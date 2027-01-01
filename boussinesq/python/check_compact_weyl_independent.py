"""Claude's independent check of notes/compact-weyl.md (Codex, review #90, item 1).

Claim: for H = i(d^3 + q d + q'/2) - p on the closed left half-line and a fixed measurement c1 m1 + c2 m2
(m1 = u'/u(0), m2 = u''/u(0), u the Weyl solution square integrable at -infinity), there are two distinct smooth real
pairs supported in [-a, 0] with the same measurement throughout the upper half-plane.

This script differs from check_compact_weyl.py (Codex) in method:
 * The free seed f0 is the explicit sum of exponentials with the prescribed jet; tau0 is kept as a symbol T with
   T' = -abs(f0)^2, and all derivatives (including q') are exact symbolic derivatives, so the plain equation
   u''' = -i(lam + p) u - q u' - q' u/2 is integrated, not the modified jet.
 * Its own cutoff (exp(-1/x) smooth step) in (log g, v) between -0.35 and -0.1.
 * Tests:
   1. In the free window near zero the reconstruction formulas return q = p = 0 to rounding. This is the
      independent test of the constant -2 nu / g and of nu = 0 (jet (0,0,1)) and nu = 1/(2t) (jet (0,1,h)).
   2. On the left tail q = p = q# = p# = 0 exactly (symbolically, with nu = b^3 - 3 b c^2, alpha = c^3 - 3 b^2 c).
   3. Integrating both operators from the free tail with the exact decaying exponential:
      case 1 (c2 = 0): m1# = m1 and m2# - m2 = i/(t(lam - alpha));
      case 2 (c2 != 0, h = -c1/c2 complex): m2# - h m1# = m2 - h m1;
      at four spectral parameters each; and q# - q is not identically zero near 0 (pairs distinct).

Run from python. Most of the time goes into building the symbolic expressions.
In the nonreal case the window residual is about 1e-17/x^2 at any working precision: some step (not located)
runs in double precision. The test is therefore relative to the 1/x^2 size of the terms: a wrong sign or constant
would give order one.
"""

from __future__ import annotations

import cmath

import numpy as np
import sympy as sp
from scipy.integrate import quad, solve_ivp

SCALAR = [{"exp": cmath.exp, "log": cmath.log}, "math"]  # for lambdify: functions of one complex number
X = sp.Symbol("x", real=True)
T = sp.Function("T")(X)


def smoothstep(x):
    """0 for x <= -0.35, 1 for x >= -0.1, C-infinity, built from exp(-1/y)."""
    y = (x + 0.35) / 0.25

    def f(s):
        return sp.Piecewise((sp.exp(-1 / s), s > 0), (0, True))
    return f(y) / (f(y) + f(1 - y))


