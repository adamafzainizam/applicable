# Rules

The agent drafts and verifies. The person sends. Each rule has a reason. Two also have a short story from a real hunt, kept generic.

## Baseline

The common rules are covered well by existing projects such as career-ops and ai-job-search, so this skill doesn't repeat them: back every claim with something the person built and ran, never click Submit or Send without consent for that action, vet a company before emailing it, and run an anti-AI-prose pass on outgoing text. Use those projects for the tailoring and tracking side. This skill adds the rules below.

## Rules

1. **Re-measure a figure before reusing it.** Run the test suite or the app and read the number. Never trust a README or an old letter.
   *Story: a stale test count sat in 14 sent letters before anyone ran the suite again.*

2. **Freeze sent bundles as a record.** Never edit a letter that went out, and never silently swap its numbers for new ones. You need to know later what each employer was told.

3. **Never type government ID numbers. Never guess race, religion, health or criminal-record answers.** Hand those fields to the person. A wrong guess is a false statement made in their name.

4. **Never put personal details in a URL.** Pre-filled compose links land in browser history and logs.

5. **"Sent" means confirmed in the Sent folder.** The launcher exiting is not confirmation.
   *Story: a background-task notice only meant the launcher had exited, and the email never left.*

6. **If a reviewer the person named is unavailable, stop and tell them.** Do not substitute another reviewer. They picked that check on purpose, and a swap changes what it is worth.

7. **Check institution-mandated placements against their fixed rules before applying.** That means the placement window, required school documents, diploma versus degree eligibility, and commute limits. A role that breaks one of these wastes everyone's time.

8. **Seed files are the source of truth, and hand-logged status survives rebuilds.** The person's own entries are the one thing the agent can't regenerate.

## Out of scope

No browser automation of job boards, and no auto-apply. Both break site terms, and the second removes the person from the decision.

## Where each rule is enforced

| Rule | Mechanism |
|---|---|
| 1, 2 | `scripts/claims_check.py`, `references/claims-ledger.md` |
| 3, 4, 5, 6 | `references/pre-send-checklist.md` |
| 7 | the profile from `references/intake.md` |
| 8 | tracker (planned, not in v0.1) |
