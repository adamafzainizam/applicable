# Gotchas

As of Dec 2026, best effort. Sites change, so treat the portal notes as hints and not as a guarantee. Each item says what to do instead.

## Gmail and drafts
- **Don't open a pre-filled compose URL.** It puts name, phone and email in the address and once froze the tab. Click Compose and type into the fields.
- **Check the From address on every draft.** The connector may be signed into a different account from the one you must send from.
- **Create drafts without a reply reference.** A draft created as a reply drags the quoted thread's images in as attachments.
- **Pick a draft by recipient, never by row position.** The drafts list re-sorts by last edit after each save.
- **Check attachments in the compose window itself,** not from memory.
- **A "completed" background-task notice can mean only that the launcher returned.** Look for the done marker or the Sent folder.

## Job boards
- **JobStreet.** The apply-form URL opens the form directly. The cover-letter section defaults to "don't include". Answers prefill from earlier applications, so read every one back. The search and detail API was open but later returned 403 behind Cloudflare, so fall back to page reads. Submit sometimes fails with "something has gone wrong" and works on a later retry. A submitted application can't be edited or have documents added, so send missing documents by email.
- **Indeed Apply.** The review page takes about 20 seconds to render. It has an optional supporting-documents step and ends in a captcha only the person can tick. Replacing a stored resume: "Replace file" did not take. Delete, then upload, worked.
- **Hiredly Quick Apply.** One click queues the application after a delay, with no review page. Treat it as Submit. Never Apply-to-All.
- **SmartRecruiters.** It can sit behind a bot check the person must pass themselves.
- **Odoo-style company forms.** Fields reset when a file is uploaded. Attach files first, then fill the text fields, then re-check.
- **Joget and Dropzone forms.** Upload through the hidden dz input, not the visible one.
- **Government and large-company portals.** One tab only. Sessions expire. Log in through the proper URL. The person ticks the declaration and presses Submit.

## Browser automation
Used only to prepare forms up to the review page, never to submit.
- The Chrome extension connection drops now and then. List browsers, then re-fetch tab context. Tabs and state survive.
- Typing into some profile editors drops characters (LinkedIn). Set values with the native setter plus input and change events, then re-read before saving.
- Screenshots can time out while the page is fine. Verify with a script that reads field values.

## Documents
- Build CV and resume from source with a page budget, and check `pdfinfo` after every edit. Never send from an old copy.
- Merge with `pdfunite`.
- Figures in letters go stale (rule 1).

## Tracker
- A rebuild drops rows that exist only in the workbook. Put anything the person applies to into a dated seed file first.
- The first seed file to define a company wins. Edit the existing seed. Don't add a new dated one.
- Two companies with short first words ("E-Alpha", "E-Beta") must not collapse into one row. The tracker uses the first two words when the first is under 3 characters.
