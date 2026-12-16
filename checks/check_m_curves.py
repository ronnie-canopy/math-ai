"""Question 5 of the draft: real curves y^3 + S(z) y = T(z) with the maximal number g + 1 of ovals, for every m.

Construction (Harnack's method of small perturbation of solitary points).
  1. The rational curve z = p(s) = s^3 + a s, y = q(s) = s^m + b_{m-1} s^{m-1} + ... + b_1 s has the weights of the
     family and has delta = g double points. A pair of complex conjugate parameters s = u +- iv with p(s), q(s) real
     gives a solitary real point (an isolated real node). Im p = 0 means v^2 = 3u^2 + a, and then Im q / v = 0 is a
     polynomial equation R(u) = 0 of degree m - 1 = g in u, affine in the b_k, with leading coefficient
     2^m sin(pi m / 3) / sqrt(3) != 0. We need g real roots with 3u^2 + a > 0; then all g double points are
     solitary. R is not arbitrary: with P(u) = Re p = -8u^3 - 2au it has the form A(P(u)) + u B(P(u)), which imposes
     about g/3 linear conditions. For m = 4, 5 the roots u = 1, ..., g or roots centred at 0 can be prescribed exactly.
     Otherwise a and the b_k come from a numerical search (hill climbing), rounded to rationals.
  2. Implicitize (resultant), remove the y^2 term by a shift of y and the z^{m-1} term of T by a shift of z. Then
     F_0 = y^3 + S(z) y - T(z), with rational coefficients.
  3. Near a solitary point F_0 has a strict local extremum (definite Hessian, checked to 60 digits). Add eps G(z)
     to T, with deg G <= m - 2 and the sign of G at each solitary point chosen so that the point opens into a small oval.
  4. Exact checks on the final curve (these alone are the certificate; steps 1 to 3 only find it): it is
     nonsingular (resultants), and its real points form exactly g + 1 components. The count: over each interval where the discriminant D = -4 S^3 - 27 T^2 is positive there are three
     real sheets, and an oval lies over such an interval exactly when the same pair of sheets (lower or upper) merges
     at both ends. At a simple real root of D the double root of the cubic is 3T/(2S) and the simple one -3T/S, so the
     lower pair merges if and only if T S < 0 there. Real roots of D are isolated with certified bounds (python-flint, Arb).
     Earlier versions used sympy (Sturm sequences); the flint version is much faster and gives the same results.

For m = 3n + 2 the coefficient s_* of z^{2n+1} in S has weight one, so it is a multiple of b_{m-1}, the only
parameter of weight one. For m = 5, s_* = -3 b_4 = 6 (u_1 + ... + u_4), and s_* = 0 would force a < 0 and
3u_i^2 + a < 0 for some i: this construction cannot give s_* = 0 when m = 5. Theorem 10.1 does not need s_* = 0.
"""

import sys
from fractions import Fraction

import flint
import mpmath as mp
import numpy as np
import sympy as sp

mp.mp.dps = 60

s, u, v2, z, y = sp.symbols("s u v2 z y")


def solitary_polynomial(m: int, a: sp.Expr, bs: list[sp.Expr]) -> sp.Poly:
    """Im q(u + iv) / v with v^2 = 3u^2 + a, for q = s^m + sum b_k s^k: its real roots u with 3u^2 + a > 0 give the
    solitary points of the rational curve z = s^3 + a s, y = q(s)."""
    q = s**m + sum(b * s**k for k, b in enumerate(bs, start=1))
    vv = sp.Symbol("vv", positive=True)
    expanded = sp.expand(q.subs(s, u + sp.I * vv))
    im_part = sp.expand((expanded - expanded.subs(sp.I, -sp.I)) / (2 * sp.I))  # u, a, b_k are real
    reduced = sp.expand(sp.expand(sp.cancel(im_part / vv)).subs(vv, sp.sqrt(v2)))
    return sp.Poly(sp.expand(reduced.subs(v2, 3 * u**2 + a)), u)


