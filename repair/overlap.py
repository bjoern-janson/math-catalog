"""Task sets and coordinate sets use integer masks. Values are bit counts."""


def measure(tasks):
    """Minimum storage for each subfamily at zero probes, including empty."""
    unions = [0]
    for task in tasks:
        unions += [old | task for old in unions]
    return [u.bit_count() for u in unions]


def recover(profile):
    """Return counts indexed by exact task membership. Ignore unused bits."""
    size = len(profile)
    if not size or size & (size - 1) or profile[0] != 0:
        raise ValueError("expected 2^k measurements with empty entry zero")
    if any(type(x) is not int or x < 0 for x in profile):
        raise ValueError("expected nonnegative integer bit counts")
    full = size - 1
    counts = [profile[full] - profile[full ^ mask] for mask in range(size)]
    bit = 1
    while bit < size:
        for mask in range(size):
            if mask & bit:
                counts[mask] -= counts[mask ^ bit]
        bit <<= 1
    if min(counts) < 0:
        raise ValueError("inconsistent with independent coordinate tasks")
    return counts


def parity_pair(k, missing):
    """Two task lists that differ on precisely one subfamily measurement."""
    full = (1 << k) - 1
    if not 0 < missing <= full:
        raise ValueError("expected a nonempty subfamily")
    worlds = [[0] * k for _ in range(2)]
    sizes = [0, 0]
    subset = missing
    while True:
        side = subset.bit_count() % 2
        support = (full ^ missing) | subset
        for i in range(k):
            if support & (1 << i):
                worlds[side][i] |= 1 << sizes[side]
        sizes[side] += 1
        if not subset:
            return worlds
        subset = (subset - 1) & missing


def recover_pairs(k, read):
    """Sparse support counts under the promise of at most two tasks per bit."""
    singles = [1 << i for i in range(k)]
    residual = {i: read(i) for i in singles}
    sizes = residual.copy()
    for pos, i in enumerate(singles):
        for j in singles[:pos]:
            shared = sizes[i] + sizes[j] - read(i | j)
            residual[i | j] = shared
            residual[i] -= shared
            residual[j] -= shared
    if any(type(x) is not int or x < 0 for x in residual.values()):
        raise ValueError("inconsistent with at most two tasks per bit")
    return {t: x for t, x in residual.items() if x}
