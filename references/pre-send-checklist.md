# Pre-send checklist

Walk this before every send, one line at a time. Report PASS or FAIL for each line with the evidence. Any FAIL stops the send. Don't summarise as "all good".

| # | Check | Evidence to report |
|---|---|---|
| 1 | Claims checked against the ledger | Output of `claims_check.py`, which must end in PASS |
| 2 | No ID or sensitive field was filled by the agent | List of fields handed to the person |
| 3 | Recipient address verified on the company's own site | The page where it appears. A guessed or pattern-based address fails |
| 4 | Company vetted for legitimacy | What was checked and what was found |
| 5 | Wording pass done (anti-AI-prose) | Which tool or manual pass was used |
| 6 | Named reviewer was available and has reviewed | Reviewer name and their verdict. If unavailable, stop and tell the person |
| 7 | Attachments match the standard set in the profile | File names compared with `required_documents` |
| 8 | No personal details in any URL | The links in the message |
| 9 | Placement rules checked (window, documents, eligibility, commute) | Role dates against the profile |
| 10 | A human is pressing Send | The person's explicit go-ahead for this message, as permitted by `sending` in the profile |

After sending, confirm in the Sent folder before writing "sent" anywhere. Log the date and the follow-up date.
