"""Checks for Paper 0R, Proposition 4.1 (prop:sstar): for m = 3n + 2 and s_* = 0 no curve has g + 1 ovals.

Run from inside python/. The proof uses four facts, tested here:

A. (exact) The double root of y^3 + S y - T over a zero of D = -4 S^3 - 27 T^2 is y_0 = 3T / (2S):
   F(y_0) = -T D / (8 S^3) and F_y(y_0) = -D / (4 S^2). So D = 0 exactly where (T / (-S)^(3/2))^2 = 4/27.
B. (exact) With W = 2 T' S - 3 T S': d/dz [T (-S)^(-3/2)] = -W / (2 (-S)^(5/2)) and d/dz [T S^(-3/2)] = W / (2 S^(5/2)),
   and for deg T = 3n + 2, deg S = 2n the leading coefficient of W is 4 times that of S (so deg W = 5n + 1).
C. (numerical, 40 digits) The argument principle count: for S of degree 2n with 2n real roots and negative leading
   coefficient, f = T / (-S)^(3/2) on C minus the intervals where S > 0 (branch positive near +infinity), and c > 0,
   the number of zeros of f - c is 3n + 2 + sum_j delta_j, where delta_j = -1 if f -> +infinity at both ends of the
   j-th interval (from outside), +1 if f -> -infinity at both, 0 otherwise. In the extremal case of the proof all
   delta_j = -1, which gives 2n + 2 zeros.
D. (exact) An example for m = 5, s_* = 0 with two finite ovals, and a random search: no curve with s_* = 0 and more
   than 3n finite ovals is found for m = 5 and m = 8 (floating-point counts; any count above 3n would be rechecked
   exactly).
E. (exact) The bound 3n is attained for m = 5 and m = 8 (Question 3 of the first paper). The curves were found by
   search_s_star_zero.py: 3n solitary real double points on a curve with s_* = 0, opened into ovals by T -> T -+ eps.
   m = 5: S = -3 - 3z - 12z^2, T = z^5 - 6z^4 - 5z^3 - 14z^2 - 3z + t_0 has three finite ovals for t_0 = -39/20 (and
   two for t_0 = -19/10, one for t_0 = 0; at t_0 = -2 it is singular, with a double point at (0, 1);
   the curve before rounding the coefficients had three solitary double points, over z = -1, 0, 1). m = 8: six finite
   ovals, coefficients in units of 10^-6. A floating-point contour plot of the m = 5 curve also shows three closed
   components (not part of this script).
F. (exact) n = 0 is excluded: for m = 2, y^3 - 3y = z^2 (S constant, so s_* = 0) is nonsingular with one finite oval.
"""

import sys

import mpmath as mp
import numpy as np
import sympy as sp
from check_m_curves import count_ovals, nonsingular, z

y = sp.Symbol("y")


def part_a() -> None:
    s, t = sp.symbols("S T")
    y0 = 3 * t / (2 * s)
    d = -4 * s**3 - 27 * t**2
    assert sp.simplify(y0**3 + s * y0 - t - (-t * d / (8 * s**3))) == 0
    assert sp.simplify(3 * y0**2 + s - (-d / (4 * s**2))) == 0
    print("A. double root y_0 = 3T/(2S); F(y_0) = -T D/(8 S^3), F_y(y_0) = -D/(4 S^2): exact")


def part_b() -> None:
    for n in range(1, 5):
        m = 3 * n + 2
        sc = sp.symbols(f"s0:{2 * n + 1}")
        tc = sp.symbols(f"t0:{m}")
        s_poly = sum(sc[k] * z**k for k in range(2 * n + 1))
        t_poly = z**m + sum(tc[k] * z**k for k in range(m))
        w = sp.expand(2 * sp.diff(t_poly, z) * s_poly - 3 * t_poly * sp.diff(s_poly, z))
        assert sp.Poly(w, z).degree() == 5 * n + 1 and sp.Poly(w, z).LC() == 4 * sc[2 * n]
        # derivative of T (-S)^(-3/2) and of T S^(-3/2)
        expr = sp.diff(t_poly, z) * (-s_poly) ** sp.Rational(-3, 2) + t_poly * sp.Rational(3, 2) * (
            -s_poly) ** sp.Rational(-5, 2) * sp.diff(s_poly, z)
        assert sp.simplify(expr * (-s_poly) ** sp.Rational(5, 2) + w / 2) == 0
        expr2 = sp.diff(t_poly, z) * s_poly ** sp.Rational(-3, 2) - t_poly * sp.Rational(3, 2) * s_poly ** sp.Rational(
            -5, 2) * sp.diff(s_poly, z)
        assert sp.simplify(expr2 * s_poly ** sp.Rational(5, 2) - w / 2) == 0
    print("B. W = 2T'S - 3TS' gives both derivatives; deg W = 5n + 1 with leading coefficient 4 s_{2n}, n = 1..4: exact")


