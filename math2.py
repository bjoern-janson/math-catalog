"""Finite action language. All public records use JSON values."""
import json
import sys
from collections import deque


def require(ok, message):
    if not ok:
        raise ValueError(message)


def validate(w):
    require(type(w) is dict and set(w) == {"format", "see", "do"}
            and w["format"] == "m2.world/1", "world format")
    see, actions = w["see"], w["do"]
    require(type(see) is list and 0 < len(see) <= 128
            and all(type(x) is int for x in see), "observations")
    require(type(actions) is dict and 0 < len(actions) <= 16, "actions")
    for key, row in actions.items():
        require(type(key) is str and key and type(row) is list
                and len(row) == len(see)
                and all(type(x) is int and 0 <= x < len(see) for x in row),
                "total action required")
    return sorted(actions)


def partition(w):
    """Refine until each action respects the current classes."""
    keys = validate(w)
    labels = w["see"]
    while True:
        ids = {}
        new = []
        for i, value in enumerate(labels):
            sig = (value, *(labels[w["do"][a][i]] for a in keys))
            new.append(ids.setdefault(sig, len(ids)))
        if new == labels:
            return new
        labels = new


def compile_world(w, limit=512):
    keys = validate(w)
    labels = partition(w)
    reps = [labels.index(i) for i in range(max(labels)+1)]
    step = {a: [labels[w["do"][a][i]] for i in reps] for a in keys}
    identity = tuple(range(len(reps)))
    ids = {identity: 0}
    maps, words, append = [identity], [[]], []
    require(type(limit) is int and limit >= 1, "positive limit required")
    # Growing queue in breadth-first order. No partial table on exhaustion.
    for i, effect in enumerate(maps):
        row = {}
        for a in keys:
            dest = tuple(step[a][s] for s in effect)
            if dest not in ids:
                require(len(ids) < limit, "effect budget exhausted")
                ids[dest] = len(ids)
                maps.append(dest)
                words.append(words[i] + [a])
            row[a] = ids[dest]
        append.append(row)
    return dict(format="m2.table/1", classes=labels,
                see=[w["see"][i] for i in reps], step=step,
                maps=list(map(list, maps)), words=words, append=append)


def normal(t, word):
    require(type(word) is list and all(type(a) is str and a in t["step"]
                                      for a in word), "unknown action or invalid word")
    i = 0
    for a in word:
        i = t["append"][i][a]
    return i


def compare(w, t, left, right):
    """Use a checked table. Return a replayable raw-state witness on failure."""
    x, y = normal(t, left), normal(t, right)
    result = dict(format="m2.answer/1", equal=x == y, ids=[x, y],
                  forms=[t["words"][x], t["words"][y]])
    if x == y:
        return result
    for start, c in enumerate(t["classes"]):
        u, v = t["maps"][x][c], t["maps"][y][c]
        if u != v:
            break
    queue = deque([(u, v, [])])
    seen = {(u, v)}
    while queue:
        i, j, tail = queue.popleft()
        if t["see"][i] != t["see"][j]:
            result["witness"] = dict(start=start, suffix=tail,
                                     outputs=[t["see"][i], t["see"][j]])
            return result
        for a in sorted(w["do"]):
            pair = t["step"][a][i], t["step"][a][j]
            if pair not in seen:
                seen.add(pair)
                queue.append((*pair, tail + [a]))
    raise ValueError("table has indistinguishable classes")


def load(path):
    def unique(pairs):
        require(len(dict(pairs)) == len(pairs), "duplicate key")
        return dict(pairs)
    with open(path, encoding="utf8") as f:
        return json.load(f, object_pairs_hook=unique)


def main(args):
    from check import check
    require(len(args) >= 2, "compile WORLD [LIMIT] | check WORLD TABLE | ask WORLD TABLE QUERY")
    mode, path, *rest = args
    w = load(path)
    if mode == "compile" and len(rest) <= 1:
        t = compile_world(w, int(rest[0]) if rest else 512)
        check(w, t)
        return t
    require((mode, len(rest)) in [("check", 1), ("ask", 2)], "invalid arguments")
    t = load(rest[0])
    check(w, t)
    if mode == "check":
        return {"checked": True}
    q = load(rest[1])
    require(type(q) is dict and set(q) == {"left", "right"}, "query format")
    return compare(w, t, q["left"], q["right"])


if __name__ == "__main__":
    try:
        print(json.dumps(main(sys.argv[1:]), sort_keys=True, indent=2))
    except (ValueError, OSError, TypeError, KeyError, IndexError) as err:
        print(json.dumps({"error": str(err)}), file=sys.stderr)
        sys.exit(1)
