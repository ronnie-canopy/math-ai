"""The diagonal Green's function of H = i L_3 on the real axis at high energy, and the expansion of xi there.

Setting (paper 2, Section 4): q_1 real, q_0 = i p with p real, smooth and bounded with all derivatives.
For Im lam >= 0 and |lam| large the equation H psi = lam psi has
  - a one-dimensional space K^u(lam) of solutions that decay at -infinity faster than exp(mu x),
  - at conj(lam), a one-dimensional space K^ss(conj(lam)) of solutions that decay at +infinity faster than exp(-mu x),
with mu = (sqrt(3)/4) |lam|^(1/3), and (Theorem 4.2)
    G_H(x, x, lam) = i psi(x) conj(chi(x)) / B(psi, chi),   psi in K^u(lam), chi in K^ss(conj(lam)),
also for real lam (the boundary value from the upper half plane), where B is the Lagrange form of Lemma 2.2.
Numerically psi is what any solution turns into when it is integrated forward over a few decay lengths, and chi
the same for backward integration. No monodromy matrix is needed, so |lam| is not limited to 1000.

With zeta the cube root of z = -i lam with |arg zeta| <= pi/6, a_4 = q_1/3, a_5 = (2/3) q_0, a_6 = 0 and
a_7 = (4/9) q_0 q_1 + (2/9) q_0'':
    log(G_H / G_0) = a_4 zeta^-2 + a_5 zeta^-3 - (a_4^2/2) zeta^-4 + c_5 zeta^-5 + O(zeta^-6),   G_0 = (i/3) zeta^-2,
    c_5 = a_7 - a_4 a_5 = (2i/9) (p'' + q_1 p),
uniformly for Im lam >= 0. On the real axis this gives (Corollary 4.3), with s = sign(lam),
    xi = xi_0 + s (sqrt(3)/(6 pi)) q_1 |lam|^(-2/3) - s (sqrt(3)/(36 pi)) q_1^2 |lam|^(-4/3)
         - (sqrt(3)/(9 pi)) (p'' + q_1 p) |lam|^(-5/3) + O(|lam|^(-7/3)),
so xi(lam) + xi(-lam) - 1 = -(2 sqrt(3)/(9 pi)) (p'' + q_1 p) |lam|^(-5/3) + O(|lam|^(-7/3)), and (Theorem 4.4)
    int (xi - xi_0) y^2 / (lam^2 + y^2) dlam = y Im log(G_H / G_0)(i y) = (2/3) p + (2/9) (p'' + q_1 p) y^(-2/3) + O(y^(-4/3)),
    lim_{R -> inf} int_{-R}^{R} (xi - xi_0) dlam = (2/3) p(x).
There are no terms of order lam^-2 or 1/y because a_k is real for even k and imaginary for odd k (Theorem 4.2(v)).

Tested, for the periodic potential of check_trace_xi.py (which has no curve) and for a quasi-periodic one:
 1. the formula against the resolvent computed from the monodromy matrix (periodic potential, |lam| <= 300);
 2. the order of the remainder of log(G_H / G_0) on the real axis, for |lam| up to 1e7, and the coefficient c_5;
 3. the correction terms of xi;
 4. the trace formula in principal-value form;
 5. the two terms of y Im log(G_H / G_0)(i y).
"""

import itertools
import sys
import time
from collections.abc import Callable

import numpy as np
from scipy.integrate import solve_ivp

TWO_PI: float = 2 * np.pi
ROOT3: float = float(np.sqrt(3))
Fn = Callable[[float], float]
Potential = tuple[Fn, Fn, Fn, Fn]  # q_1, q_1', p, p''


def periodic() -> Potential:
    return (lambda x: 4 * np.cos(TWO_PI * x) + 2 * np.sin(2 * TWO_PI * x),
            lambda x: -4 * TWO_PI * np.sin(TWO_PI * x) + 4 * TWO_PI * np.cos(2 * TWO_PI * x),
            lambda x: 3 * np.sin(TWO_PI * x) + 1 + 1.5 * np.cos(2 * TWO_PI * x),
            lambda x: -3 * TWO_PI**2 * np.sin(TWO_PI * x) - 6 * TWO_PI**2 * np.cos(2 * TWO_PI * x))


