# Companion skills

This skill works alone. These companions make some steps faster. They are declared here and not copied into this repo. Each is described by role, and every checklist line they serve falls back to a manual step when one is missing.

If you ever want a third-party skill vendored into this repo, check its licence first, keep its licence file, and tell the user. Don't decide that yourself.

## Other agents

**Hermes.** A separate agent runtime the user may call for an independent wording or legitimacy review before sending. The user decides when it is called. This skill never calls it unprompted. If the user named Hermes as the reviewer and it is unavailable, stop and tell them (rule 6). Don't use another reviewer in its place. No account details or config belong in this repo.

**Codex or another second model.** Same role and same rules as Hermes, for users who prefer it.

## Skills

| Role | Used for | If absent | Notes |
|---|---|---|---|
| Humanizer (anti-AI-prose pass) | Checklist line 5 | Read the text aloud and remove stock phrases, forced triplets and filler by hand | Hermes has one of these too |
| Email (drafting, mailbox handling) | Drafts and checking the Sent folder | Create drafts by hand. Check the Sent folder yourself | Drafts only. The person sends |
| Contact or address verification | Checklist lines 3 and 4 | Open the company's own site and find the address there | Never guess from a naming pattern |
| Research, web research (e.g. agent-reach) | Company background and red flags | Search by hand and note the sources | |
| Multi-model review "council" (e.g. claude-council) | Optional second look at wording or a hard decision | Ask the named reviewer, or skip | Only if the person asked for a council |
| Browser automation (e.g. playwright-cli, Chrome extension) | Filling long portal forms for the person to review | Fill the form by hand | Check the site's terms. Never press Submit unless authorised for that action. Don't automate job boards |
| PDF, DOCX, XLSX skills | Reading school forms, producing letters and the tracker workbook | Use plain text and CSV | Needed by the tracker only for the .xlsx output |

Skills for design, video, 3D, social media, smart home and MLOps are unrelated to this workflow. Security-audit isn't needed.
