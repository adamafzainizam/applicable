#!/usr/bin/env python3
"""Application tracker rebuilt from JSON seed files.

Seeds are the source of truth. A rebuild merges them into a workbook and keeps
everything the person logged by hand in the Tracker sheet.

Commands:
    consolidate   seeds -> merged_rows.json
    build         merged_rows.json -> workbook (backs up the old one first)
    rebuild       consolidate + build
    check         list follow-ups due, stale drafts, rows without a verified contact

Needs openpyxl for .xlsx. Without it, the Directory and Tracker are written as
CSV files next to the workbook path. Everything else is standard library.
"""
import argparse
import csv
import json
import os
import re
import shutil
import sys
from datetime import date, datetime

try:
    import openpyxl
    from openpyxl.comments import Comment
    from openpyxl.styles import Font, PatternFill
    from openpyxl.worksheet.datavalidation import DataValidation
except ImportError:  # CSV fallback
    openpyxl = None

DEFAULT_STATUSES = ["Not started", "Drafted", "Sent", "Followed up",
                    "Interview", "Offered", "Rejected", "Declined"]
DEFAULT_ROLE_TYPES = ["SOFTWARE", "MIXED", "HOLD", "INELIGIBLE"]
UNCLASSIFIED = "UNCLASSIFIED"
SUFFIXES = {"sdn", "bhd", "ltd", "limited", "inc", "llc", "group", "co", "corp",
            "company", "plc", "pte", "gmbh", "ag"}
DIRECTORY_COLS = [
    ("Company", "name"), ("Region", "region"), ("Role type", "role_type"),
    ("Area", "area"), ("What they do", "what_they_do"),
    ("Why relevant", "why_relevant"), ("Website", "website"),
    ("Careers URL", "careers_url"), ("HR email", "hr_email"),
    ("Enquiry email", "enquiry_email"), ("Phone", "general_phone"),
    ("Address", "address"), ("Transit", "transit"), ("Job links", "job_links"),
    ("Verified", "verified"), ("Route", "route"), ("Apply via", "apply_via"),
]
LOGGED = ["Status", "Date drafted", "Date sent", "Follow-up due",
          "Reply received?", "Offer (Y/N)", "Result / notes"]
TRACKER_COLS = (["Company", "Region", "Role type", "Area", "Primary contact",
                 "Phone"] + LOGGED)
REPLY_VALUES = ["Y", "N", "Pending"]
RESERVED_SEED_NAMES = ("role_types.json",)


# ---------------------------------------------------------------- helpers
def first_key(name):
    """De-dupe key: first significant word, or first two if it is under 3 chars."""
    words = [w for w in re.split(r"[^a-z0-9]+", name.lower()) if w]
    words = [w for w in words if w not in SUFFIXES] or words
    if not words:
        return ""
    if len(words[0]) < 3 and len(words) > 1:
        return words[0] + " " + words[1]
    return words[0]


def load_json(path, default=None):
    if not os.path.exists(path):
        return default
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def find_support(seeds_dir, pattern_name):
    """Look for a support file in the seeds folder, then its parent."""
    for d in (seeds_dir, os.path.dirname(os.path.abspath(seeds_dir))):
        p = os.path.join(d, pattern_name)
        if os.path.exists(p):
            return p
    return None


def load_profile_settings(profile_path):
    prof = load_json(profile_path, {}) if profile_path else {}
    t = prof.get("tracker", {}) if isinstance(prof, dict) else {}
    statuses = t.get("statuses") or DEFAULT_STATUSES
    return {
        "statuses": statuses,
        # The first status means "not worked yet". The names below are what
        # `check` looks for, so a custom status list keeps working.
        "not_started": statuses[0],
        "sent_status": t.get("sent_status", "Sent"),
        "drafted_status": t.get("drafted_status", "Drafted"),
        "role_types": t.get("role_types") or DEFAULT_ROLE_TYPES,
        "region_priority": t.get("region_priority") or [],
    }


def to_iso(v):
    if isinstance(v, (datetime, date)):
        return v.strftime("%Y-%m-%d")
    return "" if v is None else str(v).strip()


def parse_date(v):
    s = to_iso(v)[:10]
    try:
        return date.fromisoformat(s)
    except ValueError:
        return None