def parameters_with_rational_roots(m: int) -> tuple[sp.Rational, list[sp.Rational]] | None:
    """a and b_k such that the solitary points have u = 1, ..., g, or u centred at 0; None if neither works."""
    g = m - 1
    a = sp.Symbol("a")
    bs = list(sp.symbols(f"b1:{m}"))
    target_poly = solitary_polynomial(m, a, bs)
    assert target_poly.degree() == g
    lead = target_poly.LC()
    for roots in ([sp.Integer(k) for k in range(1, g + 1)], [sp.Rational(2 * k - g - 1, 2) for k in range(1, g + 1)]):
        want = sp.Poly(lead * sp.prod([u - r for r in roots]), u)
        eqs = [sp.expand(target_poly.coeff_monomial(u**k) - want.coeff_monomial(u**k)) for k in range(g)]
        a_eqs = [e for e in eqs if not e.free_symbols & set(bs) and e != 0]
        if any(not e.free_symbols for e in a_eqs):
            continue  # a nonzero constant: these roots are impossible
        a_choices = [d[a] for d in sp.solve(a_eqs, a, dict=True)] if a_eqs else [sp.Integer(10 * g * g)]
        a_choices = [c for c in a_choices if c.is_real and c.is_rational]
        if not a_choices:
            continue
        a_now = max(a_choices)
        lin = [sp.expand(e.subs(a, a_now)) for e in eqs if e.free_symbols & set(bs)]
        sol_set = sp.linsolve(lin, bs)
        if sol_set == sp.EmptySet:
            continue
        (row,) = list(sol_set)
        pick = dict.fromkeys(bs, 0)
        b_vals = [sp.Rational(sp.sympify(val).subs(pick)) for val in row]
        if all(3 * r**2 + a_now > 0 for r in roots):
            return sp.Rational(a_now), b_vals
    return None


def search_parameters(m: int, seed: int) -> tuple[sp.Rational, list[sp.Rational]] | None:
    """Numerical search (hill climbing) for a, b_k such that the solitary polynomial has g real roots with
    3u^2 + a > 0, keeping a margin (root separation, distance from 3u^2 + a = 0). Uses the recursion
    s^k = X_k + i v Y_k: X_{k+1} = u X_k - (3u^2 + a) Y_k, Y_{k+1} = X_k + u Y_k, and R = Y_m + sum b_k Y_k.
    The result is rounded to rationals; it is only a starting point, the final curve is certified exactly."""
    g = m - 1
    rng = np.random.default_rng(seed)
    pp = np.polynomial.polynomial

    def score(x: np.ndarray) -> float:
        a, b = x[0], x[1:]
        big_x, big_y = np.array([1.0]), np.array([0.0])
        r_poly = np.zeros(1)
        for k in range(1, m + 1):
            big_x, big_y = pp.polysub(pp.polymul([0, 1], big_x), pp.polymul([a, 0, 3], big_y)), pp.polyadd(
                big_x, pp.polymul([0, 1], big_y))
            r_poly = pp.polyadd(r_poly, (b[k - 1] if k < m else 1.0) * big_y)
        r = pp.polyroots(r_poly)
        scale = 1 + np.abs(r).max()
        real = np.sort(r[np.abs(r.imag) < 1e-7 * scale].real)
        good = real[3 * real**2 + a > 0]
        if len(good) < g:
            return len(good) - float(np.sum(np.abs(r.imag))) / scale / g
        sep = float(np.min(np.diff(good))) / scale if g > 1 else 1.0
        return g + min(sep, float(np.min(3 * good**2 + a)) / scale**2)

    for _ in range(3000):
        x = np.concatenate([[rng.uniform(-2, 2)], rng.normal(size=m - 1) * rng.uniform(0.1, 3) ** np.arange(m - 1, 0, -1)])
        sc, step = score(x), 0.3
        for _ in range(4000):
            trial = x + step * rng.normal(size=x.size) * (np.abs(x) + 1e-3)
            t = score(trial)
            if t >= sc:
                x, sc = trial, t
            else:
                step = max(step * 0.998, 1e-4)
        if sc > g + 1e-3:
            return sp.Rational(Fraction(x[0]).limit_denominator(10**8)), [
                sp.Rational(Fraction(v).limit_denominator(10**8)) for v in x[1:]]
    return None