def branch(zz: mp.mpc, a: sp.Rational, roots: list) -> mp.mpc:
    # (-S)^(1/2) for -S = a prod (z - r): the product of principal square roots jumps exactly where an odd
    # number of roots lies to the right, that is on the intervals where S > 0.
    v = mp.sqrt(mp.mpf(a.p) / a.q)
    for r in roots:
        v *= mp.sqrt(zz - mp.mpf(r.p) / r.q)
    return v


def part_c(trials: int = 120) -> None:
    mp.mp.dps = 40
    rng = np.random.default_rng(4)
    worst = mp.mpf(0)
    for _ in range(trials):
        n = int(rng.integers(1, 4))
        m = 3 * n + 2
        q = sp.Rational
        roots = sorted(q(round(float(v), 6)) for v in rng.normal(0, 2, 2 * n))
        a = q(round(float(rng.uniform(0.2, 3)), 6))
        t_coef = [q(1)] + [q(round(float(v), 6)) for v in rng.normal(0, 3, m)]
        c = q(round(float(rng.uniform(0.1, 5)), 6))
        neg_s = sp.Poly(a * sp.prod([z - r for r in roots]), z)
        t_poly = sp.Poly(t_coef, z)
        p = t_poly**2 - c**2 * neg_s**3  # exact
        zs = mp.polyroots([mp.mpf(v.p) / v.q for v in p.all_coeffs()], maxsteps=400, extraprec=200)

        def tv(zz: mp.mpc, t_coef: list = t_coef) -> mp.mpc:
            return mp.polyval([mp.mpf(v.p) / v.q for v in t_coef], zz)

        fv = [tv(zz) / branch(zz, a, roots) ** 3 for zz in zs]
        worst = max(worst, max(min(abs(v - c), abs(v + c)) for v in fv) / c)  # every root has f = c or f = -c
        count = sum(1 for v in fv if abs(v - c) < abs(v + c))
        delta = 0
        for i in range(n):  # the interval (roots[2i], roots[2i+1]) where S > 0
            lo = mp.mpf(roots[2 * i].p) / roots[2 * i].q - mp.mpf("1e-12")
            hi = mp.mpf(roots[2 * i + 1].p) / roots[2 * i + 1].q + mp.mpf("1e-12")
            el = mp.sign(mp.re(tv(lo) / branch(lo, a, roots) ** 3))
            er = mp.sign(mp.re(tv(hi) / branch(hi, a, roots) ** 3))
            delta += -1 if el > 0 and er > 0 else (1 if el < 0 and er < 0 else 0)
        assert count == 3 * n + 2 + delta, (n, count, delta)
    assert worst < mp.mpf("1e-25")
    print(f"C. zeros of f - c = 3n + 2 + sum delta_j in {trials} random cases, n = 1, 2, 3 (|f| = c to {float(worst):.0e})")


def float_ovals(s: np.ndarray, t: np.ndarray) -> int:
    sp_ = np.poly1d(s)
    tp_ = np.poly1d(t)
    disc = -4 * sp_**3 - 27 * tp_**2
    r = disc.roots
    real = np.sort(r[np.abs(r.imag) < 1e-7 * (1 + np.abs(r))].real)
    if len(real) % 2:
        return -1
    st = (sp_ * tp_)(real)
    return int(sum(np.sign(st[i]) == np.sign(st[i + 1]) for i in range(0, len(real), 2)))


