---
name: job-hunt-guardrails
description: Guardrails and workflow discipline for a long, agent-assisted job or internship hunt. Use when helping with job applications, internship placements, cover letters, application emails, follow-ups, or a hunt tracker, and especially before sending anything to an employer. Covers re-measuring project figures, claims ledger, pre-send checklist, sensitive-field handling, and a first-run intake interview. The agent drafts and verifies. The person sends.
license: MIT
---

# job-hunt-guardrails

The agent drafts and verifies. The person sends. Never auto-apply.

This skill doesn't tailor resumes or track applications. Tools such as career-ops and ai-job-search do that. It covers the discipline around a long hunt. Read `RULES.md` once for the eight rules and the reason behind each.

## 1. First run: intake

If `profile.json` doesn't exist in the working folder, do nothing else until it does. Follow `references/intake.md`:

- Identify the host (the agent running this skill). If you can't tell, ask the person which agent they are running.
- Interview the person with the host's structured-question tool if it has one (for example `AskUserQuestion` in Claude Code): 2-4 options per question, with a free-text "Other" where the tool allows it. If the host has no such tool, ask numbered questions in plain text.
- Keep questions neutral. Don't suggest an answer.
- Summarise after each round and let the person correct it.
- Write `profile.json`. It's git-ignored. Only `profile.example.json` (fictional) is committed.

Every later step reads the profile. Never fill a gap with a guess. Ask.

## 2. Before writing any text

1. Read the profile: window, eligibility, languages, transport, hard excludes.
2. Check the role against the placement rules in the profile (rule 7). If the dates, documents or eligibility don't fit, tell the person before drafting.
3. Re-measure every figure you plan to use (rule 1). Run the tests or the app. Don't read a README or an old letter. Record the result in the claims ledger (`references/claims-ledger.md`).
4. Only claim a skill if something the person built and ran backs it. This includes lines you wrote yourself.

## 3. Drafting

- Write in the language the employer used.
- State eligibility gaps plainly (degree-only ad, language level, no transport). Don't hide them and don't apologise at length.
- Do not put personal details in any URL, including pre-filled mail links (rule 4).
- Never type government ID numbers. Never guess race, religion, health or criminal-record answers. Hand those fields to the person (rule 3).
- Run an anti-AI-prose pass. See `references/companion-skills.md` for tools, or do it by hand.
- Check the draft: `python3 scripts/claims_check.py claims-ledger.json draft.txt`. Any output other than PASS is a stop.

## 4. Before any send

Walk `references/pre-send-checklist.md` line by line. Report PASS or FAIL with evidence for each. One FAIL stops the send.

- Verify the recipient address on the company's own website. Don't infer it from a naming pattern.
- Vet the company for legitimacy and red flags first.
- If the person named a reviewer (a person, or a second agent or model) and it's unavailable, stop and tell them. Don't substitute (rule 6).
- Never call a reviewer unless the person asked for it. The host is never its own reviewer.
- Obey the `sending` setting in the profile. Never press Submit or Send without explicit permission for that specific action. Treat one-click "apply" buttons as Submit, since some queue the application with no review page.

## 5. After sending

- "Sent" means confirmed in the Sent folder, not that a launcher or background task returned (rule 5). If you haven't checked, say "not confirmed".
- Freeze the sent letter and its attachments in a local `sent/` folder. Don't edit it, and don't swap its numbers later (rule 2).
- Log the send date and a follow-up date at the interval in the profile.
- Don't state any status you didn't observe.

## 6. End of session

Write a dated handoff file from `references/handoff-template.md`, with one entry point. Mark old notes superseded.

## Tracker (planned)

`scripts/tracker.py` isn't in v0.1. The design: JSON seed files are the source of truth and rebuild an `.xlsx`. Status, dates and notes typed into the spreadsheet survive rebuilds, matched by company name (rule 8). A company with no role type prints `UNCLASSIFIED` and doesn't take a silent default. When seeds conflict, the first file defining a company wins, so edit the existing seed and don't add a new dated one.

## Out of scope

- No browser automation of JobStreet, Indeed, LinkedIn or similar. It risks breaking their terms, and such scripts go stale.
- No auto-apply.
- No resume tailoring. Use a dedicated tool.

## Files

| Path | Purpose |
|---|---|
| `RULES.md` | The eight rules and their reasons |
| `references/intake.md` | First-run interview |
| `references/claims-ledger.md` | Ledger format and workflow |
| `references/pre-send-checklist.md` | Gated checklist |
| `references/companion-skills.md` | Optional companion reviewers and skills, and fallbacks |
| `references/handoff-template.md` | Session handoff |
| `scripts/claims_check.py` | Draft-vs-ledger checker (stdlib, tested in `tests/`) |
| `examples/`, `profile.example.json` | Fictional persona "Sam Example" |
