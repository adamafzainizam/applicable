# Working folder structure

A template from the original hunt. The names are examples. Keep the idea: finals in one place, sources in another, research and tracker apart, and one entry point at the root. All of it is personal data and stays out of version control.

```
exampleapp-hunt/
  AGENTS.md                  entry point: who the person is, hard constraints,
                             standing rules, then dated session closures in
                             reverse order, each saying "read X first"
  profile.json               constants from the intake interview
  claims-ledger.json         measured figures (see claims-ledger.md)
  application-pack/          FINAL PDFs only
    cv.pdf
    resume.pdf
    school-letter.pdf
    school-reply-form.pdf
    programme-structure.pdf
    letters/
      2026-03-04_alpha-software.pdf
    bundles/
      2026-03-04_alpha-software_bundle.pdf     merged with pdfunite
    source/                  builders, per-company letter JSON, profile constants
      build_letters.py
      letters/alpha-software.json
  research/
    raw/                     raw JSON with source URLs
    seeds/
      sweep_2026-03-01.json
      sweep_2026-03-05_self_applied.json
    role_types.json
    pruned_2026-03-06.json
  planning/                  one note per session or decision, prep sheets;
                             each note regenerated to plain text for easy reading
    handoff-2026-03-06.md
  tracker/
    tracker.xlsx
    merged_rows.json
    backups/
  sent/                      frozen copies of what went out
```

- Letters are built from JSON through a template to a one-page, dated PDF. Bundles are merged afterwards.
- `AGENTS.md` carries the session closures. Each one names the single file to read first.
- Traps: a rebuild that drops workbook-only rows, the first seed winning on duplicates, and background tasks reporting done too early.
