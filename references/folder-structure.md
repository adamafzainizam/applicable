# Working folder structure

The folder layout of the original hunt, generalised. All of it is personal data and stays out of version control. Names are examples (persona "Sam Example").

**Fix:** building this structure ad hoc over weeks was a pain, so `scripts/scaffold.py` creates it, empty, with short README stubs. Run it once after intake:

    python3 scripts/scaffold.py ~/sam-hunt [--offer "Example Co"] [--event "Career Fair"]

It never overwrites. A file that already exists is kept and reported.

## Example tree

```
sam-hunt/
  AGENTS.md                                  the one entry point
  Application Pack/                          attachments only, as PDF
    CV - Sam Example.pdf
    Resume - Sam Example.pdf
    School Letter - Sam Example.pdf
    School Reply Form - Sam Example.pdf
    Programme Structure - Sam Example.pdf
    Results Slip - Sam Example.pdf
    Cover Letter - Example Co - Sam Example.pdf
    Bundle - Example Co - Sam Example.pdf    letter + school documents, one PDF
    Email Copies/                            smaller copies of the scans
    _source/                                 builders, never attached
      build-cover-letter.py
      cover-letter-template.html
      profile.json                           constants: name, contact, links
      letters/example-co.json                one file per company
      cv/        build-cv.py + .fodt + .pdf + .docx
      resume/    build-resume.py + .fodt + .pdf + .docx
      build-academic-summary.py
      README.md
  Certificates/
    README.md
    2026-01-15 Example Academy Intro to Testing - Certificate.pdf
  Cover Letters/
    Top targets - draft.md
    Sent Emails - Batch 1 - 4 March 2026.txt
  Email Templates/
  Planning/
    Session closure - 6 March 2026.md
    Session closure - 6 March 2026.txt       generated twin
  Reference/
    Programme Structure (official).pdf
    Old CV source (stale)/                   WARNING: do not use
  _research/
    seeds/  sweep_2026-03-01.json  sweep_2026-03-05_self_applied.json
    out/    raw research with source URLs
    role_types.json
    pruned_2026-03-06.json
    consolidate.py -> merged_rows.json -> build_spreadsheet.py
  Tracker/
    tracker.xlsx
  Tools/
  Career Fair/                               event folder, as needed
  Example Co-offer/                          per-offer folder, as needed
    Blank forms to fill by hand/
  sent/                                      frozen copies of what went out
```

The scripts in this repo cover the tracker part: `scripts/tracker.py` reads `_research/seeds/` and writes `Tracker/tracker.xlsx` by default.

## The root entry file

`AGENTS.md`, or the host's equivalent. The one entry point any agent reads first. Block order:

1. A standing rule at the very top: always use the latest CV and resume.
2. "Session closed, <date>: read <closure note> first" blocks, newest first. A newer block supersedes an older one. Older blocks stay as history.
3. Who the person is.
4. Hard constraints.
5. The documents table (what is current, what is stale, with dates).
6. The files table.
7. Working notes.

Nothing else sits loose at the root except the folders below.

**Fix:** the original entry file grew very long. Keep it under about 300 lines and, when it grows past that, consolidate old closures into one summary block. Keeping the file short is a fix. The original hunt had no such limit.

## Folders

Each has a purpose and a reason.

