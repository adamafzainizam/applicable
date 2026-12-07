# Rules

The agent prepares. The person sends and submits. Each rule has a reason. Some also have a short story from the hunt this skill comes from, kept generic.

## Figures and claims

1. **Re-measure a figure before reusing it.** Run the test suite or the app and read the number. Never trust a README or an old letter.
   *Story: one stale test count sat in 14 sent letters.*

2. **Freeze sent bundles as a record.** Never edit a letter that went out, and never silently swap its numbers for new ones. You need to know later what each employer was told.

3. **Skills and projects go on a document only if something the person built and ran stands behind them.** That includes lines the agent wrote.
   *Story: the agent added one skill with no evidence, and it had to be pulled.*

4. **Don't claim anything untested, and don't quote scanner scores.**
   *Story: a letter said "accessibility tested" when the manual pass had never been done.*

5. **Describe a project the person sees as a failure plainly.** Don't brag about it. A project with no real users is described as that.

6. **Don't name individuals (a lecturer, for example) in public-facing project descriptions without their leave.**

7. **Never send from an old copy of the CV or resume.** Build them from source with a page budget, check the page count after every edit, and check the file's modified date.

## Honesty about state

8. **"Sent" and "submitted" mean confirmed.** Confirmed in the Sent folder, or on the portal's own confirmation. A launcher returning or a background task finishing is not confirmation.
   *Story: a background-task notice only meant the launcher had exited. Separately, a claimed "submitted" that nobody verified had to be corrected later.*

9. **Never claim transport the person lacks.** Use their own wording: "I do not have a car or motorcycle licence", not "I do not drive".

10. **State eligibility gaps plainly in the letter** (degree-only ad, language requirement). Degree-only ads were skipped after one failed attempt.

11. **Reply to an employer in the language they wrote in.**

## Personal data

12. **Never type government ID numbers, and never guess race, religion, health or criminal-record answers.** The person types or answers these. A wrong guess is a false statement made in their name.

13. **Never put personal details in a URL.** A pre-filled compose link puts name, phone and email in the address, lands in history, and once froze the tab. Click Compose and type into the fields.

## Sending and review

14. **Never click Submit or Send for the person unless they authorised that specific action.** Treat one-click "apply" buttons as Submit: some queue the application at once with no review page. Never Apply-to-All.

15. **Vet each company for legitimacy and red flags before emailing it, and verify the contact address on the company's own site.** Never guess one from a naming pattern.

16. **Run an anti-AI-prose pass on every outgoing text.**

17. **If a reviewer the person named is unavailable, stop and tell them.** Do not substitute another reviewer. They picked that check on purpose, and a swap changes what it is worth.

## Placements and records

18. **Check institution-mandated placements against their fixed rules before applying.** That means the placement window, required school documents, diploma versus degree eligibility, and commute limits.

19. **Seed files are the source of truth, and hand-logged status survives rebuilds.** The person's own entries are the one thing the agent can't regenerate. Anything the person applies to must go into a seed file first, or the next rebuild drops it.

20. **Keep one dated handoff file per session with a single entry point, and mark older notes superseded.** Re-check numbers and dates. Don't copy them forward.

## Out of scope

Bots that click through job boards, auto-submit, and scraping behind logins. The agent prepares a form up to its review page. The person presses Submit.

## Where each rule is enforced

| Rule | Mechanism |
|---|---|
| 1-4 | `scripts/claims_check.py`, `references/claims-ledger.md`, checklist line 14 |
| 7 | `references/folder-structure.md`, checklist line 13 |
| 8, 12-17 | `references/pre-send-checklist.md` |
| 9-11, 18 | the profile from `references/intake.md`, checklist lines 9, 14, 15 |
| 19 | `scripts/tracker.py` |
| 20 | `references/handoff-template.md` |
