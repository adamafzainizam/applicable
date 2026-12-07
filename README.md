# applicable

![licence MIT](https://img.shields.io/badge/licence-MIT-blue) ![python 3 stdlib](https://img.shields.io/badge/python-3%20(stdlib)-lightgrey) ![agentskills format](https://img.shields.io/badge/format-Agent%20Skill-informational)

**An Agent Skill that replicates a real internship hunt, with the hiccups fixed.**

About 180 targets, 110+ applications, several interviews and an offer, run with an agent over about three months. This skill keeps what worked and fixes what went wrong. The agent prepares. The person sends and submits.

Nothing in it is invented. The author can only speak to what they lived, and anything new is a direct fix for a documented gotcha. Distilled from a real hunt; credited to the repo owner's GitHub account.

## What it does

| Problem in the real hunt | What the skill does about it |
|---|---|
| A stale test count sat in 14 sent letters | `claims_check.py` checks every number and skill in a draft against a ledger of measured figures |
| "Sent" claimed when the launcher had only exited | The pre-send checklist requires confirmation in the Sent folder |
| A rebuilt tracker wiped hand-logged status | `tracker.py` rebuilds from JSON seeds and keeps status, dates and notes |
| Folder structure grew ad hoc over weeks | `scaffold.py` creates it once, after intake |
| Portal quirks cost time | `references/gotchas.md` records them, dated and best effort |

It also starts with an intake interview that builds a local profile (window, eligibility, transport, languages, sending permissions), so later steps never guess.

## Example

A draft that claims a stale user count and a skill with nothing behind it:

    $ python3 scripts/claims_check.py examples/claims-ledger.example.json examples/draft-letter.example.txt --today 2026-03-05
    STATUS: 'ExampleApp active users' is stale
    STALE: 'ExampleApp active users' measured 54 days ago (limit 14)
    UNBACKED SKILL: 'Kubernetes' is in the draft but has no skill entry
    FAIL

Any output other than `PASS` stops the send.

## Install

Skills are a folder with a `SKILL.md`. For Claude Code, clone into the skills folder:

    git clone https://github.com/adamafzainizam/applicable ~/.claude/skills/applicable

Other agents that read agentskills.io-style skills: copy the folder to wherever that agent looks for skills. This install route hasn't been checked from a clean machine yet.

The scripts are plain Python 3. Only the `.xlsx` output of the tracker needs `pip install openpyxl`. Without it the tracker writes CSV.

## Try it

    python3 -m unittest tests/test_claims_check.py tests/test_tracker.py tests/test_scaffold.py tests/test_md_to_txt.py
    python3 scripts/tracker.py rebuild --seeds examples/seeds --workbook /tmp/demo/tracker.xlsx --profile none
    python3 scripts/tracker.py check --seeds examples/seeds --workbook /tmp/demo/tracker.xlsx --profile none

The tracker tests are skipped without `openpyxl`. In your own working folder the defaults apply: `python3 scripts/tracker.py rebuild` reads `_research/seeds/` and writes `Tracker/tracker.xlsx`.

## What's in the repo

| Path | Purpose |
|---|---|
| `SKILL.md` | The workflow an agent follows |
| `RULES.md` | 20 rules, each with a reason and sometimes a story |
| `references/` | Playbook, gotchas, folder structure, interviews, claims ledger, pre-send checklist, handoff template, optional companions |
| `scripts/claims_check.py` | Draft vs ledger checker |
| `scripts/tracker.py` | Seeds to workbook, hand-logged state survives rebuilds |
| `scripts/scaffold.py` | Empty working-folder structure, never overwrites |
| `scripts/md_to_txt.py` | Plain-text twin of a markdown note |
| `examples/` | Fictional persona "Sam Example", a draft that fails on purpose, example seeds |

It works with any agent that reads agentskills.io-style skills. The agent running the skill is the host. Every other agent is an optional reviewer, offered to the person and never called unprompted.

## Not included

Bots that automate job boards, auto-submit, and scraping behind logins.

## Known limits

- Only a fictional persona has been tested. No stranger has used it yet.
- `claims_check.py` matches text, not meaning, so it can miss a paraphrased number.
- Portal gotchas are dated Dec 2026 and will go stale.
- The tracker and scaffold have unit tests but haven't been driven through a full agent session.

## Privacy

`profile.json`, `claims-ledger.json`, the working folders (`_research/`, `Tracker/`, `Application Pack/` and the rest), `sent/` and `handoff/` are git-ignored. Only fictional examples are committed. Keep it that way.

## Licence

MIT.
