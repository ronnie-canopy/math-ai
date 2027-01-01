"""Sum rules (Proposition IV.4.2): moments of log D(t + i0) against the constants of motion A_k.

For n >= 1 let w_n(t) = zeta_+(t)^n / t, with zeta_+(t) = |t|^(1/3) exp(-i pi sgn(t) / 6) on the real axis, and
    Gamma_n(R) = 6 i sum_{1 <= m < n} A_(m+3) sin(pi (n - m) / 6) / (m (n - m)) R^((n - m) / 3).
Statement (i):  int_{-R}^{R} w_n(t) log D(t + i0) dt - Gamma_n(R) -> i pi A_(n+3) / n, and A_(3j+3) = 0.
Statement (ii): for j >= 1, with the time delay tau = -2 pi xi_K' and the eigenvalues lam_i,
    sum_i lam_i^j = lim [ -(1/2pi) int_{-R}^{R} t^j tau dt - R^j xi_K(R) + (-R)^j xi_K(-R) + (j/pi) Im(i^j
    Gamma_(3j)(R)) ].

A. The decaying soliton of Proposition V.2.4 (kappa = 1, c = p_inf = 0), D = (K - conj k1)/(K - k1), K = -i zeta_+,
   with A_(m+3) = -2 i^(m+1) Im(k1^m), in 20-digit mpmath: (i) for n = 1..7, with all terms of the series subtracted;
   (ii) for j = 1..4 against lam_b^j; and the real form of (i) for n = 1, which gives (1/3) int q_1.
   Numerical traps: k1^3 is real only to the working precision, so Im(D'/D) has a spurious Lorentzian of mass pi at
   lam_b; the time delay is integrated with a gap of 2e-9 around lam_b (it is bounded there).
B. The pair of bumps of check_scattering.py (support [-1.5, 1.5], no eigenvalue), D from the differential equation
   alone, Gauss panels in k = lam^(1/3) up to |k| = 40 (R = 64000), refined geometrically towards k = 0 (log D has a
   logarithmic singularity there): (i) for n = 1..5 with A_4, A_5, A_7, A_8 from the integrals of q_1, p, q_1 p,
   q_1^3, p^2, q_1'^2. The error is the first unknown term, O(R^((n - 7)/3)).
C. Statement (ii) with an embedded eigenvalue and compact support:
   the coefficients of Proposition 2.3 with an eigenvalue at lam_0 = -8 (check_embedded.Prescribed, support [-3/2,
   3/2]); exactly one eigenvalue by the Levinson count. xi_K' = Im(D'/D) / pi with D' exact, from the lam-derivative of
   the solution integrated with it (a fourth-order difference quotient of D has relative error 1e-8 at |lam| = 5e4,
   which left a floor of 3e-5 in j = 1). j = 1 with the series through A_8 subtracted (remainder O(R^(-4/3))); j = 2,
   whose remainder c R^(-1/3) + ... comes from A_10, A_11 (not computed), by a least-squares fit in R^(-1/3), R^(-2/3),
   R^(-1) over seven cut-offs.
Run from python. About 3 minutes (part C uses all cores).
"""

from functools import cache

import julia_transfer as jt
import numpy as np
from check_embedded import Prescribed
from check_scattering import (
    A_SUPPORT,
    POT,
    continuous_variation,
    gauss_panels,
    jost,
    moments,
    phase_on_line,
)
from lax3 import rhs, zeta_plus
from mpmath import mp
from parallel import pmap
from scipy.integrate import solve_ivp

mp.dps = 20
KAP = mp.mpf(1)
KC = KAP / mp.sqrt(3)
K1 = KC + 1j * KAP
LAM_B = mp.re(K1**3)


def zp(t):
    return mp.power(-1j * mp.mpf(t), mp.mpf(1) / 3)


