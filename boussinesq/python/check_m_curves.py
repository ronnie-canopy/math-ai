"""Question 3 of the draft: real curves y^3 + S(z) y = T(z) with the maximal number g + 1 of ovals.

Construction (Harnack's method of small perturbation of solitary points), with no numerical search.
  1. The rational curve z = s^3, y = s beta(z) + s^2 gamma(z) is
         F_0 = y^3 - 3 z beta gamma y - (z beta^3 + z^2 gamma^3) = 0,
     so S_0 = -3 z beta gamma and T_0 = z beta^3 + z^2 gamma^3. It belongs to the family of weight (3, m) if
         m = 3n + 1: beta monic of degree n, deg gamma <= n - 1;
         m = 3n + 2: gamma monic of degree n, deg beta <= n.
     Its discriminant is -4 S_0^3 - 27 T_0^2 = -27 z^2 (beta^3 - z gamma^3)^2. Two parameters s_1 != s_2 give the
     same point exactly when s_2 = w s_1 with w a cube root of unity and beta(z) = t gamma(z), t^3 = z, that is when
         f(t) = beta(t^3) - t gamma(t^3) = 0.
     A real root t != 0 of f gives the pair s = w t, w^2 t of complex conjugate parameters, so the real point
     (t^3, -t^2 gamma(t^3)) is a solitary double point. The polynomial f has degree g = m - 1 and no monomials
     t^(3j+2). If all its roots are real, distinct and nonzero, all g double points are solitary.
  2. f is determined by 2n (m = 3n + 1) or 2n + 1 (m = 3n + 2) of its roots, by linear equations. Lemma: if the
     prescribed roots t_k are positive and distinct, the remaining n roots are real, negative and simple.
     Proof for m = 3n + 1, with z_k = t_k^3 and omega(z) = prod (z - z_k), which is positive on z < 0: the measure
     dnu = (sqrt(3)/(2 pi)) x^(-1/3) dx / omega(-x) on x > 0 has finite moments up to order 2n - 1. Let xi_i and
     Lambda_i > 0 be the nodes and weights of its n-point Gauss quadrature. Applying the quadrature to the
     polynomial (omega(zeta) - omega(-x))/(zeta + x) of degree 2n - 1 in x shows that
         R(zeta) = sum_i Lambda_i omega(-xi_i) / (zeta + xi_i)
     equals zeta^(-1/3) at the z_k. So beta = prod (z + xi_i) and gamma = beta R: gamma / beta has n poles on the
     negative axis, with positive residues. On z < 0 the equation f = 0 is gamma/beta = z^(-1/3) (real cube root),
     and the left side runs from +infinity to -infinity between two poles, and from 0- to -infinity to the left of
     all poles, where z^(-1/3) is larger. That gives n negative roots. For m = 3n + 2 the same argument with
     x^(-2/3) / |omega(-x)| and the Gauss-Radau quadrature with a node at 0 gives beta / (z gamma) with positive
     residues at 0 and at n negative poles. The lemma and the residues are tested below for two sets of roots.
     In the constructions the prescribed roots are 1, 2, 3, ....
  3. At the solitary point F_0 has a strict local extremum, a minimum if y = -t^2 gamma(t^3) > 0 and a maximum if
     y < 0. So F_0 + eps gamma(z), that is T = T_0 - eps gamma, turns every solitary point into a small oval for
     small eps > 0: no interpolation is needed for the perturbation. Then z is shifted to remove z^(m-1) from T.
  4. Exact checks on the final curve (these alone are the certificate; steps 1 to 3 only find it): it is
     nonsingular (resultants), and its real points form exactly g + 1 components. The count: over each interval
     where the discriminant D = -4 S^3 - 27 T^2 is positive there are three real sheets, and an oval lies over
     such an interval exactly when the same pair of sheets (lower or upper) merges at both ends. At a simple real
     root of D the double root of the cubic is 3T/(2S) and the simple one -3T/S, so the lower pair merges if and
     only if T S < 0 there. Real roots of D are isolated exactly (sympy, Sturm sequences).
  5. How small eps must be (Paper 0R, after Proposition 3.2): the curve is nonsingular where
         Delta(eps) = Res_z(-4 S^3 - 27 T^2, 3 T'^2 + S S'^2) != 0,
     and the number of ovals cannot change on an interval of nonsingular curves. So the conclusion holds for
     0 < eps < eps_0, the smallest positive root of Delta. eps_0 is computed exactly (python-flint), and for m = 4, 5
     the count is certified just below and just above eps_0: g ovals below, fewer above, so eps_0 is sharp there.

For m = 3n + 2 the coefficient s_* of z^(2n+1) in S is -3 times the coefficient of z^n in beta. If it is zero,
f has no monomials t^(3n) and t^(3n-1), and a polynomial with two consecutive zero coefficients and nonzero roots
does not have only real roots. So this construction cannot give s_* = 0. Theorem 3.1 of Paper 0R does not need s_* = 0.

Usage: python check_m_curves.py [m ...]    (default 4 5 7 8 10 11)
Run time on a laptop: about 5 s in all, with the bounds eps_0 and the sharpness test (m = 11 takes most of it).
"""

