"""Proposition IV.3.2 (prop:expdecay): coefficients that decay exponentially with all their derivatives.

A. Exact (sympy), the decaying soliton of Proposition V.2.4 with c = p_inf = 0 (k_c = kappa/sqrt3):
   q_1 = 3 kappa^2 sech^2(kappa x), p = k_c q_1, D = (K - conj k_1)/(K - k_1), K = -i zeta, k_1 = k_c + i kappa.
   (a) the trace formula: int (G_H - G_0) dx = -D'/D, with G_H from Proposition V.2.4(ii);
   (b) the expansion of log D through zeta^-5 against -sum A_k zeta^(3-k)/(k-3) with A_k = int a_k dx
       (the formula written out in Proposition IV.2.1(v));
   (c) n(zeta) = 3 zeta^2 D is analytic at zeta = 0 with a zero of order m = 2, so the jump of xi_K at 0 is 0;
       N = 1 eigenvalue; the Levinson count: the total change of arg D over the intervals is pi (N - (2 - m)/3) = pi;
   (d) the time delay at real lam: int (|phi|^2 - |lam|^(-2/3)/3) dx = d arg T / d lam with B(phi, phi) = -1.
B. Numerical, coefficients without closed forms: q_1 = 2 sech^2 x, p = sech x tanh x + (1/2) sech^2(x - 1).
   (a) n(zeta) from Volterra solutions in the free jets near zeta = 0 (both sides of the sector) is analytic:
       its values on a small circle reproduce it inside by Cauchy's formula; m = order of the zero at 0;
   (b) the count: the change of arg D along the real axis gives N = (number of eigenvalues) = integer, consistent with
       (2 - m)/3 at zero;
   (c) log D at large lam against the expansion through zeta^-5 with A_k = int a_k dx by quadrature.
"""

from functools import cache

import julia_transfer as jt
import numpy as np
import sympy as sp
from scipy.integrate import quad, solve_ivp

ROOT3 = np.sqrt(3.0)


