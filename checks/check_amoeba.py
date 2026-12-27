"""Paper 0R (bsq_0r_real_curves), Theorem 4.3 and Corollary 4.4. Real boundaries of amoeba holes.

Exact checks of the phase and Hessian bounds and of the two-monomial comparisons
at every interior vertex of the patchwork, n=1,...,10, t=2^(-128). Qhull only
proposes triangles. Supporting planes and total area are checked exactly.
Also test Nisse's Theorem 26.1 circuit at c=-4,-3,+4 and a sign change in
the patchwork. A singular quintic tests persistence under two perturbations.
Real sign changes alone cannot exclude complex zeros.
"""
from fractions import Fraction
from itertools import product

import sympy as sp
from check_patchwork import area2, harnack, heights, lattice, lower_faces

Point = tuple[int, int]
K = 128


def diff(a, b):
    return a[0]-b[0], a[1]-b[1]


def det(a, b):
    return a[0]*b[1]-a[1]*b[0]


def signs(v, neighbors, coeff):
    def sign(p, x, y):
        return coeff[p]*x**(p[0] % 2)*y**(p[1] % 2)

    return [(x, y) for x, y in product((1, -1), repeat=2)
            if all(sign(w, x, y) == -sign(v, x, y) for w in neighbors)]


def circuit():
    # At the origin of log space, the three magnitudes sum to 3.
    # On y=1, x+1/x=-1-c has two positive roots at c=-4 and a double root at -3.
    v = (0, 0)
    nbr = [(1, 0), (0, 1), (-1, -1)]
    for c in (-4, -3, 4):
        coeff = dict.fromkeys(nbr, 1)
        coeff[v] = 1 if c > 0 else -1
        assert signs(v, nbr, coeff) == ([(1, 1)] if c < 0 else [])
        assert 3 < abs(c) or c == -3
        assert (c+1)**2-4 == {-4: 5, -3: 0, 4: 21}[c]
    print("Nisse circuit: negative centre isolated, threshold 3, positive centre not isolated")


def index_two():
    # Without unimodularity the phase comparison can fail even for
    # primitive edges. At y=-1 and |z|=r>1 all five negative terms align.
    v = (0, 0)
    nbr = [(1, 0), (1, 2), (-1, 0), (-1, -2)]
    assert all(det(nbr[i-1], nbr[i]) == 2 for i in range(4))
    coeff = dict.fromkeys(nbr, -1)
    coeff[v] = coeff[(2, 1)] = 1
    for a, b in product((-1, 1), repeat=2):
        # Face slopes have s1=a, s1+2*s2=b. The extra point lies strictly above.
        assert 2*a + Fraction(b-a, 2) < 3
    assert signs(v, nbr, coeff) == [(1, 1), (1, -1)]
    for k in (5, 8, 32, 128):
        t = Fraction(1, k)
        r = sp.Symbol("r")
        p = sp.Poly(r - 2*t*(r**2+1) - t**3*r**3, r)
        assert p.eval(1) > 0 and p.eval(k) < 0 and p.count_roots(1, k) == 1
        assert sp.gcd(p, p+2*t**3*r**3).degree() == 0


def singular_quintic():
    # y^3-3y=T(z) is singular at (0,-1). Separately, the two negative
    # branches over [2,3] form an oval. Perturb the constant both ways.
    z = sp.Symbol("z")
    t = sp.Poly(2 + z**2*(z-1)*(z-2)*(z-3)/4, z)
    assert t.eval(0) == 2 and t.diff().eval(0) == 0
    lo, mid, hi = sp.Rational(7, 4), sp.Rational(5, 2), sp.Rational(13, 4)
    for k in (0, -1, 1):
        u = t + sp.Rational(k, 64)
        assert (u**2 - 4).is_sqf == (k != 0)
        assert u.eval(lo) > 2 and u.eval(hi) > 2 and 0 < u.eval(mid) < 2
        assert (u-2).count_roots(lo, hi) == 2 and u.count_roots(lo, hi) == 0
    print("Singular quintic: oval persists for both constant perturbations")


def coordinates(w: Point, a: Point, b: Point) -> tuple[int, int]:
    d = det(a, b)
    assert abs(d) == 1
    return det(w, b)*d, det(a, w)*d


def test_star(v, faces, h):
    pairs = [tuple(p for p in tri if p != v) for tri in faces if v in tri]
    nbr = {a for pair in pairs for a in pair}
    assert len(pairs) == len(nbr) and all(area2(v, *pair) == 1 for pair in pairs)
    coeff = {w: harnack(w) for w in h}
    assert signs(v, nbr, coeff) == [((-1)**v[1], (-1)**v[0])]
    rejects = 0
    for w in nbr:
        coeff[w] *= -1
        rejects += not signs(v, nbr, coeff)
        coeff[w] *= -1

    def gap(w, pair):
        a, b = pair
        i, j = coordinates(diff(w, v), diff(a, v), diff(b, v))
        return h[w]-h[v]-i*(h[a]-h[v])-j*(h[b]-h[v])

    # The mean slope of the incident faces makes v strictly dominant.
    # For each incident edge, the mean of its two slopes exposes that edge.
    gaps = {w: [gap(w, pair) for pair in pairs] for w in h if w != v}
    assert all(min(gs) >= 0 and sum(gs) > 0 for gs in gaps.values())
    assert sum(Fraction(1, 2**min(64, K*sum(gs)//len(gs))) for gs in gaps.values()) < Fraction(1, 4)
    for u in nbr:
        i, j = [k for k, pair in enumerate(pairs) if u in pair]
        assert gaps[u][i] == gaps[u][j] == 0
        # Shift along one coordinate by at most log 2, so u/v ranges from
        # 1/2 to 2. Bound the remaining terms uniformly on this interval.
        axis = int(u[0] == v[0])
        margin = [K*(gs[i]+gs[j])//2-abs(w[axis]-v[axis]) for w, gs in gaps.items() if w != u]
        assert min(margin) > 0 and sum(Fraction(1, 2**min(64, d)) for d in margin) < Fraction(1, 4)

    error = Fraction(0)
    for w in gaps.keys()-nbr:
        for a, b in pairs:
            i, j = coordinates(diff(w, v), diff(a, v), diff(b, v))
            if min(i, j) >= 0:
                delta = gap(w, (a, b))
                assert delta > 0 and (i+j) >= 2
                # For A+B<=2, bound r_w and both quadratic errors by
                # the corresponding neighbour sums times this one constant.
                error += Fraction((i+j)**2, 2**min(160, K*delta-(i+j-1)))
                break
        else:
            raise AssertionError("fan failed to cover a direction")
    assert error < Fraction(1, 4)
    return len(nbr), rejects, error


def main():
    circuit()
    index_two()
    singular_quintic()
    stars = walls = rejects = 0
    worst = Fraction(0)
    for n in range(1, 11):
        h = heights(n)
        faces = lower_faces(lattice(n), h)
        m = 3*n+2
        assert len(set(faces)) == len(faces) and sum(area2(*f) for f in faces) == 3*m
        interior = [v for v in h if min(v) > 0 and 3*v[0]+m*v[1] < 3*m]
        assert len(interior) == 3*n
        for v in interior:
            edges, rejected, bound = test_star(v, faces, h)
            stars += 1
            walls += edges
            rejects += rejected
            worst = max(worst, bound)
    assert rejects > 0
    print(f"{stars} stars, {walls} incident edges counted at their interior ends, {rejects} sign flips rejected")
    print(f"largest error bound {float(worst):.4g} (rounded for display)")
    print("ALL PASS")


if __name__ == "__main__":
    main()
