"""Check of the lemma in the proof of Theorem 7.2 of the first paper: the Dirichlet divisor D(x) is never special.

The proof: the normalized eigenvector (1, chi_1, chi_2) of J(z, x) at P = (z, y) has components chi_j with poles only
on D(x) in the affine curve and pole order exactly j at P_infinity; so z^a chi_j (3a + j <= k) are k + 1 functions in
L(D + k P_infinity) with different pole orders, which is all of it for large k by Riemann-Roch;
hence no nonzero function in L(D - P_infinity), and h^0(D - P_infinity) = i(D) = 0, i.e.
D(x) is nonspecial and sigma(u(D(x))) != 0. The argument is algebraic at a fixed x:
it uses only that J(z) is the matrix built from the first row (H, G - F'/2, F) at one point.

Tests, for m = 4 (g = 3) and m = 5 (g = 4), at 40 digits (mpmath),
with random rational values of the jets of q_1 and q_0 at x (no stationarity needed), 40 trials each:
A. det(y - J) = y^3 + S y - T with S, T polynomials in z of the right degrees (trace zero), and the Krylov determinant
   Delta(z) has degree g (Theorem 4.4(iii)).
B. Over each zero z_i of Delta of multiplicity k there are exactly k roots y of F(z_i, y) at which the first row of
   adj(y - J) vanishes (the points of D(x) over z_i). Delta is factored square-free over Q first, so that the roots are
   simple and keep full precision. One trial (m = 4) has a double zero at z = -11/12 carrying two points on different
   sheets. Until 2026-12-18 the symbols got their random values in set order, which changes with PYTHONHASHSEED, so the
   trials changed from run to run; they are now sorted by name and the run is reproducible.
C. The pole orders: along the branch y ~ zeta^m at large |z|, chi_1 / zeta -> 1 and chi_2 / zeta^2 -> 1.
D. Nonspecial: the g x g matrix (phi(P_i)) over the monomials phi = z^a y^b of weight <= 2g - 2 (b <= 1) is invertible;
   the smallest normalized determinant over all trials is printed (it is a generic quantity, so this is a sanity test,
   not a proof).

Run from python/: python check_nonspecial.py   (about 20 s)
"""

import random

import mpmath as mp
import sympy as sp
from check1 import U, first_row
from check2 import fg, krylov_det
from jetlib import jet_matrix, y, z

mp.mp.dps = 40
random.seed(11)
TRIALS = 40
MULTI: list = []  # zeros of Delta of multiplicity two met in the trials


def rand_q() -> sp.Rational:
    return sp.Rational(random.randint(-9, 9), random.randint(1, 4))


def setup(m: int):
    F, G = fg(m)
    J = jet_matrix(first_row(F, G), U)
    return J


def jets_in(expr: sp.Expr) -> set[sp.Symbol]:
    return {s for s in expr.free_symbols if "_" in s.name}


def trial(J: sp.Matrix, m: int, g: int) -> float:
    syms = sorted(set().union(*(jets_in(e) for e in J)), key=lambda s: s.name)  # set order varies with PYTHONHASHSEED
    sub = {s: rand_q() for s in syms}
    Jn = J.subs(sub).applyfunc(sp.expand)
    Fc = sp.expand((y * sp.eye(3) - Jn).det(method="berkowitz"))
    P = sp.Poly(Fc, y)
    assert P.coeff_monomial(y**2) == 0 and P.coeff_monomial(y**3) == 1
    S = sp.Poly(P.coeff_monomial(y), z)
    T = sp.Poly(-P.coeff_monomial(1), z)
    assert S.degree() <= 2 * m // 3 and T.degree() == m
    delta = sp.Poly(krylov_det(Jn), z)
    assert delta.degree() == g, delta.degree()
    adj = (y * sp.eye(3) - Jn).adjugate().applyfunc(sp.expand)
    row1 = [sp.lambdify((z, y), adj[0, k], "mpmath") for k in range(3)]
    col3 = [sp.lambdify((z, y), adj[k, 2], "mpmath") for k in range(3)]
    Ff = sp.lambdify((z, y), Fc, "mpmath")
    pts = []
    # Factor Delta square-free over Q, so that every root is computed from a polynomial with simple roots (full
    # precision). A zero of multiplicity k can carry k distinct points of D(x) over the same z (two sheets): m = 4 with
    # these seeds has one.
    for factor, k in delta.sqf_list()[1]:
        for zi in mp.polyroots([mp.mpf(c.p) / c.q for c in factor.all_coeffs()], maxsteps=200, extraprec=200):
            ys = mp.polyroots([1, 0, S_eval(S, zi), -S_eval(T, zi)], maxsteps=200, extraprec=200)
            sizes = [max(abs(f(zi, yy)) for f in row1) for yy in ys]
            order = sorted(range(3), key=lambda i: sizes[i])
            scale = max(1, abs(zi)) ** (m - 1) * 10
            assert k <= 2, k  # not met; k = 3 would need the three sheets
            for j in range(k):  # B: k roots kill the first row
                assert sizes[order[j]] < mp.mpf(10) ** -25 * scale, sizes
                assert abs(Ff(zi, ys[order[j]])) < mp.mpf(10) ** -25 * scale**3
                pts.append((zi, ys[order[j]]))
            assert sizes[order[k]] > mp.mpf(10) ** -10 * scale, sizes  # and no other
            if k == 2:
                assert abs(ys[order[0]] - ys[order[1]]) > 1e-10, "a double point of D(x): test D would need derivatives"
                MULTI.append((m, zi))
    assert len(pts) == g
    # C: pole orders of chi_j = a_{j3}/a_{13} at P_infinity (zeta = z^(1/3), y = zeta^m (1 + o(1)))
    zeta = mp.mpf(10) ** 4 * mp.exp(0.3j)
    zz = zeta**3
    yy = min(mp.polyroots([1, 0, S_eval(S, zz), -S_eval(T, zz)], maxsteps=500, extraprec=400),
             key=lambda r: abs(r / zeta**m - 1))
    a13 = col3[0](zz, yy)
    assert abs(yy / zeta**m - 1) < 1e-2
    assert abs(col3[1](zz, yy) / a13 / zeta - 1) < 1e-2 and abs(col3[2](zz, yy) / a13 / zeta**2 - 1) < 1e-2
    # D: nonspecial
    mons = [(a, b) for b in (0, 1) for a in range(2 * g) if 3 * a + m * b <= 2 * g - 2]
    assert len(mons) == g, mons
    rows = [[zi**a * yi**b for (a, b) in mons] for (zi, yi) in pts]
    M = mp.matrix(rows)
    norm = mp.fprod(mp.norm(mp.matrix(r)) for r in rows)
    return float(abs(mp.det(M)) / norm)


def S_eval(poly: sp.Poly, zv):
    return mp.polyval([mp.mpf(c.p) / c.q for c in poly.all_coeffs()], zv)


def main() -> None:
    for m in (4, 5):
        g = m - 1
        J = setup(m)
        worst = min(trial(J, m, g) for _ in range(TRIALS))
        print(f"m = {m}, g = {g}: {TRIALS} random jets; smallest normalized det(phi(P_i)) = {worst:.3e}")
        for mm, zi in MULTI:
            if mm == m:
                print(f"   a double zero of Delta at z = {mp.nstr(zi, 8)} carries two distinct points of D(x) (two sheets)")
        assert worst > 1e-8
    print("ALL PASS")


if __name__ == "__main__":
    main()
