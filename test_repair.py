"""Finite checks for repair/README.md. Run python3 -m unittest -v test_repair."""
from functools import lru_cache
from itertools import product
import unittest

from repair.overlap import measure, parity_pair, recover, recover_pairs


def partitions(n):
    """Each partition of n items into unlabelled nonempty cells once."""
    if not n:
        yield ()
        return
    bit = 1 << (n - 1)
    for p in partitions(n - 1):
        yield p + (bit,)
        for i, block in enumerate(p):
            yield p[:i] + (block | bit,) + p[i + 1:]


def query_depth(n):
    """A cell is a bitset of worlds. Try every possible next coordinate."""
    cuts = [sum(1 << x for x in range(1 << n) if x & (1 << i))
            for i in range(n)]

    @lru_cache(None)
    def depth(cell, target):
        splits = [(cell & q, cell & ~q) for q in cuts]
        if all(not (a and b) or not target & (1 << i)
               for i, (a, b) in enumerate(splits)):
            return 0
        return 1 + min(max(depth(a, target), depth(b, target))
                       for a, b in splits if a and b)
    return depth


class RepairTests(unittest.TestCase):
    def test_cells_and_attainment(self):
        cases = 0
        for n in range(1, 5):
            depth = query_depth(n)
            for tasks in partitions(n):
                largest = [0] * (n + 1)
                for cell in range(1, 1 << (1 << n)):
                    d = max(depth(cell, t) for t in tasks)
                    largest[d] = max(largest[d], cell.bit_count())
                for b in range(n + 1):
                    s = sum(max(0, t.bit_count() - b) for t in tasks)
                    self.assertEqual(max(largest[:b+1]), 1 << (n - s))
                    mask = 0
                    for t in tasks:
                        for _ in range(b):
                            t &= t - 1
                        mask |= t
                    cells = {}
                    for x in range(1 << n):
                        key = x & mask
                        cells[key] = cells.get(key, 0) | (1 << x)
                    self.assertEqual(len(cells), 1 << s)
                    self.assertTrue(all(depth(c, t) <= b
                                        for c in cells.values() for t in tasks))
                    cases += 1
            depth.cache_clear()
        self.assertEqual(cases, 103)

    def test_collision(self):
        depth = query_depth(3)
        codes = list(partitions(8))
        self.assertEqual(len(codes), 4140)
        for tasks in [(3, 6), (3, 4)]:
            costs = [(len(p), max(depth(c, t) for c in p for t in tasks))
                     for p in codes]
            self.assertEqual([min(m for m, d in costs if d <= b)
                              for b in range(3)], [8, 2, 1])
        self.assertEqual(measure([3, 6]), [0, 2, 2, 3])
        self.assertEqual(measure([3, 4]), [0, 2, 1, 3])

    def test_reconstruct(self):
        cases = 0
        for k in range(1, 5):
            for tasks in product(range(16), repeat=k):
                expected = [0] * (1 << k)
                for j in range(4):
                    support = sum(1 << i for i, t in enumerate(tasks) if t & (1 << j))
                    if support:
                        expected[support] += 1
                self.assertEqual(recover(measure(tasks)), expected)
                cases += 1
        self.assertEqual(cases, 69904)

    def test_every_measurement_matters(self):
        for k in range(1, 9):
            for missing in range(1, 1 << k):
                a, b = map(measure, parity_pair(k, missing))
                self.assertEqual([i for i in range(1 << k) if a[i] != b[i]], [missing])
                self.assertEqual(abs(a[missing] - b[missing]), 1)

    def test_bad_data(self):
        for bad in ([], [1, 2], [0, 1, 2], [0, 1, 1, 3], [0, 2, 2, 1]):
            with self.assertRaises(ValueError):
                recover(bad)

    def test_pair_shortcut(self):
        for tasks in product(range(8), repeat=4):
            counts = recover(measure(tasks))
            if any(x and t.bit_count() > 2 for t, x in enumerate(counts)):
                continue
            def read(mask):
                self.assertIn(mask.bit_count(), (1, 2))
                union = 0
                for i, t in enumerate(tasks):
                    if mask & (1 << i):
                        union |= t
                return union.bit_count()
            self.assertEqual(recover_pairs(4, read),
                             {i: x for i, x in enumerate(counts) if x})
