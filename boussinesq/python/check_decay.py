"""Proposition IV.3.1 (prop:decay): Jost solutions and D(lambda) for coefficients that decay.

Jets v = (u, u', u'' + q_1 u / 2): H u = lam u is v' = (E - lam Y - (q_1/2) X - p Y) v, Lagrange form
B_0(v, w) = v_3 conj(w_1) - v_2 conj(w_2) + v_1 conj(w_3). psi is asymptotic to e^(zeta x) at -infinity, chi (at
conj(lam)) to e^(-conj(zeta) x) at +infinity, and D = B_0(psi, chi) / (3 zeta^2).

A. The decaying soliton of Proposition V.2.4 (c = 0, p_inf = 0): q_1 = 3 kappa^2 sech^2(kappa (x - a)),
   p = k_c q_1 with k_c = kappa / sqrt3. Prediction: D(lam) = (K - conj k_1) / (K - k_1), K = -i zeta_+(lam),
   k_1 = k_c + i kappa; one eigenvalue lam_b = -2 k_c (k_c^2 + kappa^2), where D = 0, with
   D'(lam_b) = -(i / (3 zeta^2)) int psi conj(chi) dx  (part (iv)).
B. The same soliton at real lam: T = conj(D) / D against the transmission factor (k - conj k_1)/(k - k_1) of the bounded
   solution e^(ikx)(k - k_c + i kappa tanh) of Proposition V.2.4, k the real cube root.
C. Coefficients that decay like x^-2 (integrable, not exponentially): D computed with the Volterra solutions started at
   -L and +L converges as L grows (differences of order 1/L),
   and |D - 1| |zeta| stays bounded at high energy (part (i)).
D. Analytic continuation (part (i), added 2026-12-18): for lam off the ray -i[0,
   infinity), zeta_plus continued (the principal cube root of -i lam,
   |arg| < pi/3) is strictly the root with the largest real part, so the Volterra series for psi and chi
   converge for integrable coefficients and D is analytic on C minus that ray. Tested (D1) on the soliton below the real
   axis against the closed form continued (it is analytic in zeta),
   and (D2) on the x^-2 coefficients of C below the axis: the values converge as L grows, like 1/L,
   as above the axis (for each fixed L the function is analytic anyway, so the
   content is the convergence), and the converged values satisfy Cauchy's formula on a circle around a real lam_0 that
   crosses the axis. On the cut two roots tie. The bound 1 holds on both lips, with different root choices.
"""

import numpy as np
from lax3 import zeta_plus
from scipy.integrate import solve_ivp

ROOT3 = np.sqrt(3.0)
E = np.array([[0, 1, 0], [0, 0, 1], [0, 0, 0]], dtype=complex)
X = np.array([[0, 0, 0], [1, 0, 0], [0, 1, 0]], dtype=complex)
Y = np.array([[0, 0, 0], [0, 0, 0], [1j, 0, 0]], dtype=complex)


def b0(v: np.ndarray, w: np.ndarray) -> complex:
    return complex(v[2] * np.conj(w[0]) - v[1] * np.conj(w[1]) + v[0] * np.conj(w[2]))


def jost(lam: complex, theta: complex, q1, p, start: float, end: float, dense: bool = False):
    """w = v e^(-theta x) for the solution with w -> (1, theta, theta^2) at x = start (start = -L or +L)."""
    def rhs(x, w):
        m = E - lam * Y - 0.5 * q1(x) * X - p(x) * Y - theta * np.eye(3)
        return m @ w
    w0 = np.array([1, theta, theta**2], dtype=complex)
    return solve_ivp(rhs, (start, end), w0, rtol=1e-11, atol=1e-13, method="DOP853", dense_output=dense)


def d_numeric(lam: complex, q1, p, length: float) -> complex:
    zeta = zeta_plus(lam)
    lam_bar = np.conj(lam)
    theta_chi = -np.conj(zeta)  # chi solves H chi = conj(lam) chi
    w_psi = jost(lam, zeta, q1, p, -length, 0.0).y[:, -1]
    w_chi = jost(lam_bar, theta_chi, q1, p, length, 0.0).y[:, -1]
    return b0(w_psi, w_chi) / (3 * zeta**2)  # at x = 0 the exponentials are 1


