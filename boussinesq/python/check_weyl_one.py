"""Does one Weyl function suffice in the local Borg-Marchenko theorem (Theorem V.5.3)?  Proposition V.5.4.

The Weyl functions of the half line (-infinity, 0] are m_1 = psi_x / psi and m_2 = psi_xx / psi at 0, psi in N_-(lam).
With sigma = psi_x / psi the equation H psi = lam psi is the Riccati equation
    sigma'' + 3 sigma sigma' + sigma^3 + q_1 sigma + q_1'/2 + i p = zeta^3,
and m_1 = sigma(0), m_2 = sigma'(0) + sigma(0)^2.  For zero coefficients sigma = zeta.

A. Exact (sympy).  First variation at zero coefficients: for a polynomial forcing the linearized equation
   d'' + 3 zeta d' + 3 zeta^2 d = -(zeta dq_1 + dq_1'/2 + i dp) has a unique polynomial solution, which is the Weyl one
   (the homogeneous solutions grow at -infinity).  For the monomials x^j, j <= 13: the variation of m_1 vanishes
   identically in zeta exactly for dq_1 = x^j with j = 3 mod 6 and for dp = x^j with j = 5 mod 6; that of m_2 exactly
   for dq_1 = x^j, j = 1 mod 6, and dp = x^j, j = 3 mod 6.  The m_1 response to dq_1 = x^j equals the closed form
   (-1)^(j+1) j! 3^(-(j+2)/2) sin((3-j) pi/6) zeta^(-(j+1)) from the kernel of the proof.
B. Exact (fractions; zeta = 1 by homogeneity, p = 0).  Formal nonlinear continuation: q_1 = sum_n c_n eps^n x^{5n-2}
   with c_1 = 1 (seed x^3) keeps m_1 = zeta to order eps^13: at each order the defect is removed by the monomial of
   the right weight, and at the orders n = 7, 13, where that monomial is blind, the defect is exactly zero.  The same
   for m_2 with q_1 = sum_n d_n eps^n x^{3n-2}, seed x (blind orders: all odd n; the defect is zero there).
C. Numerical, nonlinear.  q_1 = chi(x) * (truncated series of B, order 12), p = 0, with chi = 1 on [-b, 0] and 0 below
   -2b (smooth), b = 1, eps = 1/2: |m_1 - zeta| at lam = i kappa decays like exp(-(3/2) zeta b) (bounded after the
   factor exp((3/2) zeta b); the fitted slope is steeper, since the cutoff is flat at -b), while
   for the visible q_1 = chi x^2 / 2 it decays only like zeta^-3, and m_2 sees the m_1-blind series (-eps/(3 zeta^3));
   the same for m_2 with its series (eps = 1/2).  Also at lam on the ray arg lam = pi/4 against r(lam).
Traps: m_1 and m_2 must be compared with the free values zeta, zeta^2, not with each other; forward integration of the
Weyl solution from -2b - 2 (where the coefficients vanish) is the stable direction.
"""

import sys
from fractions import Fraction as Fr

import numpy as np
import sympy as sp
from lax3 import zeta_plus
from scipy.integrate import solve_ivp