# ------------------------------------------------------------ consolidate
def consolidate(seeds_dir, settings, out=print):
    """Merge seeds. Returns (rows, stats). First file defining a company wins."""
    files = sorted(f for f in os.listdir(seeds_dir)
                   if f.endswith(".json") and f not in RESERVED_SEED_NAMES
                   and not f.startswith("pruned_"))
    merged, order = {}, []
    for fn in files:
        data = load_json(os.path.join(seeds_dir, fn), [])
        if not isinstance(data, list):
            out(f"WARNING: {fn} is not a list of companies, skipped")
            continue
        for c in data:
            key = first_key(c.get("name", ""))
            if not key:
                out(f"WARNING: {fn} has a row with no name, skipped")
                continue
            if key not in merged:
                merged[key] = dict(c, _source=fn)
                order.append(key)
            else:
                fold(merged[key], c)

    prefixes = []
    for d in {seeds_dir, os.path.dirname(os.path.abspath(seeds_dir))}:
        for fn in sorted(os.listdir(d)):
            if fn.startswith("pruned_") and fn.endswith(".json"):
                for p in load_json(os.path.join(d, fn), {}).get("prefixes", []):
                    prefixes.append(p["prefix"].lower())
    rows, pruned = [], 0
    for key in order:
        r = merged[key]
        if any(r["name"].lower().startswith(p) for p in prefixes):
            pruned += 1
            continue
        rows.append(r)

    rt_path = find_support(seeds_dir, "role_types.json")
    role_types = load_json(rt_path, {}) if rt_path else {}
    unclassified = []
    for r in rows:
        entry = role_types.get(r["name"])
        if entry:
            r["role_type"], r["role_note"] = entry.get("type", UNCLASSIFIED), entry.get("note", "")
        else:
            r["role_type"], r["role_note"] = UNCLASSIFIED, ""
        if r["role_type"] == UNCLASSIFIED:
            unclassified.append(r["name"])
            out(f"UNCLASSIFIED role type: {r['name']}")

    rt_order = settings["role_types"] + [UNCLASSIFIED]
    reg = settings["region_priority"]

    def sort_key(r):
        region = r.get("region", "")
        ri = reg.index(region) if region in reg else len(reg)
        ti = rt_order.index(r["role_type"]) if r["role_type"] in rt_order else len(rt_order)
        return (ri, region, ti, 0 if r.get("route") == "posted" else 1, r["name"].lower())

    rows.sort(key=sort_key)
    return rows, {"rows": len(rows), "pruned": pruned, "unclassified": len(unclassified)}


def fold(base, later):
    """Fold a later duplicate into the first definition. The first file wins."""
    for k, v in later.items():
        if k in ("name", "notes", "job_links", "tracker_seed") or k.startswith("_"):
            continue
        if v not in (None, "", []) and base.get(k) in (None, "", []):
            base[k] = v
    if later.get("notes") and later["notes"] not in (base.get("notes") or ""):
        base["notes"] = " | ".join(x for x in (base.get("notes"), later["notes"]) if x)
    links = list(base.get("job_links") or [])
    for l in later.get("job_links") or []:
        if l not in links:
            links.append(l)
    if links:
        base["job_links"] = links
    if "tracker_seed" not in base and "tracker_seed" in later:
        base["tracker_seed"] = later["tracker_seed"]


# ------------------------------------------------------------ read workbook
def read_logged(workbook, out=print, not_started="Not started"):
    """Read hand-logged rows from the Tracker sheet BY HEADER NAME.

    Returns {company: {field: value}} for rows that were actually worked.
    """
    table = read_tracker_table(workbook)
    worked = {}
    for rec in table:
        name = to_iso(rec.get("Company"))
        if not name:
            continue
        vals = {h: to_iso(rec.get(h)) for h in LOGGED}
        status = vals["Status"]
        if (status and status != not_started) or any(
                vals[h] for h in LOGGED if h != "Status"):
            worked[name] = vals
    return worked


def read_tracker_table(workbook):
    """Return the Tracker rows as a list of {header: value}."""
    if openpyxl and os.path.exists(workbook):
        wb = openpyxl.load_workbook(workbook, data_only=True)
        if "Tracker" not in wb.sheetnames:
            return []
        ws = wb["Tracker"]
        rows = list(ws.iter_rows(values_only=True))
        if not rows:
            return []
        head = [str(h) if h is not None else "" for h in rows[0]]
        return [dict(zip(head, r)) for r in rows[1:]]
    csv_path = os.path.splitext(workbook)[0] + "_tracker.csv"
    if os.path.exists(csv_path):
        with open(csv_path, newline="", encoding="utf-8") as f:
            return list(csv.DictReader(f))
    return []


# ------------------------------------------------------------------ build
def apply_state(rows, worked, out=print):
    """Decide each row's logged fields. Returns (state, stats)."""
    state, stats = {}, {"carried": 0, "seeded": 0, "force_seeded": 0}
    forced = []
    for r in rows:
        name = r["name"]
        seed = r.get("tracker_seed") or {}
        seed_vals = {h: to_iso(seed.get(h)) for h in LOGGED if seed.get(h)}
        if seed.get("force_seed") and seed_vals:
            state[name] = dict({h: "" for h in LOGGED}, **seed_vals)
            stats["force_seeded"] += 1
            forced.append(name)
        elif name in worked:
            state[name] = worked[name]
            stats["carried"] += 1
        elif seed_vals:
            state[name] = dict({h: "" for h in LOGGED}, **seed_vals)
            stats["seeded"] += 1
        else:
            state[name] = {h: "" for h in LOGGED}
    for name in forced:
        out(f"FORCE-SEEDED: {name} (seed overrode the workbook)")
    names = {r["name"] for r in rows}
    for name in sorted(set(worked) - names):
        out(f"WARNING: worked row '{name}' is in the workbook but in no seed (or was "
            f"pruned) and is NOT in the rebuilt Tracker. Add it to a seed file.")
    return state, stats


