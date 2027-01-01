"""The Thouless formula at every real energy (Proposition III.2.3).

For an ergodic family and complex lam let Phi(x, lam) be the transfer matrix of the jets (u, u', u'') and
    T(lam) = lim (1/x) E log max(|Phi(x, lam)|, |Phi(x, lam)^-1|) = max(gamma_1, -gamma_3)   (Lyapunov exponents).
Proposition III.2.3: T is subharmonic, T(conj lam) = T(lam) (Lagrange identity),
T = Re w on the upper half plane and T = gamma
(the exponent of Proposition III.2.2) on the real axis; so T = c + int (log|t - lam| - log|t - i|) d nu(t) everywhere,
and gamma(lam) = lim Re w(lam + i eps), decreasing, at every real lam.
The method is that of Craig and Simon (Duke Math. J. 50, 1983), Theorems 2.1 and 4.2, for Schroedinger operators;
the new point is the max with the inverse, since gamma_1 alone is not symmetric under lam -> conj lam for H
(gamma_1(conj lam) = -gamma_3(lam)).

 A. Exact (sympy, general q_1(x), p(x)): A(conj lam)^* B + B' + B A(lam) = 0 for the matrix A of the equation in jets
    and the matrix B of the Lagrange form; so Phi(x, conj lam)^* B(x) Phi(x, lam) = B(0).
 B. Periodic coefficients (Proposition II.4.1, the known case: gamma = Re w(lam + i0) there):
    T from the Floquet multipliers, T(conj z) = T(z), T = log of the largest multiplier on the upper half plane,
    T(E + i eps) decreasing to T(E) = gamma(E), at energies with gamma > 0 and with gamma = 0.
 C. Quasi-periodic coefficients of `check_ergodic.py` (beta = sqrt 2, no closed form):
    T(E + i eps) and T(E - i eps) by QR steps along one orbit,
    Re w(E + i eps) from the Weyl solution (`check_ergodic.orbit`, a different method), and the limit
    eps -> 0 against gamma(E) by QR at real E; also for the shifted family with small measured growth near 0.
"""

import julia_transfer as jt
import numpy as np
import sympy as sp
from check_ergodic import BETA, make_pot, orbit
from lax3 import rhs
from parallel import pmap
from scipy.integrate import solve_ivp

TWO_PI = 2 * np.pi
EPS = (0.4, 0.2, 0.1, 0.05, 0.02)


def part_a() -> None:
    print("== A: the Lagrange identity at lam and conj lam (exact)")
    a, b, q1, q1x, p = sp.symbols("a b q1 q1x p", real=True)  # the values of q_1, q_1,x, p at a point
    lam = a + sp.I * b

    def jets_matrix(l: sp.Expr) -> sp.Matrix:  # u''' = (-i l - i p - q_1,x / 2) u - q_1 u'
        return sp.Matrix([[0, 1, 0], [0, 0, 1], [-sp.I * l - sp.I * p - q1x / 2, -q1, 0]])

    bmat = sp.Matrix([[q1, 0, 1], [0, -1, 0], [1, 0, 0]])
    dbmat = sp.Matrix([[q1x, 0, 0], [0, 0, 0], [0, 0, 0]])
    lhs = jets_matrix(sp.conjugate(lam)).H * bmat + dbmat + bmat * jets_matrix(lam)
    assert sp.simplify(lhs) == sp.zeros(3, 3)
    same = jets_matrix(lam).H * bmat + dbmat + bmat * jets_matrix(lam)
    assert sp.simplify(same - sp.diag(2 * b, 0, 0)) == sp.zeros(3, 3)  # at the same lam: the term 2 Im(lam) |u|^2
    print("   A(conj lam)^* B + B' + B A(lam) = 0 identically: |Phi(lam)^-1| and |Phi(conj lam)| are comparable,"
          " so T(conj lam) = T(lam)")


# ---------------------------------------------------------------- periodic
def periodic_pot(amp: float = 1.0, shift: float = 0.0):
    def q1(x):
        return shift + amp * (2 * np.cos(TWO_PI * x) + 1.5 * np.sin(2 * TWO_PI * x))

    def dq1(x):
        return amp * (-2 * TWO_PI * np.sin(TWO_PI * x) + 3 * TWO_PI * np.cos(2 * TWO_PI * x))

    def p(x):
        return amp * (np.sin(TWO_PI * x) + 0.7 * np.cos(2 * TWO_PI * x + 0.3))
    return jt.attach((q1, dq1, p, None), (TWO_PI, 2 * TWO_PI))


def monodromy_t(z: complex, amp: float = 1.0, shift: float = 0.0) -> tuple[float, float]:
    """(T(z), log of the largest |multiplier|) for the period-one coefficients."""
    pot, one = periodic_pot(amp, shift), np.eye(3, dtype=complex)
    if (eq := jt.equation(pot)) is not None:
        mono = jt.step(eq, z, one, 0.0, 1.0, rtol=1e-12)
    else:
        mono = solve_ivp(rhs, (0.0, 1.0), one.ravel(), args=(-1j * z, pot), rtol=1e-12, atol=1e-14,
                         method="DOP853").y[:, -1].reshape(3, 3)
    mods = np.abs(np.linalg.eigvals(mono))
    return float(max(np.log(mods.max()), -np.log(mods.min()))), float(np.log(mods.max()))


