# Companions

This skill works alone. Companions are optional: other agents the person may use as an independent reviewer, and skills that speed up some steps. Nothing here is required, and none of it is copied into this repo.

The **host** is the agent running this skill. Every other agent is a companion offered to the person. No agent is privileged by name.

## A. Agent registry (independent wording and legitimacy reviewers)

| Agent | Role | Typically invoked by | Caveats |
|---|---|---|---|
| Claude | Independent reviewer | Running the agent as a separate session or command-line call with the draft as input | Use a fresh session with no shared context |
| Codex | Independent reviewer | Same pattern: a separate session or command-line call | Same |
| OpenCode | Independent reviewer | Same pattern | Same |
| Hermes | Independent reviewer | Same pattern | Same |
| Any other | Independent reviewer | The person says how | The person adds it. It needn't be in this table |

Invocation details differ by version, so check the agent's own documentation and don't hard-code commands here. Never put an agent's login, config, tokens or private paths in this repo.

## B. Choosing reviewers at intake

1. The host identifies itself. If it can't tell, ask the person.
2. Offer every registry agent except the host, plus "none" and a free-text option. Examples: host Codex, offer Claude, OpenCode and Hermes. Host Claude, offer Codex, OpenCode and Hermes. Host Hermes, offer Claude, Codex and OpenCode.
3. Never offer the host as its own reviewer. It isn't independent.
4. The person may pick none, pick several, or add one not in the table. Record the choice in `reviewers`.
5. Call a reviewer only when the person has asked for a review. Never call one unprompted.
6. If a reviewer the person named is unavailable, stop and tell them (rule 17). Don't use a different one in its place.

## C. Skills by role

Use whatever the host has. When one is missing, the checklist line becomes a manual step.

| Role | Used for | If absent | Notes |
|---|---|---|---|
| Humanizer (anti-AI-prose pass) | Checklist line 5 | Read the text aloud and remove stock phrases, forced triplets and filler by hand | |
| Email (drafting, mailbox handling) | Drafts and checking the Sent folder | Create drafts by hand. Check the Sent folder yourself | Drafts only. The person sends |
| Contact or address verification | Checklist lines 3 and 4 | Open the company's own site and find the address there | Never guess from a naming pattern |
| Research (company and web) | Background and red flags | Search by hand and note the sources | |
| Multi-agent review ("council") | Optional second look at wording or a hard decision | Ask the named reviewer, or skip | Only if the person asked |
| Browser automation | Filling long portal forms for the person to review | Fill the form by hand | Check the site's terms. Never press Submit unless authorised for that action. Don't automate job boards |
| PDF, DOCX, XLSX | Reading school forms, producing letters and the tracker workbook | Use plain text and CSV | The tracker needs XLSX only for its output |

Skills for design, video, 3D, social media, smart home and MLOps are unrelated to this workflow.

## Vendoring

If a third-party skill is ever to be copied into this repo, check its licence first, keep its licence file, and tell the user. Don't decide that yourself.