def primary_contact(r):
    return r.get("apply_via") or r.get("hr_email") or r.get("enquiry_email") or ""


def backup(workbook, backups_dir):
    if not os.path.exists(workbook):
        return None
    os.makedirs(backups_dir, exist_ok=True)
    stamp = datetime.now().strftime("%Y%m%d-%H%M%S")
    base, ext = os.path.splitext(os.path.basename(workbook))
    dest = os.path.join(backups_dir, f"{base}_{stamp}{ext}")
    n = 1
    while os.path.exists(dest):
        dest = os.path.join(backups_dir, f"{base}_{stamp}_{n}{ext}")
        n += 1
    shutil.copy2(workbook, dest)
    return dest


REGION_FILLS = ["DDEBF7", "E2EFDA", "FFF2CC", "FCE4D6", "EDEDED"]
ROLE_FILLS = {"SOFTWARE": "C6EFCE", "MIXED": "FFEB9C", "HOLD": "D9D9D9",
              "INELIGIBLE": "F4B084", UNCLASSIFIED: "FFC7CE"}


def build(rows, state, workbook, settings):
    directory = [[r.get(k, "") if k != "job_links" else "\n".join(r.get("job_links") or [])
                  for _, k in DIRECTORY_COLS] for r in rows]
    tracker = [[r["name"], r.get("region", ""), r["role_type"], r.get("area", ""),
                primary_contact(r), r.get("general_phone", "")]
               + [state[r["name"]][h] for h in LOGGED] for r in rows]
    os.makedirs(os.path.dirname(os.path.abspath(workbook)), exist_ok=True)
    if openpyxl is None:
        base = os.path.splitext(workbook)[0]
        for suffix, head, body in (("_directory.csv", [h for h, _ in DIRECTORY_COLS], directory),
                                   ("_tracker.csv", TRACKER_COLS, tracker)):
            with open(base + suffix, "w", newline="", encoding="utf-8") as f:
                w = csv.writer(f)
                w.writerow(head)
                w.writerows(body)
        return base + "_tracker.csv"

    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Directory"
    ws.append([h for h, _ in DIRECTORY_COLS])
    regions = []
    for r, vals in zip(rows, directory):
        ws.append(vals)
        i = ws.max_row
        reg = r.get("region", "")
        if reg not in regions:
            regions.append(reg)
        ws.cell(i, 2).fill = PatternFill("solid", fgColor=REGION_FILLS[regions.index(reg) % len(REGION_FILLS)])
        ws.cell(i, 3).fill = PatternFill("solid", fgColor=ROLE_FILLS.get(r["role_type"], "FFFFFF"))
        if r.get("verified"):
            ws.cell(i, 1).fill = PatternFill("solid", fgColor="92D050")
        note = " | ".join(x for x in (r.get("role_note"), r.get("notes")) if x)
        if note:
            ws.cell(i, 1).comment = Comment(note, "tracker.py")
        for col, key in ((7, "website"), (8, "careers_url"), (17, "apply_via")):
            if r.get(key):
                ws.cell(i, col).hyperlink = r[key]
        for col, key in ((9, "hr_email"), (10, "enquiry_email")):
            if r.get(key):
                ws.cell(i, col).hyperlink = "mailto:" + r[key]
    style_header(ws, len(DIRECTORY_COLS))

    wt = wb.create_sheet("Tracker")
    wt.append(TRACKER_COLS)
    for row in tracker:
        wt.append(row)
    style_header(wt, len(TRACKER_COLS))
    n = max(wt.max_row, 2)
    col = lambda h: openpyxl.utils.get_column_letter(TRACKER_COLS.index(h) + 1)
    dv1 = DataValidation(type="list", formula1='"' + ",".join(settings["statuses"]) + '"', allow_blank=True)
    dv2 = DataValidation(type="list", formula1='"' + ",".join(REPLY_VALUES) + '"', allow_blank=True)
    dv3 = DataValidation(type="list", formula1='"Y,N"', allow_blank=True)
    for dv, h in ((dv1, "Status"), (dv2, "Reply received?"), (dv3, "Offer (Y/N)")):
        wt.add_data_validation(dv)
        dv.add(f"{col(h)}2:{col(h)}{n + 200}")
    for i in range(2, wt.max_row + 1):
        rt = wt.cell(i, 3).value
        wt.cell(i, 3).fill = PatternFill("solid", fgColor=ROLE_FILLS.get(rt, "FFFFFF"))

    wr = wb.create_sheet("Read me")
    for line in README_LINES:
        wr.append([line])
    wr.column_dimensions["A"].width = 110
    for row in wr.iter_rows():
        for cell in row:
            cell.alignment = openpyxl.styles.Alignment(wrap_text=True, vertical="top")
    wb.save(workbook)
    return workbook


