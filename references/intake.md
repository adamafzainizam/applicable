# Intake interview

Run this when no `profile.json` exists, before doing anything else. The output is a local `profile.json` (git-ignored). Every later step reads it. Never guess a value that was not answered.

## How to ask

First identify the host: the agent running this skill. Record it in `host`. If you can't determine it, ask the person which agent they are running.

Use the host's structured-question tool if it has one (for example `AskUserQuestion` in Claude Code): up to 4 questions per call, 2-4 options each, a one-line description on every option, and a free-text "Other" so the person can always type their own answer. Questions must be neutral. Don't recommend an option or word one as the normal choice.

If the host has no such tool, ask the same questions as a plain numbered list and let the person answer by number or in words.

After each round, summarise what you understood in a few lines and ask what to correct. Only then go on.

## Rounds

1. **Targets.** Role types wanted. Role types to exclude.
2. **Place and transport.** Base location and radius. Remote, hybrid or onsite. Transport: own vehicle, public transit only, or relocation possible. Record exactly what the person has. Never claim transport they lack.
3. **Pay and timing.** Minimum allowance. Whether unpaid is acceptable. Currency. Duration and fixed window dates.
4. **Eligibility.** Degree or diploma. Citizenship or visa status. Institution requirements, and which documents the institution requires.
5. **Languages and limits.** Each language with an honest level. Hard excludes: industries, company types, longest commute.
6. **Sending and review.** May the agent send email, press Submit, never, or ask each time. Which companion reviewer(s), if any, must check wording. Build the options from the registry in `companion-skills.md`, minus the host, plus "none" and the free-text Other. Never list the host as an option. Record the answer in `reviewers`. Follow-up interval in days. Policy for sensitive fields (default: hand to the person).

7. **Anything else.** Ask what else the person wants to add to tailor the search. Free text, with a skip option. Record the answer under `extra` in the profile. Never invent content for this field.

## Writing the profile

The `tracker` block holds the statuses, role types and region priority that `scripts/tracker.py` uses, and `sent_status` and `drafted_status`, the names `check` looks for. The first status in the list means "not worked yet". Take them from the person's answers, not from a default for one country. Fields are shown in `profile.example.json`. Save it in the root of the working folder (the one `scripts/scaffold.py` creates), next to `AGENTS.md`. The scaffold writes a `.gitignore` that ignores everything there. If the person keeps the profile elsewhere under git, check that `.gitignore` lists `profile.json`. Read the file back to the person once and get a yes. If the window dates are already in the past, ask the person to confirm them. If any answer changes later, edit the profile and say so.