# ---------- A: first variations, exact ----------
def part_a() -> None:
    x = sp.Symbol("x")
    z = sp.Symbol("zeta")

    def psol(f):
        f = sp.expand(f)
        n = sp.Poly(f, x).degree()
        c = sp.symbols(f"c0:{n + 1}")
        d = sum(c[k] * x**k for k in range(n + 1))
        eqs = sp.Poly(sp.expand(d.diff(x, 2) + 3 * z * d.diff(x) + 3 * z**2 * d + f), x).all_coeffs()
        return sp.expand(d.subs(sp.solve(eqs, c, dict=True)[0]))

    for j in range(14):
        dq = psol(z * x**j + sp.Rational(1, 2) * sp.diff(x**j, x))
        dp = psol(sp.I * x**j)
        m1q, m1p = sp.simplify(dq.subs(x, 0)), sp.simplify(dp.subs(x, 0))
        m2q = sp.simplify((dq.diff(x) + 2 * z * dq).subs(x, 0))
        m2p = sp.simplify((dp.diff(x) + 2 * z * dp).subs(x, 0))
        assert (m1q == 0) == (j % 6 == 3), (j, m1q)
        assert (m1p == 0) == (j % 6 == 5), (j, m1p)
        assert (m2q == 0) == (j % 6 == 1), (j, m2q)
        assert (m2p == 0) == (j % 6 == 3), (j, m2p)
        # the kernel formula: m_1 response to x^j in q_1 is (-1)^(j+1) j! 3^(-(j+2)/2) sin((3-j) pi/6) / zeta^(j+1)
        pred = (-1) ** (j + 1) * sp.factorial(j) * sp.Integer(3) ** (-sp.Rational(j + 2, 2)) * sp.sin(
            (3 - j) * sp.pi / 6)
        assert sp.simplify(m1q * z ** (j + 1) - pred) == 0, (j, m1q, pred)
        # the kernels of Proposition I.6.4(i), with int_{-inf}^0 y^j e^{s y} dy = (-1)^j j! / s^(j+1)
        om = sp.exp(2 * sp.pi * sp.I / 3)
        s1, s2 = (1 - om) * z, (1 - om**2) * z

        def lap(s, j=j):
            return (-1) ** j * sp.factorial(j) / s ** (j + 1)

        r3 = sp.sqrt(3)
        k1q = (om**2 * lap(s1) - om * lap(s2)) / (2 * sp.I * r3)
        k1p = -(lap(s1) - lap(s2)) / (r3 * z)
        k2q = -sp.Rational(1, 2) * (1 if j == 0 else 0) - z / (2 * sp.I * r3) * (om * lap(s1) - om**2 * lap(s2))
        k2p = (om**2 * lap(s1) - om * lap(s2)) / r3
        for got, want in ((m1q, k1q), (m1p, k1p), (m2q, k2q), (m2p, k2p)):
            assert abs(complex(sp.N((got - want).subs(z, sp.Rational(7, 5)), 30))) < 1e-25, (j, got, want)
    print("A. first variations at zero coefficients, j <= 13: m_1 blind exactly to q_1 = x^(3 mod 6), p = x^(5 mod 6);")
    print("   m_2 blind exactly to q_1 = x^(1 mod 6), p = x^(3 mod 6); the four kernels of Proposition I.6.4(i) agree.  PASS")


# ---------- B: formal nonlinear continuation, exact ----------
def _add(a, b):
    n = max(len(a), len(b))
    return [(a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0) for i in range(n)]


def _mul(a, b):
    if not a or not b:
        return []
    r = [Fr(0)] * (len(a) + len(b) - 1)
    for i, u in enumerate(a):
        if u:
            for j, v in enumerate(b):
                if v:
                    r[i + j] += u * v
    return r


def _sc(c, a):
    return [c * u for u in a]


def _der(a):
    return [i * a[i] for i in range(1, len(a))]


def _psol(f):
    """Polynomial solution of d'' + 3 d' + 3 d = -f (zeta = 1)."""
    term = _sc(Fr(-1, 3), f)
    d = list(term)
    while any(term):
        term = _sc(Fr(-1), _add(_der(term), _sc(Fr(1, 3), _der(_der(term)))))
        d = _add(d, term)
    return d