def part_a() -> None:
    x = sp.Symbol("x", real=True)
    kap = sp.Symbol("kappa", positive=True)
    kk = sp.Symbol("K")  # K = -i zeta, Lambda(K) = K^3 = lambda
    kc = kap / sp.sqrt(3)
    k1 = kc + sp.I * kap
    q1 = 3 * kap**2 * sp.sech(kap * x) ** 2
    p = kc * q1
    dfun = (kk - (kc - sp.I * kap)) / (kk - k1)

    def integ(f):
        # f is a polynomial in t = tanh(kappa x) (sech^2 = 1 - t^2), integrated with dx = dt / (kappa (1 - t^2))
        t, s = sp.symbols("t s")
        g = sp.expand(f.subs({sp.sech(kap * x): s, sp.tanh(kap * x): t}))
        assert not g.has(x)
        g = sp.expand(g.subs(s, sp.sqrt(1 - t**2)))
        g = sp.cancel(g / (kap * (1 - t**2)))
        assert g.is_polynomial(t), g
        return sp.simplify(sp.integrate(g, (t, -1, 1)))
    # (a) trace formula; G_H - G_0 = (i / Lambda'(K)) kappa^2 sech^2 / ((K - k_c)^2 + kappa^2), Lambda' = 3K^2
    integral = sp.I / (3 * kk**2) * kap**2 * integ(sp.sech(kap * x) ** 2) / ((kk - kc) ** 2 + kap**2)
    minus_dlog = -sp.diff(sp.log(dfun), kk) / (3 * kk**2)  # d/dlambda = (1/(3K^2)) d/dK
    assert sp.cancel(sp.together(integral - minus_dlog)) == 0
    print("A(a). int (G_H - G_0) dx = -D'/D, exactly")

    # (b) expansion of log D in zeta = i K
    zeta = sp.Symbol("zeta")
    u = sp.Symbol("u")  # u = 1/zeta
    logd = sp.log(dfun.subs(kk, -sp.I / u))
    ser = sp.series(logd, u, 0, 6).removeO()

    i_q1, i_p, i_q1p = integ(q1), integ(p), integ(q1 * p)
    i_c5 = integ(q1**3 / 81 + p**2 / 9 - sp.diff(q1, x) ** 2 / 108)
    pred = -i_q1 / 3 * u - sp.I * i_p / 3 * u**2 - sp.I * i_q1p / 9 * u**4 + i_c5 * u**5
    diff = sp.simplify(sp.expand(ser - pred))
    assert diff == 0, diff
    print("A(b). log D = -int q1/(3 zeta) - i int p/(3 zeta^2) - i int q1 p/(9 zeta^4) + (...) zeta^-5, exactly")
    del zeta

    # (c) n(zeta) at zeta = 0: D(0) = conj(k1)/k1 != 0, so n = 3 zeta^2 D has a zero of order m = 2
    d0 = sp.simplify(dfun.subs(kk, 0))
    assert sp.simplify(sp.Abs(d0) - 1) == 0 and d0 != 0
    # arg D along the real axis: for real lam the root K = -i zeta_+(lam) is K = |lam|^(1/3) e^(-i pi/3) (lam>0)
    # and |lam|^(1/3) e^(-2 i pi/3) (lam<0); total change over the intervals of Sigma' = R minus {0, lam_b}
    kv, kcv = 1.0, 1 / ROOT3
    k1v = kcv + 1j * kv
    lam_b = -2 * kcv * (kcv**2 + kv**2)

    def dval(lam):
        r = abs(lam) ** (1 / 3)
        kkv = r * np.exp(-2j * np.pi / 3) if lam > 0 else r * np.exp(-1j * np.pi / 3)  # K = -i zeta_+
        return (kkv - np.conj(k1v)) / (kkv - k1v)

    total = 0.0
    eps, e0, big = 1e-9, 1e-18, 1e18  # xi_K moves like |lam|^(1/3) near 0 and like |lam|^(-1/3) at infinity
    for a, b in ((-big, lam_b - eps), (lam_b + eps, -e0), (e0, big)):
        grid = np.concatenate([-np.logspace(np.log10(-a), np.log10(-b), 20001)] if b < 0 else
                              [np.logspace(np.log10(a), np.log10(b), 20001)])
        ang = np.unwrap(np.angle([dval(v) for v in grid]))
        total += ang[-1] - ang[0]
    n_eig, m = 1, 2
    print(f"A(c). n(0) = 0 to order m = 2 (D(0) = {complex(sp.N(d0)):.6f}); total change of arg D over Sigma' = "
          f"{total / np.pi:.6f} pi; predicted (N - (2 - m)/3) pi = {n_eig - (2 - m) / 3:.6f} pi")
    assert abs(total / np.pi - (n_eig - (2 - m) / 3)) < 1e-4

    # (d) time delay at real lam > 0: phi = e^{ikx}(k - k_c + i kappa tanh) with the real root k of k^3 = lam
    for lam in (0.7, 3.0, -2.0):
        k = np.cbrt(lam)

        def b_form(xx, k=k):
            t = np.tanh(xx)
            u0 = k - kcv + 1j * t
            du = 1j * k * u0 + 1j * (1 - t**2)
            ddu = 1j * k * du + 1j * (1j * k * (1 - t**2) - 2 * t * (1 - t**2))
            q = 3 / np.cosh(xx) ** 2
            return (2 * (ddu * np.conj(u0)).real - abs(du) ** 2 + q * abs(u0) ** 2)
        bphi = b_form(0.3)
        assert abs(b_form(-1.7) - bphi) < 1e-12 and bphi < 0

        def integrand(xx, k=k, bphi=bphi, lam=lam):
            return ((k - kcv) ** 2 + np.tanh(xx) ** 2) / abs(bphi) - abs(lam) ** (-2 / 3) / 3
        lhs = quad(integrand, -60, 60, limit=400)[0]
        h = 1e-5

        def argt(lv):
            return -2 * np.angle(dval(lv))  # T = conj(D)/D
        rhs = (argt(lam + h) - argt(lam - h)) / (2 * h)
        print(f"A(d). lam = {lam}: int (|phi|^2 - |lam|^(-2/3)/3) = {lhs:.10f};  d arg T/d lam = {rhs:.10f}")
        assert abs(lhs - rhs) < 1e-7
    print("   PASS")


