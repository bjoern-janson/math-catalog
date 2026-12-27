"""Offline catalog consistency checks."""
from collections import Counter, defaultdict
import json
from pathlib import Path
import unittest


class CatalogTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        path = Path(json.loads(Path("math2.json").read_text())["catalog"])
        cls.data = json.loads(path.read_text(encoding="utf-8"))
        cls.index = path.with_name("README.md").read_text(encoding="utf-8")
        cls.rows = cls.data["entries"]

    def test_inventory(self):
        actual = defaultdict(Counter)
        ids = set()
        for row in self.rows:
            self.assertRegex(row["id"], r"^R[0-9]{3,}$")
            self.assertNotIn(row["id"], ids)
            ids.add(row["id"])
            actual[row["repo"]][row["kind"]] += 1
        self.assertEqual(set(actual), set(self.data["counts"]))
        for repo, counts in self.data["counts"].items():
            self.assertEqual(actual[repo], Counter(counts))
        self.assertTrue({f"R{i:03}" for i in range(1, 73)} <= ids)

    def test_source_links(self):
        for row in self.rows:
            with self.subTest(id=row["id"]):
                self.assertRegex(row["commit"], r"^[0-9a-f]{40}$")
                self.assertGreaterEqual(row["start"], 1)
                self.assertTrue(row["excerpt"].strip())
                self.assertEqual(len(row["excerpt"].split("\n")), row["end"]-row["start"]+1)
                url = (f'https://github.com/{self.data["owner"]}/{row["repo"]}/'
                       f'blob/{row["commit"]}/{row["path"]}#L{row["start"]}-L{row["end"]}')
                self.assertEqual(row["url"], url)
                self.assertEqual(self.index.count(f'[{row["id"]}]({url})'), 1)
