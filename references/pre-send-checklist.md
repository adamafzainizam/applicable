# Pre-send checklist

Walk this before every send, one line at a time. Report PASS or FAIL for each line with the evidence. Any FAIL stops the send. Don't summarise as "all good".

| # | Check | Evidence to report |
|---|---|---|
| 1 | Claims checked against the ledger | Output of `claims_check.py`, which must end in PASS |
| 2 | No ID or sensitive field was filled by the agent | List of fields handed to the person |
| 3 | Recipient address verified on the company's own site | The page where it appears. A guessed or pattern-based address fails |
| 4 | Company vetted for legitimacy | What was checked and what was found |
| 5 | Wording pass done (anti-AI-prose) | Which tool or manual pass was used |
| 6 | Named reviewer was available and has reviewed | Reviewer and their verdict. If unavailable, stop and tell the person |
| 7 | Attachments match the standard set in the profile | File names compared with `required_documents` |
| 8 | No personal details in any URL | The links in the message |
| 9 | Placement rules checked (window, documents, eligibility, commute) | Role dates against the profile |
| 10 | A human is pressing Send | The person's explicit go-ahead for this message, as permitted by `sending` in the profile |
| 11 | The From address is the one the person must send from | The From line on this draft. A connector can be signed into a different account |
| 12 | The draft isn't a reply to a thread | A reply drags the quoted thread's images in as attachments |
| 13 | Attachments checked in the compose window itself | The attachment list as shown there, not from memory. Each file's modified date is recent |
| 14 | No claim of transport the person lacks, no untested claim, no named individual | Read the text for these. Use the person's own wording for transport |
| 15 | Reply language matches the employer's, and eligibility gaps are stated plainly | The line in the letter |

One recipient per email, PDFs only, formal register, sent from the institution address if the profile says so. Pick a draft by recipient, never by row position, because the drafts list re-sorts after every save.

After sending, confirm in the Sent folder before writing "sent" anywhere. Log the date and the follow-up date.