# ---------------------------------------------------------------- B: numerical example
def q1f(x):
    return 2 / np.cosh(x) ** 2


def pf(x):
    return np.tanh(x) / np.cosh(x) + 0.5 / np.cosh(x - 1) ** 2


EM = np.array([[0, 1, 0], [0, 0, 1], [0, 0, 0]], dtype=complex)
XM = np.array([[0, 0, 0], [1, 0, 0], [0, 1, 0]], dtype=complex)
YM = np.array([[0, 0, 0], [0, 0, 0], [1j, 0, 0]], dtype=complex)


@cache
def equation() -> jt.Table:
    """The coefficients of the third derivative -i (lam + p) u - q u' - q' u / 2 on [-40, 40]."""
    def row(x):
        return -1j * pf(x) + 2 * np.tanh(x) / np.cosh(x) ** 2, -q1f(x), 0.0
    return jt.table(row, -40.0, 40.0, 160)


def jet_at_zero(zeta: complex, lam: complex, theta: complex, start: float) -> np.ndarray:
    """w = v e^(-theta x) at x = 0 for the solution of H u = lam u with w = e(theta) at x = start (canonical jets)."""
    def rhs(x, w):
        return (EM - lam * YM - 0.5 * q1f(x) * XM - pf(x) * YM - theta * np.eye(3)) @ w
    w0 = np.array([1, theta, theta**2], dtype=complex)
    if jt.ENABLED:  # the plain jet, in short steps: w = v e^(-theta x), and u'' + q u / 2 is canonical
        grid = np.linspace(start, 0.0, int(abs(start) * (1 + abs(theta))) + 1)
        jets, logs = jt.line(equation(), lam, w0, grid, rtol=1e-12)
        u = jets[-1] / jets[-1, 0] * np.exp(np.sum(logs - theta * np.diff(grid)))
        return u + np.array([0, 0, q1f(0.0) / 2 * u[0]])
    return solve_ivp(rhs, (start, 0.0), w0, rtol=1e-12, atol=1e-14, method="DOP853").y[:, -1]


def n_of_zeta(zeta: complex, length: float = 40.0) -> complex:
    """n = 3 zeta^2 D = B_0(psi, chi) at x = 0, psi ~ e^(zeta x) at -inf, chi ~ e^(-conj(zeta) x) at +inf,
    lam = i zeta^3."""
    lam = 1j * zeta**3
    wpsi = jet_at_zero(zeta, lam, zeta, -length)
    wchi = jet_at_zero(np.conj(zeta), np.conj(lam), -np.conj(zeta), length)
    return complex(wpsi[2] * np.conj(wchi[0]) - wpsi[1] * np.conj(wchi[1]) + wpsi[0] * np.conj(wchi[2]))


