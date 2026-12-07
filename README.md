# applicable

An Agent Skill (SKILL.md format) that replicates a real internship hunt: about 180 targets, 110+ applications, several interviews and an offer, run with an agent over about three months. It adds fixes so you skip the hiccups and gotchas. Nothing in it is invented. The author can only speak to what they lived, and anything new is a direct fix for a documented gotcha.

Distilled from a real hunt; credited to the repo owner's GitHub account.

The agent prepares. The person sends and submits. It works with any agent that reads agentskills.io-style skills. The agent running the skill is the host, and every other agent is an optional reviewer.

## What's in it

- `RULES.md`: the rules, each with a reason and sometimes a story.
- `SKILL.md`: the workflow, starting with an intake interview that builds a local profile.
- `references/`: playbook, gotchas (dated Dec 2026, best effort), folder structure, interviews, claims ledger, pre-send checklist, handoff template, optional companions.
- `scripts/claims_check.py`: checks a draft against a ledger of measured figures. Stdlib only.
- `scripts/tracker.py`: rebuilds an `.xlsx` tracker from JSON seeds and keeps hand-logged status across rebuilds. Needs `openpyxl` for `.xlsx`, and falls back to CSV without it.
- `scripts/scaffold.py`: creates the empty working-folder structure with README stubs, never overwriting. A fix for building it ad hoc.
- `scripts/md_to_txt.py`: makes the plain-text twin of a markdown note.
- `examples/`: fictional persona ("Sam Example"), a draft that fails the check, and example seeds.

## Try it

    python3 -m unittest tests/test_claims_check.py tests/test_tracker.py tests/test_scaffold.py tests/test_md_to_txt.py
    python3 scripts/claims_check.py examples/claims-ledger.example.json examples/draft-letter.example.txt
    python3 scripts/tracker.py rebuild --seeds examples/seeds --workbook /tmp/demo/tracker.xlsx --profile none
    python3 scripts/tracker.py check --seeds examples/seeds --workbook /tmp/demo/tracker.xlsx --profile none

The tracker tests are skipped when `openpyxl` isn't installed (`pip install openpyxl`). The example draft fails on purpose. In your own working folder the defaults apply, so `python3 scripts/tracker.py rebuild` reads `_research/seeds/` and writes `Tracker/tracker.xlsx`.

## Not included

Bots that automate job boards, auto-submit, and scraping behind logins.

## Privacy

`profile.json`, `claims-ledger.json`, the working folders (`_research/`, `Tracker/`, `Application Pack/` and the rest), `sent/` and `handoff/` are git-ignored. Only fictional examples are committed. Keep it that way.

## Licence

MIT.