def build(lam0: complex, jet: tuple, t: float):
    lam0 = complex(lam0)
    # exact rationals: a 15-digit sympy Float here would round the 60-digit seed coefficients it multiplies
    alpha, nu = sp.Rational(lam0.real), sp.Rational(lam0.imag)
    # zeta^3 = -i lam0 at 60 digits (binary-exact inputs), a_k = (1/3) sum_m jet_m zeta_k^(-m)
    import mpmath as mp
    mp.mp.dps = 60
    zm = [mp.root(-1j * mp.mpc(lam0), 3, kk) for kk in range(3)]
    am = [sum(mp.mpc(jet[mm]) * z ** (-mm) for mm in range(3)) / 3 for z in zm]

    def S(zz):
        return sp.Float(str(mp.re(zz)), 60) + sp.I * sp.Float(str(mp.im(zz)), 60)

    def Sc(zz):
        return sp.Float(str(mp.re(zz)), 60) - sp.I * sp.Float(str(mp.im(zz)), 60)
    zetas = [complex(z) for z in zm]
    f0 = sum(S(ak) * sp.exp(S(z) * X) for ak, z in zip(am, zm))
    fc = sum(Sc(ak) * sp.exp(Sc(z) * X) for ak, z in zip(am, zm))
    F = sp.expand(f0 * fc)
    g0 = F / T
    v0 = sp.expand(sp.diff(f0, X) * fc - f0 * sp.diff(fc, X)) / (2 * sp.I * F)
    # the decaying root rho = b + ic with b < 0
    rho = min(zetas, key=lambda z: z.real)
    b, c = rho.real, rho.imag
    assert b < 0
    chi = smoothstep(X)
    g = sp.exp(chi * sp.log(g0) + (1 - chi) * sp.log(-2 * b))
    v = chi * v0 + (1 - chi) * c
    s = (sp.diff(g, X) / g - g) / 2
    q = 3 * v ** 2 - s ** 2 - 2 * sp.diff(s, X) - 2 * nu / g
    p = -alpha - sp.diff(v, X, 2) - 3 * (s * sp.diff(v, X) + v * sp.diff(s, X)) - 3 * s ** 2 * v + v ** 3 - q * v
    qs = q - 3 * sp.diff(g, X)
    ps = p - 3 * sp.diff(v * g, X)
    exprs = [q, sp.diff(q, X), p, qs, sp.diff(qs, X), ps]

    def subsT(e):
        # replace derivatives of T by derivatives of -F, highest first
        for n in range(5, 0, -1):
            e = e.subs(sp.Derivative(T, (X, n)), -sp.diff(F, X, n - 1))
        return e

    exprs = [subsT(e) for e in exprs]
    Ts = sp.Symbol("Ts")
    # Scalar functions with shared subexpressions are about 300 times as fast as NumPy functions of the same
    # formulas. Sharing adds rounding errors near 1e-12 of the size of a coefficient, so main compares with `plain`.
    plain = [sp.lambdify((X, Ts), e.subs(T, Ts), SCALAR) for e in exprs]
    funcs = [sp.lambdify((X, Ts), e.subs(T, Ts), SCALAR, cse=True) for e in exprs]
    mpfuncs = [sp.lambdify((X, Ts), exprs[i].subs(T, Ts), "mpmath") for i in (0, 2)]
    # in the free window (chi = 1) only the transformation terms remain: q# = -3 g0', p# = -3 (v0 g0)'
    window = [subsT(e) for e in (-3 * sp.diff(g0, X), -3 * sp.diff(g0, X, 2), -3 * sp.diff(v0 * g0, X))]
    wfuncs = [sp.lambdify((X, Ts), e.subs(T, Ts), SCALAR, cse=True) for e in window]
    Fn = sp.lambdify(X, F, SCALAR, cse=True)
    Fmp = sp.lambdify(X, F, "mpmath")

    def tau_of(x):
        return t + quad(lambda y: Fn(y).real, x, 0, epsabs=1e-15, epsrel=1e-13)[0]

    def coeffs(x, tau=None):
        if x <= -0.35:
            return [0.0] * 6  # free tail, checked exactly in tail_exact
        if tau is None:
            tau = tau_of(x)
        if x >= -0.1:
            # q = p = 0 here is test 1 (high precision); double precision cancels badly near the zero of f0
            return [0.0, 0.0, 0.0, *(complex(fn(x, tau)) for fn in wfuncs)]
        return [complex(fn(x, tau)) for fn in funcs]

    def window_qp(x, dps=50):
        import mpmath as mp
        mp.mp.dps = dps
        xm = mp.mpf(x)
        tau = t + mp.quad(Fmp, [xm, 0])
        return [abs(fn(xm, tau)) for fn in mpfuncs]

    return {"coeffs": coeffs, "plain": lambda x: [complex(fn(x, tau_of(x))) for fn in plain], "window_qp": window_qp, "tau_of": tau_of, "F": lambda x: Fn(x).real,
            "alpha": float(alpha), "nu": float(nu)}