def log_d(t):
    """log D(t + i0) on the real axis, the branch that tends to 0 at infinity (jump -i pi at lam_b)."""
    kk = -1j * zp(t)
    v = mp.log(kk - mp.conj(K1)) - mp.log(kk - K1)
    return v - 2j * mp.pi if LAM_B < t < -LAM_B else v  # the principal logarithms jump at lam_b and at -lam_b


def a_sol(m: int):
    """A_(m+3) for the soliton, from log D = sum_m 2 i Im(k1^m) / (m K^m)."""
    return -2 * 1j ** (m + 1) * mp.im(K1**m)


def gamma_terms(n: int, r, a, ms) -> complex:
    """Gamma_n(R) when ms = range(1, n); with m > n the decaying terms of the series as well."""
    return sum(6j * a(m) * mp.sin(mp.pi * (n - m) / 6) / (m * (n - m)) * r ** (mp.mpf(n - m) / 3) for m in ms if m != n)


def part_a() -> None:
    print("== A: the decaying soliton (exact closed form)")
    for t in (mp.mpf(-500), mp.mpf(500)):  # the branch of log_d against the series at large |t|
        series = sum(-a_sol(m) / m * zp(t) ** (-m) for m in range(1, 200))
        assert abs(log_d(t) - series) < 1e-18
    for m in (3, 6, 9):
        assert abs(a_sol(m)) < 1e-18, "A_(3j+3) = 0"
    r = mp.mpf(1e4)
    pts = [-r, -1e3, -30, -3, LAM_B, -0.1, 0, 0.1, 3, 30, 1e3, r]
    for n in range(1, 8):
        integral = mp.quad(lambda t, n=n: zp(t) ** n * log_d(t) / t, pts, maxdegree=10)
        err = abs(integral - gamma_terms(n, r, a_sol, range(1, 60)) - 1j * mp.pi * a_sol(n) / n)
        print(f"   (i) n = {n}: i pi A_(n+3)/n = {mp.nstr(1j * mp.pi * a_sol(n) / n, 10)}, error {mp.nstr(err, 2)}")
        assert err < 1e-7

    def xi(t):
        return mp.im(log_d(t)) / mp.pi

    def tau(t):
        kk = -1j * zp(t)
        return -2 * mp.im(kk / (3 * t) * (1 / (kk - mp.conj(K1)) - 1 / (kk - K1)))

    gap, r = mp.mpf("1e-9"), mp.mpf(1e3)
    for j in (1, 2, 3, 4):
        def f(t, j=j):
            return t**j * tau(t)
        integral = mp.quad(f, [-r, -30, -3, LAM_B - gap]) + mp.quad(f, [LAM_B + gap, -0.1, 0, 0.1, 3, 30, r])
        total = (-integral / (2 * mp.pi) - r**j * xi(r) + (-r) ** j * xi(-r)
                 + j / mp.pi * mp.im(1j**j * gamma_terms(3 * j, r, a_sol, range(1, 60))))
        print(f"   (ii) j = {j}: sum rule {mp.nstr(total, 12)}, lam_b^j = {mp.nstr(LAM_B**j, 12)}")
        assert abs(total - LAM_B**j) < 1e-8
    r = mp.mpf(1e6)
    pts = [-r, -1e3, -30, -3, LAM_B, -0.1, 0, 0.1, 3, 30, 1e3, r]

    def real_form(t):
        return abs(t) ** (-mp.mpf(2) / 3) * (mp.sqrt(3) / 2 * mp.sign(t) * xi(t) - mp.re(log_d(t)) / (2 * mp.pi))

    value = mp.quad(real_form, pts)
    print(f"   n = 1, real form: int |t|^(-2/3) ((sqrt3/2) sgn xi_K - log|D|/(2 pi)) dt = {mp.nstr(value, 10)},"
          f" (1/3) int q_1 = {mp.nstr(2 * KAP, 10)}")
    assert abs(value - 2 * KAP) < 1e-7


