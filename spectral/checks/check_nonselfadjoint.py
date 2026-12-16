"""The non-self-adjoint case: q_0 real (paper 2, Proposition 7.1).

H = i L_3 = H_0 + i q_0 with H_0 = i (d^3 + q_1 d + q_1'/2) self-adjoint. Claims:
 (i)   the spectrum lies in the strip  inf q_0 <= Im lam <= sup q_0;
 (ii)  for periodic coefficients, at high energy the spectrum is one curve,
           lam(s) = s^3 - <q_1> s + i <q_0> - (i/3) cov(q_0, q_1) s^-2 + c_3 s^-3 + O(s^-4),   s real, |s| large,
       cov(q_0, q_1) = <q_0 q_1> - <q_0><q_1>, c_3 real; so Im lam = <q_0> - cov(q_0, q_1) / (3 s^2) + O(s^-4).
This comes from inverting w(zeta) = i s, with the expansion of the Floquet exponent of Proposition 5.7(iv),
w = zeta - <q_1>/(3 zeta) - <q_0>/(3 zeta^2) - <q_0 q_1>/(9 zeta^4) + ..., for the central root zeta.

Example: q_1 = 2 + 3 cos 2 pi x + sin 4 pi x, q_0 = 0.5 + 2 cos 2 pi x + 0.7 sin 4 pi x; cov = 3.35.
 A. independent of the Floquet theory: H on a circle of 40 periods in a Fourier basis (a non-Hermitian matrix); all its
    eigenvalues lie in the strip, and those with large |Re lam| lie on the curve (ii);
 B. the Floquet multipliers: for Re lam = +-30 ... +-1e4, Im lam where the central multiplier has modulus one, against (ii):
    (Im lam - <q_0>) s^2 tends to -cov/3, and the remainder after the s^-2 term, times s^4, stays bounded;
 C. exact (sympy): the inversion of the series of w that gives (ii).
"""

import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

TWO_PI = 2 * np.pi


def q1(x):
    return 2 + 3 * np.cos(TWO_PI * x) + np.sin(2 * TWO_PI * x)


def dq1(x):
    return -3 * TWO_PI * np.sin(TWO_PI * x) + 2 * TWO_PI * np.cos(2 * TWO_PI * x)


def q0(x):
    return 0.5 + 2 * np.cos(TWO_PI * x) + 0.7 * np.sin(2 * TWO_PI * x)


XS = np.arange(512) / 512
MEAN_Q0, MEAN_Q1 = float(np.mean(q0(XS))), float(np.mean(q1(XS)))
COV = float(np.mean(q0(XS) * q1(XS))) - MEAN_Q0 * MEAN_Q1
LOW, HIGH = float(np.min(q0(np.arange(4096) / 4096))), float(np.max(q0(np.arange(4096) / 4096)))


def transfer(lam: complex, a: float, b: float) -> np.ndarray:
    z = -1j * lam

    def rhs(x, v):
        m = v.reshape(3, 3)
        return np.vstack([m[1], m[2], (z - q0(x) - 0.5 * dq1(x)) * m[0] - q1(x) * m[1]]).ravel()

    s = solve_ivp(rhs, (a, b), np.eye(3, dtype=complex).ravel(), rtol=1e-12, atol=1e-14, method="DOP853")
    return s.y[:, -1].reshape(3, 3)


def central_log_modulus(lam: complex) -> float:
    """log |rho_c| for the central multiplier. The product of the three multipliers is det M = 1 (the companion matrix
    has trace zero), so rho_c = 1 / (rho_1 rho_3); rho_1 is the dominant eigenvalue of M and 1/rho_3 that of M^-1,
    computed by integrating backwards. Both stay accurate when the middle eigenvalue of M does not."""
    forward = np.max(np.abs(np.linalg.eigvals(transfer(lam, 0.0, 1.0))))
    backward = np.max(np.abs(np.linalg.eigvals(transfer(lam, 1.0, 0.0))))
    return float(np.log(backward) - np.log(forward))


def predicted(s: float) -> complex:
    return s**3 - MEAN_Q1 * s + 1j * MEAN_Q0 - 1j * COV / 3 / s**2


def s_of(re_lam: float) -> float:
    roots = np.roots([1, 0, -MEAN_Q1, -re_lam])
    real = roots[np.abs(roots.imag) < 1e-9].real
    return float(real[np.argmax(np.abs(real))])