def part_b() -> None:
    # (a) analyticity near 0 (the decay rate is 1, so |zeta| < 1/2 is inside the disc of the proof): Cauchy's formula
    r = 0.3
    ts = np.linspace(0, 2 * np.pi, 129)[:-1]
    circle = r * np.exp(1j * ts)
    vals = np.array([n_of_zeta(z, length=30.0) for z in circle])
    worst = 0.0
    for z0 in (0.1, -0.12j, 0.05 + 0.08j):
        cauchy = np.mean(vals * circle / (circle - z0))
        worst = max(worst, abs(cauchy - n_of_zeta(z0, length=30.0)))
    coeffs = [np.mean(vals * circle ** (-j)) for j in range(4)]  # Taylor coefficients
    m = next(j for j, c in enumerate(coeffs) if abs(c) > 1e-8)
    print(f"B(a). n(zeta) on |zeta| = 0.3 reproduces n inside by Cauchy's formula to {worst:.1e};"
          f" Taylor coefficients {', '.join(f'{abs(c):.2e}' for c in coeffs)}; order of the zero at 0: m = {m}")
    assert worst < 1e-8

    # (b) count: change of arg D = arg n - 2 arg zeta along the real axis, from -inf to +inf
    def dreal(lam):
        z = -1j * lam
        zeta = abs(z) ** (1 / 3) * np.exp(1j * np.angle(z) / 3)
        return n_of_zeta(zeta) / (3 * zeta**2)
    big, small = 1e3, 1e-9
    neg = -np.logspace(np.log10(big), np.log10(small), 2500)
    pos = np.logspace(np.log10(small), np.log10(big), 2500)
    dn = np.array([dreal(v) for v in neg])
    dp = np.array([dreal(v) for v in pos])
    assert np.min(np.abs(np.concatenate([dn, dp]))) > 1e-3, "no eigenvalue on the grid"
    change = (np.unwrap(np.angle(dn))[-1] - np.unwrap(np.angle(dn))[0]
              + np.unwrap(np.angle(dp))[-1] - np.unwrap(np.angle(dp))[0]) / np.pi
    # tails from the expansion of xi_K at infinity (Proposition IV.2.2(v)): changes xi(-big) - 0 and 0 - xi(big)
    i_q1 = quad(q1f, -50, 50, limit=500)[0]
    i_p = quad(pf, -50, 50, limit=500)[0]

    def xi_inf(t):
        return -np.sign(t) * i_q1 / (6 * np.pi) * abs(t) ** (-1 / 3) - i_p / (6 * np.pi) * abs(t) ** (-2 / 3)
    tails = xi_inf(-big) - xi_inf(big)
    xi_check = np.angle(dp[-1]) / np.pi
    n_eig = change + tails + (2 - m) / 3
    print(f"B(b). xi_K(1e3) = {xi_check:.5f} against the expansion {xi_inf(big):.5f}; change of xi_K over"
          f" [-1e3, -1e-9] and [1e-9, 1e3] = {change:.5f}, tails {tails:.5f}; so N = {n_eig:.5f}")
    assert abs(xi_check - xi_inf(big)) < 2e-3
    assert abs(n_eig - round(n_eig)) < 0.01

    # (c) expansion at large lam
    def integ(f):
        return quad(f, -50, 50, limit=500, epsabs=1e-13)[0]
    h = 1e-4

    def dq1(x):
        return (q1f(x + h) - q1f(x - h)) / (2 * h)
    i_q1, i_p, i_q1p = integ(q1f), integ(pf), integ(lambda x: q1f(x) * pf(x))
    i_c5 = integ(lambda x: q1f(x) ** 3 / 81 + pf(x) ** 2 / 9 - dq1(x) ** 2 / 108)
    for lam in (2e3, -2e3, 2e3j, 2e4):
        z = -1j * lam
        zeta = abs(z) ** (1 / 3) * np.exp(1j * np.angle(z) / 3)
        logd = np.log(n_of_zeta(zeta) / (3 * zeta**2))
        pred = -i_q1 / (3 * zeta) - 1j * i_p / (3 * zeta**2) - 1j * i_q1p / (9 * zeta**4) + i_c5 / zeta**5
        print(f"B(c). lam = {lam:.3g}: (log D - expansion) |zeta|^6 = {abs(logd - pred) * abs(zeta) ** 6:.3f}")
        assert abs(logd - pred) * abs(zeta) ** 6 < 5
    print("   PASS")


def main() -> None:
    part_a()
    part_b()
    print("ALL PASS")


if __name__ == "__main__":
    main()
