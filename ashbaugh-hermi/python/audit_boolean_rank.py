"""Codex. Integer audits for the Boolean rank cut argument."""
from functools import lru_cache
from math import comb


@lru_cache(None)
def ideals(m):
    if m == 0:
        return (0, 1)
    prev = ideals(m-1)
    return tuple(a | (b << (1 << (m-1))) for a in prev for b in prev if a & b == b)


def count(x):
    return bin(x).count('1')


def check_covariance(m):
    n = 1 << m
    for s in range(m):
        cutoff = sum(1 << i for i in range(n) if count(i) <= s)
        c, k = comb(m-1, s), count(cutoff)
        for D in ideals(m):
            a, r = count(D), count(D & cutoff)
            assert (n*r-k*a)*(n-1) >= c*a*(n-a)
    print('variables', m, 'down-sets', len(ideals(m)))


def check_restrictions(m):
    n = 1 << m
    order = sorted(range(n), key=lambda x: (count(x), x))
    evaluations = [sum(1 << x for x in range(n) if x & u == u) for u in range(n)]
    for S in range(1 << n):
        pivots = {}
        chosen = 0
        for u in order:
            col = S & evaluations[u]
            while col and col.bit_length() in pivots:
                col ^= pivots[col.bit_length()]
            if col:
                pivots[col.bit_length()] = col
                chosen |= 1 << u
        assert count(chosen) == count(S)
        assert chosen in valid[m]
    print('variables', m, 'restrictions', 1 << n)


def check_grid(q, m):
    n = q**m
    deg = [sum((i//q**j) % q for j in range(m)) for i in range(n)]
    ideals_on_grid = [0]
    for i in range(n):
        need = sum(1<<(i-q**j) for j in range(m) if (i//q**j) % q)
        ideals_on_grid += [a | (1<<i) for a in ideals_on_grid if a & need == need]
    for s in range(m*(q-1)):
        L = sum(1<<i for i in range(n) if deg[i] <= s)
        k = count(L)
        C = sum(s-q+1 < deg[i] <= s for i in range(n//q))
        W = sum(min(max(s-deg[i]+1, 0), max(q-1-s+deg[i], 0))
                for i in range(n//q))
        for D in ideals_on_grid:
            a = count(D)
            assert n*(n*count(D & L)-k*a) >= C*a*(n-a)
            assert (n-1)*(n*count(D & L)-k*a) >= W*a*(n-a)
    print('alphabet', q, 'variables', m, 'down-sets', len(ideals_on_grid))


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Assertions required')
    for m in range(1, 6):
        check_covariance(m)
    valid = {m: set(ideals(m)) for m in range(1, 5)}
    for m in valid:
        check_restrictions(m)
    for q, m in [(3, 3), (4, 3), (5, 2), (7, 2)]:
        check_grid(q, m)
    print('PASS')