def part_a_b() -> None:
    kappa, a = 1.0, 0.3
    kc = kappa / ROOT3
    k1 = kc + 1j * kappa

    def q1(x):
        return 3 * kappa**2 / np.cosh(kappa * (x - a)) ** 2

    def p(x):
        return kc * q1(x)

    def d_exact(lam):
        kk = -1j * zeta_plus(lam)
        return (kk - np.conj(k1)) / (kk - k1)

    lam_b = -2 * kc * (kc**2 + kappa**2)
    print(f"A. decaying soliton, kappa = {kappa}, a = {a}: lam_b = {lam_b:.10f}")
    worst = 0.0
    for lam in [2 + 1j, -3 + 0.5j, 5j, 0.2 + 0.05j, 1.0, -1.0, 4.0, -7.0, 30.0, -0.3, lam_b + 0.1, lam_b - 0.1, lam_b]:
        dn, de = d_numeric(lam, q1, p, 40.0), d_exact(lam)
        worst = max(worst, abs(dn - de))
        print(f"   lam = {complex(lam):.4g}:  D numeric {dn:.10f}   formula {de:.10f}")
    print(f"   largest difference {worst:.1e}")
    assert worst < 1e-8

    # D'(lam_b) against -(i/(3 zeta^2)) int psi conj(chi)
    zeta = zeta_plus(lam_b)
    h = 1e-4
    dprime = (d_exact(lam_b + h) - d_exact(lam_b - h)) / (2 * h)
    length = 40.0
    sp_ = jost(lam_b, zeta, q1, p, -length, length, dense=True)
    sc = jost(lam_b, -np.conj(zeta), q1, p, length, -length, dense=True)
    x = np.linspace(-length, length, 400001)
    psi = sp_.sol(x)[0] * np.exp(zeta * x)
    chi = sc.sol(x)[0] * np.exp(-np.conj(zeta) * x)
    integral = np.trapezoid(psi * np.conj(chi), x)
    formula = -1j / (3 * zeta**2) * integral
    print(f"   D'(lam_b) = {dprime:.8f};  -(i/(3 zeta^2)) int psi conj(chi) = {formula:.8f}")
    assert abs(dprime - formula) < 1e-6 * abs(dprime)
    mid = np.abs(x) <= 5  # forward integration of psi to +40 amplifies rounding along the growing solution
    ratio = psi[200000] / chi[200000]
    assert np.max(np.abs((psi - ratio
                          * chi)[mid])) < 1e-8 * np.max(np.abs(psi[mid])), "psi = beta chi at the eigenvalue"
    print("   at lam_b, psi is a multiple of chi (square integrable eigenfunction).  PASS")

    print("B. real lam: T = conj(D)/D against the transmission factor of the explicit bounded solution")
    worst = 0.0
    for lam in [0.5, 2.0, -0.7, -3.0, 10.0]:
        dn = d_numeric(lam, q1, p, 40.0)
        k = np.cbrt(lam)
        t_explicit = (k - np.conj(k1)) / (k - k1)
        worst = max(worst, abs(np.conj(dn) / dn - t_explicit))
        print(f"   lam = {lam}: conj(D)/D = {np.conj(dn) / dn:.10f},  explicit {t_explicit:.10f},  |T| - 1 = {abs(t_explicit) - 1:.0e}")
    assert worst < 1e-8
    print("   PASS")


def part_c() -> None:
    def q1(x):
        return 2.0 / (1 + x**2)

    def p(x):
        return 1.5 / (1 + x**2) + 0.8 * x / (1 + x**2) ** 2

    print("C. q_1 = 2/(1+x^2), p = 1.5/(1+x^2) + 0.8 x/(1+x^2)^2 (integrable, not exponentially decaying)")
    for lam in [2 + 0.5j, 3.0, -5.0]:
        vals = {length: d_numeric(lam, q1, p, length) for length in (100.0, 200.0, 400.0, 800.0)}
        diffs = [abs(vals[2 * length] - vals[length]) for length in (100.0, 200.0, 400.0)]
        print(f"   lam = {complex(lam):.3g}: D(L=800) = {vals[800.0]:.8f}; |D(2L) - D(L)| for L = 100, 200, 400:"
              f" {diffs[0]:.1e} {diffs[1]:.1e} {diffs[2]:.1e}")
        assert diffs[2] < 0.7 * diffs[1] < 0.7**2 * diffs[0], "convergence in L"
    norm_q1, norm_p = 2 * np.pi, 2.5 * np.pi  # int q_1 = ||q_1||_1 = 2 pi; ||p||_1 < 1.5 pi + 0.8
    print("   high energy: |D - 1| times |zeta|, which tends to int q_1 / 3 = 2.094")
    for lam in [1e2, 1e3, 1e4, -1e4, 1e4j]:
        dn = d_numeric(lam, q1, p, 400.0)
        print(f"   lam = {complex(lam):.3g}: |D - 1| |zeta| = {abs(dn - 1) * abs(zeta_plus(lam)):.4f}")
        assert abs(dn - 1) * abs(zeta_plus(lam)) < norm_q1 + norm_p
    # the first term of log D = -int q_1 / (3 zeta) + ... (Proposition IV.2.1(v) for compact support)
    lam = 1e5
    dn = d_numeric(lam, q1, p, 400.0)
    first = -norm_q1 / (3 * zeta_plus(lam))
    print(f"   lam = 1e5: log D = {np.log(dn):.6f}, -int q_1 / (3 zeta) = {first:.6f}")
    assert abs(np.log(dn) - first) < 0.02 * abs(first)
    print("   PASS")


