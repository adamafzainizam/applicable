# Claims ledger

A claim is any number or skill that appears in outgoing text. The ledger is a local JSON file, `claims-ledger.json` (git-ignored). `examples/claims-ledger.example.json` shows the shape.

## Entry fields

| Field | Meaning |
|---|---|
| `claim` | Short name, e.g. "ExampleApp test count" or "Python" |
| `kind` | Optional. `skill` marks an entry that backs a skill name |
| `value` | The text as it would appear, e.g. "412 tests, all passing" |
| `measured_on` | ISO date the figure was last measured |
| `command_or_source` | The exact command run or source read. A README is not a source |
| `status` | `current`, `stale` or `superseded` |

Top-level keys: `entries`, `skill_vocabulary` (skill names to watch for in drafts), and `ignore_numbers` (harmless numbers such as "3 month").

## Workflow

1. Before drafting, re-measure each figure you plan to use. Run the command. Update `value` and `measured_on`.
2. Draft the text.
3. Run `python3 scripts/claims_check.py claims-ledger.json draft.txt` (`--max-days N`, default 14).
4. Staleness and status are only reported for entries the draft actually uses: a number from the entry, the entry's name, or a skill it backs appears in the text. Unused old entries stay quiet. `UNBACKED NUMBER` and `UNBACKED SKILL` are always reported. Any line of output is a stop. Fix the draft or re-measure, then run again.
5. After sending, move the letter to a frozen folder. Never run the checker on it again, and never edit it. If a figure changes later, set the old entry to `superseded` and add a new one.

## Limits

The checker matches text, not meaning. It finds numbers and listed skill names only. It can't tell that "about 400 tests" is wrong, and it can't read a skill you left out of `skill_vocabulary`. It supports the human check and does not replace it.
