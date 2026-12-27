"""Public formulas use a small field allowlist and have a matching reading view."""
import json
from pathlib import Path
import unittest


class FormulaTests(unittest.TestCase):
    def setUp(self):
        manifest = json.loads(Path("math2.json").read_text())
        path = Path(manifest["formulas"])
        self.data = json.loads(path.read_text(encoding="utf-8"))
        self.md = path.with_name("README.md").read_text(encoding="utf-8")

    def test_public_fields(self):
        self.assertEqual(set(self.data), {"format", "status", "entries"})
        for row in self.data["entries"]:
            self.assertEqual(set(row), {"id", "kind", "topic", "title", "description", "latex"})
            self.assertIn(row["kind"], {"algorithm", "definition", "model", "conjecture",
                                        "condition", "score"})
            for value in row.values():
                self.assertTrue(value.strip())
                self.assertNotRegex(value, r"https?://|@[a-zA-Z]|\b[0-9a-f]{40}\b")

    def test_reading_view(self):
        rows = self.data["entries"]
        self.assertGreaterEqual(len(rows), 89)
        sections = self.md.split("\n### ")[1:]
        self.assertEqual(len(sections), len(rows))
        for i, (row, section) in enumerate(zip(rows, sections), 1):
            self.assertEqual(row["id"], f"F{i:03}")
            self.assertTrue(section.startswith(f"{row['id']} · {row['title']}\n"))
            self.assertIn(row["description"], section)
            self.assertIn(f"$$\n{row['latex']}\n$$", section)
            self.assertEqual(row["latex"].count("{"), row["latex"].count("}"))
