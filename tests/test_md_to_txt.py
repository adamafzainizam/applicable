import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))
from md_to_txt import convert  # noqa: E402


class MdToTxt(unittest.TestCase):
    def test_headings_inline_bullets_quotes(self):
        md = "# My note\n\n## Part one\n### Sub\nSome **bold**, *italic* and `code`.\n- item\n> quoted\n"
        out = convert(md).split("\n")
        self.assertEqual(out[0], "-" * 78)
        self.assertEqual(out[1], "MY NOTE")
        self.assertEqual(out[2], "-" * 78)
        self.assertIn("PART ONE", out)
        self.assertEqual(out[out.index("PART ONE") + 1], "-" * len("PART ONE"))
        self.assertIn("Sub", out)
        self.assertIn("Some bold, italic and code.", out)
        self.assertIn("  * item", out)
        self.assertIn("    | quoted", out)

    def test_rule_char_and_snake_case_kept(self):
        out = convert("a\n---\nclaims_check.py\n", "=").split("\n")
        self.assertEqual(out[1], "=" * 78)
        self.assertEqual(out[2], "claims_check.py")


if __name__ == "__main__":
    unittest.main()