def quasi_periodic() -> Potential:
    r2 = float(np.sqrt(2))
    return (lambda x: 2 * np.cos(TWO_PI * x) + 1.5 * np.sin(TWO_PI * r2 * x) + 1,
            lambda x: -2 * TWO_PI * np.sin(TWO_PI * x) + 1.5 * TWO_PI * r2 * np.cos(TWO_PI * r2 * x),
            lambda x: np.sin(TWO_PI * x) + 0.7 * np.cos(TWO_PI * r2 * x) - 0.4,
            lambda x: -(TWO_PI**2) * np.sin(TWO_PI * x) - 0.7 * 2 * TWO_PI**2 * np.cos(TWO_PI * r2 * x))


def rhs(x: float, v: np.ndarray, z: complex, pot: Potential) -> np.ndarray:
    # L_3 psi = z psi with q_0 = i p:  psi''' = (z - i p - q_1'/2) psi - q_1 psi'
    q1, dq1, p, _ = pot
    m = v.reshape(3, -1)
    return np.vstack([m[1], m[2], (z - 1j * p(x) - 0.5 * dq1(x)) * m[0] - q1(x) * m[1]]).ravel()


def dominant_jet(lam: complex, x0: float, pot: Potential, forward: bool) -> np.ndarray:
    """Jet at x0 of the solution of H psi = lam psi that decays fastest at -infinity (forward) or +infinity."""
    length = 45 / (ROOT3 / 2 * abs(lam) ** (1 / 3))  # 45 e-foldings of the gap between the exponents
    start = x0 - length if forward else x0 + length
    v0 = np.array([1.0, 0.3 - 0.2j, 0.1 + 0.4j], dtype=complex)
    s = solve_ivp(rhs, (start, x0), v0, args=(-1j * lam, pot), rtol=1e-12, atol=1e-13, method="DOP853")
    v = s.y[:, -1]
    return v / np.linalg.norm(v)


def lagrange_form(u: np.ndarray, v: np.ndarray, x0: float, pot: Potential) -> complex:
    b = np.array([[pot[0](x0), 0, 1], [0, -1, 0], [1, 0, 0]], dtype=complex)
    return complex(np.conj(v) @ b @ u)


def green_dominant(lam: complex, x0: float, pot: Potential) -> complex:
    """G_H(x0, x0, lam) for Im lam >= 0 from the two dominant solutions (Theorem 4.2)."""
    psi = dominant_jet(lam=lam, x0=x0, pot=pot, forward=True)
    chi = dominant_jet(lam=np.conj(lam), x0=x0, pot=pot, forward=False)
    return 1j * psi[0] * np.conj(chi[0]) / lagrange_form(u=psi, v=chi, x0=x0, pot=pot)


def green_monodromy(lam: complex, x0: float, pot: Potential) -> complex:
    """G_H(x0, x0, lam) for Im lam > 0 and a 1-periodic potential, from the monodromy matrix."""
    s = solve_ivp(rhs, (x0, x0 + 1.0), np.eye(3, dtype=complex).ravel(), args=(-1j * lam, pot), rtol=1e-11, atol=1e-12,
                  method="DOP853")
    ev, er = np.linalg.eig(s.y[:, -1].reshape(3, 3))
    inv = np.linalg.inv(er)
    grow = int(np.argmax(np.abs(ev)))
    return complex(-1j * sum(er[0, j] * inv[j, 2] for j in range(3) if j != grow))


def zeta_plus(lam: complex) -> complex:
    """The cube root of z = -i lam with |arg| <= pi/6, for Im lam >= 0."""
    z = -1j * complex(lam)
    return abs(z) ** (1 / 3) * np.exp(1j * np.angle(z) / 3)


def log_ratio(lam: complex, x0: float, pot: Potential) -> complex:
    """log(G_H / G_0) at lam, with G_0 = (i/3) zeta^-2."""
    return complex(np.log(green_dominant(lam=lam, x0=x0, pot=pot) / (1j / 3 * zeta_plus(lam) ** -2)))


