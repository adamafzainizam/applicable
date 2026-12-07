import json
import os
import sys
import tempfile
import unittest
from argparse import Namespace

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))
import tracker  # noqa: E402

try:
    import openpyxl
except ImportError:
    openpyxl = None


def seed(name, extra=None):
    d = {"name": name, "region": "Exampleville", "route": "posted",
         "hr_email": "x@" + name.split()[0].lower() + ".example.com", "verified": True}
    d.update(extra or {})
    return d


@unittest.skipUnless(openpyxl, "openpyxl not installed")
class TrackerTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = self.tmp.name
        self.seeds = os.path.join(self.root, "research", "seeds")
        os.makedirs(self.seeds)
        self.wb = os.path.join(self.root, "tracker", "tracker.xlsx")
        self.out = []

    def tearDown(self):
        self.tmp.cleanup()

    def write(self, fn, obj, folder=None):
        with open(os.path.join(folder or self.seeds, fn), "w") as f:
            json.dump(obj, f)

    def types(self, **kw):
        self.write("role_types.json", {k: {"type": v, "note": ""} for k, v in kw.items()})

    def run_cmd(self, cmd="rebuild"):
        self.out = []
        a = Namespace(command=cmd, seeds=self.seeds, workbook=self.wb, merged=None,
                      backups=None, profile=None)
        rc = tracker.run(a, out=self.out.append)
        return rc

    def rows(self):
        return {r["Company"]: r for r in tracker.read_tracker_table(self.wb)}

    def hand_edit(self, company, **fields):
        wb = openpyxl.load_workbook(self.wb)
        ws = wb["Tracker"]
        head = [c.value for c in ws[1]]
        for row in ws.iter_rows(min_row=2):
            if row[0].value == company:
                for h, v in fields.items():
                    row[head.index(h)].value = v
        wb.save(self.wb)

    def test_hand_logged_state_survives_two_rebuilds(self):
        self.write("a.json", [seed("Alpha Ltd"), seed("Beta Inc")])
        self.types(**{"Alpha Ltd": "SOFTWARE", "Beta Inc": "MIXED"})
        self.run_cmd()
        self.hand_edit("Alpha Ltd", Status="Sent", **{"Result / notes": "emailed"})
        for _ in range(2):
            self.run_cmd()
            r = self.rows()["Alpha Ltd"]
            self.assertEqual(r["Status"], "Sent")
            self.assertEqual(r["Result / notes"], "emailed")
        self.assertTrue(any("carried-over=1" in l for l in self.out))

    def test_survives_a_changed_column_layout(self):
        self.write("a.json", [seed("Alpha Ltd")])
        self.types(**{"Alpha Ltd": "SOFTWARE"})
        self.run_cmd()
        self.hand_edit("Alpha Ltd", Status="Interview")
        wb = openpyxl.load_workbook(self.wb)
        wb["Tracker"].insert_cols(2)  # shifts every column right
        wb["Tracker"].cell(1, 2).value = "Extra"
        wb.save(self.wb)
        self.run_cmd()
        self.assertEqual(self.rows()["Alpha Ltd"]["Status"], "Interview")

    def test_first_file_wins_on_duplicate(self):
        self.write("a_first.json", [seed("Alpha Ltd", {"area": "first"})])
        self.write("b_second.json", [seed("Alpha Software", {"area": "second", "notes": "late note"})])
        self.types(**{"Alpha Ltd": "SOFTWARE"})
        self.run_cmd()
        with open(os.path.join(self.root, "tracker", "merged_rows.json")) as f:
            merged = json.load(f)
        self.assertEqual(len(merged), 1)
        self.assertEqual(merged[0]["name"], "Alpha Ltd")
        self.assertEqual(merged[0]["area"], "first")
        self.assertIn("late note", merged[0]["notes"])

    def test_short_first_token_does_not_collapse(self):
        self.write("a.json", [seed("E-Alpha"), seed("E-Beta")])
        self.run_cmd()
        self.assertEqual(len(self.rows()), 2)

    def test_unclassified_is_reported_not_defaulted(self):
        self.write("a.json", [seed("Alpha Ltd")])
        self.run_cmd()
        self.assertIn("UNCLASSIFIED role type: Alpha Ltd", self.out)
        self.assertEqual(self.rows()["Alpha Ltd"]["Role type"], "UNCLASSIFIED")

    def test_force_seed_overrides_and_is_announced(self):
        self.write("a.json", [seed("Alpha Ltd")])
        self.types(**{"Alpha Ltd": "SOFTWARE"})
        self.run_cmd()
        self.hand_edit("Alpha Ltd", Status="Sent")
        self.write("a.json", [seed("Alpha Ltd", {"tracker_seed": {
            "Status": "Drafted", "force_seed": True}})])
        self.run_cmd()
        self.assertEqual(self.rows()["Alpha Ltd"]["Status"], "Drafted")
        self.assertTrue(any(l.startswith("FORCE-SEEDED: Alpha Ltd") for l in self.out))

    def test_plain_seed_does_not_override_worked_row(self):
        self.write("a.json", [seed("Alpha Ltd", {"tracker_seed": {"Status": "Drafted"}})])
        self.types(**{"Alpha Ltd": "SOFTWARE"})
        self.run_cmd()
        self.assertEqual(self.rows()["Alpha Ltd"]["Status"], "Drafted")
        self.hand_edit("Alpha Ltd", Status="Interview")
        self.run_cmd()
        self.assertEqual(self.rows()["Alpha Ltd"]["Status"], "Interview")

    def test_pruned_prefix_removes_row_and_deleting_restores_it(self):
        self.write("a.json", [seed("Alpha Ltd"), seed("Expired Co")])
        self.write("pruned_1.json", {"prefixes": [{"prefix": "expired", "why": "closed"}]})
        self.run_cmd()
        self.assertNotIn("Expired Co", self.rows())
        self.assertTrue(any("pruned=1" in l for l in self.out))
        os.remove(os.path.join(self.seeds, "pruned_1.json"))
        self.run_cmd()
        self.assertIn("Expired Co", self.rows())

    def test_row_only_in_workbook_is_warned_about(self):
        self.write("a.json", [seed("Alpha Ltd")])
        self.run_cmd()
        wb = openpyxl.load_workbook(self.wb)
        wb["Tracker"].append(["Ghost Co", "", "", "", "", "", "Sent"])
        wb.save(self.wb)
        self.run_cmd()
        self.assertTrue(any("Ghost Co" in l and "NOT in the rebuilt" in l for l in self.out))

    def test_backup_is_created_with_timestamp(self):
        self.write("a.json", [seed("Alpha Ltd")])
        self.run_cmd()
        self.run_cmd()
        files = os.listdir(os.path.join(self.root, "tracker", "backups"))
        self.assertEqual(len(files), 1)
        self.assertRegex(files[0], r"tracker_\d{8}-\d{6}")

    def test_check_reports_due_followups_and_unverified(self):
        self.write("a.json", [seed("Alpha Ltd"), seed("Beta Inc", {"verified": False})])
        self.types(**{"Alpha Ltd": "SOFTWARE", "Beta Inc": "MIXED"})
        self.run_cmd()
        self.hand_edit("Alpha Ltd", Status="Sent", **{"Follow-up due": "2020-01-01"})
        self.run_cmd("check")
        self.assertTrue(any(l.startswith("FOLLOW-UP DUE: Alpha Ltd") for l in self.out))
        self.assertTrue(any(l.startswith("NO VERIFIED CONTACT: Beta Inc") for l in self.out))


