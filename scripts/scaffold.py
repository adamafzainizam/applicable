#!/usr/bin/env python3
"""Create the empty working-folder structure for a new hunt.

A fix for building the structure ad hoc over weeks. Run it once after intake.
It never overwrites: a file that already exists is kept and reported.

Usage:
    scaffold.py TARGET_DIR [--offer NAME ...] [--event NAME ...]

--offer NAME  also create "NAME-offer/" with "Blank forms to fill by hand/"
--event NAME  also create an event folder such as "Career Fair/"
"""
import argparse
import os
import sys

ENTRY = """# Entry file

<!-- Order: standing rule, session closures (newest first), person, constraints,
documents table, files table, working notes. Newer blocks supersede older ones.
Keep this file under about 300 lines; consolidate old closures into one
summary block when it grows (a fix: the original grew very long). -->

STANDING RULE: always use the latest CV and resume from `Application Pack/`.

## Session closed, <date>: read <closure note in Planning/> first

## Who the person is
<from profile.json>

## Hard constraints
<window, eligibility, transport in the person's own words, pay floor>

## Documents (what is current, what is stale, with dates)

## Files

## Working notes
"""

FILES = {
    ".gitignore": "# Everything in a hunt folder is personal data. If you ever run git here, nothing is tracked by default.\n*\n!.gitignore\n",
    "AGENTS.md": ENTRY,
    "Application Pack/README.md": "Attachments only, as PDF. Every file ends with ' - <Full Name>.pdf'. Nothing else lives here, so attaching is always straight from this folder.\n",
    "Application Pack/Email Copies/README.md": "Smaller (about 150 dpi) copies of the scanned school documents, same filenames, for email. Originals stay one level up for printing.\n",
    "Application Pack/_source/README.md": "Builders, never attached. Edit the source, rebuild, copy the PDF up into Application Pack/. Never hand-edit a PDF. Check page budgets with pdfinfo after every build.\n",
    "Application Pack/_source/letters/README.md": "One JSON file per company: the letter's variable parts.\n",
    "Application Pack/_source/cv/README.md": "build script plus generated document and PDF. Page budget: set in profile.json.\n",
    "Application Pack/_source/resume/README.md": "build script plus generated document and PDF. Page budget: set in profile.json.\n",
    "Certificates/README.md": "One line per file: what it is, and which dates are PRINTED on the document versus inferred from file dates. Name files 'YYYY-MM-DD Issuer Title - Certificate.pdf'. Verify against the CV once, and again when the CV changes.\n",
    "Cover Letters/README.md": "Drafted text as plain text and markdown, plus the exact text of each sent batch as 'Sent Emails - <batch> - <date>.txt'. These are the record of what employers received. Never edit them.\n",
    "Email Templates/README.md": "Reusable templates: application, follow-up, phone script; collecting documents, asking for the company list, schedule questions, forwarding offers; accepting, declining, chasing the written letter.\n",
    "Planning/README.md": "One dated note per session or decision, named '<Topic> - <D Month YYYY>'. Each .md has a generated .txt twin. The latest session closure is the entry point for the next session.\n",
    "Reference/README.md": "Source-of-truth documents that are not the person's own (official programme structure, the school's briefing). Anything stale goes in a folder with a loud warning not to use it.\n",
    "_research/README.md": "Working data, never attached. seeds/ holds the dated seed files (the tracker's source of truth). role_types.json and pruned_<date>.json sit here. Raw research with source URLs goes in out/.\n",
    "_research/seeds/README.md": "Dated seed files. When two seeds define a company, the first file read wins: edit the existing seed, do not add a new dated one.\n",
    "_research/out/README.md": "Raw verified research with source URLs.\n",
    "_research/role_types.json": "{}\n",
    "Tracker/README.md": "The one workbook. Rebuilt with scripts/tracker.py, never hand-edited, except Status, dates and notes typed into the Tracker sheet, which a rebuild preserves.\n",
    "Tools/README.md": "Tiny utilities, such as scripts/md_to_txt.py from the applicable repo, which makes the .txt twin of every markdown note. Trap: the rule character differs per file. Record which one each file uses here and pass it as the third argument, or regenerating rewrites every horizontal rule.\n",
    "sent/README.md": "Frozen copies of what went out. Never silently replace a sent bundle. Build a new one.\n",
}


def plan(target, offers=(), events=()):
    files = dict(FILES)
    for name in events:
        files[f"{name}/README.md"] = "Event material (for example photographed flyers), decoded into leads and logged in _research/.\n"
    for name in offers:
        files[f"{name}-offer/README.md"] = "The acceptance, the forms the employer needs, and filled copies.\n"
        files[f"{name}-offer/Blank forms to fill by hand/README.md"] = "Forms the person completes by hand. The agent never pre-fills them.\n"
    return files


def scaffold(target, offers=(), events=(), out=print):
    created, kept = [], []
    for rel, text in plan(target, offers, events).items():
        path = os.path.join(target, *rel.split("/"))
        os.makedirs(os.path.dirname(path), exist_ok=True)
        if os.path.exists(path):
            kept.append(rel)
            out(f"kept (exists): {rel}")
            continue
        with open(path, "x", encoding="utf-8") as f:  # "x" refuses to overwrite
            f.write(text)
        created.append(rel)
    out(f"created {len(created)} file(s), kept {len(kept)}")
    return created, kept


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    p.add_argument("target")
    p.add_argument("--offer", action="append", default=[])
    p.add_argument("--event", action="append", default=[])
    a = p.parse_args(argv)
    scaffold(a.target, a.offer, a.event)
    return 0


if __name__ == "__main__":
    sys.exit(main())
