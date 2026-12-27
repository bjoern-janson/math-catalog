import copy
import itertools
import random
import unittest

from battery.check import check
from battery.model import compare, compile_world, load, normal
from battery.experiment import run


def play(w, start, word):
    for a in word:
        start = w["do"][a][start]
    return start


def oracle(w, left, right):
    # Scan raw state pairs under all common continuations to a fixed point.
    pending = [(play(w, s, left), play(w, s, right)) for s in range(len(w["see"]))]
    visited = set()
    while pending:
        i, j = pending.pop()
        if (i, j) in visited:
            continue
        visited.add((i, j))
        if w["see"][i] != w["see"][j]:
            return False
        pending.extend((r[i], r[j]) for r in w["do"].values())
    return True


class Tests(unittest.TestCase):
    def setUp(self):
        self.w = load("examples/battery.json")
        self.t = compile_world(self.w)

    def test_examples(self):
        self.assertEqual(self.t, load("examples/table.json"))
        for name, answer in [("battery", True), ("visible", False)]:
            w = load("examples/"+name+".json")
            t = compile_world(w)
            self.assertTrue(check(w, t))
            self.assertEqual(compare(w, t, **load("examples/law.json"))["equal"], answer)

    def test_delayed_difference(self):
        r = compare(self.w, self.t, **load("examples/trap.json"))
        self.assertEqual(r["witness"], dict(start=0, suffix=["charge"], outputs=[0, 1]))

    def test_budget(self):
        with self.assertRaises(ValueError):
            compile_world(self.w, 7)
        self.assertEqual(compile_world(self.w, 8), self.t)

    def test_bad_input(self):
        for v in (True, -1, 12, 1.0, None):
            self.w["do"]["paint"][0] = v
            with self.assertRaises(ValueError):
                compile_world(self.w)
        with self.assertRaises(ValueError):
            normal(self.t, ["teleport"])

    def test_certificate_corruption(self):
        for key, i, v in [("classes", 0, 1), ("see", 1, 1), ("words", 1, []),
                          ("maps", 0, [0, 1, False]), ("append", 0, {}),
                          ("step", "paint", [1, 1, 2])]:
            t = copy.deepcopy(self.t)
            t[key][i] = v
            with self.assertRaises(ValueError):
                check(self.w, t)

    def test_observer_collapse(self):
        self.w["see"] = [5]*12
        t = compile_world(self.w)
        self.assertTrue(check(self.w, t))
        self.assertEqual(t["maps"], [[0]])

    def test_raw_oracle(self):
        rng = random.Random(27)
        words = [list(p) for size in range(4) for p in itertools.product("ab", repeat=size)]
        for n in range(1, 6):
            for _ in range(10):
                w = dict(format="m2.world/1", see=[rng.randrange(2) for _ in range(n)],
                         do={a: [rng.randrange(n) for _ in range(n)] for a in "ab"})
                t = compile_world(w, 3125)
                check(w, t)
                for x, y in itertools.product(words, repeat=2):
                    r = compare(w, t, x, y)
                    self.assertEqual(r["equal"], oracle(w, x, y))
                    if not r["equal"]:
                        z = r["witness"]
                        out = [w["see"][play(w, z["start"], p+z["suffix"])] for p in (x, y)]
                        self.assertEqual(out, z["outputs"])
                        self.assertNotEqual(*out)

    def test_replay(self):
        for name, record in load("battery/results.json").items():
            self.assertEqual(run(load("examples/"+name+".json")), record)