def part_d() -> None:
    kappa, a = 1.0, 0.3
    kc = kappa / ROOT3
    k1 = kc + 1j * kappa

    def q1s(x):
        return 3 * kappa**2 / np.cosh(kappa * (x - a)) ** 2

    def ps(x):
        return kc * q1s(x)

    print("D1. soliton below the real axis: Volterra D (zeta continued) against (K - conj k_1)/(K - k_1), K = -i zeta")
    worst = 0.0
    for lam in [2 - 0.5j, -3 - 0.4j, 1 - 1j, -2 - 1.5j, 0.3 - 0.05j, -0.25 - 0.02j, 0.4 - 2j]:
        zeta = zeta_plus(lam)
        assert abs(np.angle(zeta)) < np.pi / 3
        dn = d_numeric(lam, q1s, ps, 40.0)
        de = (-1j * zeta - np.conj(k1)) / (-1j * zeta - k1)
        worst = max(worst, abs(dn - de))
        print(f"   lam = {complex(lam):.4g}: arg zeta = {np.angle(zeta):+.3f}, D numeric {dn:.10f}, formula {de:.10f}")
    print(f"   largest difference {worst:.1e}")
    assert worst < 1e-8

    def q1(x):
        return 2.0 / (1 + x**2)

    def p(x):
        return 1.5 / (1 + x**2) + 0.8 * x / (1 + x**2) ** 2

    print("D2. x^-2 coefficients below the real axis: convergence in L")
    for lam in [3 - 0.5j, -5 - 1j, 2 - 2j]:
        vals = {length: d_numeric(lam, q1, p, length) for length in (100.0, 200.0, 400.0, 800.0)}
        diffs = [abs(vals[2 * length] - vals[length]) for length in (100.0, 200.0, 400.0)]
        print(f"   lam = {complex(lam):.3g}: D(L=800) = {vals[800.0]:.8f}; |D(2L) - D(L)| for L = 100, 200, 400:"
              f" {diffs[0]:.1e} {diffs[1]:.1e} {diffs[2]:.1e}")
        assert diffs[2] < 0.7 * diffs[1] < 0.7**2 * diffs[0], "convergence in L below the axis"
    # Cauchy's formula on a circle around lam_0 = 3 of radius 1, crossing the axis; L = 800 and Richardson in L
    lam0, rad, n = 3.0, 1.0, 32
    pts = lam0 + rad * np.exp(2j * np.pi * np.arange(n) / n)

    def d_rich(lam):
        return 2 * d_numeric(lam, q1, p, 800.0) - d_numeric(lam, q1, p, 400.0)  # error ~ 1/L removed to first order

    vals = np.array([d_rich(z) for z in pts])
    for target in [lam0, lam0 - 0.4j, lam0 + 0.3 - 0.6j]:
        cauchy = np.mean(vals * (pts - lam0) / (pts - target))
        direct = d_rich(target)
        print(f"   Cauchy integral at {complex(target):.3g}: {cauchy:.8f}, direct {direct:.8f}, difference {abs(cauchy - direct):.1e}")
        assert abs(cauchy - direct) < 1e-5
    print("   PASS")


def main() -> None:
    part_a_b()
    part_c()
    part_d()
    print("ALL PASS")


if __name__ == "__main__":
    main()
