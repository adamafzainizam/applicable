#!/usr/bin/env python3
"""Check a draft text file against a claims ledger.

Flags numbers and skill names in the draft that are missing from the ledger.
For ledger entries the draft actually uses, also flags a status that is not
"current" and a measurement older than --max-days. Exit code 0 = clean, 1 = problems found, 2 = bad input.
Stdlib only.

Usage:
    claims_check.py LEDGER.json DRAFT.txt [--max-days 14] [--today YYYY-MM-DD]

Do not run this on frozen sent letters: they keep their old numbers on purpose.
"""
import argparse
import json
import re
import sys
from datetime import date

NUM_RE = re.compile(r"(?<![\w.])\d[\d,]*(?:\.\d+)?%?")


MONTH = (r"(?:jan(?:uary)?|feb(?:ruary)?|mar(?:ch)?|apr(?:il)?|may|june?|july?|"
         r"aug(?:ust)?|sep(?:t(?:ember)?)?|oct(?:ober)?|nov(?:ember)?|dec(?:ember)?)")
BEFORE_MONTH = re.compile(r"\b" + MONTH + r"\.?\s+(?:the\s+)?$", re.I)
AFTER_MONTH = re.compile(r"(?:st|nd|rd|th)?\s*(?:of\s+)?" + MONTH + r"\b", re.I)
ORDINAL = re.compile(r"(?:st|nd|rd|th)\b", re.I)
YEAR_WORD = re.compile(r"\b(?:in|since|from|until|till|during|of)\s+$", re.I)
YEAR_RANGE = re.compile(r"(?:19|20)\d\d\s*[-\u2013]\s*$")
YEAR_RANGE_AFTER = re.compile(r"\s*[-\u2013]\s*(?:19|20)\d\d\b")
ISO_DATE = re.compile(r"\b\d{4}-\d{2}-\d{2}\b")


def numbers_in(text):
    """Return the set of normalised numbers in text (commas removed).

    Dates are not claims and are skipped: ISO dates, day numbers next to a month
    name, ordinals, and a 4-digit 19xx/20xx year that has date context (a month
    name, "in", "since", "class of", a range). A number written with a comma is
    never a year. A bare "2000 users" is still checked.
    """
    text = ISO_DATE.sub(" ", text)
    found = set()
    for m in NUM_RE.finditer(text):
        raw = m.group(0).rstrip(",")
        norm = raw.replace(",", "")
        before, after = text[:m.start()], text[m.end():]
        if "," not in raw and re.fullmatch(r"\d{1,2}", norm) and int(norm) <= 31:
            if ORDINAL.match(after) or BEFORE_MONTH.search(before) or AFTER_MONTH.match(after):
                continue
        if "," not in raw and re.fullmatch(r"(?:19|20)\d\d", norm):
            if (BEFORE_MONTH.search(before) or YEAR_WORD.search(before)
                    or YEAR_RANGE.search(before) or YEAR_RANGE_AFTER.match(after) or AFTER_MONTH.match(after.lstrip())):
                continue
        found.add(norm)
    return found


def check(ledger, draft, max_days=14, today=None):
    """Return a list of problem strings. Empty list means clean."""
    today = today or date.today()
    problems = []
    entries = ledger.get("entries", [])
    ignore = {str(n) for n in ledger.get("ignore_numbers", [])}

    draft_nums = numbers_in(draft)
    low = draft.lower()

    def word_in_draft(term):
        return re.search(r"(?<!\w)" + re.escape(term.lower()) + r"(?!\w)", low) is not None

    backed = set()
    skills = set()
    for e in entries:
        status = e.get("status", "current")
        label = e.get("claim", "?")
        nums = numbers_in(str(e.get("value", "")))
        backed |= nums
        if e.get("kind") == "skill":
            skills.add(label.lower())
        # Only entries the draft actually uses can be stale or superseded.
        used = bool(nums & draft_nums) or word_in_draft(label)
        if not used:
            continue
        if status != "current":
            problems.append(f"STATUS: '{label}' is {status}")
        try:
            age = (today - date.fromisoformat(e["measured_on"])).days
        except (KeyError, ValueError):
            problems.append(f"DATE: '{label}' has no valid measured_on")
            continue
        if age > max_days:
            problems.append(f"STALE: '{label}' measured {age} days ago (limit {max_days})")

    for n in sorted(draft_nums - backed - ignore, key=lambda x: (len(x), x)):
        problems.append(f"UNBACKED NUMBER: {n} is not in the ledger")

    for term in ledger.get("skill_vocabulary", []):
        if word_in_draft(term) and term.lower() not in skills:
            problems.append(f"UNBACKED SKILL: '{term}' is in the draft but has no skill entry")
    return problems


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    p.add_argument("ledger")
    p.add_argument("draft")
    p.add_argument("--max-days", type=int, default=14)
    p.add_argument("--today", help="override today's date (YYYY-MM-DD), for tests")
    a = p.parse_args(argv)
    try:
        with open(a.ledger, encoding="utf-8") as f:
            ledger = json.load(f)
        with open(a.draft, encoding="utf-8") as f:
            draft = f.read()
        today = date.fromisoformat(a.today) if a.today else None
    except (OSError, ValueError) as e:
        print(f"error: {e}", file=sys.stderr)
        return 2
    problems = check(ledger, draft, a.max_days, today)
    for line in problems:
        print(line)
    print("FAIL" if problems else "PASS")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