import itertools
import math
import sys
import time
from collections.abc import Sequence

import flint
import mpmath as mp
import sympy as sp
from mpmath.libmp import NoConvergence

t, z, y = sp.symbols("t z y")


def prescribed_count(m: int) -> int:
    """How many roots of f determine it: 2n for m = 3n + 1, 2n + 1 for m = 3n + 2."""
    n, r = divmod(m, 3)
    assert r in (1, 2), "m must not be divisible by 3"
    return 2 * n + r - 1


def node_polynomial(m: int, roots: Sequence[sp.Rational]) -> tuple[sp.Poly, sp.Poly, sp.Poly]:
    """beta, gamma (in z) and f(t) = +-(beta(t^3) - t gamma(t^3)), monic, vanishing at the given roots."""
    n, r = divmod(m, 3)
    assert len(roots) == prescribed_count(m=m)
    n_beta = n if r == 1 else n + 1  # number of unknown coefficients of beta
    b_syms = list(sp.symbols(f"b0:{n_beta}"))
    c_syms = list(sp.symbols(f"c0:{n}"))
    beta = sum(b * z**j for j, b in enumerate(b_syms)) + (z**n if r == 1 else 0)
    gamma = sum(c * z**j for j, c in enumerate(c_syms)) + (z**n if r == 2 else 0)
    f = beta.subs(z, t**3) - t * gamma.subs(z, t**3)
    (sol,) = sp.linsolve([f.subs(t, k) for k in roots], b_syms + c_syms)
    values = dict(zip(b_syms + c_syms, sol, strict=True))
    beta_poly = sp.Poly(beta.subs(values), z, domain="QQ")
    gamma_poly = sp.Poly(gamma.subs(values), z, domain="QQ")
    f_poly = sp.Poly(sp.expand(f.subs(values)), t, domain="QQ")
    return beta_poly, gamma_poly, f_poly.monic()


def check_lemma(m: int, roots: Sequence[sp.Rational]) -> None:
    """The lemma of step 2 for one m and one set of positive roots: exact root counts, residues to 40 digits."""
    n, r = divmod(m, 3)
    g = m - 1
    beta, gamma, f = node_polynomial(m=m, roots=roots)
    assert f.degree() == g and sp.gcd(f, f.diff(t)).degree() == 0, "f has a multiple root"
    assert f.eval(0) != 0 and f.count_roots() == g, "f does not have g nonzero real roots"
    assert f.count_roots(-sp.oo, 0) == n, "f does not have n negative roots"
    assert sp.gcd(beta, gamma).degree() == 0, "beta and gamma have a common root"
    assert all(c > 0 for c in beta.all_coeffs() + gamma.all_coeffs()), "beta, gamma have positive coefficients"
    # m = 3n + 1: gamma / beta; m = 3n + 2: beta / (z gamma). n (or n + 1) poles <= 0, positive residues.
    num, den = (gamma, beta) if r == 1 else (beta, sp.Poly(z, z, domain="QQ") * gamma)
    assert den.count_roots(-sp.oo, 0) == den.degree() and sp.gcd(den, den.diff(z)).degree() == 0
    with mp.workdps(40):
        for pole in sp.Poly(den, z).nroots(n=40):
            residue = mp.mpf(num.eval(pole) / den.diff(z).eval(pole))
            assert residue > 0, "a residue is not positive"


