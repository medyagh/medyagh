import runpy
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path


render_card = runpy.run_path(str(Path(__file__).with_name("update-cncf-stats.py")))["render_card"]


class CardTest(unittest.TestCase):
    def test_renders_counts_in_matching_size_card(self):
        card = render_card({"contributions": {
            "total": 1234,
            "by_kind": {"commit": 1000, "pull_request": 200, "issue": 34},
        }})
        root = ET.fromstring(card)
        self.assertEqual((root.get("width"), root.get("height")), ("450", "195"))
        self.assertIn("1,234 contributions: 1,000 commits, 200 pull requests, 34 issues", card)

    def test_rejects_invalid_counts(self):
        for invalid in (-1, True, "100"):
            with self.subTest(count=invalid), self.assertRaises(ValueError):
                render_card({"contributions": {
                    "total": invalid,
                    "by_kind": {"commit": 0, "pull_request": 0, "issue": 0},
                }})


if __name__ == "__main__":
    unittest.main()
