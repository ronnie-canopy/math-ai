"""Curves with s_* = 0 and 3n compact ovals for every m = 3n + 2, by Viro's patchworking (first paper, the proposition
after Proposition 10.6, prop:patch).

Newton triangle T with vertices (0, 0), (m, 0), (0, 3); s_* = 0 removes the lattice point X = (2n + 1, 1). The triangle
D = (0, 3), C = (m, 0), E = (m - 1, 0) has area 3/2, primitive sides and X as its only other lattice point. The rest of T is
the triangle T' = (0, 0), (m - 1, 0), (0, 3), triangulated by the lift h(i, j) = i^2 + j^2 + i j (rows of unit triangles).
Signs: Harnack's distribution sigma(i, j) = + if i and j are both even, - otherwise.

A. (exact, every n <= N) The lower hull of the lifted points (h(C) chosen with h(D) + h(C) + h(E) divisible by 3, so that
   the convex function is an integer at X) is a triangulation: every other lifted point lies strictly above the plane of
   each lower face. Its faces are DCE and unimodular triangles. Every one of the 3n interior lattice points other than X is
   an isolated vertex: in some quadrant copy all its neighbours have the opposite sign (the sign rule of Viro, 1.1.B).
   By Viro's Theorems 1.7.A and 1.3.C each such vertex gives a compact oval of b_t for small t.
B. (exact) For n = 1 the polynomial b_t, normalized (y^3 coefficient 1, y^2 term removed by y -> y - c(z)/3, z -> -z if
   needed so that T has positive leading coefficient), is nonsingular with 3 finite ovals for t = 1/8, 1/10, 1/20; and the
   normalization keeps deg S <= 2n. Also n = 2 by exact sign brackets in the default run.
   Larger n: python check_patchwork.py --exact n t. For n = 2 this
   gave 6 finite ovals, nonsingular, at t = 1/8, 1/12, 1/20 (Mac mini, 2026-12-17: 6, 10 and 17 minutes); t = 1/5 gave 4
   and t = 1/2, 1/3 gave 2 with an earlier lift, so t must be small.
Run from inside checks/.
"""

import itertools
import sys
from fractions import Fraction

import numpy as np
import sympy as sp
from check_m_curves import count_ovals, nonsingular, z
from flint import ctx, fmpz_poly
from scipy.spatial import ConvexHull

y = sp.Symbol("y")


def lattice(n: int) -> list[tuple[int, int]]:
    m = 3 * n + 2
    return [(i, j) for j in range(4) for i in range(m + 1) if 3 * i + m * j <= 3 * m and (i, j) != (2 * n + 1, 1)]


def heights(n: int) -> dict[tuple[int, int], int]:
    m = 3 * n + 2
    pts = lattice(n)
    h = {p: p[0] ** 2 + p[1] ** 2 + p[0] * p[1] for p in pts if p != (m, 0)}
    for hc in itertools.count(h[(m - 1, 0)]):
        if (h[(0, 3)] + h[(m - 1, 0)] + hc) % 3 == 0:
            h[(m, 0)] = hc
            faces = lower_faces(pts, h)
            if faces is not None and tuple(sorted([(0, 3), (m, 0), (m - 1, 0)])) in faces:
                return h
    raise AssertionError


def lower_faces(pts: list, h: dict) -> list | None:
    """Lower faces of the lifted points, if they form a triangulation in which every other point lies strictly above each
    face (exact rational check); else None."""
    hull = ConvexHull(np.array([(i, j, h[(i, j)]) for i, j in pts], float))
    faces = []
    for simplex, eq in zip(hull.simplices, hull.equations, strict=True):
        if eq[2] >= -1e-9:
            continue
        tri = [pts[k] for k in simplex]
        (x1, y1), (x2, y2), (x3, y3) = tri
        det = (x2 - x1) * (y3 - y1) - (x3 - x1) * (y2 - y1)
        h1, h2, h3 = (Fraction(h[p]) for p in tri)
        for p in pts:
            if p in tri:
                continue
            l2 = Fraction((p[0] - x1) * (y3 - y1) - (x3 - x1) * (p[1] - y1), det)
            l3 = Fraction((x2 - x1) * (p[1] - y1) - (p[0] - x1) * (y2 - y1), det)
            if h[p] <= h1 + l2 * (h2 - h1) + l3 * (h3 - h1):
                return None
        faces.append(tuple(sorted(tri)))
    return faces


def area2(a: tuple, b: tuple, c: tuple) -> int:
    return abs((b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0]))


def harnack(p: tuple[int, int]) -> int:
    return 1 if p[0] % 2 == 0 and p[1] % 2 == 0 else -1


