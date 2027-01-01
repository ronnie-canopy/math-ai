"""Codex. Construct the ternary linear code and compare all projected ranks."""
from itertools import product

from audit_projective_parity import lines, points


def reduce_rows(rows):
    """Reduced echelon basis over F3, indexed by pivot column."""
    pivots = {}
    for row in rows:
        x = list(row)
        for i, y in pivots.items():
            if x[i]:
                x = [(a-x[i]*b) % 3 for a, b in zip(x, y)]
        if not any(x):
            continue
        j = next(i for i, a in enumerate(x) if a)
        x = [a*x[j] % 3 for a in x]
        for i, y in pivots.items():
            if y[j]:
                pivots[i] = [(a-y[j]*b) % 3 for a, b in zip(y, x)]
        pivots[j] = x
    return pivots


def local(i):
    idx = [j for j, L in enumerate(lines) if L >> i & 1]
    assert len(idx) == 4
    for t in product(range(3), repeat=4):
        if all(sum(a*points[j][k] for a, j in zip(t, idx)) % 3 == 0
               for k in range(3)):
            yield [t[idx.index(j)] if j in idx else 0 for j in range(13)]


def check():
    blocks = [list(reduce_rows(local(i)).values()) for i in range(13)]
    assert all(len(b) == 2 for b in blocks)
    matrix = list(zip(*(col for block in blocks for col in block)))
    piv = reduce_rows(matrix)
    assert len(piv) == 10
    generators = [[-piv[i][j] % 3 if i in piv else int(i == j)
                   for i in range(26)] for j in range(26) if j not in piv]
    assert len(generators) == len(reduce_rows(generators)) == 16
    assert all(sum(a*b for a, b in zip(row, x)) % 3 == 0
               for row in matrix for x in generators)
    cols = list(zip(*generators))
    g = []
    for S in range(8192):
        a = bin(S).count('1')
        r = sum(S & L == L for L in lines)
        rank = len(reduce_rows(cols[i] for i in range(26) if S >> (i//2) & 1))
        value = 5*rank + 2*min(a, 12) - 8*a
        expected = 0 if a == 13 else 80-6*a
        if a <= 9:
            expected = min(expected, 4*a-5*r)
        assert value == expected, (S, value, expected)
        g.append(value)
    for S in range(8192):
        a = bin(S).count('1')
        assert g[S]+g[8191 ^ S] >= a*(13-a)
    assert all(g[L] == 11 for L in lines)
    print('PASS. Kernel dimension 16. All 8192 centered entropies match.')
    print('All cuts feasible. Centered line value 11. Ratio 11/18.')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Assertions required')
    check()