def part_b() -> None:
    print("== B: compact support, D from the differential equation")
    i_q, i_p, i_qp, i_8 = moments()
    a = {1: i_q / 3, 2: 2j * i_p / 3, 3: 0.0, 4: 4j * i_qp / 9, 5: -5 * i_8}
    big = 40.0
    edges = np.concatenate([[0.0], np.geomspace(1e-9, 0.125, 25), np.linspace(0.25, 2.0, 15), np.linspace(2.25, 4.0, 8),
                            np.arange(5.0, big + 0.5)])
    kp, wp = gauss_panels(edges=edges, order=12)
    ks, w = np.concatenate([-kp[::-1], kp]), np.concatenate([wp[::-1], wp])
    d, phase = phase_on_line(ks=ks, pot=POT, eigenvalues=())
    arg_z2 = -np.pi / 3 * np.sign(ks)
    logd = np.log(np.abs(d)) + 1j * (phase - phase[-1] + np.angle(d[-1]) - (arg_z2 - arg_z2[-1]))
    r = big**3
    bounds = {1: 1e-7, 2: 1e-6, 3: 1e-5, 4: 5e-4, 5: 2e-2}  # the first unknown term, O(R^((n - 7)/3))
    for n in range(1, 6):
        weight = 3 * np.abs(ks) ** n * np.exp(-1j * np.pi * n * np.sign(ks) / 6) / ks
        integral = complex(np.sum(w * weight * logd))
        grow = sum(6j * a[m] * np.sin(np.pi * (n - m) / 6) / (m * (n - m)) * r ** ((n - m) / 3) for m in a if m != n)
        err = abs(integral - grow - 1j * np.pi * a[n] / n)
        print(f"   (i) n = {n}: i pi A_(n+3)/n = {1j * np.pi * a[n] / n:.8f}, error {err:.1e} (R = {r:.0f})")
        assert err < bounds[n]


LAM0_C: float = -8.0


@cache
def potential_c():
    return Prescribed(lam0=LAM0_C, b_s=0.0, b_t=0.0).potential()


def d_and_derivative(lam: float, pot) -> tuple[complex, complex]:
    """D(lam) and D'(lam) for support [-a, a]: psi and d psi / d lam integrated together (L_3 psi_l = z psi_l - i
    psi). The Julia backend has no joint integration: there both come from Cauchy's formula on a small circle."""
    if jt.equation(pot) is not None:
        turn = np.exp(2j * np.pi * np.arange(12) / 12)
        r = 0.05 * abs(lam)  # D is analytic within abs(lam)
        vals = np.array([jost(lam=lam + r * t, pot=pot)[0] for t in turn])
        return complex(np.mean(vals)), complex(np.mean(vals / turn) / r)
    zeta = zeta_plus(lam)
    dz = -1j / (3 * zeta**2)  # d zeta / d lam, from zeta^3 = -i lam

    def f(x: float, v: np.ndarray) -> np.ndarray:
        fa = rhs(x, v[:3], -1j * lam, pot)
        fb = rhs(x, v[3:], -1j * lam, pot) + np.array([0, 0, -1j * v[0]])
        return np.concatenate([fa, fb])

    v0 = np.array([1, zeta, zeta**2, 0, dz, 2 * zeta * dz], dtype=complex)
    s = solve_ivp(f, (-A_SUPPORT, A_SUPPORT), v0, rtol=1e-12, atol=1e-14, method="DOP853")
    e, de = s.y[:3, -1], s.y[3:, -1]
    num = e[2] + zeta * e[1] + zeta**2 * e[0]
    dnum = de[2] + zeta * de[1] + zeta**2 * de[0] + dz * (e[1] + 2 * zeta * e[0])
    ex = np.exp(-2 * A_SUPPORT * zeta)
    d = num / (3 * zeta**2) * ex
    dd = (dnum / (3 * zeta**2) - 2 * num * dz / (3 * zeta**3) - 2 * A_SUPPORT * dz * num / (3 * zeta**2)) * ex
    return complex(d), complex(dd)