def rational_curve(m: int) -> tuple[sp.Expr, list[tuple[mp.mpf, mp.mpf]], sp.Expr, sp.Expr]:
    g = m - 1
    found = parameters_with_rational_roots(m)
    seed = 0
    while True:
        if found is None:
            found = search_parameters(m, seed)
            seed += 1
            if found is None:
                continue
        a_val, b_vals = found
        rpoly = solitary_polynomial(m, a_val, b_vals)
        roots = [r for r in mp.polyroots([mp.mpf(c.p) / c.q for c in map(sp.Rational, rpoly.all_coeffs())],
                                         maxsteps=500, extraprec=500)
                 if abs(mp.im(r)) < mp.mpf(10) ** -40]
        roots = [mp.re(r) for r in roots if 3 * mp.re(r) ** 2 + a_val > 0]
        if len(roots) == g:
            break
        found = None  # rounding lost a solitary point: search again
    p_val = s**3 + a_val * s
    q_val = s**m + sum(b * s**k for k, b in enumerate(b_vals, start=1))
    # implicit equation and normalization
    f = sp.Poly(sp.resultant(p_val - z, q_val - y, s), y, z)
    f_expr = sp.expand(f.as_expr() / sp.Poly(f.as_expr(), y).LC())
    y_shift = sp.Poly(f_expr, y).coeff_monomial(y**2) / 3  # a polynomial in z of weight m: alpha z + beta
    f_expr = sp.expand(f_expr.subs(y, y - y_shift))
    t_poly = sp.Poly(-sp.Poly(f_expr, y).coeff_monomial(1), z)
    z_shift = t_poly.coeff_monomial(z ** (m - 1)) / m
    f_expr = sp.expand(f_expr.subs(z, z - z_shift))
    # the solitary points, in the new coordinates
    p_num, q_num = sp.lambdify(s, p_val, "mpmath"), sp.lambdify(s, q_val, "mpmath")
    y_shift_num = sp.lambdify(z, y_shift, "mpmath")
    points = []
    for r in roots:
        sc = mp.mpc(r, mp.sqrt(3 * r**2 + a_val))
        pr, qr = p_num(sc), q_num(sc)
        assert abs(mp.im(pr)) + abs(mp.im(qr)) < mp.mpf(10) ** -30 * (1 + abs(pr) + abs(qr))
        points.append((mp.re(pr) + z_shift, mp.re(qr) + y_shift_num(mp.re(pr))))
    return f_expr, points, p_val, q_val


def coefficients(f_expr: sp.Expr) -> tuple[sp.Poly, sp.Poly]:
    fy = sp.Poly(f_expr, y)
    assert fy.coeff_monomial(y**2) == 0 and fy.LC() == 1
    return sp.Poly(fy.coeff_monomial(y), z), sp.Poly(-fy.coeff_monomial(1), z)


def _flint_st(f_expr: sp.Expr) -> tuple[flint.fmpq_poly, flint.fmpq_poly]:
    s_poly, t_poly = coefficients(f_expr)

    def conv(p: sp.Poly) -> flint.fmpq_poly:
        cs = [sp.Rational(c) for c in reversed(p.all_coeffs())]
        return flint.fmpq_poly([flint.fmpq(int(c.p), int(c.q)) for c in cs])

    return conv(s_poly), conv(t_poly)


def nonsingular(f_expr: sp.Expr) -> bool:
    """F = y^3 + S y - T: Res_y(F, F_y) = -(4 S^3 + 27 T^2) and Res_y(F_y, F_z) = 3 T'^2 + S S'^2 (up to constants).
    As before, the curve is accepted if the two have no common zero (exact gcd, in python-flint)."""
    s, t = _flint_st(f_expr)
    disc = -4 * s**3 - 27 * t**2
    r2 = 3 * t.derivative() ** 2 + s * s.derivative() ** 2
    return disc.gcd(r2).degree() == 0


