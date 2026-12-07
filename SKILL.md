---
name: applicable
description: Use when the user wants help finding, applying for, or following up on a job or internship placement: choosing roles, writing or checking cover letters and application emails, tracking applications, preparing for interviews, or before anything is sent to an employer. It replicates one real hunt (about 180 targets, an offer) with its gotchas fixed. The agent prepares and the person sends.
license: MIT
---

# applicable

This skill replicates a real internship hunt (about 180 targets, 110+ applications, several interviews and an offer, run with an agent over about three months), with fixes so you skip the hiccups and gotchas. Do not invent workflows or advice that did not happen in that hunt. Anything new here is a direct fix for a documented gotcha.

The agent prepares. The person sends and submits. Never auto-apply.

## Scope

In scope: the tracker, file structure, handoff, company vetting, letters and document packs, follow-ups, interview prep, portal gotchas, the rules and the pre-send checklist.

Out of scope: bots that automate job boards, auto-submit, scraping behind logins.

## 1. First run: intake

If `profile.json` doesn't exist in the working folder, do nothing else until it does. Follow `references/intake.md`:

- Identify the host (the agent running this skill). If you can't tell, ask the person which agent they are running.
- Interview with the host's structured-question tool if it has one (for example `AskUserQuestion` in Claude Code): 2-4 options per question, with a free-text "Other" where the tool allows it. If the host has none, ask numbered questions in plain text.
- Keep questions neutral. Summarise after each round and let the person correct it.
- End with an open round: what else the person wants to add (free text, skip allowed). Store it under `extra`.
- Run `python3 scripts/scaffold.py <target folder>` to create the working structure (`references/folder-structure.md`). It never overwrites. It is a fix for building the structure ad hoc.
- Write `profile.json` in the root of that folder, next to `AGENTS.md`. The scaffold gives the folder its own `.gitignore`. In this repo `profile.json` is ignored too, and only `profile.example.json` (fictional) is committed.
- Keep the root entry file (`AGENTS.md` or the host's equivalent) under about 300 lines and consolidate old closures when it grows. This is a fix, since the original grew very long.

Every later step reads the profile. Never fill a gap with a guess. Ask.

## 2. Per company

Follow `references/playbook.md`. In short: research, choose the route, vet legitimacy, draft a letter naming a role the company really advertised, wording pass, review, standard attachments, the person sends, log, follow up at the profile's interval.

Before drafting:
1. Check the role against the placement rules in the profile (window, documents, eligibility, commute). If it doesn't fit, tell the person before drafting.
2. Re-measure every figure you plan to use (rule 1). Record it in the claims ledger (`references/claims-ledger.md`).
3. Only claim a skill if something the person built and ran backs it, including lines you wrote yourself.

Drafting:
- Write in the employer's language. State eligibility gaps plainly.
- Use the person's own wording on transport and other recorded limits.
- No personal details in any URL. Never type ID numbers or guess sensitive answers.
- Run an anti-AI-prose pass (tools in `references/companion-skills.md`, or by hand).
- Run `python3 scripts/claims_check.py claims-ledger.json draft.txt`. Any output other than PASS is a stop.
- CV and resume come from source with a page budget. Never send from an old copy.

## 3. Before any send

Walk `references/pre-send-checklist.md` line by line. Report PASS or FAIL with evidence for each. One FAIL stops the send.

- Verify the recipient address on the company's own site. Never infer it from a naming pattern.
- If the person named a reviewer (a person, or a second agent or model) and it's unavailable, stop and tell them. Never substitute.
- Never call a reviewer unless the person asked for it. The host is never its own reviewer.
- Obey the profile's `sending` setting. Never press Submit or Send without explicit permission for that specific action. Treat one-click "apply" buttons as Submit.
- Portal quirks are in `references/gotchas.md` (dated, best effort).

## 4. After sending

- "Sent" means confirmed in the Sent folder or on the portal. If you haven't checked, say "not confirmed".
- Freeze the sent letter and its attachments in `sent/` (and the exact text in `Cover Letters/`). Never edit them or swap their numbers.
- Log it in the tracker with a follow-up date at the profile's interval.

## 5. Tracker

`scripts/tracker.py` rebuilds an `.xlsx` from JSON seed files. Needs `openpyxl` for the workbook. Without it, CSV files are written.

    python3 scripts/tracker.py rebuild      # consolidate + build, backs up the old workbook first
    python3 scripts/tracker.py check        # follow-ups due, stale drafts, rows without a verified contact

Rules to keep in mind (defaults: seeds in `_research/seeds/`, workbook in `Tracker/tracker.xlsx`; details in the script's docstring and `references/gotchas.md`):
- Seeds are the source of truth. Status, dates and notes typed in the Tracker sheet survive a rebuild, matched by company name.
- A company with no entry in `role_types.json` prints `UNCLASSIFIED`. Nothing defaults.
- When seeds conflict, the first file defining a company wins. Edit the existing seed. Don't add a new dated one.
- Anything the person applies to must go into a seed first, or the next rebuild drops it. The rebuild warns about such rows.
- The Tracker sheet has a "Date drafted" column. It is a fix: without it the "Drafted for more than 7 days" check in `check` has no date to use.
- `force_seed: true` inside a `tracker_seed` overrides the workbook for that company, and is announced.

## 6. Interviews and end of session

Interview prep and post-offer steps are in `references/interviews.md`. At the end of every session write a dated handoff file from `references/handoff-template.md`, with one entry point. Mark old notes superseded.

## Files

| Path | Purpose |
|---|---|
| `RULES.md` | The rules and their reasons |
| `references/playbook.md` | The workflow |
| `references/gotchas.md` | Portal, Gmail, document and tracker gotchas |
| `references/folder-structure.md` | Working-folder template |
| `references/interviews.md` | Interview and offer follow-through |
| `references/intake.md` | First-run interview |
| `references/claims-ledger.md` | Ledger format and workflow |
| `references/pre-send-checklist.md` | Gated checklist |
| `references/companion-skills.md` | Optional companion reviewers and skills |
| `references/handoff-template.md` | Session handoff |
| `scripts/claims_check.py`, `scripts/tracker.py`, `scripts/scaffold.py`, `scripts/md_to_txt.py` | Tested in `tests/` |
| `examples/`, `profile.example.json` | Fictional persona "Sam Example", example seeds |
