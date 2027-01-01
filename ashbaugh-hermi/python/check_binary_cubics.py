"""Prepared for Lotfi Hermi. Exact certificates for F + q L in ashbaugh-ratios.md.

Run python/check_binary_cubics.py with the shared environment, assertions enabled.
Only necessary equations are retained. Every exclusion is ideal membership over Q.
"""
import sys
from collections import defaultdict
from functools import lru_cache
from itertools import combinations
from math import gcd, lcm

import sympy as sp
from check_degree_seven import basis, block, det, empty, nullity_at_least
from flint import fmpz_mat, fmpz_mpoly_ctx
from sympy import QQ, ring

R, b, B, c, d = ring("b B c d", QQ, sp.polys.orderings.grevlex)
CTX = fmpz_mpoly_ctx.get(("b", "B", "c", "d"), "degrevlex")
DISC = b*b*B*B - 4*b**3 - 4*B**3 + 18*b*B - 27
G = {(0, 0, 3, 0): R(1), (0, 0, 0, 3): R(1), (0, 0, 2, 1): b+2*c,
     (0, 0, 1, 2): B+2*d, (1, 1, 1, 0): 2*c, (1, 1, 0, 1): 2*d}


@lru_cache(None)
def matrix(k, n):
    """Eliminate rational pivots from the Laplacian, starting at large |x-degree minus y-degree|."""
    p = k-n
    mons = [(p+j, j, i, n-3-2*j-i) for j in range((n-3)//2+1) for i in range(n-2-2*j)]
    eq = {}
    for col, mon in enumerate(mons):
        for g, coef in G.items():
            s, t, x, y = (i+j for i, j in zip(mon, g, strict=True))
            for key, f in (((s-1, t-1, x, y), 2*s*t), ((s, t, x-1, y-1), 2*x*y)):
                if f:
                    row = eq.setdefault(key, {})
                    row[col] = row.get(col, R.zero) + coef*f
    cols = set(range(len(mons)))
    while True:
        choices = [((-abs(key[2]-key[3]), len(row), sum(map(len, row.values()))), key, u)
                   for key, row in eq.items() for u, v in row.items() if v and v.is_ground]
        if not choices:
            break
        _, key, u = min(choices)
        piv = eq.pop(key)
        cols.remove(u)
        for row in eq.values():
            if u in row:
                val = row.pop(u)/piv[u].LC
                for i, g in piv.items():
                    if i != u:
                        row[i] = row.get(i, R.zero)-val*g
                        if not row[i]:
                            del row[i]
    return [[row.get(u, R.zero) for u in sorted(cols)] for row in eq.values() if row]


def minors(k, n, r, cap):
    """Minors necessary for nullity >= r. Clear denominators separately in each row."""
    data = []
    for row in matrix(k, n):
        den = lcm(*(int(v.denominator) for g in row for v in g.values()))
        data.append([CTX.from_dict({m: int(v*den) for m, v in g.items()}) for g in row])
    width = len(data[0])
    size = width-r+1
    assert size >= 1

    @lru_cache(8192)
    def minor(rows, cols):
        if len(rows) == 1:
            return data[rows[0]][cols[0]]
        return sum((-1)**t * data[rows[0]][j] * minor(rows[1:], cols[:t]+cols[t+1:])
                   for t, j in enumerate(cols) if data[rows[0]][j])

    out = []
    for rows in combinations(range(len(data)), size):
        for cols in combinations(range(width), size):
            g = minor(rows, cols)
            if g and g.total_degree() <= cap:
                out.append(R.from_dict({tuple(map(int, m)): int(v) for m, v in g.terms()}))
    minor.cache_clear()
    return out


def degree(g):
    return sum(g.LM)


def eliminate(gens, split=True):
    """Row operations within each character of the cube roots of unity. High degrees first."""
    def weight(m):
        return (m[0]+m[2]-m[1]-m[3]) % 3 if split else 0

    groups = defaultdict(list)
    for g in gens:
        w = weight(g.LM)
        assert all(weight(m) == w for m in g)
        groups[w].append(g)
    out = []
    for group in groups.values():
        ring_ = group[0].ring
        mons = sorted({m for q in group for m in q},
                      key=lambda m: (sum(m), tuple(-a for a in m[::-1])), reverse=True)
        rows = []
        for g in group:
            a = g*lcm(*(int(v.denominator) for v in g.values()))
            rows.append([int(a.get(m, 0)) for m in mons])
        mat, _, rank = fmpz_mat(rows).rref()
        for i in range(rank):
            vals = [int(mat[i, j]) for j in range(len(mons))]
            content = gcd(*vals)
            out.append(ring_.from_dict({m: u//content for m, u in zip(mons, vals, strict=True) if u}))
    return out


def short(k, n, r, cap, rounds):
    rows = eliminate(minors(k, n, r, cap))
    for _ in range(rounds):
        rows = eliminate(rows + [x*g for g in rows if degree(g) < cap for x in R.gens])
    return [g for g in rows if degree(g) <= 3]


def excluded(gb):
    """Both (disc*c)^16 and (disc*d)^16 must vanish on this locus."""
    if any(f.is_ground and f for f in gb):
        return True
    if not gb:
        return False
    for z in (c, d):
        p = (DISC*z).rem(gb)
        for _ in range(4):
            if not p:
                break
            p = (p*p).rem(gb)
        if p:
            return False
    return True


def intersect(gb, k, n):
    """Adjoin maximal minors one at a time in the quotient by the previous conditions."""
    data = [[p.rem(gb) for p in row] for row in matrix(k, n)]
    for rows in combinations(data, len(data[0])):
        f = det(list(rows)).rem(gb)
        if f:
            gb = basis(gb + [f])
            if excluded(gb):
                break
    return gb


def refine(rows, cap):
    low = [f for f in rows if degree(f) <= cap]
    return eliminate(low + [x*f for f in low if degree(f) < cap for x in R.gens])


def late_weights(k):
    # A double at weight 9 forces symmetry after a cube root of unity.
    nine = minors(k, 9, 2, 12)
    rows = refine(refine(eliminate(nine), 12), 10)
    gb = basis([f for f in rows if degree(f) <= 3])
    assert not (c**3-d**3).rem(gb) and not (B*c-b*d).rem(gb)
    # Hence we can assume b=B and c=d. Even the selected minors suffice.
    sym = [h for g in nine if (h := g.compose([(B, b), (d, c)]))]
    reduced = eliminate(sym, split=False)
    gb = basis([B-b, d-c]+reduced[-12:])
    for p in sorted(reduced, key=degree):
        if f := p.rem(gb):
            gb = basis(gb+[f])
    assert all(excluded(intersect(gb, k, n)) for n in range(3, 9))
    print(f"k={k} double at 9 excludes all lower orders", flush=True)
    # A triple at 10 forces c=d=0 or discriminant zero.
    rows = refine(refine(eliminate(minors(k, 10, 3, 12)), 7), 7)
    assert excluded(basis([f for f in rows if degree(f) <= 3]))


def certify(k):
    small = range(3, 7)
    blocks = {n: block(R, G, k, [(1, -1, 0, 0)], (k-n,)) for n in small}
    assert [blocks[n][1] for n in small] == [1, 1, 2, 2]
    assert all(empty(nullity_at_least(blocks[n], 2)) for n in (5, 6))
    assert empty(nullity_at_least((matrix(k, 7), len(matrix(k, 7)[0])), 3))
    assert empty(short(k, 8, 3, 7, 0))
    single = {n: nullity_at_least(blocks[n], 1) for n in small}
    double = short(k, 7, 2, 7, 1)
    assert all(excluded(basis(double+single[n])) for n in small)
    for i, j in combinations(small, 2):
        pair = basis(single[i] + single[j])
        if excluded(pair):
            continue
        for n in range(j+1, 7):
            assert excluded(basis(pair + single[n])), (k, i, j, n)
        assert excluded(intersect(pair, k, 7)), (k, i, j, 7)
    # Now sum(n_3,...,n_7) <= 2. A double at 8 cannot coexist with two of these.
    if k >= 9:
        eight = short(k, 8, 2, 9, 1)
        assert all(excluded(basis(eight+single[n])) for n in small)
        assert excluded(basis(eight+double))
        assert excluded(basis(short(k, 9, 3, 9, 1)))
    if k >= 10:
        late_weights(k)
    if k == 11:
        # Half of the retained minors already suffice to exclude nullity four.
        rows = eliminate(minors(k, 11, 4, 12)[::2])
        for _ in range(3):
            rows = refine(rows, 9)
        assert excluded(basis([f for f in rows if degree(f) <= 3]))
    print(f"k={k} passed", flush=True)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions must be enabled")
    degrees = list(map(int, sys.argv[1:])) or [8, 9, 10, 11]
    for k in degrees:
        if k not in range(8, 12):
            raise ValueError("Choose degrees 8 through 11")
        certify(k)
