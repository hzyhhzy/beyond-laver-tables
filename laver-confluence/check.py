"""Bounded checks of the definition, finite lemmas and pair projection."""

from itertools import product

from confluence import laver_confluence, passes


def make_table(s):
    m = 2**s
    table = [list(range(m))] + [[0] * m for _ in range(1, m)]
    for a in range(m - 1, 0, -1):
        for b in range(1, m):
            table[a][b] = table[table[a][b - 1]][(a + 1) % m]
    return table


def close(table, rows):
    pending = list(rows)
    while pending:
        x = pending.pop()
        for y in list(rows):
            for z in (table[x][y], table[y][x]):
                if z not in rows:
                    rows.add(z)
                    pending.append(z)


def descending(choices, threshold, s):
    # Keep every possible height. No greedy decisions.
    reachable = {s}
    for stage in choices:
        reachable = {x for x in stage if x >= threshold and
                     any(x < y for y in reachable)}
    return bool(reachable)


def ascending(choices, threshold, s):
    # Work backwards, starting with the smallest permissible last height.
    a = threshold
    assert a in choices[-1]
    for stage in reversed(choices[:-1]):
        a = min((x for x in stage if x > a), default=s)
    return a < s


def check(s):
    m = 2**s
    table = make_table(s)

    def h(x):
        return (x & -x).bit_length() - 1 if x else s

    def compose(a, b):
        return (table[a][(b + 1) % m] - 1) % m

    for a in range(m):
        if a and table[a][a] == 0:
            assert a == m - 2**h(a)
        for b in range(m):
            assert h(compose(a, b)) == min(h(a), h(b))
            assert h(table[a][b]) == h(table[a][(2**h(b)) % m])
    for r in range(s):
        e = m - 2**r
        assert table[e][e] == 0
        assert all(compose(e, y) == e + y % 2**r for y in range(m))
    if s <= 4:
        for a, b, u, v in product(range(m), repeat=4):
            left = compose(table[a][table[b][u]], table[a][table[b][v]])
            assert left == table[compose(a, b)][compose(u, v)]

    K = [1]
    while K[-1]:
        a = K[-1]
        assert table[a][a] == table[1][a]
        K.append(table[a][a])
        assert h(K[-1]) > h(a)
    H = len(K) - 1
    if s == 6:
        assert K == [1, 2, 12, 48, 0]
        assert table[K[2]][8] == 32

    # Build the list L_d from the embedding description.
    L = []
    for d in range(1, H):
        k = K[d - 1]
        L = [table[k][x] for x in L] + [k]
        rows, choices, pairs = set(), [], []
        for i, x in enumerate(L):
            z = K[i]
            for _ in range(d - i - 1):
                z = table[K[i + 1]][z]
            assert x == z and h(x) == h(K[i])
            assert table[x][x] == K[d]
            pair = (x, compose(1, x))
            pairs.append(pair)
            rows.update(pair)
            close(table, rows)
            choices.append({h(y) for y in rows})
            assert set(range(h(K[i + 1]))) <= choices[-1]

        if s == 3 and d == 2:
            assert pairs == [(3, 7), (2, 5)]
            assert choices == [{0, 2, 3}, {0, 1, 2, 3}]
        blocked = descending(choices, h(K[d]), s)
        assert blocked == ascending(choices, h(K[d]), s)
        if s <= 3:
            assert passes(s, H - d) == (not blocked)
    if s <= 3:
        assert not passes(s, H) and not passes(s, H + 1)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O so that assertions are enabled.")
    for exponent in range(1, 9):
        check(exponent)
    assert laver_confluence(1) == 3
    print("Passed: tables A_1 through A_8, direct recursion through A_3, LC(1) = 3.")