def formal_family(which: str, seed: int, order: int) -> tuple[dict[int, Fr], list[int]]:
    """Coefficients c_n of q_1 = sum c_n eps^n x^{(seed+2)n-2}, p = 0, keeping m_which free to the given order.
    Returns the coefficients and the orders at which the defect was zero."""

    def v0(a):
        return a[0] if a else Fr(0)

    def forcing(mono):
        return _psol(_add(mono, _sc(Fr(1, 2), _der(mono))))

    def mval(s, n):
        if which == "m1":
            return v0(s[n])
        t = _add(_der(s[n]), _sc(2, s[n]))
        for k in range(1, n):
            t = _add(t, _mul(s[k], s[n - k]))
        return v0(t)

    def resp(j):
        s = {1: forcing([Fr(0)] * j + [Fr(1)])}
        return mval(s, 1)

    a = {1: [Fr(0)] * seed + [Fr(1)]}
    s = {1: forcing(a[1])}
    coef = {1: Fr(1)}
    zero_orders = []
    assert mval(s, 1) == 0
    for n in range(2, order + 1):
        nl: list = []
        for k in range(1, n):
            l = n - k
            nl = _add(nl, _add(_sc(3, _mul(s[k], _der(s[l]))), _add(_sc(3, _mul(s[k], s[l])), _mul(a[k], s[l]))))
            for m in range(1, n):
                r = n - k - m
                if r >= 1:
                    nl = _add(nl, _mul(_mul(s[k], s[m]), s[r]))
        s[n] = _psol(nl)
        v = mval(s, n)
        deg = (seed + 2) * n - 2
        if v == 0:
            a[n], coef[n] = [], Fr(0)
            zero_orders.append(n)
            continue
        r = resp(deg)
        assert r != 0, f"obstruction at order {n}: defect {v}, x^{deg} is blind"
        c = -v / r
        a[n] = [Fr(0)] * deg + [c]
        coef[n] = c
        s[n] = _add(s[n], forcing(a[n]))
        assert mval(s, n) == 0
    return coef, zero_orders


def part_b() -> tuple[dict[int, Fr], dict[int, Fr]]:
    c1, z1 = formal_family("m1", 3, 13)
    blind1 = [n for n in range(2, 14) if (5 * n - 2) % 6 == 3]
    assert set(blind1) <= set(z1), (blind1, z1)
    assert c1[2] == Fr(-3, 80) and c1[3] == Fr(7, 7200)
    c2, z2 = formal_family("m2", 1, 13)
    blind2 = [n for n in range(2, 14) if (3 * n - 2) % 6 == 1]
    assert set(blind2) <= set(z2), (blind2, z2)
    assert c2[2] == Fr(-5, 32)
    print(f"B. m_1 free to order 13 with q_1 = eps x^3 - 3/80 eps^2 x^8 + 7/7200 eps^3 x^13 - ...; blind orders {blind1}")
    print(f"   had defect 0.  m_2 free to order 13 with q_1 = eps x - 5/32 eps^2 x^4 + ...; blind orders {blind2} had")
    print("   defect 0.  No obstruction.  PASS")
    return c1, c2


# ---------- C: numerical, nonlinear ----------
def _chi(x: float, b: float) -> tuple[float, float]:
    """Smooth step: 1 on [-b, 0], 0 for x <= -2b; returns (chi, chi')."""

    def h(t):
        return np.exp(-1 / t) if t > 0 else 0.0

    def dh(t):
        return np.exp(-1 / t) / t**2 if t > 0 else 0.0

    t = (x + 2 * b) / b
    num, den = h(t), h(t) + h(1 - t)
    if den == 0:
        return (0.0, 0.0)
    dnum, dden = dh(t) / b, (dh(t) - dh(1 - t)) / b
    return num / den, (dnum * den - num * dden) / den**2


def weyl(lam: complex, q1, dq1, b: float) -> tuple[complex, complex]:
    """m_1, m_2 at 0 for p = 0 and the given q_1 (vanishing below -2b)."""
    zeta = zeta_plus(lam)
    z = -1j * lam
    x0 = -2 * b - 2

    def f(x, v):
        return [v[1], v[2], (z - 0.5 * dq1(x)) * v[0] - q1(x) * v[1]]

    sol = solve_ivp(f, (x0, 0.0), np.array([1, zeta, zeta**2], dtype=complex), method="DOP853", rtol=1e-13, atol=1e-300)
    w = sol.y[:, -1]
    return w[1] / w[0], w[2] / w[0]