@unittest.skipUnless(openpyxl, "openpyxl not installed")
class CustomStatusTests(unittest.TestCase):
    def test_check_and_carry_over_use_the_profile_statuses(self):
        with tempfile.TemporaryDirectory() as root:
            seeds = os.path.join(root, "seeds")
            os.makedirs(seeds)
            with open(os.path.join(seeds, "a.json"), "w") as f:
                json.dump([seed("Alpha Ltd")], f)
            prof = os.path.join(root, "profile.json")
            with open(prof, "w") as f:
                json.dump({"tracker": {"statuses": ["Idea", "Applied", "Done"],
                                       "sent_status": "Applied"}}, f)
            wb = os.path.join(root, "t", "t.xlsx")
            out = []
            a = Namespace(command="rebuild", seeds=seeds, workbook=wb, merged=None,
                          backups=None, profile=prof)
            tracker.run(a, out=out.append)
            book = openpyxl.load_workbook(wb)
            ws = book["Tracker"]
            head = [c.value for c in ws[1]]
            row = list(ws.iter_rows(min_row=2))[0]
            row[head.index("Status")].value = "Applied"
            row[head.index("Follow-up due")].value = "2020-01-01"
            book.save(wb)
            out.clear()
            tracker.run(a, out=out.append)
            self.assertTrue(any("carried-over=1" in l for l in out))
            out.clear()
            a.command = "check"
            tracker.run(a, out=out.append)
            self.assertTrue(any(l.startswith("FOLLOW-UP DUE: Alpha Ltd") for l in out))


class PureTests(unittest.TestCase):
    def test_first_key(self):
        self.assertEqual(tracker.first_key("Alpha Software Sdn Bhd"), "alpha")
        self.assertEqual(tracker.first_key("E-Alpha"), "e alpha")
        self.assertEqual(tracker.first_key("E-Beta"), "e beta")


if __name__ == "__main__":
    unittest.main()
