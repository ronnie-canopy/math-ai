"""Independently test marked moment rank directly on spectral data at collisions.

Linearize the implicit physical root in truncated series over a prime field.
No walk matrices or inverse divisor lifts enter this test.
"""

from math import factorial, gcd
from random import Random

from flint import nmod_mat, nmod_poly

P = 1000003
ONE = nmod_poly([1], P)
ZERO = nmod_poly([], P)


def rank(n, r, groups, epsilon=None, weight=factorial, perturb=None):
    h = gcd(n, r)
    e, m = r//h, n//h
    size = n*(r+1)
    assert sum(groups) == h-1
    rng = Random(81)
    # (w,z) exponents of all freely varying non-edge terms and all interior terms.
    free = [(i, j) for i in range(1, r+1) for j in range(n) if m*i > e*j]
    interior = [(i, j) for i, j in free if j]
    assert 2*len(interior) == size-r-h
    assert len(free)+len(interior)+h == size
    y = nmod_poly([0, 1], P)
    b = ONE
    for value, count in enumerate(groups, 2):
        b *= (y-value)**count
    u = 37
    if epsilon is not None:
        b = (y-1)**(h-1)
        u = 1
    edge = [(e*i, m*i) for i in range(h+1)]
    f = dict(zip(edge, list(-(y-u)*b)))
    a = dict(zip(edge, list(-y*b)))
    f[r+1, 0] = 1
    if epsilon is None:
        f.update({key: rng.randrange(1, P) for key in free})
        a.update({key: rng.randrange(1, P) for key in interior})
    elif perturb is not None:
        a.update(perturb)
    else:
        for j in range(1, n):
            a[r, n-j] = weight(j)*pow(epsilon, j, P) % P

    def jet(terms, v, prec):
        powers = [ONE]
        for _ in range(r+1):
            powers.append((powers[-1]*v).truncate(prec))
        out = [ZERO]*3
        for (i, j), coeff in terms.items():
            shift = size-n*i-j
            if shift >= prec:
                continue
            for k in range(min(i, 2)+1):
                out[k] += (powers[i-k]*coeff).truncate(prec-shift).left_shift(shift)
                coeff = coeff*(i-k)
        return out

    def trunc(a):
        return a.truncate(size+1)

    v = ONE
    prec = 1
    while prec < size+1:
        prec = min(prec*2, size+1)
        val, slope, _ = jet(f, v, prec)
        v = (v-val*slope.inverse_series_trunc(prec)).truncate(prec)
    val, fv, fvv = jet(f, v, prec)
    assert not val and fv[0] == 1
    av, da, _ = jet(a, v, prec)
    assert int(av[0]) == P-1
    # Scale each tangent by the same unit v*F_v. For the implicit term use dv=-dF/F_v.
    inv = fv.inverse_series_trunc(prec)
    beta = trunc(av*inv)
    alpha = trunc((da-trunc(av*v.inverse_series_trunc(prec))-trunc(beta*fvv))*inv)
    cols = []

    def column(df, dh):
        val, dv, _ = jet(df, v, prec)
        entry = trunc(jet(dh, v, prec)[0]-alpha*val-beta*dv)
        assert not entry[0]
        cols.append([int(entry[k]) for k in range(1, size+1)])

    for key in free:
        column({key: 1}, {})
    for key in interior:
        column({}, {key: 1})
    column(dict(zip(edge, list(b))), {})
    for i in range(h-1):
        column({edge[i]: u, edge[i+1]: -1}, {edge[i+1]: -1})
    if perturb is not None:
        return cols, free, interior
    if epsilon is not None:
        return int(nmod_mat(cols, P).det())
    result = nmod_mat(cols, P).rank()
    print(f"N={n} r={r} groups={groups} spectral rank {result}/{size}")
    assert result == size


def main():
    for n, r in ((3, 3), (4, 4), (5, 5), (6, 3), (5, 10), (12, 8), (9, 6), (10, 10)):
        rank(n, r, [gcd(n, r)-1])
    rank(6, 6, [2, 3])
    rank(8, 8, [2, 2, 2, 1])
    rank(6, 6, [1]*5)
    rank(12, 6, [2, 2, 1])
    print("ALL PASS")


if __name__ == "__main__":
    main()
