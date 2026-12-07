import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))
import scaffold  # noqa: E402


class ScaffoldTests(unittest.TestCase):
    def test_creates_tree(self):
        with tempfile.TemporaryDirectory() as d:
            created, kept = scaffold.scaffold(d, out=lambda s: None)
            self.assertEqual(kept, [])
            for rel in ("AGENTS.md", "Application Pack/Email Copies/README.md",
                        "Application Pack/_source/letters/README.md",
                        "Certificates/README.md", "_research/seeds/README.md",
                        "Tracker/README.md", "Planning/README.md", ".gitignore"):
                self.assertTrue(os.path.exists(os.path.join(d, *rel.split("/"))), rel)

    def test_does_not_overwrite(self):
        with tempfile.TemporaryDirectory() as d:
            scaffold.scaffold(d, out=lambda s: None)
            p = os.path.join(d, "AGENTS.md")
            with open(p, "w") as f:
                f.write("my notes")
            created, kept = scaffold.scaffold(d, out=lambda s: None)
            self.assertEqual(created, [])
            self.assertIn("AGENTS.md", kept)
            with open(p) as f:
                self.assertEqual(f.read(), "my notes")

    def test_offer_and_event_folders(self):
        with tempfile.TemporaryDirectory() as d:
            scaffold.scaffold(d, offers=["Example Co"], events=["Career Fair"], out=lambda s: None)
            self.assertTrue(os.path.isdir(os.path.join(d, "Example Co-offer", "Blank forms to fill by hand")))
            self.assertTrue(os.path.isdir(os.path.join(d, "Career Fair")))


if __name__ == "__main__":
    unittest.main()
