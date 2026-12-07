# job-hunt-guardrails

An Agent Skill (SKILL.md format) with guardrails for a long, agent-assisted job or internship hunt. The agent drafts and verifies. The person sends.

Tailoring, trackers and Gmail drafts are already covered well by projects like career-ops and ai-job-search. This skill covers what happens over weeks of use: figures going stale in sent letters, "sent" claimed without checking, reviewers silently swapped, and institution-mandated placements with fixed rules.

## What's in it

- `RULES.md`: eight rules, each with a reason.
- `SKILL.md`: the workflow any agent that reads agentskills.io-style skills can follow, starting with an intake interview that builds a local profile.
- `scripts/claims_check.py`: checks a draft against a ledger of measured figures. Stdlib only.
- `references/`: ledger format, pre-send checklist, intake questions, handoff template, optional companion skills.
- `examples/`: a fictional persona ("Sam Example") and a draft that fails the check.

## Try the checker

    python3 -m unittest tests/test_claims_check.py
    python3 scripts/claims_check.py examples/claims-ledger.example.json examples/draft-letter.example.txt

The example draft fails on purpose: one figure is stale and one skill has no backing entry.

## Privacy

`profile.json`, `claims-ledger.json`, `sent/` and `handoff/` are git-ignored. Only fictional examples are committed. Keep it that way.

## Status

v0.1. The tracker script is designed but not written.

## Licence

MIT.
