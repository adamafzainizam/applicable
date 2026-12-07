import os
import sys
import unittest
from datetime import date

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))
from claims_check import check, numbers_in  # noqa: E402

TODAY = date(2026, 3, 1)


def ledger(**over):
    base = {
        "skill_vocabulary": ["Python", "Rust"],
        "entries": [
            {"claim": "test count", "value": "1,204 tests", "measured_on": "2026-02-25",
             "command_or_source": "pytest -q", "status": "current"},
            {"claim": "Python", "kind": "skill", "value": "ExampleApp backend",
             "measured_on": "2026-02-25", "command_or_source": "repo", "status": "current"},
        ],
    }
    base.update(over)
    return base


class ClaimsCheck(unittest.TestCase):
    def test_clean_draft_passes(self):
        self.assertEqual(check(ledger(), "I wrote Python with 1204 tests in 2026.", 14, TODAY), [])

    def test_unbacked_number(self):
        out = check(ledger(), "It has 9000 users.", 14, TODAY)
        self.assertTrue(any("UNBACKED NUMBER: 9000" in p for p in out))

    def test_unbacked_skill(self):
        out = check(ledger(), "I know Rust.", 14, TODAY)
        self.assertTrue(any("UNBACKED SKILL: 'Rust'" in p for p in out))

    def test_stale_entry(self):
        out = check(ledger(), "1204 tests", 3, TODAY)
        self.assertTrue(any(p.startswith("STALE") for p in out))

    def test_superseded_entry(self):
        led = ledger()
        led["entries"][0]["status"] = "superseded"
        out = check(led, "1204 tests", 14, TODAY)
        self.assertTrue(any(p.startswith("STATUS") for p in out))

    def test_years_and_commas(self):
        self.assertEqual(numbers_in("In 2025, 1,204 tests, 98.5%."), {"1204", "98.5%"})
        self.assertEqual(numbers_in("on 2026-03-05 there were 7 users"), {"7"})

    def test_unused_stale_entry_is_not_reported(self):
        led = ledger()
        led["entries"].append({"claim": "old users", "value": "35 users",
                               "measured_on": "2025-01-01", "status": "stale"})
        self.assertEqual(check(led, "I wrote Python with 1204 tests.", 14, TODAY), [])

    def test_used_stale_entry_is_reported(self):
        led = ledger()
        led["entries"].append({"claim": "old users", "value": "35 users",
                               "measured_on": "2025-01-01", "status": "stale"})
        out = check(led, "35 users", 14, TODAY)
        self.assertTrue(any(p.startswith("STALE") for p in out))
        self.assertTrue(any(p.startswith("STATUS") for p in out))

    def test_thousands_with_comma_is_never_a_year(self):
        out = check({"entries": []}, "about 2,000 active users", 14, TODAY)
        self.assertTrue(any("UNBACKED NUMBER: 2000" in p for p in out))

    def test_bare_year_like_number_without_context_is_flagged(self):
        out = check({"entries": []}, "2000 users", 14, TODAY)
        self.assertTrue(any("UNBACKED NUMBER: 2000" in p for p in out))

    def test_years_with_date_context_are_skipped(self):
        for s in ("June 2026", "in 2026", "since 2024", "class of 2027", "2024-2026"):
            self.assertEqual(check({"entries": []}, s, 14, TODAY), [], s)

    def test_day_numbers_next_to_months_are_skipped(self):
        for s in ("1 June", "June 1st", "15th March", "Sept 3", "the 2nd of May"):
            self.assertEqual(check({"entries": []}, s, 14, TODAY), [], s)

    def test_backed_number_passes(self):
        self.assertEqual(check(ledger(), "412 tests", 14, TODAY)[:0], [])
        led = ledger()
        led["entries"][0]["value"] = "412 tests"
        self.assertEqual(check(led, "412 tests", 14, TODAY), [])

    def test_ignore_list(self):
        led = ledger(ignore_numbers=[3])
        self.assertEqual(check(led, "a 3 month placement", 14, TODAY), [])


if __name__ == "__main__":
    unittest.main()
