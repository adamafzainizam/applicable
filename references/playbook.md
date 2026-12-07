# Playbook

How the hunt this skill comes from was run: about 180 targets, 110+ applications, several interviews and an offer, with an agent, over about three months. Follow the same order. The agent prepares. The person sends and submits.

## 1. Constraints first
Write down once, in `profile.json`, and reuse every time: the placement window (fixed dates), who may apply (diploma or degree), where (home city first, then the public-transport corridor, then remote), the transport the person really has, the pay floor, and the role types wanted.

## 2. Role-type filter
The person's coordinator sets which roles come first. In the original hunt, roles with real coding went first, and general IT or helpdesk roles were held back unless the pipeline ran dry. Tag every company SOFTWARE, MIXED, HOLD or INELIGIBLE in `role_types.json`. An untagged company shows as UNCLASSIFIED and is never defaulted.

## 3. Lead sources
Job-board searches and page reads, company websites, career-fair flyers, directories of software houses, speculative approaches to companies that never post internships, and the school's own employer list. Prune dead and ineligible leads in a `pruned_*.json` file so a rebuild respects it.

## 4. Per company
1. Research first.
2. Pick the best route: a direct email to a verified address, an application form, or a job board. A form URL the company names beats an email.
3. Vet legitimacy (rule 15).
4. Draft a letter that names a role the company really advertised.
5. Wording pass (rule 16), then review by the reviewer the person named, if any.
6. Attach the standard document set.
7. The person sends. Confirm in the Sent folder (rule 8).
8. Log it in the tracker, with the follow-up date.
9. Follow up after the fixed interval from the profile. In the original hunt this was two to three weeks. That figure is the follow-up interval and not a limit on sending.

## 5. Pace
Send daily in small batches. Don't wait two to three weeks between sends.

## 6. Standard attachment set
CV, resume, school letter, school reply form, programme structure. Merge them into one PDF when a form has a single upload slot (`pdfunite`). Use smaller email copies of scanned documents. A scan of an official letter is not a transcript, and an own-summary of results must never be presented as an official document.

## 7. Contact style
Phone only when no email exists. Emails go from the institution address, in a formal register ("Dear Ms/Mr ..."), one recipient per email, PDFs only.

## 8. CV and resume
Keep them as buildable sources (script, then document, then PDF) with a page budget. Check the page count with `pdfinfo` after every edit. Never send from an old copy. Check the file's modified date.

## 9. Review gates
Added over time in the original hunt: a second model vets each new company for legitimacy and red flags, and another reviews wording. If the reviewer the person named is down, stop and tell them. A multi-agent "council" was used for big decisions only. See `companion-skills.md`.

## 10. Handoff
End every session with a dated handoff file and one entry point (`handoff-template.md`). Mark older notes superseded. Re-check numbers and dates, and don't copy them forward.

## 11. Interviews
See `interviews.md`.