def rational_curve(m: int) -> tuple[sp.Poly, sp.Poly, sp.Poly, sp.Poly]:
    """S_0, T_0, beta and gamma for the rational curve of weight (3, m) with g solitary double points."""
    roots = [sp.Integer(k) for k in range(1, prescribed_count(m=m) + 1)]
    check_lemma(m=m, roots=roots)
    beta, gamma, _ = node_polynomial(m=m, roots=roots)
    zp = sp.Poly(z, z, domain="QQ")
    s0 = -3 * zp * beta * gamma
    t0 = zp * beta**3 + zp**2 * gamma**3
    # the implicit equation, checked on the parametrization
    s_par = sp.Symbol("s")
    y_par = s_par * beta.as_expr().subs(z, s_par**3) + s_par**2 * gamma.as_expr().subs(z, s_par**3)
    assert sp.expand(y_par**3 + s0.as_expr().subs(z, s_par**3) * y_par - t0.as_expr().subs(z, s_par**3)) == 0
    assert (-4 * s0**3 - 27 * t0**2 + 27 * zp**2 * (beta**3 - zp * gamma**3) ** 2).is_zero
    return s0, t0, beta, gamma


def perturbed(m: int, s0: sp.Poly, t0: sp.Poly, gamma: sp.Poly, eps: sp.Rational) -> tuple[sp.Poly, sp.Poly]:
    """S and T of the curve F_0 + eps gamma = 0, after the shift of z that removes z^(m-1) from T."""
    t_new = t0 - eps * gamma
    shift = t_new.coeff_monomial(z ** (m - 1)) / m
    return (sp.Poly(s0.as_expr().subs(z, z - shift), z, domain="QQ"),
            sp.Poly(t_new.as_expr().subs(z, z - shift), z, domain="QQ"))


def discriminant(s_poly: sp.Poly, t_poly: sp.Poly) -> sp.Poly:
    return -4 * s_poly**3 - 27 * t_poly**2