def part_c(c1: dict[int, Fr], c2: dict[int, Fr]) -> None:
    b, eps = 1.0, 0.5

    def series(coef, seed):
        terms = [(float(c) * eps**n, (seed + 2) * n - 2) for n, c in coef.items() if c != 0 and n <= 12]

        def g(x):
            return sum(c * x**k for c, k in terms)

        def dg(x):
            return sum(c * k * x ** (k - 1) for c, k in terms)

        def q(x):
            ch, _ = _chi(x, b)
            return ch * g(x)

        def dq(x):
            ch, dch = _chi(x, b)
            return dch * g(x) + ch * dg(x)

        return q, dq

    def visible(x):
        return _chi(x, b)[0] * 0.5 * x**2

    def dvisible(x):
        ch, dch = _chi(x, b)
        return dch * 0.5 * x**2 + ch * x

    q1a, dq1a = series(c1, 3)
    q1b, dq1b = series(c2, 1)
    zetas = np.arange(3.0, 10.5, 1.0)
    d1, d2, dv = [], [], []
    for zt in zetas:
        lam = 1j * zt**3
        m1, _ = weyl(lam, q1a, dq1a, b)
        _, m2 = weyl(lam, q1b, dq1b, b)
        mv, _ = weyl(lam, visible, dvisible, b)
        d1.append(abs(m1 - zt))
        d2.append(abs(m2 - zt**2))
        dv.append(abs(mv - zt))
    s1 = np.polyfit(zetas[2:], np.log(d1[2:]), 1)[0]
    s2 = np.polyfit(zetas[2:], np.log(d2[2:]), 1)[0]
    sv = np.polyfit(np.log(zetas), np.log(dv), 1)[0]
    print("C. lam = i kappa, zeta = kappa^(1/3); b = 1, eps = 1/2, q_1 = 0 below -2b:")
    for zt, a1, a2, av in zip(zetas, d1, d2, dv, strict=True):
        print(f"   zeta = {zt:4.1f}: |m_1 - zeta| = {a1:.2e} (m_1-blind series), |m_2 - zeta^2| = {a2:.2e} (m_2-blind),"
              f" visible x^2/2: |m_1 - zeta| = {av:.2e}")
    print(f"   fitted slopes of log|.| in zeta: m_1 {s1:.3f}, m_2 {s2:.3f} (exp(-3/2 zeta b) has -1.5); visible: power {sv:.2f}")
    # exp(-(3/2) zeta b) is an upper bound; the smooth cutoff is flat at -b, so the decay is faster still
    assert s1 < -1.2 and s2 < -1.2, (s1, s2)
    w1 = [d * np.exp(1.5 * zt * b) for d, zt in zip(d1, zetas, strict=True)]
    w2 = [d * np.exp(1.5 * zt * b) for d, zt in zip(d2, zetas, strict=True)]
    print(f"   |m_1 - zeta| exp(3/2 zeta b) stays below {max(w1):.2e}, |m_2 - zeta^2| exp(3/2 zeta b) below {max(w2):.2e}")
    assert max(w1) < 0.1 and max(w2) < 0.1
    assert -3.3 < sv < -2.7, sv
    assert max(d1[-1], d2[-1] / 10.0**2) < 1e-4 * dv[-1]
    # the other Weyl function sees the m_1-blind perturbation: m_2 - zeta^2 ~ -eps/(3 zeta^3) (first variation, x^3)
    for zt in (6.0, 10.0):
        _, m2 = weyl(1j * zt**3, q1a, dq1a, b)
        ratio = (m2 - zt**2).real / (-eps / (3 * zt**3))
        print(f"   m_1-blind series at zeta = {zt}: m_2 - zeta^2 = {m2 - zt**2:.3e}, ratio to -eps/(3 zeta^3) = {ratio:.4f}")
        assert abs(ratio - 1) < 0.05
    # another ray: arg lam = pi/4, rate r(lam)
    rs, dd = [], []
    for zt in np.arange(4.0, 10.5, 1.0):
        lam = zt**3 * np.exp(1j * np.pi / 4)
        zeta = zeta_plus(lam)
        om = np.exp(2j * np.pi / 3)
        r = zeta.real - max((om * zeta).real, (om**2 * zeta).real)
        m1, _ = weyl(lam, q1a, dq1a, b)
        rs.append(r)
        dd.append(abs(m1 - zeta))
    sr = np.polyfit(rs, np.log(dd), 1)[0]
    print(f"   ray arg lam = pi/4: log|m_1 - zeta| against r(lam) has slope {sr:.3f} (exp(-r b) has -1)")
    assert sr < -0.8, sr
    print("   PASS")


def main() -> None:
    part_a()
    c1, c2 = part_b()
    part_c(c1, c2)
    print("\nALL PASS")


if __name__ == "__main__":
    sys.exit(main())