def part_d(samples: int) -> None:
    r = sp.Rational
    t_ex = sp.Poly(sp.expand((z + r(99, 100)) * ((z - r(25, 4)) ** 2 + r(1, 900)) * ((z - r(8, 3)) ** 2 + r(1, 900))),
                   z)
    s_ex = sp.Poly(1 - z**2, z)
    assert nonsingular(s_ex, t_ex) and count_ovals(s_ex, t_ex) == 2
    print("D. m = 5, S = 1 - z^2, T =", t_ex.as_expr(), ": nonsingular, 2 finite ovals (exact)")
    rng = np.random.default_rng(1)
    for n in (1, 2):
        m = 3 * n + 2
        best = 0
        for _ in range(samples):
            k = int(rng.choice(range(1, m + 1, 2)))
            roots = list(rng.uniform(-3, 3, k))
            for _ in range((m - k) // 2):
                w = complex(rng.uniform(-4, 4), 10 ** rng.uniform(-2, 0.5))
                roots += [w, w.conjugate()]
            t = np.poly(roots).real
            s = rng.normal(0, 1, 2 * n + 1) * 10 ** rng.uniform(-1, 1.5)
            c = float_ovals(np.concatenate([[0.0], s]), t)
            if c > 3 * n:
                sx = sp.Poly(sum(sp.Rational(float(v)) * z ** (2 * n - i) for i, v in enumerate(s)), z)
                tx = sp.Poly(sum(sp.Rational(float(v)) * z ** (m - i) for i, v in enumerate(t)), z)
                c = count_ovals(sx, tx)
                assert c <= 3 * n, ("counterexample", s, t)
            best = max(best, c)
        print(f"   m = {m}: {samples} random curves with s_* = 0, at most {best} finite ovals (bound 3n = {3 * n})")


M8_S = [-86549679, 25896834, 28463808, -8905487, -8343972]  # s_0, ..., s_4 in units of 10^-6
M8_T = [309918131, -139107652, -142431323, 71333012, 51638263, -13533233, -6128101, 2027076]  # t_0, ..., t_7


def part_e() -> None:
    r = sp.Rational
    s5 = sp.Poly(-12 * z**2 - 3 * z - 3, z)
    for t0, expected in ((r(-39, 20), 3), (r(-19, 10), 2), (r(0), 1)):
        t5 = sp.Poly(z**5 - 6 * z**4 - 5 * z**3 - 14 * z**2 - 3 * z + t0, z)
        assert nonsingular(s5, t5)
        assert count_ovals(s5, t5) == expected
    t5 = z**5 - 6 * z**4 - 5 * z**3 - 14 * z**2 - 3 * z - 2
    f = y**3 + s5.as_expr() * y - t5
    assert all(g.subs({z: 0, y: 1}) == 0 for g in (f, sp.diff(f, z), sp.diff(f, y)))
    print("E. m = 5, S =", s5.as_expr(),
          ", T = z^5 - 6z^4 - 5z^3 - 14z^2 - 3z - 39/20: nonsingular, 3 finite ovals (exact)")
    s8 = sp.Poly(sum(r(v, 10**6) * z**k for k, v in enumerate(M8_S)), z)
    t8 = sp.Poly(sum(r(v, 10**6) * z**k for k, v in enumerate(M8_T)) + z**8 - r(1, 1000), z)
    assert s8.degree() == 4 and t8.degree() == 8 and t8.LC() == 1
    assert nonsingular(s8, t8)
    assert count_ovals(s8, t8) == 6
    print("   m = 8, deg S = 4, T monic of degree 8 (coefficients in the script): nonsingular, 6 finite ovals (exact)")
    print("   so 3n finite ovals occur for n = 1 and n = 2")


def part_f() -> None:
    s0, t0 = sp.Poly(-3, z), sp.Poly(z**2, z)
    assert nonsingular(s0, t0) and count_ovals(s0, t0) == 1
    print("F. n = 0 (m = 2): y^3 - 3y = z^2 has s_* = 0, is nonsingular and has 1 finite oval > 3n = 0 (exact);")
    print("   so the proposition needs n >= 1")


def main() -> None:
    samples = int(sys.argv[1]) if len(sys.argv) > 1 else 100000
    part_a()
    part_b()
    part_c()
    part_d(samples)
    part_e()
    part_f()
    print("ALL PASS")


if __name__ == "__main__":
    main()