def part_a() -> None:
    length, kmax = 40, 60.0
    n_max = int(kmax * length / TWO_PI)
    k = TWO_PI * np.arange(-n_max, n_max + 1) / length
    h = np.diag(k**3).astype(complex)
    size = k.size
    c1 = np.fft.fft(q1(np.arange(64) / 64)) / 64
    c0 = np.fft.fft(q0(np.arange(64) / 64)) / 64
    for m in range(-4, 5):
        shift = m * length
        rows = np.arange(max(0, shift), min(size, size + shift))
        cols = rows - shift
        # i q_1 d + (i/2) q_1' = (i/2)(q_1 d + d q_1): matrix elements -(1/2)(k + k') c1; then i q_0
        h[rows, cols] += -0.5 * (k[rows] + k[cols]) * c1[m % 64] + 1j * c0[m % 64]
    ev = np.linalg.eigvals(h)
    inner = ev[np.abs(ev.real) < 0.1 * kmax**3]  # away from the cutoff
    print(f"A. H on a circle of {length} periods, {size} modes: Im lam of the {inner.size} eigenvalues with |Re lam| < "
          f"{0.1 * kmax**3:.0f} lies in [{inner.imag.min():.4f}, {inner.imag.max():.4f}]; strip [inf q_0, sup q_0] = [{LOW:.4f}, {HIGH:.4f}]")
    assert inner.imag.min() >= LOW - 1e-8 and inner.imag.max() <= HIGH + 1e-8
    worst = 0.0
    for e in inner[np.abs(inner.real) > 1000]:
        s = s_of(e.real)
        worst = max(worst, abs(e.imag - predicted(s).imag) * s**4)
    print(f"   eigenvalues with |Re lam| > 1000: |Im lam - Im lam(s)| s^4 <= {worst:.2f}")
    assert worst < 50


def part_b() -> None:
    print(f"B. <q_0> = {MEAN_Q0:.4f}, <q_1> = {MEAN_Q1:.4f}, cov(q_0, q_1) = {COV:.4f}, -cov/3 = {-COV / 3:.4f}")
    rows = []
    for mu in (30.0, -30.0, 100.0, -100.0, 300.0, -300.0, 1000.0, -1000.0, 3000.0, -3000.0, 10000.0, -10000.0):
        nu = brentq(lambda v, mu=mu: central_log_modulus(complex(mu, v)), LOW - 0.5, HIGH + 0.5, xtol=1e-14)
        s = s_of(mu)
        rows.append((mu, nu, (nu - MEAN_Q0) * s**2, (nu - predicted(s).imag) * s**4))
        print(f"   Re lam = {mu:8.0f}: Im lam = {nu:.10f}   (Im lam - <q_0>) s^2 = {rows[-1][2]:+.6f}   remainder s^4 = {rows[-1][3]:+.3f}")
        assert LOW <= nu <= HIGH
    assert all(abs(r[2] + COV / 3) < 5e-3 for r in rows if abs(r[0]) >= 3000)
    assert max(abs(r[3]) for r in rows if abs(r[0]) >= 300) < 3 * max(abs(r[3]) for r in rows if abs(r[0]) <= 100) + 1


def part_c() -> None:
    """Exact: invert w(zeta) = i s for zeta = i s (1 + c_1/s + ...), then lam = i zeta^3 (z = -i lam = zeta^3)."""
    import sympy as sp

    u = sp.symbols("u", positive=True)  # u = 1/s
    a1, a2, a4, a5 = sp.symbols("A1 A2 A4 A5", real=True)  # w = zeta - A1/zeta - A2/zeta^2 - A4/zeta^4 + A5/zeta^5
    cs = sp.symbols("c1:7")
    zeta = sp.I / u * (1 + sum(c * u ** (k + 1) for k, c in enumerate(cs)))
    w = zeta - a1 / zeta - a2 / zeta**2 - a4 / zeta**4 + a5 / zeta**5
    expr = sp.series(sp.expand((w - sp.I / u) * u), u, 0, 7).removeO()
    sol: dict = {}
    for k in range(1, 7):
        sol[cs[k - 1]] = sp.solve(sp.expand(expr.coeff(u, k).subs(sol)), cs[k - 1])[0]
    lam = sp.expand(sp.series(sp.expand(sp.I * zeta**3).subs(sol), u, 0, 4).removeO())
    coeff = {k: sp.simplify(lam.coeff(u, k)) for k in range(-3, 4)}
    assert coeff[-3] == 1 and coeff[-2] == 0 and coeff[-1] == -3 * a1 and coeff[0] == 3 * sp.I * a2 and coeff[1] == 0
    assert sp.simplify(coeff[2] - 3 * sp.I * (a1 * a2 - a4)) == 0 and sp.im(coeff[3]) == 0
    print(f"C. exact: lam = s^3 - 3 A1 s + 3i A2 + 3i (A1 A2 - A4) s^-2 + ({coeff[3]}) s^-3 + ...;")
    print("   with A1 = <q_1>/3, A2 = <q_0>/3, A4 = <q_0 q_1>/9:  3i (A1 A2 - A4) = -(i/3) cov(q_0, q_1)")


if __name__ == "__main__":
    part_c()
    part_a()
    part_b()
    print("PASS")