| Folder | Purpose | Why it is like this |
|---|---|---|
| `Application Pack/` | Everything attachable to an email or form, as PDF: CV, resume, the school's letter and reply form (full-resolution scans), programme structure, results slip, academic summary, one cover-letter PDF per company, and merged bundles. Every filename ends " - <Full Name>.pdf". | Nothing else lives here, so attaching is always "straight from this folder", and recipients see a consistent name. |
| `Application Pack/Email Copies/` | Smaller (about 150 dpi) copies of the scanned school documents, same filenames. | Email stays light. Originals stay one level up for printing. |
| `Application Pack/_source/` | Builders: the letter builder, template and `profile.json`; `letters/<company>.json`; `cv/` and `resume/` build scripts and generated files; the academic-summary builder; a README. | Edit the source, rebuild, copy the PDF up. Never hand-edit a PDF. Page budgets (for example CV 4 pages, resume 2) are checked with `pdfinfo` after every build. |
| `Certificates/` | Credential PDFs and badges named `YYYY-MM-DD Issuer Title - Certificate\|Badge.pdf`, plus a README. | Dated names sort by date. The README records what each file is and which dates are PRINTED on the document and which are inferred from file dates. It is checked against the CV once, and again whenever the CV changes. |
| `Cover Letters/` | Drafted text for outgoing emails and letters, as plain text and markdown (batch files such as top targets, remaining targets, software targets without letters), plus the exact text of each sent batch as `Sent Emails - <batch> - <date>.txt`. | The sent files are the record of what employers received. They are distinct from the designed PDFs in `Application Pack/`. |
| `Email Templates/` | Reusable templates. For companies: application, follow-up, phone script. For the school's placement officer: collecting documents, asking for the company list, schedule questions, forwarding offers. For offers: accepting, declining, chasing the written letter, the post-offer sequence. | The same messages recur. Templates keep wording consistent and quick to check. |
| `Planning/` | One dated note per session or decision: session closures, lead sweeps, inbox checks, call-prep sheets, interview prep and cheat sheets, quiz practice sets, role-type filter and send-order plans, review briefs, per-application notes, registration checklists. Named `<Topic> - <D Month YYYY>`. Every `.md` has a generated `.txt` beside it. | Dated notes show what superseded what. The latest session closure is the next session's entry point. |
| `Reference/` | Source-of-truth documents that aren't the person's own: the official programme structure, the school's briefing deck, and `Old CV source (stale)/`. | The stale folder is kept only as history, with a loud warning not to use it. |
| `_research/` | Working data, never attached. `seeds/` (dated seed files), `out/*.json` (raw verified research with source URLs: posted roles, speculative targets, fallback-region leads, non-software hosts, dated sweeps, `self_applied_<date>.json`, inbox-update files), `role_types.json`, `pruned_<date>.json`, the consolidate and build scripts, small job-board helper scripts, first-wave email draft JSON, a Python virtualenv for the spreadsheet library. | Keeps working data out of the folder you attach from. Seeds are the tracker's source of truth. |
| `Tracker/` | The one workbook: Directory, Tracker and Read me sheets. | Rebuilt, never hand-edited, except Status, dates and notes typed into the Tracker sheet, which a rebuild preserves. |
| `Tools/` | Tiny utilities, such as the markdown-to-plain-text converter that makes the `.txt` twins. | `scripts/md_to_txt.py` is that converter. The rule character for horizontal rules differs per file, so record it here and pass it as the third argument. Using the wrong one rewrites every horizontal rule in the twin. |
| Event folders, as needed | For example `Career Fair/` with the photographed flyers. | The flyers are decoded into leads and logged in `_research/`. |
| Per-offer folders, as needed | For example `Example Co-offer/`: the acceptance, the forms the employer needs, filled copies, and `Blank forms to fill by hand/`. | The blank-forms folder holds forms the person must complete by hand. The agent never pre-fills them. |
| `sent/` | Frozen copies of what went out. | Rule 2: sent bundles are a record. Build a new bundle, never silently replace one. |
| Desktop "current documents" folder | Mirrors the current CV and resume for correspondence. | A stale copy there caused risk. Refresh it whenever the `Application Pack/` copies change. |

## Conventions

- Every markdown note has a plain-text twin generated by a script, never hand-edited. Edit the `.md`, regenerate the `.txt`.
- Sent bundles are historical records. Never silently replace them.
- Final deliverables (PDF) live in one folder, working data in another, notes in a third. Don't mix them.
- The entry file always says what is current and what is stale, with dates.
- Date-stamp filenames for anything that will be superseded.
- Trap: regenerating a `.txt` twin with the wrong rule character rewrites every horizontal rule.
- Traps: a rebuild that drops workbook-only rows, the first seed winning on duplicates, background tasks reporting done too early.