def xi_prime_c(k: float) -> float:
    d, dd = d_and_derivative(float(k) ** 3, potential_c())
    return float((dd / d).imag / np.pi)


def part_c() -> None:
    print("== C: (ii) with an embedded eigenvalue at lam_0 = -8, compact support")
    case = Prescribed(lam0=LAM0_C, b_s=0.0, b_t=0.0)
    pot = case.potential()
    for lam in (-8.5, 30.0, 2 + 1j):  # D from the joint integration against D alone
        assert abs(d_and_derivative(lam, pot)[0] - jost(lam=lam, pot=pot)[0]) < 1e-9
    count = continuous_variation(ks=np.concatenate([np.linspace(-16, -0.01, 200), np.linspace(0.01, 16, 200)]), pot=pot,
                                 eigenvalues=(LAM0_C,)) / np.pi + 2 / 3
    print(f"   number of eigenvalues by the Levinson count: {count:.9f}")
    assert abs(count - 1) < 1e-6
    x = np.linspace(-A_SUPPORT, A_SUPPORT, 40001)
    h = float(x[1] - x[0])
    vq, vdq, vp = (np.array([f(float(t)) for t in x]) for f in (case.q1, case.dq1, case.p))
    i_q, i_p, i_qp, i_8 = (float(np.sum(v) * h) for v in (vq, vp, vq * vp, vq**3 / 81 + vp**2 / 9 - vdq**2 / 108))
    a = {1: i_q / 3, 2: 2j * i_p / 3, 3: 0.0, 4: 4j * i_qp / 9, 5: -5 * i_8}
    side = np.unique(np.concatenate([[0.0], np.geomspace(1e-6, 0.125, 14), np.linspace(0.25, 4.0, 16),
                                     np.arange(4.5, 40.25, 0.5)]))  # an edge at k = -2, the eigenvalue
    ks, w = gauss_panels(edges=np.concatenate([-side[::-1], side[1:]]), order=10)
    xp = pmap(xi_prime_c, ks)
    lams, dt = ks**3, 3 * ks**2 * w
    cuts = (10.0, 12.5, 16.0, 20.0, 25.0, 32.0, 40.0)
    values: dict[int, list[float]] = {1: [], 2: []}
    for big in cuts:
        r = big**3
        inside = np.abs(ks) <= big
        xi_r, xi_mr = (np.angle(jost(lam=s * r, pot=pot)[0]) / np.pi for s in (1.0, -1.0))
        for j in (1, 2):
            counter = sum(6j * a[m] * np.sin(np.pi * (3 * j - m) / 6) / (m * (3 * j - m)) * r ** ((3 * j - m) / 3)
                          for m in a if m != 3 * j)
            values[j].append(float(np.sum((lams**j * xp * dt)[inside]) - r**j * xi_r + (-r) ** j * xi_mr
                                   + j / np.pi * (1j**j * counter).imag))
    for big, v in zip(cuts, values[1], strict=True):
        print(f"   j = 1, R = {big:4.1f}^3: {v:.10f}  (lam_0 = -8, error {v - LAM0_C:.1e})")
    assert abs(values[1][-1] - LAM0_C) < 1e-6 and abs(values[1][0] - LAM0_C) > abs(values[1][-1] - LAM0_C)
    u = np.array(cuts) ** -1.0  # R^(-1/3) = 1 / K
    fit = np.linalg.lstsq(np.vstack([np.ones_like(u), u, u**2, u**3]).T, np.array(values[2]), rcond=None)[0]
    print(f"   j = 2: values {[round(v, 4) for v in values[2]]}; fit in powers of R^(-1/3): limit {fit[0]:.5f} (lam_0^2 = 64)")
    assert abs(fit[0] - LAM0_C**2) < 0.05


def main() -> None:
    part_a()
    part_b()
    part_c()
    print("ALL PASS")


if __name__ == "__main__":
    main()
