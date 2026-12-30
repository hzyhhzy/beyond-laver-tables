"""Laver Confluence. A literal definition, practical only for tiny tables."""

from itertools import count


def passes(s, n):
    """Test exponent s for positive input n. Store a height h as 2**h."""
    m = 2**s

    def star(a, b):
        if a == 0 or b == 0:
            return b
        return star(star(a, b - 1), (a + 1) % m)

    K = [1]
    while K[-1]:
        K.append(star(1, K[-1]))

    d = len(K) - 1 - n
    rows, bound = set(), m
    for i in range(d):
        z = K[i]
        for _ in range(d - i - 1):
            z = star(K[i + 1], z)
        rows.update((z, (star(1, (z + 1) % m) - 1) % m))
        while (new := {star(a, x) for a in rows for x in rows} - rows):
            rows.update(new)
        bound = max(x & -x for x in rows if 0 < (x & -x) < bound)
        if bound < (K[d] & -K[d]):
            return True
    return False


def laver_confluence(n):
    """Return the first passing exponent, if one exists."""
    if n < 1:
        raise ValueError("n must be positive")
    return next(s for s in count(1) if passes(s, n))


if __name__ == "__main__":
    print(laver_confluence(1))
