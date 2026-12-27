"""Reproducible payload and lookup accounting for a fixed workload."""
from itertools import product
import json

from math2 import compile_world, load, normal, require
from check import check


def run(w, length=6):
    t = compile_world(w)
    check(w, t)
    keys = sorted(w["do"])
    n, k, m = len(w["see"]), len(t["see"]), len(t["maps"])
    count = 0
    used = set()
    for word in product(keys, repeat=length):
        effect = normal(t, list(word))
        used.add(effect)
        for i in range(n):
            raw, small = i, t["classes"][i]
            for a in word:
                raw = w["do"][a][raw]
                small = t["step"][a][small]
            require(t["classes"][raw] == small == t["maps"][effect][t["classes"][i]],
                    "disagreement")
        count += 1
    # Return each transformation on k classes. Raw uses one representative
    # per class after the same partition is available.
    letters = count * length
    edges = sum(len(keys)**i for i in range(1, length+1))
    return dict(raw_states=n, classes=k, effects=m, effects_used=len(used),
                words=count, length=length, raw_endpoints_checked=count*n,
                canonical_table_bytes=len(json.dumps(t, sort_keys=True,
                    separators=(",", ":")).encode()),
                transition_reads=dict(raw_all_starts=n*letters,
                    reduced_direct=k*letters, reduced_shared_prefix=k*edges,
                    compiled=letters, compiled_shared_prefix=edges,
                    extra_compile_after_partition=m*len(keys)*k,
                    extra_check_composition=m*len(keys)*k))


if __name__ == "__main__":
    print(json.dumps({name: run(load("examples/"+name+".json"))
                      for name in ("battery", "visible")}, indent=2, sort_keys=True))
