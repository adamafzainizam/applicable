<p align="center"><img src="assets/banner.svg" alt="applicable: the agent prepares, you send" width="100%"></p>

<p align="center">
<img alt="licence MIT" src="https://img.shields.io/badge/licence-MIT-blue">
<img alt="python 3, standard library" src="https://img.shields.io/badge/python-3%20(stdlib)-lightgrey">
<img alt="Agent Skill format" src="https://img.shields.io/badge/format-Agent%20Skill-informational">
</p>

An Agent Skill for students and new graduates hunting for an internship or placement. It lets an agent research, draft and track while you keep control of every send. It is built from one real hunt, about 180 targets, 110+ applications, several interviews and an offer, run with an agent over about three months. Everything in it comes from that hunt, plus fixes for the problems the hunt hit.

By [adamafzainizam](https://github.com/adamafzainizam), from their own hunt.

## Try it in 30 seconds

    git clone https://github.com/adamafzainizam/applicable ~/.claude/skills/applicable
    cd ~/.claude/skills/applicable
    python3 scripts/claims_check.py examples/claims-ledger.example.json examples/draft-letter.example.txt --today 2026-03-05

    STATUS: 'ExampleApp active users' is stale
    STALE: 'ExampleApp active users' measured 54 days ago (limit 14)
    UNBACKED SKILL: 'Kubernetes' is in the draft but has no skill entry
    FAIL

That draft claims a stale user count and a skill with nothing behind it. Anything other than `PASS` means fix the draft before it goes out. The example ledger is fictional and dated March 2026, which is why `--today` is set.

## Use it

Start your agent and say something like "help me apply for internships" or "check this cover letter before I send it". The first run is an intake interview that builds a local profile (placement window, eligibility, transport, languages, what the agent may send). Later steps read that profile and never have to guess.

## What it does

| Problem in the real hunt | What the skill does about it |
|---|---|
| A stale test count sat in 14 sent letters | `claims_check.py` checks every number and skill in a draft against a ledger of measured figures |
| "Sent" was claimed when the launcher had only exited | The pre-send checklist requires confirmation in the Sent folder |
| A rebuilt tracker wiped hand-logged status | `tracker.py` rebuilds from JSON seeds and keeps status, dates and notes |
| The folder structure grew ad hoc over weeks | `scaffold.py` creates it once, after intake |
| Portal quirks cost time | `references/gotchas.md` records them, dated and best effort |

<p align="center"><img src="assets/workflow.svg" alt="Workflow: intake, research and vet, draft and check, pre-send checklist, you press Send, log and follow up" width="100%"></p>

## Install

Skills are a folder with a `SKILL.md`. For Claude Code, clone it into `~/.claude/skills/applicable` (all projects) or `.claude/skills/applicable` (one project), then start a new session. Any other agent that reads agentskills.io-style skills should work if you copy the folder to where it looks for skills. Only Claude Code has been used so far.

The scripts are plain Python 3 and need no install. Only the `.xlsx` output of the tracker needs `pip install openpyxl`. Without it the tracker writes CSV.

## What's in the repo

| Path | Purpose |
|---|---|
| `SKILL.md` | The workflow an agent follows |
| `RULES.md` | 20 rules, each with a reason and sometimes a story |
| `references/` | Playbook, gotchas, folder structure, interviews, claims ledger, pre-send checklist, handoff template, optional companions |
| `scripts/claims_check.py` | Draft against ledger |
| `scripts/tracker.py` | Seeds to workbook, hand-logged state survives rebuilds |
| `scripts/scaffold.py` | Empty working-folder structure, never overwrites |
| `scripts/md_to_txt.py` | Plain-text twin of a markdown note |
| `examples/` | Fictional persona "Sam Example", a draft that fails on purpose, example seeds |

Other agents can act as optional reviewers of a draft. You choose them at intake, and the skill never calls one on its own.

## Known limits

- Only a fictional persona has been tested. No outside user has tried it yet.
- `claims_check.py` matches text, not meaning, so it can miss a paraphrased number.
- Portal gotchas were last checked in December 2026 and will go stale. If one has, open an issue with the portal name and the date.
- The intake, draft check and scaffold have been run through a headless agent session, and the tracker workbook has been opened in LibreOffice. Real-world use will turn up more.
- Out of scope by design: bots that automate job boards, auto-submit, and scraping behind logins.

## Contributing

Issues and pull requests are welcome. Stale portal gotchas, bugs in the scripts, and fixes for problems you hit in your own hunt are the most useful. The skill is distilled from a real hunt, so new advice should come from something someone actually lived.

## Privacy

`profile.json`, `claims-ledger.json`, the working folders (`_research/`, `Tracker/`, `Application Pack/` and the rest), `sent/` and `handoff/` are git-ignored. Only fictional examples are committed. Leave those paths ignored.

## Development

    python3 -m unittest tests/test_claims_check.py tests/test_tracker.py tests/test_scaffold.py tests/test_md_to_txt.py
    python3 scripts/tracker.py rebuild --seeds examples/seeds --workbook /tmp/demo/tracker.xlsx --profile none
    python3 scripts/tracker.py check --seeds examples/seeds --workbook /tmp/demo/tracker.xlsx --profile none

12 of the 32 tests are skipped without `openpyxl`. `/tmp/demo` assumes Linux or macOS. In your own working folder the defaults apply: `python3 scripts/tracker.py rebuild` reads `_research/seeds/` and writes `Tracker/tracker.xlsx`.

## Licence

[MIT](LICENSE).
