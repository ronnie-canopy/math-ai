"""Exact ranks and vanishing orders of return-moment Jacobians at boundary collisions.

Differentiate weighted walks on Z, retaining winding. Work modulo a prime
and a power of t. A nonzero coefficient certifies characteristic zero.
"""

from itertools import combinations
from math import gcd, prod
from random import Random

from flint import nmod_mat, nmod_poly

P = 1000003
ZERO = nmod_poly([], P)
ONE = nmod_poly([1], P)


def valuation(f):
    return next((i for i in range(len(f)) if f[i]), 100000)


def eliminate(rows, prec):
    a = [row[:] for row in rows]
    pivots = []
    while a and a[0]:
        v, i, j = min((valuation(f), i, j) for i, row in enumerate(a)
                      for j, f in enumerate(row))
        if v >= prec:
            break
        pivots.append(v)
        pivot = a.pop(i)
        unit = pivot.pop(j).right_shift(v).inverse_series_trunc(prec-v)
        for row in a:
            q = (row.pop(j).right_shift(v)*unit).truncate(prec-v)
            for k, b in enumerate(pivot):
                row[k] = (row[k]-q*b).truncate(prec)
    return pivots


def coefficients(n, r):
    h = gcd(n, r)
    rows = []
    for i in range(n):
        row = [nmod_poly([2+((i+2)**3+7*k+i*k*k) % 47], P) for k in range(r)]
        row.append(nmod_poly([2 if i % h else 3, i if i < h else 0], P))
        rows.append(row)
    return rows


def jacobian(n, r):
    h = gcd(n, r)
    size = n*(r+1)
    prec = h
    rows = coefficients(n, r)
    paths = {0: (ONE, [ZERO]*size)}
    jac = []
    for step in range(1, size+1):
        new = {}
        for site, (weight, grad) in paths.items():
            i = site % n
            for k in range(-1, r+1):
                dst = site-k
                if dst < step-size or dst > (size-step)*r:
                    continue
                a = rows[i][k] if k >= 0 else ONE
                total, deriv = new.get(dst, (ZERO, [ZERO]*size))
                for j, g in enumerate(grad):
                    if g:
                        deriv[j] = (deriv[j]+a*g).truncate(prec)
                if k >= 0:
                    deriv[i*(r+1)+k] += weight
                new[dst] = ((total+a*weight).truncate(prec), deriv)
        paths = new
        jac.append(paths[0][1])
    return jac


def test(n, r):
    h = gcd(n, r)
    size = n*(r+1)
    jac = jacobian(n, r)
    pivots = eliminate(jac, h)
    base = [[int(f[0]) for f in row] for row in jac]
    assert pivots == [0]*(size-h+2)+list(range(1, h-1))
    assert nmod_mat(base, P).rank() == size-h+2
    coeff = coefficients(n, r)

    def first(j):
        return [int(i == j*(r+1)) for i in range(size)]

    def second(j):
        # (L^2)_jj = b_j^2 + a_{j,-1} + a_{j+1,-1}.
        row = [0]*size
        row[j*(r+1)] = 2*int(coeff[j][0][0])
        row[j*(r+1)+1] = row[((j+1) % n)*(r+1)+1] = 1
        return row

    for missing in range(1, h):
        extra = [first(j) for j in range(1, h) if j != missing]
        assert nmod_mat(base+extra, P).rank() == size
    sites = range(1, h)
    for k in range(h):
        for selected in combinations(sites, k):
            covered = {i for i in range(1, h-1) if i in selected or i+1 in selected}
            observations = [f(j) for j in selected for f in (first, second)]
            rank = nmod_mat(base+observations, P).rank()
            assert rank == size-h+2+len(covered), (n, r, selected, rank)
    print(f"N={n}, r={r}: rank {size-h+2}/{size}, Jacobian order {sum(pivots)}, "
          f"{2**(h-1)} placements")


def repeated_sites():
    """Build transverse vectors directly from cyclic adjugates, including multi-site classes."""
    rng = Random(291)
    for n, r in ((10, 5), (12, 8)):
        h = gcd(n, r)
        a = [rng.randrange(1, P) for _ in range(n)]
        for i in range(1, h):
            a[i] = pow(prod(a[i+h::h]), -1, P)
        incidence = [[0]*(h-2) for _ in range(n)]
        for i in range(1, h-1):
            sites = list(range(i, n, h))
            mat = [[0]*len(sites) for _ in sites]
            for row, j in enumerate(sites):
                mat[row][row] = a[j+1]
                mat[row][sites.index((j-r) % n)] -= a[j]
            assert nmod_mat(mat, P).det() == 0
            # Use the first adjugate column, fixing a harmless edge scaling.
            for l, j in enumerate(sites):
                minor = [row[:l]+row[l+1:] for row in mat[1:]]
                theta = pow((-1)**l*int(nmod_mat(minor, P).det()), -1, P)
                incidence[j][i-1] = theta
                incidence[j+1][i-1] = -theta
            for j in sites:
                assert (incidence[(j-r) % n][i-1]*a[j+1]-incidence[j][i-1]*a[j]) % P == 0
        free = [i for i in range(n) if i % h]
        for k in range(1, len(free)+1):
            for selected in combinations(free, k):
                possible = {0}
                for site in selected:
                    possible |= {mask | (1 << (edge-1)) for mask in possible
                                 for edge in (site % h-1, site % h) if 0 < edge < h-1}
                rank = nmod_mat([incidence[j] for j in selected], P).rank()
                assert rank == max(mask.bit_count() for mask in possible)
        print(f"N={n}, r={r}: repeated residues, {2**len(free)-1} nonempty subsets")


def main():
    repeated_sites()
    for n, r in ([(k, k) for k in range(3, 10)]
                 + [(6, 3), (10, 5), (5, 10), (8, 12), (6, 9), (12, 6), (12, 4)]):
        test(n, r)
    print("ALL PASS")


if __name__ == "__main__":
    main()