def series(lam: complex, x0: float, pot: Potential) -> complex:
    a4, a5 = pot[0](x0) / 3, 2j * pot[2](x0) / 3
    zeta = zeta_plus(lam)
    return a4 * zeta**-2 + a5 * zeta**-3 - a4**2 / 2 * zeta**-4


def xi_minus_free(lam: float, x0: float, pot: Potential) -> float:
    """xi(lam, x0) - xi_0(lam) for real lam, |lam| large."""
    return log_ratio(lam=lam, x0=x0, pot=pot).imag / np.pi


def main() -> None:
    X0: float = float(sys.argv[1]) if len(sys.argv) > 1 else 0.3
    PER: Potential = periodic()
    QP: Potential = quasi_periodic()

    print("== 1: the formula with the two dominant solutions against the resolvent from the monodromy matrix (periodic)")
    worst = 0.0
    for lam in (30 + 5j, -80 + 1j, 200 + 0.3j, 40j, 60 + 1e-7j, -150 + 1e-7j, 300 + 1e-7j, -300 + 1e-7j):
        lam_dom = complex(lam.real, 0.0) if lam.imag < 1e-6 else lam  # on the real axis the new formula needs no i eps
        a, b = green_dominant(lam=lam_dom, x0=X0, pot=PER), green_monodromy(lam=lam, x0=X0, pot=PER)
        worst = max(worst, abs(a - b) / abs(b))
        print(f"   lam = {lam!s:>14}  G_H = {a:.9f}  relative difference {abs(a - b) / abs(b):.1e}")
    assert worst < 2e-6, worst

    print("\n== 2, 3: remainders on the real axis. r = log(G_H/G_0) - (a_4 zeta^-2 + a_5 zeta^-3 - a_4^2/2 zeta^-4)")
    print("   columns, for lam > 0 and lam < 0: r zeta^5 (-> c_5 = (2i/9)(p'' + q_1 p), since a_7 = (4/9) q_0 q_1 + (2/9) q_0''),")
    print("            (xi - xi_0 - first term) |lam|^(4/3) / q_1^2  (-> -+ sqrt(3)/(36 pi) = -+0.015315);")
    print("            then the even part of xi - xi_0 times |lam|^(5/3)  (-> -(2 sqrt(3)/(9 pi)) (p'' + q_1 p))")
    STEP: float = 10 ** (1 / 3)  # the corrections are one power of zeta smaller, and lam grows by 10 per row
    for name, pot in (("periodic", PER), ("quasi-periodic", QP)):
        q1_0 = pot[0](X0)
        c5 = 2j / 9 * (pot[3](X0) + q1_0 * pot[2](X0))
        even_limit = -2 * ROOT3 / (9 * np.pi) * (pot[3](X0) + q1_0 * pot[2](X0))
        print(f"   {name}: q_1 = {q1_0:.5f}, p = {pot[2](X0):.5f}, c_5 = {c5:.4f}, limit of the even part = {even_limit:.4f}")
        table: list[list[complex]] = []
        for lam in (1e3, 1e4, 1e5, 1e6, 1e7):
            row: list[complex] = []
            for sgn in (1, -1):
                r = log_ratio(lam=sgn * lam, x0=X0, pot=pot) - series(lam=sgn * lam, x0=X0, pot=pot)
                d = xi_minus_free(lam=sgn * lam, x0=X0, pot=pot)
                first = sgn * ROOT3 / (6 * np.pi) * q1_0 * lam ** (-2 / 3)
                row += [r * zeta_plus(sgn * lam) ** 5, (d - first) * lam ** (4 / 3) / q1_0**2]
            even = xi_minus_free(lam=lam, x0=X0, pot=pot) + xi_minus_free(lam=-lam, x0=X0, pot=pot)
            row.append(even * lam ** (5 / 3))
            table.append(row)
            print(f"     |lam| = {lam:.0e}:  +: {row[0]:9.3f} {row[1].real:+.6f}   -: {row[2]:9.3f} {row[3].real:+.6f}   even: {row[4].real:+.4f}")
        # Richardson extrapolation of the last two rows, for an error proportional to 1/zeta
        limit = [(b * STEP - a) / (STEP - 1) for a, b in zip(table[-2], table[-1], strict=True)]
        c2 = ROOT3 / (36 * np.pi)
        print(f"     extrapolated:   +: {limit[0]:9.3f} {limit[1].real:+.6f}   -: {limit[2]:9.3f} {limit[3].real:+.6f}   even: {table[-1][4].real:+.4f}")
        assert abs(limit[1] + c2) < 0.01 * c2 and abs(limit[3] - c2) < 0.01 * c2, "second term of xi"
        assert abs(limit[0] - c5) < 0.03 * abs(c5) and abs(limit[2] - c5) < 0.03 * abs(c5), "coefficient of zeta^-5"
        assert abs(table[-1][4] - even_limit) < 0.002 * abs(even_limit), "even part of xi - xi_0"

    print("\n== 4: trace formula, lim int_{-R}^{R} (xi - xi_0) dlam = (2/3) p(x0), periodic potential")
    target = 2 / 3 * PER[2](X0)
    R0, R1 = 300.0, 1e7
    t0 = time.time()
    u = np.linspace(-np.arcsinh(R0 / 2), np.arcsinh(R0 / 2), 4001)
    lams = 2 * np.sinh(u)  # dense near 0, where xi has structure
    xi = np.array([np.angle(green_monodromy(lam=complex(lam, 1e-7), x0=X0, pot=PER)) / np.pi for lam in lams])
    assert xi.min() > -1e-6 and xi.max() < 1 + 1e-6
    w = 2 * np.cosh(u) * (u[1] - u[0])
    w[0] /= 2
    w[-1] /= 2
    low = float(np.sum(w * (xi - np.where(lams > 0, 5 / 6, 1 / 6))))
    # R0 < |lam| < R1: the even part e(lam) = (xi - xi_0)(lam) + (xi - xi_0)(-lam), integrated in t = log(lam) by Simpson
    t = np.linspace(np.log(R0), np.log(R1), 401)
    e = np.array([xi_minus_free(lam=float(np.exp(s)), x0=X0, pot=PER) + xi_minus_free(lam=-float(np.exp(s)), x0=X0, pot=PER)
                  for s in t])
    f = e * np.exp(t)
    h = t[1] - t[0]
    high = float(h / 3 * (f[0] + f[-1] + 4 * np.sum(f[1:-1:2]) + 2 * np.sum(f[2:-1:2])))
    tail = float(e[-1] * R1 ** (5 / 3) * 1.5 * R1 ** (-2 / 3))  # e ~ c lam^(-5/3) beyond R1
    total = low + high + tail
    print(f"   |lam| < {R0:.0f} (monodromy, {len(lams)} points): {low:.6f};  {R0:.0f} < |lam| < {R1:.0e}: {high:+.6f};  tail: {tail:+.6f}")
    print(f"   total {total:.6f},  target (2/3) p(x0) = {target:.6f},  difference {total - target:+.1e}   ({time.time() - t0:.0f} s)")
    assert abs(total - target) < 5e-3

    print("\n== 5: y Im log(G_H/G_0)(i y) = (2/3) p + (2/9)(p'' + q_1 p) y^(-2/3) + O(y^(-4/3))")
    for name, pot in (("periodic", PER), ("quasi-periodic", QP)):
        lead = 2 / 3 * pot[2](X0)
        second = 2 / 9 * (pot[3](X0) + pot[0](X0) * pot[2](X0))
        print(f"   {name}: (2/3) p = {lead:.6f}, (2/9)(p'' + q_1 p) = {second:.5f}")
        rests: list[float] = []
        for y in (1e3, 1e4, 1e5, 1e6):
            value = y * log_ratio(lam=1j * y, x0=X0, pot=pot).imag
            rests.append((value - lead - second * y ** (-2 / 3)) * y)
            print(f"     y = {y:.0e}:  {value:.7f}   without the second term {value - lead:+.2e}   remainder times y: {rests[-1]:+.3f}")
        # the coefficients a_k are real for even k and imaginary for odd k, so there is no term of order 1/y:
        # (remainder times y) tends to zero
        assert all(abs(b) < abs(a) for a, b in itertools.pairwise(rests)), rests
        assert abs(rests[-1]) < 0.05, rests
    print("\nALL PASS")


if __name__ == "__main__":
    main()