def count_ovals(f_expr: sp.Expr) -> int:
    """Number of compact real components (ovals) of F = 0 in the affine plane, exactly.

    Certified with Arb (python-flint): the real roots of the discriminant D = -4 S^3 - 27 T^2 (squarefree) are
    enclosed in disjoint balls, and the sign of T S at each root is read off a ball that excludes 0; the working
    precision is raised until all signs are determined. An interval where D > 0 carries an oval if and only if
    T S has the same sign at both ends."""
    s, t = _flint_st(f_expr)
    disc = -4 * s**3 - 27 * t**2
    assert disc.gcd(disc.derivative()).degree() == 0, "discriminant has a multiple root"
    dz = disc.numer()
    ts = (t * s).numer()
    assert dz.degree() % 2 == 0 and dz.coeffs()[-1] < 0  # D < 0 near -infinity: positive intervals (r0, r1), ...
    prec = 256
    while True:
        old = flint.ctx.prec
        flint.ctx.prec = prec
        try:
            # complex_roots isolates all roots; real roots come back with an exactly zero imaginary part
            roots = sorted((r.real for r, _ in dz.complex_roots() if r.imag.is_zero()), key=lambda b: b.mid())
            vals = [ts(r) for r in roots]
        finally:
            flint.ctx.prec = old
        if all(v > 0 or v < 0 for v in vals):
            break
        prec *= 4
        assert prec < 10**6, "signs of T S not determined"
    signs = [1 if v > 0 else -1 for v in vals]
    assert len(signs) % 2 == 0
    return sum(signs[i] == signs[i + 1] for i in range(0, len(signs), 2))


def build(m: int) -> None:
    g = m - 1
    f0, points, p_val, q_val = rational_curve(m)
    s0, _ = coefficients(f0)
    print(f"\nm = {m}, genus {g}: z = {p_val}, y = {q_val}")
    star = s0.coeff_monomial(z ** ((2 * m - 1) // 3)) if m % 3 == 2 else None
    if star is not None:
        print(f"  s_* (coefficient of z^{(2 * m - 1) // 3} in S) = {star}")
    hess = sp.lambdify((z, y), sp.hessian(f0, (z, y)), "mpmath")
    grad = sp.lambdify((z, y), [f0, sp.diff(f0, z), sp.diff(f0, y)], "mpmath")
    hess_sign = []
    for zp, yp in points:
        scale = 1 + abs(zp) ** m
        assert all(abs(e) < mp.mpf(10) ** -25 * scale**3 for e in grad(zp, yp)), "not a singular point"
        h = hess(zp, yp)
        assert h[0, 0] * h[1, 1] - h[0, 1] ** 2 > 0, "the node is not solitary"
        hess_sign.append(1 if h[0, 0] > 0 else -1)
    # G(z) of degree <= g - 1 = m - 2 with G = hess_sign_i near z_i; T -> T + eps G, so F -> F - eps G
    zs = [sp.Rational(str(mp.nstr(zp, 30))) for zp, _ in points]
    g_poly = sp.interpolate(list(zip(zs, hess_sign, strict=True)), z)
    for k in range(4, 40, 2):
        eps = sp.Rational(1, 10**k)
        f = sp.expand(f0 - eps * g_poly)
        if not nonsingular(f):
            continue
        n = count_ovals(f)
        print(f"  eps = 1e-{k}: nonsingular, {n} ovals and the branch through P_infinity")
        if n == g:
            s_poly, t_poly = coefficients(f)
            print(f"  S = {s_poly.as_expr()}")
            print(f"  T = {t_poly.as_expr()}")
            return
    raise AssertionError(f"no maximal curve found for m = {m}")


if __name__ == "__main__":
    ms = [int(a) for a in sys.argv[1:]] or [4, 5, 7, 8]
    for m in ms:
        build(m)

# Run time: seconds for m = 4, 5; minutes for larger m, mostly the search. Usage: python check_m_curves.py [m ...]