def part_b() -> None:
    print("\n== B: periodic coefficients, T from the Floquet multipliers")
    worst_sym = 0.0
    cases = [(e, 1.0, 0.0) for e in (-30.0, -12.0, -3.0, 0.7, 4.0, 15.0, 40.0)] + [(e, 0.3, 12.0)
                                                                                   for e in (-6.0, 2.0, 9.0)]
    for e, amp, shift in cases:
        t0 = monodromy_t(e, amp, shift)[0]
        ts = []
        for eps in EPS + (0.005, 0.001):
            up, top = monodromy_t(e + 1j * eps, amp, shift)
            down = monodromy_t(e - 1j * eps, amp, shift)[0]
            worst_sym = max(worst_sym, abs(up - down))
            assert abs(up - top) < 1e-12  # on the upper half plane T is the growth of the Weyl solution
            ts.append(up)
        ts = np.array(ts)
        tag = "" if amp == 1.0 else " (q_1 + 12, x 0.3)"
        print(f"   E = {e:6.1f}{tag}: gamma(E) = {t0:.6f};  T(E + i eps) - gamma(E) for eps = 0.4 ... 0.001:"
              f" {np.array2string(ts - t0, precision=2, max_line_width=200, floatmode="maxprec_equal")}")
        assert np.all(np.diff(ts) <= 1e-12) and abs(ts[-1] - t0) < 5e-3
    print(f"   |T(E + i eps) - T(E - i eps)| <= {worst_sym:.1e}")
    assert worst_sym < 1e-9


# ---------------------------------------------------------------- quasi-periodic
def qr_t(args: tuple) -> float:
    """T(z) = max(gamma_1, -gamma_3) by QR steps of length one along [0, length]."""
    z, length, amp, shift = args
    pot = make_pot(BETA, amp, shift)
    y = np.eye(3, dtype=complex)
    if (eq := jt.equation(pot)) is not None:
        rates = jt.flow(eq, z, y, np.arange(-20.0, length + 1), discard=20, rtol=1e-11)[1]
        return float(max(rates.max(), -rates.min()))
    acc = np.zeros(3)
    for x0 in np.arange(-20.0, length, 1.0):
        s = solve_ivp(rhs, (x0, x0 + 1.0), y.ravel(), args=(-1j * z, pot), rtol=1e-11, atol=1e-13, method="DOP853")
        y, r = np.linalg.qr(s.y[:, -1].reshape(3, 3))
        if x0 >= 0:
            acc += np.log(np.abs(np.diag(r)))
    ex = np.sort(acc / length)[::-1]
    return float(max(ex[0], -ex[2]))


def part_c() -> None:
    print("\n== C: quasi-periodic coefficients (beta = sqrt 2), orbit of length 2000")
    length = 2000.0
    cases = [(3.0, 1.0, 0.0), (-8.0, 1.0, 0.0), (20.0, 1.0, 0.0), (5.0, 0.3, 12.0)]
    jobs = []
    for e, amp, shift in cases:
        jobs.append((complex(e), length, amp, shift))
        for eps in EPS:
            jobs += [(e + 1j * eps, length, amp, shift), (e - 1j * eps, length, amp, shift)]
    vals = pmap(qr_t, jobs)
    weyl = pmap(orbit, [(e + 1j * eps, length, False, BETA) for e, amp, _ in cases if amp == 1.0 for eps in EPS[:3]])
    k = 0
    wk = 0
    for e, amp, shift in cases:
        gamma = vals[k]
        up = np.array(vals[k + 1: k + 1 + 2 * len(EPS): 2])
        down = np.array(vals[k + 2: k + 2 + 2 * len(EPS): 2])
        k += 1 + 2 * len(EPS)
        label = f"E = {e:5.1f}" + ("" if amp == 1.0 else " (q_1 + 12, oscillation x 0.3)")
        print(f"   {label}: gamma(E) = {gamma:.5f}; T(E + i eps) for eps = {EPS}: {np.array2string(up, precision=5)}")
        print(f"      |T(E + i eps) - T(E - i eps)| <= {np.max(np.abs(up - down)):.1e};"
              f" T(E + 0.02 i) - gamma(E) = {up[-1] - gamma:.2e}")
        assert np.max(np.abs(up - down)) < 2e-3
        assert np.all(np.diff(up) < 2e-3)  # decreasing as eps decreases, up to the error of the orbit average
        assert abs(up[-1] - gamma) < 0.02 * max(1.0, gamma) and up[-1] - gamma > -2e-3
        if amp == 1.0:
            rew = np.array([weyl[wk + j][0].real for j in range(3)])
            wk += 3
            print(f"      Re w(E + i eps) from the Weyl solution, eps = {EPS[:3]}: {np.array2string(rew, precision=5)}"
                  f"  (difference to T {np.max(np.abs(rew - up[:3])):.1e})")
            assert np.max(np.abs(rew - up[:3])) < 2e-3


def main() -> None:
    part_a()
    part_b()
    part_c()
    print("\nALL PASS")


if __name__ == "__main__":
    main()
