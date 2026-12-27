"""Certificate checker. Uses only the input parser's world constraints."""
from .model import require, validate


def vector(row, n, bound=None):
    return (type(row) is list and len(row) == n
            and all(type(i) is int and (bound is None or 0 <= i < bound)
                    for i in row))


def check(w, t):
    keys = validate(w)
    require(type(t) is dict and set(t) == set("format classes see step maps words append".split())
            and t["format"] == "m2.table/1", "table format")
    labels, obs, step = t["classes"], t["see"], t["step"]
    require(type(obs) is list and vector(obs, len(obs)), "observations")
    k = len(obs)
    require(vector(labels, len(w["see"]), k) and set(labels) == set(range(k)),
            "classes must be onto")
    require(type(step) is dict and sorted(step) == keys
            and all(vector(row, k, k) for row in step.values()), "step")
    for i, c in enumerate(labels):
        require(obs[c] == w["see"][i], "observation mismatch")
        for a in keys:
            require(step[a][c] == labels[w["do"][a][i]], "transition mismatch")

    # Independent pair elimination. Every surviving pair refutes minimality.
    pairs = {(i, j) for i in range(k) for j in range(i) if obs[i] == obs[j]}
    while pairs:
        remaining = {(i, j) for i, j in pairs
                     if all(r[i] == r[j] or (max(r[i], r[j]), min(r[i], r[j])) in pairs
                            for r in step.values())}
        require(remaining != pairs, "redundant classes")
        pairs = remaining

    maps, words, rows = t["maps"], t["words"], t["append"]
    require(all(type(x) is list for x in (maps, words, rows))
            and 0 < len(maps) == len(words) == len(rows), "table length")
    size = len(maps)
    require(all(vector(m, k, k) for m in maps)
            and len(set(map(tuple, maps))) == size, "invalid or repeated effect")
    require(maps[0] == list(range(k)) and words[0] == [], "identity")
    reached = 1
    for i, row in enumerate(rows):
        require(i < reached and type(row) is dict and sorted(row) == keys,
                "unreachable or incomplete row")
        for a in keys:
            j = row[a]
            require(type(j) is int and 0 <= j < size and j <= reached, "effect index")
            if j == reached:
                require(words[j] == words[i] + [a], "wrong representative")
                reached += 1
            for c in range(k):
                require(maps[j][c] == step[a][maps[i][c]], "composition mismatch")
    return True