def tail_exact():
    b, c = sp.symbols("b c", real=True)
    nu, alpha = b ** 3 - 3 * b * c ** 2, c ** 3 - 3 * b ** 2 * c
    g, v = -2 * b, c
    s = (0 - g) / 2  # (g'/g - g)/2 with g constant: s = b
    q = 3 * v ** 2 - s ** 2 - 2 * nu / g
    p = -alpha - 3 * s ** 2 * v + v ** 3 - q * v
    assert sp.simplify(q) == 0 and sp.simplify(p) == 0
    # and i rho^3 = alpha + i nu for rho = b + ic
    assert sp.expand(sp.I * (b + sp.I * c) ** 3 - (alpha + sp.I * nu)) == 0


def weyl(model, lam: complex, sharp: bool, x0: float = -0.6):
    # left Weyl solution on the free tail: zeta^3 = -i lam with Re zeta > 0 (unique for Im lam > 0)
    zs = [complex(r) for r in np.roots([1, 0, 0, 1j * lam])]
    pos = [z for z in zs if z.real > 0]
    assert len(pos) == 1
    z = pos[0]
    off = 3 if sharp else 0

    def rhs(x, u):
        # u[3] carries tau, with tau' = -abs(f0)^2
        if x <= -0.35:
            q = qx = p = 0.0
        else:
            cf = model["coeffs"](x, u[3].real)
            q, qx, p = cf[off], cf[off + 1], cf[off + 2]
        return [u[1], u[2], -1j * (lam + p) * u[0] - q * u[1] - qx * u[0] / 2, -model["F"](x)]

    sol = solve_ivp(rhs, (x0, 0.0), np.array([1, z, z * z, model["tau_of"](x0)], dtype=complex), method="DOP853",
                    rtol=1e-12, atol=1e-14)
    u = sol.y[:, -1]
    return u[1] / u[0], u[2] / u[0]


def main() -> None:
    tail_exact()
    t = 1.0
    # binary-exact data, so that the 50-digit window test is not limited by the inputs
    cases = [("c2 = 0", 0.75 + 0j, (0, 0, 1), None),
             ("c2 != 0", 0.25 + 0.5j / t, (0, 1, 0.25 - 0.5j), 0.25 - 0.5j)]
    lams = [0.5 + 0.8j, -1.2 + 0.3j, 2.0 + 1.5j, -0.4 + 2.2j]
    for name, lam0, jet, h in cases:
        m = build(lam0, jet, t)
        # 1. free window near zero: q = p = 0; q# - q = -3 g' nonzero
        worst = 0.0
        for x in (-0.09, -0.05, -0.01, -0.001):
            # relative to the 1/x^2 size of the separate terms: a wrong constant or sign would give order one
            worst = max(worst, *(r * x * x for r in m["window_qp"](x)))
            assert abs(m["coeffs"](x)[3]) > 1e-12
        assert worst < 1e-15, worst
        # also inside the cutoff the coefficients are real
        for x in (-0.3, -0.2, -0.12):
            cf = m["plain"](x)
            assert max(abs(v.imag) for v in cf) < 1e-9
            assert np.max(np.abs(np.subtract(m["coeffs"](x), cf))) < 1e-10 * max(map(abs, cf))
        # 3. Weyl data
        err = 0.0
        for lam in lams:
            m1, m2 = weyl(m, lam, False)
            m1s, m2s = weyl(m, lam, True)
            if h is None:
                err = max(err, abs(m1s - m1), abs((m2s - m2) - 1j / (t * (lam - m["alpha"]))))
            else:
                err = max(err, abs((m2s - h * m1s) - (m2 - h * m1)))
                assert abs(m1s - m1) > 1e-6  # the individual functions differ
        assert err < 1e-8, err
        print(f"{name}: lambda0 = {lam0}, jet {jet}: x^2 (abs(q) + abs(p)) <= {float(worst):.1e} near 0 (50 digits); "
              f"measurement preserved to {err:.1e} at four energies")
    print("tail: q = p = q# = p# = 0 exactly; i rho^3 = lambda0")
    print("ALL PASS")


if __name__ == "__main__":
    main()
