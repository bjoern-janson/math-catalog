import json
import unittest
from inventory.find import ROOT, matches


class InventoryTests(unittest.TestCase):
    def test_snapshots(self):
        manifest = json.loads((ROOT / 'index.json').read_text())
        for src in manifest['sources']:
            with self.subTest(index=src['index']):
                data = json.loads((ROOT / src['index']).read_text())
                self.assertEqual(src['repo'], data['repo'])
                self.assertEqual(src['commit'], data['commit'])
                self.assertRegex(data['commit'], r'^[0-9a-f]{40}$')
                self.assertEqual(len(data['files']), src['files_matched'])
                count = 0
                for path, spans in data['files']:
                    self.assertTrue(path and spans)
                    for a, b, tags in spans:
                        self.assertTrue(1 <= a <= b and tags)
                        count += 1
                self.assertEqual(count, src['passages'])

    def test_lookup(self):
        hits = list(matches('hexcore', 'counterexample'))
        self.assertTrue(hits)
        self.assertTrue(all('counterexample' in r['tags'] and r['repo'] == 'hexcore'
                            for r in hits))
        self.assertTrue(any('historical' in r['tags'] for r in hits))