def style_header(ws, ncols):
    for c in range(1, ncols + 1):
        ws.cell(1, c).font = Font(bold=True)
        ws.column_dimensions[openpyxl.utils.get_column_letter(c)].width = 22
    ws.freeze_panes = "B2"
    ws.auto_filter.ref = ws.dimensions


README_LINES = [
    "Read me",
    "",
    "The seed files are the source of truth. This workbook is rebuilt from them.",
    "Status, dates, reply, offer and notes typed in the Tracker sheet survive a rebuild, matched by company name.",
    "A company that exists only in this workbook is DROPPED on the next rebuild. Add it to a seed file first.",
    "When two seeds define the same company, the first file read wins. Edit the existing seed. Do not add a new dated file.",
    "UNCLASSIFIED role type means the company is missing from role_types.json. Classify it. Nothing defaults.",
    "",
    "Route: posted = the company advertised a placement. speculative = a direct approach to a company that did not.",
    "Verified (green company cell) = the contact was checked on the company's own site.",
    "The agent prepares. The person sends and submits.",
]


# ------------------------------------------------------------------ check
def check(workbook, merged_path, today=None, out=print, settings=None):
    settings = settings or load_profile_settings(None)
    today = today or date.today()
    table = read_tracker_table(workbook)
    merged = {r["name"]: r for r in (load_json(merged_path, []) or [])}
    found = 0
    for rec in table:
        name, status = to_iso(rec.get("Company")), to_iso(rec.get("Status"))
        if status == settings["sent_status"]:
            due = parse_date(rec.get("Follow-up due"))
            if due and due <= today:
                out(f"FOLLOW-UP DUE: {name} (due {due.isoformat()})")
                found += 1
        elif status == settings["drafted_status"]:
            d = parse_date(rec.get("Date drafted"))
            if d and (today - d).days > 7:
                out(f"STALE DRAFT: {name} drafted {(today - d).days} days ago")
                found += 1
    for name, r in merged.items():
        if not r.get("verified") or not primary_contact(r):
            out(f"NO VERIFIED CONTACT: {name}")
            found += 1
    out(f"check: {found} item(s)")
    return found


# ------------------------------------------------------------------- main
def run(args, out=print):
    settings = load_profile_settings(args.profile)
    merged_path = args.merged or os.path.join(os.path.dirname(os.path.abspath(args.workbook)), "merged_rows.json")
    cmd = args.command
    if cmd in ("consolidate", "rebuild"):
        rows, stats = consolidate(args.seeds, settings, out)
        os.makedirs(os.path.dirname(merged_path), exist_ok=True)
        with open(merged_path, "w", encoding="utf-8") as f:
            json.dump(rows, f, indent=1, ensure_ascii=False)
    else:
        rows, stats = None, {}
    if cmd in ("build", "rebuild"):
        if rows is None:
            rows = load_json(merged_path, [])
        worked = read_logged(args.workbook, out, settings["not_started"])
        state, s2 = apply_state(rows, worked, out)
        bk = backup(args.workbook, args.backups or os.path.join(
            os.path.dirname(os.path.abspath(args.workbook)), "backups"))
        written = build(rows, state, args.workbook, settings)
        if bk:
            out(f"backup: {bk}")
        out(f"wrote {written}")
        stats.update(s2, rows=len(rows))
    if cmd == "check":
        return 1 if check(args.workbook, merged_path, out=out, settings=settings) else 0
    if stats:
        out("rows={rows} carried-over={carried} seeded={seeded} force-seeded={force_seeded} "
            "UNCLASSIFIED={unclassified} pruned={pruned}".format(
                **{k: stats.get(k, 0) for k in ("rows", "carried", "seeded", "force_seeded", "unclassified", "pruned")}))
    return 0


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    p.add_argument("command", choices=["consolidate", "build", "rebuild", "check"])
    p.add_argument("--seeds", default="_research/seeds")
    p.add_argument("--workbook", default="Tracker/tracker.xlsx")
    p.add_argument("--merged", help="default: merged_rows.json next to the workbook")
    p.add_argument("--backups", help="default: backups/ next to the workbook")
    p.add_argument("--profile", default="profile.json")
    return run(p.parse_args(argv))


if __name__ == "__main__":
    sys.exit(main())
