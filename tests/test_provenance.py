import contextlib
import hashlib
import io
import json
from pathlib import Path
import unittest
from unittest.mock import patch

import audit_sources as audit


class ProvenanceTests(unittest.TestCase):
    def test_map(self):
        rows = audit.read("formulas/provenance.json")
        formulas = audit.read("formulas/entries.json")
        self.assertEqual([r["id"] for r in rows], [f["id"] for f in formulas])
        view = Path("formulas/PROVENANCE.md").read_text(encoding="utf-8")
        lines = Path("formulas/entries.json").read_text(encoding="utf-8").splitlines()
        sources = json.loads(Path("inventory/index.json").read_text())["sources"]
        pins = {(s["repo"], s["commit"]) for s in sources}
        for row, formula in zip(rows, formulas):
            with self.subTest(id=row["id"]):
                pub = row["publication"]
                self.assertEqual((pub["repo"], pub["path"]), ("math-catalog", "formulas/entries.json"))
                audit.verify(pub, lines, formula)
                for c in row["comparisons"]:
                    self.assertIn(c["relation"], ("match", "partial"))
                    self.assertTrue(c["note"].strip())
                    self.assertIn((c["repo"], c["commit"]), pins)
                for ref in [pub, *row["comparisons"]]:
                    audit.key(ref)
                    self.assertTrue(1 <= ref["start"] <= ref["end"])
                    self.assertRegex(ref["sha256"], r"^[0-9a-f]{64}$")
                    url = ("https://github.com/bjoern-janson/{repo}/blob/{commit}/"
                           "{path}#L{start}-L{end}").format(**ref)
                    self.assertIn(f"]({url})", view)

    def test_exact_lines(self):
        lines = ["prefix", "α ", "b", "suffix"]
        row = dict(start=2, end=3, excerpt="α \nb")
        audit.verify(row, lines)
        for changes in [dict(start=0), dict(end=5), dict(start=1, end=2),
                        dict(excerpt="α\nb")]:
            with self.assertRaises(ValueError):
                audit.verify(row | changes, lines)
        row["sha256"] = hashlib.sha256(row.pop("excerpt").encode()).hexdigest()
        audit.verify(row, lines)
        with self.assertRaises(ValueError):
            audit.verify(row, ["prefix", "α", "b", "suffix"])

    def test_unavailable_fails_closed(self):
        calls = []

        def unavailable(name):
            self.assertNotIn(name, calls)
            calls.append(name)
            raise OSError("offline")

        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(audit.audit(unavailable), 1)
        self.assertTrue(calls)

    def test_download(self):
        with patch("audit_sources.urlopen") as mock:
            mock.return_value.__enter__.return_value.read.return_value = b"example"
            self.assertEqual(audit.download("repo/commit/a b"), "example")
            mock.assert_called_once_with(
                "https://raw.githubusercontent.com/bjoern-janson/repo/commit/a%20b",
                timeout=30)