def isolated_vertices(n: int, faces: list) -> int:
    m = 3 * n + 2
    nbrs: dict = {}
    for tri in faces:
        for a, b in itertools.permutations(tri, 2):
            nbrs.setdefault(a, set()).add(b)
    interior = [p for p in nbrs if p[0] > 0 and p[1] > 0 and 3 * p[0] + m * p[1] < 3 * m]
    assert len(interior) == 3 * n
    count = 0
    for v in interior:
        for e1, e2 in itertools.product((1, -1), repeat=2):
            sv = harnack(v) * e1 ** v[0] * e2 ** v[1]
            if all(harnack(w) * e1 ** w[0] * e2 ** w[1] == -sv for w in nbrs[v]):
                count += 1
                break
    return count


def part_a(n_max: int) -> None:
    for n in range(1, n_max + 1):
        m = 3 * n + 2
        h = heights(n)
        faces = lower_faces(lattice(n), h)
        big = tuple(sorted([(0, 3), (m, 0), (m - 1, 0)]))
        assert big in faces and area2(*big) == 3
        # Strict supporting planes alone would allow a missing lower face.
        assert len(faces) == len(set(faces))
        assert sum(area2(*tri) for tri in faces) == 3*m
        assert all(area2(*f) == 1 for f in faces if f != big)
        x_val = Fraction(h[(0, 3)] + h[(m, 0)] + h[(m - 1, 0)], 3)  # the convex function at X, the centroid of DCE
        assert x_val.denominator == 1
        assert isolated_vertices(n, faces) == 3 * n
    print(f"A. n = 1..{n_max}: regular triangulation = DCE + unimodular triangles; all 3n interior vertices isolated (exact)")


def normalized(n: int, t: sp.Rational) -> tuple[sp.Poly, sp.Poly]:
    h = heights(n)
    f = sum(harnack(p) * t ** h[p] * z ** p[0] * y ** p[1] for p in lattice(n))
    f = sp.expand(f / sp.Poly(f, y).coeff_monomial(y**3))
    c = sp.Poly(f, y).coeff_monomial(y**2)
    f = sp.expand(f.subs(y, y - c / 3))
    fp = sp.Poly(f, y)
    s, tt = sp.Poly(fp.coeff_monomial(y), z), sp.Poly(-fp.coeff_monomial(1), z)
    if tt.LC() < 0:
        s, tt = sp.Poly(s.as_expr().subs(z, -z), z), sp.Poly(tt.as_expr().subs(z, -z), z)
    assert s.degree() <= 2 * n and tt.degree() == 3 * n + 2 and fp.coeff_monomial(y**2) == 0
    return s, tt


def all_real_ovals(s: sp.Poly, t: sp.Poly) -> int:
    """Exact sign brackets, with FLINT used only to suggest the centers."""
    disc = (-4*s**3-27*t**2).clear_denoms(convert=True)[1].primitive()[1]
    assert disc.LC() < 0 and disc.degree() % 2 == 0
    coeffs = [int(a) for a in reversed(disc.all_coeffs())]
    with ctx.workprec(400):
        centers = sorted(sp.Rational(str(root.real.mid().fmpq()))
                         for root, _ in fmpz_poly(coeffs).complex_roots())
    assert len(centers) == disc.degree()
    # Disjoint sign brackets numbering deg D imply one simple real root
    # each, hence nonsingularity. Prove the sign of ST throughout each
    # bracket by interval Horner evaluation over exact rationals.
    signs = []
    previous = -sp.oo
    for center in centers:
        delta = max(1, abs(center)) * sp.Rational(1, 2**260)
        lo, hi = center-delta, center+delta
        assert previous < lo and disc.eval(lo)*disc.eval(hi) < 0
        previous = hi
        left = right = 0
        for a in (s*t).all_coeffs():
            endpoints = (left*lo, left*hi, right*lo, right*hi)
            left, right = min(endpoints)+a, max(endpoints)+a
        assert left > 0 or right < 0
        signs.append(left > 0)
    return sum(int(bool(a == b)) for a, b in zip(signs[::2], signs[1::2], strict=True))


def part_b() -> None:
    for tden in (8, 10, 20):
        s, tt = normalized(1, sp.Rational(1, tden))
        assert nonsingular(s, tt) and count_ovals(s, tt) == all_real_ovals(s, tt) == 3
    print("B. n = 1: b_t normalized is nonsingular with 3 finite ovals for t = 1/8, 1/10, 1/20 (exact)")

    for tden in (8, 12, 20):
        s, tt = normalized(2, sp.Rational(1, tden))
        assert tt.LC() > 0 and all_real_ovals(s, tt) == 6
    print("B. n = 2: 16 distinct real discriminant roots, 6 ovals for t = 1/8, 1/12, 1/20 (exact)")


def main() -> None:
    if "--exact" in sys.argv:
        n, tden = int(sys.argv[2]), int(sys.argv[3])
        s, tt = normalized(n, sp.Rational(1, tden))
        ns = nonsingular(s, tt)
        print(f"n = {n}, t = 1/{tden}: nonsingular {ns}, finite ovals {count_ovals(s, tt) if ns else '-'} (3n = {3 * n})")
        return
    part_a(int(sys.argv[1]) if len(sys.argv) > 1 else 10)
    part_b()
    print("ALL PASS")


if __name__ == "__main__":
    main()