def ovals_numerical(s_poly: sp.Poly, t_poly: sp.Poly, digits: int) -> int:
    """The oval count in floating point, used only to choose eps. Returns -1 if D seems to have a multiple root."""
    with mp.workdps(digits):
        def to_mp(p: sp.Poly) -> list[mp.mpf]:
            return [mp.mpf(c.p) / c.q for c in map(sp.Rational, p.all_coeffs())]

        s_c, t_c, d_c = to_mp(s_poly), to_mp(t_poly), to_mp(discriminant(s_poly=s_poly, t_poly=t_poly))
        try:
            roots = mp.polyroots(d_c, maxsteps=400, extraprec=4 * digits)
        except NoConvergence:
            return -1
        tol = mp.mpf(10) ** (-digits // 3)
        real = sorted(mp.re(r) for r in roots if abs(mp.im(r)) < tol * (1 + abs(r)))
        if len(real) % 2 or any(b - a < tol * (1 + abs(a)) for a, b in itertools.pairwise(real)):
            return -1
        signs = [mp.sign(mp.polyval(s_c, r) * mp.polyval(t_c, r)) for r in real]
        return sum(signs[i] == signs[i + 1] for i in range(0, len(real), 2))


def nonsingular(s_poly: sp.Poly, t_poly: sp.Poly) -> bool:
    """F, F_z, F_y have no common zero (exact)."""
    f_expr = y**3 + s_poly.as_expr() * y - t_poly.as_expr()
    fz, fy = sp.diff(f_expr, z), sp.diff(f_expr, y)
    r1 = sp.Poly(sp.resultant(f_expr, fy, y), z)
    r2 = sp.Poly(sp.resultant(fy, fz, y), z)
    return sp.gcd(r1, r2).degree() == 0


def count_ovals(s_poly: sp.Poly, t_poly: sp.Poly) -> int:
    """Number of compact real components (ovals) of y^3 + S y = T in the affine plane, exactly."""
    disc = discriminant(s_poly=s_poly, t_poly=t_poly)
    assert sp.gcd(disc, disc.diff(z)).degree() == 0, "discriminant has a multiple root"
    intervals = [iv for iv, _ in disc.intervals()]  # exact isolating intervals of the real roots, increasing
    ts = t_poly * s_poly

    def sign_at(lo: sp.Rational, hi: sp.Rational) -> int:
        # The sign of T S at the root of D in [lo, hi]: refine until T S has no root in [lo, hi].
        while lo != hi and ts.count_roots(lo, hi) > 0:
            lo, hi = disc.refine_root(lo, hi, eps=(hi - lo) / 16)
        value = ts.eval((lo + hi) / 2)
        assert value != 0
        return 1 if value > 0 else -1

    signs = [sign_at(lo=sp.Rational(lo), hi=sp.Rational(hi)) for lo, hi in intervals]
    # D < 0 near -infinity and +infinity (leading term -27 z^(2m)): the positive intervals are (r_0, r_1), (r_2, r_3),
    # ...
    assert disc.LC() < 0 and disc.degree() % 2 == 0 and len(signs) % 2 == 0
    return sum(signs[i] == signs[i + 1] for i in range(0, len(signs), 2))


def certify(m: int, s_poly: sp.Poly, t_poly: sp.Poly) -> bool:
    """Exact certificate: the curve is in the family, nonsingular,
    and has g ovals besides the branch through P_infinity."""
    in_family = (t_poly.degree() == m and t_poly.LC() == 1 and t_poly.coeff_monomial(z ** (m - 1)) == 0
                 and 3 * s_poly.degree() <= 2 * m)
    return in_family and nonsingular(s_poly=s_poly, t_poly=t_poly) and count_ovals(s_poly=s_poly,
                                                                                   t_poly=t_poly) == m - 1


def epsilon_bound(s0: sp.Poly, t0: sp.Poly, gamma: sp.Poly) -> tuple[int, int, flint.arb]:
    """The bound eps_0 after Paper 0R, Proposition 3.2: the smallest positive root of
        Delta(eps) = Res_z(-4 S^3 - 27 T^2, 3 T'^2 + S S'^2),   T = T_0 - eps gamma.
    The two polynomials are Res_y(F, F_y) and Res_y(F_y, F_z) up to constants, so the curve is nonsingular where
    Delta(eps) != 0. Exact resultant over Z (python-flint); the real roots are isolated in ball arithmetic, with the
    precision raised until every real root has a certain sign. Returns the order of Delta at 0, the degree of the
    rest, and a ball containing eps_0. (The shift of z in perturbed() does not change Delta.)"""
    ctx = flint.fmpz_mpoly_ctx.get(("z", "e"), "lex")
    zz, ee = ctx.gens()

    def to_z(p: sp.Poly) -> tuple[flint.fmpz_mpoly, int]:
        cs = [sp.Rational(c) for c in reversed(p.all_coeffs())]
        den = math.lcm(*[int(c.q) for c in cs])
        return sum((int(c * den) * zz**i for i, c in enumerate(cs)), ctx.from_dict({})), den

    s_z, d_s = to_z(s0)
    t_z, d_t = to_z(t0)
    g_z, d_g = to_z(gamma)
    lc = math.lcm(d_t, d_g)
    t_scaled = (lc // d_t) * t_z - (lc // d_g) * ee * g_z  # lc * T
    disc = -4 * s_z**3 * lc**2 - 27 * t_scaled**2 * d_s**3  # d_s^3 lc^2 (-4 S^3 - 27 T^2)
    r2 = 3 * t_scaled.derivative("z") ** 2 * d_s**3 + s_z * s_z.derivative("z") ** 2 * lc**2
    coeffs: dict[int, int] = {}
    for (iz, ie), c in disc.resultant(r2, "z").to_dict().items():
        assert iz == 0
        coeffs[ie] = int(c)
    order = min(coeffs)
    delta = flint.fmpz_poly([coeffs.get(i, 0) for i in range(order, max(coeffs) + 1)])
    prec = 128
    while True:
        old = flint.ctx.prec
        flint.ctx.prec = prec
        try:
            real = [r.real for r, _ in delta.complex_roots() if r.imag.is_zero()]
        finally:
            flint.ctx.prec = old
        if all(r > 0 or r < 0 for r in real):
            break
        prec *= 4
        assert prec < 10**6, "signs of the real roots of Delta not determined"
    positive = [r for r in real if r > 0]
    assert positive, "Delta has no positive root"
    return order, delta.degree(), min(positive, key=lambda b: b.mid())


def build(m: int) -> None:
    g = m - 1
    start = time.time()
    s0, t0, beta, gamma = rational_curve(m=m)
    print(f"\nm = {m}, genus {g}: rational curve with {g} solitary points ({time.time() - start:.1f} s)", flush=True)
    print(f"  beta = {beta.as_expr()}")
    print(f"  gamma = {gamma.as_expr()}")
    order, degree, eps0 = epsilon_bound(s0=s0, t0=t0, gamma=gamma)
    assert order == g, "Delta should vanish to order g at eps = 0 (the g solitary points)"
    print(f"  Delta(eps) = eps^{order} * (degree {degree}); nonsingular with g + 1 ovals for 0 < eps < eps_0, "
          f"eps_0 = {eps0.str(6)}", flush=True)
    if m % 3 == 2:
        print(f"  s_* (coefficient of z^{(2 * m - 1) // 3} in S) = {s0.coeff_monomial(z ** ((2 * m - 1) // 3))}")
    for k in range(2, 200, 2):
        eps = sp.Rational(1, 10**k)
        s_poly, t_poly = perturbed(m=m, s0=s0, t0=t0, gamma=gamma, eps=eps)
        if ovals_numerical(s_poly=s_poly, t_poly=t_poly, digits=60 + 6 * k) != g:
            continue
        start = time.time()
        ok = certify(m=m, s_poly=s_poly, t_poly=t_poly)
        print(f"  eps = 1e-{k}: exact certificate {'PASS' if ok else 'fail'}: nonsingular, {g} ovals and the branch "
              f"through P_infinity ({time.time() - start:.1f} s)", flush=True)
        if ok:
            assert eps < eps0, "the certified eps lies beyond eps_0"
            if "--full" in sys.argv:
                print(f"  S = {s_poly.as_expr()}")
                print(f"  T = {t_poly.as_expr()}")
            return
    raise AssertionError(f"no maximal curve found for m = {m}")


def sharpness_test(m: int) -> None:
    """eps_0 is sharp for m = 4, 5: exact oval counts at rational eps just below and just above eps_0."""
    s0, t0, _, gamma = rational_curve(m=m)
    _, _, eps0 = epsilon_bound(s0=s0, t0=t0, gamma=gamma)
    below = sp.Rational(math.floor(float(eps0.mid()) * 10**4) - 1, 10**4)
    above = sp.Rational(math.ceil(float(eps0.mid()) * 10**4) + 1, 10**4)
    assert eps0 > float(below) and eps0 < float(above)
    counts = []
    for eps in (below, above):
        s_poly, t_poly = perturbed(m=m, s0=s0, t0=t0, gamma=gamma, eps=eps)
        assert nonsingular(s_poly=s_poly, t_poly=t_poly)
        counts.append(count_ovals(s_poly=s_poly, t_poly=t_poly))
    assert counts[0] == m - 1 and counts[1] < m - 1
    print(f"m = {m}: eps_0 is sharp: {counts[0]} ovals at eps = {float(below)}, {counts[1]} at eps = {float(above)}")


def lemma_tests(m_max: int) -> None:
    """The lemma of step 2 for all m <= m_max and two sets of prescribed positive roots."""
    count = 0
    for m in (k for k in range(4, m_max + 1) if k % 3):
        k = prescribed_count(m=m)
        for roots in ([sp.Integer(j) for j in range(1, k + 1)],
                      [sp.Rational(j * j + 1, j + 2) for j in range(1, k + 1)]):
            check_lemma(m=m, roots=roots)
            count += 1
    print(f"Lemma (prescribed positive roots force n more real negative roots, positive residues): "
          f"{count} cases, m <= {m_max}: PASS", flush=True)


if __name__ == "__main__":
    lemma_tests(m_max=20)
    for m_arg in [int(a) for a in sys.argv[1:] if a != "--full"] or [4, 5, 7, 8, 10, 11]:
        build(m=m_arg)
    if not [a for a in sys.argv[1:] if a != "--full"]:
        print()
        for m_arg in (4, 5):
            sharpness_test(m=m_arg)
    print("\nAll curves certified. With --full the shifted S and T are printed.")
