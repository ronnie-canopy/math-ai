"""Coefficients with compact support: the function D(lambda), the trace of the resolvent, and the phase shift.

Setting (paper 2, Proposition 5.8): q_1 real, q_0 = i p with p real, smooth, with support in [-a, a].
zeta is the cube root of z = -i lam with |arg zeta| <= pi/6 (Im lam >= 0). Let psi be the solution of
H psi = lam psi with psi = exp(zeta x) for x <= -a. For x >= a
    psi = D exp(zeta x) + c_1 exp(omega zeta x) + c_2 exp(omega^2 zeta x),        D = D(lam).
Statements tested:
 A. For Im lam > 0, and on the real axis at high energy:
        int_R (G_H(x, x, lam) - G_0(lam)) dx = -D'(lam) / D(lam).
 B. For real lam at high energy the bounded solution phi = exp(i k x) + c psi (x <= -a), k^3 = lam, is
    T exp(i k x) + c' chi for x >= a, with T = conj(D) / D: no reflection, a phase shift only. And, with
    B(phi, phi) = -1,   int_R (|phi(x)|^2 - 1/(3 k^2)) dx = d(arg T)/d lam.
 C. log D = -(int q_1)/(3 zeta) - i (int p)/(3 zeta^2) - i (int q_1 p)/(9 zeta^4)
            + (int q_1^3 / 81 + int p^2 / 9 - int q_1'^2 / 108) zeta^-5 + O(zeta^-6).
 D. Exact: the density of the coefficient of zeta^-5 is conserved by the Boussinesq flow
        q_1,t = 2 q_0',   q_0,t = -(1/6) q_1''' - (2/3) q_1 q_1',
    and the coefficient d_6 of log(G_H / G_0) (Lemma 6.1) is not: its integral is not a constant of motion.
 E. Proposition 5.8(vi): D(lam) = det(1 + (H - H_0)(H_0 - lam)^-1), the determinant by the trapezoidal rule.

Proposition 5.12 (every real energy). For real lam != 0 the cube roots of -i lam are zeta, i k and -conj(zeta), and
for x >= a:  psi = D exp(zeta x) + alpha exp(i k x) + beta exp(-conj(zeta) x).
 F. k^2 |alpha|^2 = 2 Re(zeta^2 D conj(beta)); and A and B again at low energies, where Theorem 4.5 does not apply.
 G. xi_K(t) = (1/pi) Im log D(t + i0), with the branch that tends to 0 at infinity: arg D followed along the whole
    real axis returns to 0 if xi_K jumps by 2/3 at 0 (no eigenvalue), and log D(z) = int xi_K(t) / (t - z) dt.
 H. An eigenvalue in the continuous spectrum. For even q_1 and p, D(lam) = 0 is the pair of real conditions
    Re psi'(0)/psi(0) = 0, Im psi''(0)/psi(0) = 0; they are solved for (lam, s) in q_1 = s bump(x/a), p = 2 bump(x/a).
    Then D = alpha = 0, psi = beta chi is square integrable, D'(lam_0) = -(i / (3 zeta^2)) int psi conj(chi) dx, and
    the sum over the intervals of the real axis of the change of arg D is pi (N - 2/3), N the number of eigenvalues.
    Do not look for a real zero of D by least squares on (Re D, Im D): by F, Re(zeta^2 conj(beta) D) >= 0, so the
    Jacobian is singular at a zero.
"""

import itertools
import math

import julia_transfer as jt
import numpy as np
import sympy as sp
from check_boundary_xi import Potential, lagrange_form, rhs, zeta_plus
from scipy.integrate import solve_ivp
from scipy.optimize import root

A_SUPPORT: float = 1.5
OMEGA: complex = complex(np.exp(2j * np.pi / 3))


def bump(t: float) -> float:
    return math.exp(1 - 1 / (1 - t * t)) if abs(t) < 1 else 0.0


def dbump(t: float) -> float:
    return bump(t) * (-2 * t / (1 - t * t) ** 2) if abs(t) < 1 else 0.0


def q1(x: float) -> float:
    return 3 * bump((x - 0.2) / 1.2) - 2 * bump((x + 0.5) / 0.8)


def dq1(x: float) -> float:
    return 3 / 1.2 * dbump((x - 0.2) / 1.2) - 2 / 0.8 * dbump((x + 0.5) / 0.8)


def p(x: float) -> float:
    return 2.5 * bump((x + 0.1) / 1.3) + 1.5 * bump((x - 0.6) / 0.7)


def unused(x: float) -> float:
    return 0.0 * x


POT: Potential = jt.attach_bumps((q1, dq1, p, unused), [(0.2, 1.2, 3, 0), (-0.5, 0.8, -2, 0), (-0.1, 1.3, 0, 2.5),
                                                        (0.6, 0.7, 0, 1.5)])


def even_family(s: float, t: float) -> Potential:
    """q_1 = s bump(x / a) and p = t bump(x / a): both even, with support [-a, a]."""
    pot = (lambda x: s * bump(x / A_SUPPORT), lambda x: s / A_SUPPORT * dbump(x / A_SUPPORT),
           lambda x: t * bump(x / A_SUPPORT), unused)
    return jt.attach_bumps(pot, (0, A_SUPPORT, s, t))


def jets_from(x0: float, points: np.ndarray, lam: complex, start: np.ndarray, pot: Potential) -> np.ndarray:
    """Jets (3 x points) of the solution with jet `start` at x0. The points are monotone and lead away from x0."""
    points = np.asarray(points, float)
    if (eq := jt.equation(pot)) is not None:
        first = int(points[0] != x0)  # the bridge starts at the first point of its grid
        if first + len(points) == 1:
            return start[:, None].copy()
        return jt.samples(eq, lam, start[:, None], np.r_[[x0] * first, points], rtol=1e-12)[first:, :, 0].T
    return solve_ivp(rhs, (x0, points[-1]), start, args=(-1j * lam, pot), rtol=1e-12, atol=1e-14, method="DOP853",
                     t_eval=points).y


def jost(lam: complex, grid: np.ndarray | None = None, pot: Potential = POT) -> tuple[complex, np.ndarray]:
    """D(lam), and the jets on `grid` (inside [-a, a]) of the solution that is exp(zeta (x + a)) for x <= -a."""
    zeta = zeta_plus(lam)
    start = np.array([1.0, zeta, zeta**2], dtype=complex)
    end = jets_from(-A_SUPPORT, [A_SUPPORT], lam, start, pot)
    jets = end if grid is None else jets_from(-A_SUPPORT, grid, lam, start, pot)
    end = end[:, 0]
    d = (end[2] + zeta * end[1] + zeta**2 * end[0]) / (3 * zeta**2) * np.exp(-2 * A_SUPPORT * zeta)
    return complex(d), jets


def jost_right(lam: complex, grid: np.ndarray, pot: Potential = POT) -> np.ndarray:
    """Jets on `grid` of the solution at conj(lam) that is exp(-conj(zeta) (x - a)) for x >= a."""
    zc = -np.conj(zeta_plus(lam))
    start = np.array([1.0, zc, zc**2], dtype=complex)
    return jets_from(A_SUPPORT, grid[::-1], np.conj(lam), start, pot)[:, ::-1]


def right_coefficients(lam: float, pot: Potential = POT) -> np.ndarray:
    """For real lam: the coefficients (d, alpha, beta) of exp(zeta t), exp(i k t), exp(-conj(zeta) t), t = x - a, in
    the solution that is exp(zeta (x + a)) for x <= -a. In the normalization of the paper d = D exp(2 a zeta)."""
    zeta = zeta_plus(lam)
    roots = np.array([zeta, 1j * float(np.cbrt(lam)), -np.conj(zeta)])
    return np.linalg.solve(np.vander(roots, 3, increasing=True).T, jost(lam=lam, pot=pot)[1][:, 0])


def d_prime(lam: complex, pot: Potential = POT) -> complex:
    """D'(lam) by a central difference of fourth order."""
    h = 2e-3 * max(1.0, abs(lam)) ** (2 / 3)
    d = {j: jost(lam=lam + j * h, pot=pot)[0] for j in (-2, -1, 1, 2)}
    return (-d[2] + 8 * d[1] - 8 * d[-1] + d[-2]) / (12 * h)


def log_derivative(lam: complex) -> complex:
    """D'(lam) / D(lam) by a central difference of fourth order."""
    h = 2e-3 * max(1.0, abs(lam)) ** (2 / 3)
    d = {j: jost(lam=lam + j * h)[0] for j in (-2, -1, 0, 1, 2)}
    return (-d[2] + 8 * d[1] - 8 * d[-1] + d[-2]) / (12 * h) / d[0]


def simpson(values: np.ndarray, step: float) -> complex:
    return complex(step / 3 * (values[0] + values[-1] + 4 * np.sum(values[1:-1:2]) + 2 * np.sum(values[2:-1:2])))


def solutions_on_line(lam: complex, count: int) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """A grid on [-b, b] with b beyond the support, and the jets of psi and chi on it (exponentials outside)."""
    zeta = zeta_plus(lam)
    margin = 34 / (np.sqrt(3) / 2 * abs(zeta))
    inner = np.linspace(-A_SUPPORT, A_SUPPORT, count)
    step = inner[1] - inner[0]
    extra = 2 * math.ceil(margin / step / 2)
    left = -A_SUPPORT - step * np.arange(extra, 0, -1)
    right = A_SUPPORT + step * np.arange(1, extra + 1)
    psi_in = jost(lam=lam, grid=inner)[1]
    chi_in = jost_right(lam=lam, grid=inner)
    zc = -np.conj(zeta)
    psi_left = np.array([1, zeta, zeta**2])[:, None] * np.exp(zeta * (left + A_SUPPORT))[None, :]
    chi_right = np.array([1, zc, zc**2])[:, None] * np.exp(zc * (right - A_SUPPORT))[None, :]
    psi_right = np.array([propagate_free(jet=psi_in[:, -1], lam=lam, dist=t - A_SUPPORT) for t in right]).T
    chi_left = np.array([propagate_free(jet=chi_in[:, 0], lam=np.conj(lam), dist=t + A_SUPPORT) for t in left]).T
    grid = np.concatenate([left, inner, right])
    return grid, np.hstack([psi_left, psi_in, psi_right]), np.hstack([chi_left, chi_in, chi_right])


def propagate_free(jet: np.ndarray, lam: complex, dist: float) -> np.ndarray:
    """The jet at distance `dist` of the solution of i u''' = lam u with the given jet (zero coefficients)."""
    zeta = (-1j * complex(lam)) ** (1 / 3)
    roots = np.array([zeta, zeta * OMEGA, zeta * OMEGA**2])
    vander = np.vander(roots, 3, increasing=True).T  # columns (1, theta, theta^2)
    coeff = np.linalg.solve(vander, jet)
    return vander @ (coeff * np.exp(roots * dist))


HIGH_A: tuple[complex, ...] = (30 + 5j, -80 + 1j, 40j, 5 + 20j, 150.0, -150.0, 600.0, -600.0)
HIGH_B: tuple[float, ...] = (60.0, -60.0, 150.0, -150.0, 600.0, -600.0)
LOW: tuple[float, ...] = (0.3, -0.3, 1.0, -1.0, 4.0, -4.0, 15.0, -15.0)


def part_a(lams: tuple[complex, ...] = HIGH_A, count: int = 4001) -> None:
    print("== A: int (G_H - G_0) dx = -D'/D")
    worst = 0.0
    for lam in lams:
        zeta = zeta_plus(lam)
        grid, psi, chi = solutions_on_line(lam=lam, count=count)
        mid = grid.size // 2
        b = lagrange_form(u=psi[:, mid], v=chi[:, mid], x0=float(grid[mid]), pot=POT)
        integrand = 1j * psi[0] * np.conj(chi[0]) / b - 1j / (3 * zeta**2)
        left = simpson(values=integrand, step=float(grid[1] - grid[0]))
        right = -log_derivative(lam=lam)
        d = jost(lam=lam)[0]
        err = abs(left - right) / abs(right)
        worst = max(worst, err)
        print(f"   lam = {lam!s:>10}  D = {d:.8f}  B/(3 zeta^2 D) - 1 = {abs(b / (3 * zeta**2 * d * np.exp(2 * A_SUPPORT * zeta)) - 1):.1e}"
              f"  integral {left:.9f}  -D'/D {right:.9f}  relative difference {err:.1e}")
    assert worst < 1e-6, worst


def part_b(lams: tuple[float, ...] = HIGH_B, count: int = 4001, high_energy: bool = True) -> None:
    print("\n== B: the phase shift of the bounded solution, T = conj(D)/D, and the time delay")
    for lam in lams:
        k = float(np.cbrt(lam))
        grid, psi, chi = solutions_on_line(lam=lam, count=count)
        step = float(grid[1] - grid[0])
        theta_prime = np.empty(grid.size)
        modulus2 = np.empty(grid.size)
        for j, x in enumerate(grid):
            m = np.array([[q1(float(x)), 0, 1], [0, -1, 0], [1, 0, 0]], dtype=complex)
            w = np.cross(np.conj(psi[:, j]) @ m, np.conj(chi[:, j]) @ m)  # B(w, psi) = B(w, chi) = 0
            form = (np.conj(w) @ m @ w).real
            assert form < 0
            theta_prime[j] = (w[1] / w[0]).imag
            modulus2[j] = abs(w[0]) ** 2 / -form
        delta = simpson(values=theta_prime - k, step=step).real
        d = jost(lam=lam)[0]
        t_formula = np.conj(d) / d
        err_t = abs(np.exp(1j * delta) - t_formula)
        delay = simpson(values=modulus2 - 1 / (3 * k * k), step=step).real
        delay_formula = -2 * log_derivative(lam=lam).imag
        err_d = abs(delay - delay_formula) / abs(delay_formula)
        # Theorem 4.5(iii) for coefficients that are not periodic: 3 k^2 |phi|^2 = 1 + O(k^-2), uniformly in x
        spread = float(np.max(np.abs(3 * k * k * modulus2 - 1))) * k * k
        print(f"   lam = {lam:6.1f}  |D| = {abs(d):.6f}  phase of phi across the support {delta:+.9f}  "
              f"|exp(i delta) - conj(D)/D| = {err_t:.1e}   time delay {delay:+.3e} against {delay_formula:+.3e} ({err_d:.1e})"
              f"   max |3 k^2 |phi|^2 - 1| k^2 = {spread:.2f}")
        assert err_t < 1e-7 and err_d < 1e-5 and (spread < 2.0 or not high_energy)


def part_c() -> None:
    print("\n== C: log D against the series through zeta^-5")
    x = np.linspace(-A_SUPPORT, A_SUPPORT, 20001)
    h = float(x[1] - x[0])
    vq = np.array([q1(float(t)) for t in x])
    vdq = np.array([dq1(float(t)) for t in x])
    vp = np.array([p(float(t)) for t in x])
    i_q, i_p, i_qp = (float(np.sum(v) * h) for v in (vq, vp, vq * vp))  # the trapezoidal rule, exact to rounding here
    i_8 = float(np.sum(vq**3 / 81 + vp**2 / 9 - vdq**2 / 108) * h)
    print(f"   int q_1 = {i_q:.6f}, int p = {i_p:.6f}, int q_1 p = {i_qp:.6f}, coefficient of zeta^-5 = {i_8:.6f}")
    for name, direction in (("lam > 0", 1), ("lam = i y", 1j), ("lam < 0", -1)):
        rests: list[float] = []
        for size in (1e3, 1e4, 1e5):
            lam = direction * size
            zeta = zeta_plus(lam)
            series = -i_q / (3 * zeta) - 1j * i_p / (3 * zeta**2) - 1j * i_qp / (9 * zeta**4) + i_8 / zeta**5
            rest = np.log(jost(lam=lam)[0]) - series
            rests.append(abs(rest) * abs(zeta) ** 5)
            print(f"   {name}, |lam| = {size:.0e}: |log D| = {abs(np.log(jost(lam=lam)[0])):.3e}, remainder times |zeta|^5 = {rests[-1]:.4f},"
                  f" times |zeta|^6 = {rests[-1] * abs(zeta):.2f}")
        assert rests[0] > rests[1] > rests[2] and rests[2] < 0.3, rests


def euler(expr: sp.Expr, u: sp.Expr, x: sp.Symbol) -> sp.Expr:
    """The variational derivative of a differential polynomial with respect to the function u = u(x)."""
    total = sp.Integer(0)
    for n in range(8):
        target = u if n == 0 else sp.Derivative(u, (x, n))
        total += (-1) ** n * sp.diff(sp.diff(expr, target), x, n)
    return sp.expand(total.doit())


def part_d() -> None:
    print("\n== D (exact): which densities are conserved by q_1,t = 2 q_0', q_0,t = -(1/6) q_1''' - (2/3) q_1 q_1'")
    x = sp.Symbol("x")
    f1, f0 = sp.symbols("q1 q0", cls=sp.Function)
    u1, u0 = f1(x), f0(x)
    flow = {u1: 2 * u0.diff(x), u0: -u1.diff(x, 3) / 6 - sp.Rational(2, 3) * u1 * u1.diff(x)}

    def time_derivative(expr: sp.Expr) -> sp.Expr:
        total = sp.Integer(0)
        for u, rate in flow.items():
            for n in range(7):
                target = u if n == 0 else sp.Derivative(u, (x, n))
                total += sp.diff(expr, target) * sp.diff(rate, x, n)
        return sp.expand(total.doit())

    # with q_0 = i p: p^2 = -q_0^2
    a8 = -sp.Rational(5, 81) * u1**3 + sp.Rational(5, 9) * u0**2 + sp.Rational(5, 108) * u1.diff(x) ** 2
    d6 = (16 * u1**3 + 60 * u1 * u1.diff(x, 2) + 45 * u1.diff(x) ** 2 + 12 * u1.diff(x, 4) - 108 * u0**2) / 324
    densities = {"q_1": u1, "q_0": u0, "q_0 q_1": u0 * u1, "a_8 (coefficient of zeta^-5 in log D)": a8,
                 "d_6 (from log(G_H/G_0))": d6}
    for name, density in densities.items():
        rate = time_derivative(expr=density)
        exact = euler(expr=rate, u=u1, x=x) == 0 and euler(expr=rate, u=u0, x=x) == 0
        print(f"   {name:40s} time derivative is a total derivative: {exact}")
        assert exact == (not name.startswith("d_6"))


def fredholm(lam: complex, intervals: int) -> complex:
    """det(1 + V R_0(lam)) on L^2(-a, a) by the trapezoidal rule, V = H - H_0 = i q_1 d + (i/2) q_1' - p.

    The kernel of V R_0 is V_x G_0(x, y), with the free Green's function
        G_0(x, y) = c exp(zeta (x - y)) for x <= y,
        G_0(x, y) = -c (omega exp(omega zeta (x - y)) + omega^2 exp(omega^2 zeta (x - y))) for x >= y,
          c = i / (3 zeta^2).
    It vanishes for x outside [-a, a], so the determinant on L^2(R) is that of the kernel restricted to [-a, a]^2.
    """
    zeta = zeta_plus(lam)
    c = 1j / (3 * zeta**2)
    grid = np.linspace(-A_SUPPORT, A_SUPPORT, intervals + 1)
    t = grid[:, None] - grid[None, :]
    lower, upper = np.minimum(t, 0.0), np.maximum(t, 0.0)
    left = c * np.exp(zeta * lower)
    right_1, right_2 = np.exp(OMEGA * zeta * upper), np.exp(OMEGA**2 * zeta * upper)
    green = np.where(t <= 0, left, -c * (OMEGA * right_1 + OMEGA**2 * right_2))
    dgreen = np.where(t <= 0, zeta * left, -c * zeta * (OMEGA**2 * right_1 + OMEGA * right_2))
    vq = np.array([q1(float(s)) for s in grid])
    vdq = np.array([dq1(float(s)) for s in grid])
    vp = np.array([p(float(s)) for s in grid])
    kernel = 1j * vq[:, None] * dgreen + (0.5j * vdq - vp)[:, None] * green
    weights = np.full(grid.size, grid[1] - grid[0])
    weights[0] = weights[-1] = weights[0] / 2
    return complex(np.linalg.det(np.eye(grid.size) + kernel * weights[None, :]))


def part_e() -> None:
    print("\n== E: D(lam) = det(1 + (H - H_0) (H_0 - lam)^-1), the determinant by the trapezoidal rule on [-a, a]")
    worst = 0.0
    for lam in (30 + 5j, -80 + 1j, 40j, 5 + 20j, 2 + 1j, -300 + 30j):
        d = jost(lam=lam)[0]
        coarse, middle, fine = (fredholm(lam=lam, intervals=n) for n in (400, 800, 1600))
        order = math.log2(abs(middle - coarse) / abs(fine - middle))
        extrapolated = fine + (fine - middle) / 3  # the error of the trapezoidal rule is of order h^2
        err = abs(extrapolated - d) / abs(d)
        worst = max(worst, err)
        print(f"   lam = {lam!s:>10}  D = {d:.9f}  determinant (1600 intervals) {fine:.9f}, observed order {order:.2f},"
              f" extrapolated {extrapolated:.9f}   relative difference {err:.1e}")
        assert 1.7 < order < 2.3, order
    assert worst < 1e-6, worst


def part_f() -> None:
    print("\n== F: every real energy. k^2 |alpha|^2 = 2 Re(zeta^2 D conj(beta)), then A and B at low energy")
    for lam in (*LOW, 60.0, -60.0):
        zeta = zeta_plus(lam)
        k = float(np.cbrt(lam))
        d, alpha, beta = right_coefficients(lam=lam)
        left, right = k * k * abs(alpha) ** 2, 2 * (zeta**2 * d * np.conj(beta)).real
        err = abs(left - right) / abs(left)
        print(f"   lam = {lam:6.1f}  k^2 |alpha|^2 = {left:.9e}  2 Re(zeta^2 D conj(beta)) = {right:.9e}  ({err:.1e})")
        # alpha and beta grow like exp(2 a Re zeta), so the identity loses digits by cancellation as |lam| grows
        assert err < (1e-9 if abs(lam) < 20 else 1e-6), err
    part_a(lams=LOW, count=2001)
    part_b(lams=LOW, count=2001, high_energy=False)


def gauss_panels(edges: np.ndarray, order: int) -> tuple[np.ndarray, np.ndarray]:
    """Nodes (increasing) and weights of the Gauss-Legendre rule of the given order on the panels between `edges`."""
    nodes, weights = np.polynomial.legendre.leggauss(order)
    half, mid = (edges[1:] - edges[:-1]) / 2, (edges[1:] + edges[:-1]) / 2
    return (mid[:, None] + half[:, None] * nodes[None, :]).ravel(), (half[:, None] * weights[None, :]).ravel()


def phase_on_line(ks: np.ndarray, pot: Potential, eigenvalues: tuple[float, ...]) -> tuple[np.ndarray, np.ndarray]:
    """D at lam = k^3 for increasing k != 0, and the continuous argument of zeta^2 D / prod (lam - eigenvalue).

    zeta^2 D is continuous at lam = 0 and the quotient at the eigenvalues, so the argument is continuous on the line.
    """
    lams = ks**3
    d = np.array([jost(lam=float(lam), pot=pot)[0] for lam in lams])
    h = np.array([zeta_plus(float(lam)) ** 2 for lam in lams]) * d
    for e in eigenvalues:
        h = h / (lams - e)
    phase = np.unwrap(np.angle(h))
    assert float(np.max(np.abs(np.diff(phase)))) < 1.5, "the grid is too coarse to follow the argument"
    return d, phase


def continuous_variation(ks: np.ndarray, pot: Potential, eigenvalues: tuple[float, ...]) -> float:
    """The sum over the intervals between 0 and the eigenvalues of the change of arg D, from -infinity to +infinity.

    On each interval arg D and the argument of `phase_on_line` differ by a constant. arg D tends to 0 at both ends,
    and at the two ends of the grid it is taken as the principal value.
    """
    def quotient(k: float) -> complex:
        lam = k**3
        return complex(zeta_plus(lam) ** 2 * jost(lam=lam, pot=pot)[0] / np.prod([lam - e for e in eigenvalues]))

    values = {float(k): quotient(float(k)) for k in ks}
    for _ in range(40):  # halve every step on which the argument changes by more than 0.5
        wide = [(a, b) for a, b in itertools.pairwise(sorted(values)) if abs(np.angle(values[b] / values[a])) > 0.5]
        if not wide:
            break
        assert min(b - a for a, b in wide) > 1e-7, "the argument cannot be followed"
        for a, b in wide:
            values[(a + b) / 2] = quotient((a + b) / 2)
    grid = sorted(values)
    change = float(sum(np.angle(values[b] / values[a]) for a, b in itertools.pairwise(grid)))
    first, last = jost(lam=grid[0] ** 3, pot=pot)[0], jost(lam=grid[-1] ** 3, pot=pot)[0]
    return float(change - (np.angle(last) - np.angle(first)))


def moments() -> tuple[float, float, float, float]:
    """int q_1, int p, int q_1 p and the coefficient of zeta^-5 in log D, for the potential POT."""
    x = np.linspace(-A_SUPPORT, A_SUPPORT, 20001)
    h = float(x[1] - x[0])
    vq = np.array([q1(float(t)) for t in x])
    vdq = np.array([dq1(float(t)) for t in x])
    vp = np.array([p(float(t)) for t in x])
    return (float(np.sum(vq) * h), float(np.sum(vp) * h), float(np.sum(vq * vp) * h),
            float(np.sum(vq**3 / 81 + vp**2 / 9 - vdq**2 / 108) * h))


def tail(z: complex, big_k: float) -> complex:
    """int over |t| > K^3 of xi_K(t) / (t - z) dt, with xi_K from the series of Proposition 5.8(v) through zeta^-5.

    With t = sign u^-3 the integral is  sign int_0^(1/K) 3 xi_K / (u (1 - sign z u^3)) du,
    and 1/zeta_+ = u exp(sign i pi/6).
    """
    i_q, i_p, i_qp, i_8 = moments()
    u, w = gauss_panels(edges=np.array([0.0, 1 / big_k]), order=20)
    total = 0j
    for sign in (1, -1):
        inv = u * np.exp(sign * 1j * np.pi / 6)
        xi = (-i_q / 3 * inv - 1j * i_p / 3 * inv**2 - 1j * i_qp / 9 * inv**4 + i_8 * inv**5).imag / np.pi
        total += sign * complex(np.sum(w * 3 * xi / (u * (1 - sign * z * u**3))))
    return total


def part_g() -> None:
    print("\n== G: xi_K = (1/pi) arg D(. + i0), and log D(z) = int xi_K(t) / (t - z) dt")
    big_k = 20.0
    points = (2 + 1j, -5 + 0.5j, 40j, 30 + 5j)
    results: dict[int, list[complex]] = {}
    # in k = lam^(1/3): panels of width 1/8 for |k| < 2 (arg D moves fast near lam = -2.2), 1/4 up to 4, and 1 beyond
    edges = np.concatenate([np.linspace(0.0, 2.0, 17), np.linspace(2.25, 4.0, 8), np.arange(5.0, big_k + 0.5)])
    for order in (8, 12):
        ks_pos, w_pos = gauss_panels(edges=edges, order=order)
        ks, w = np.concatenate([-ks_pos[::-1], ks_pos]), np.concatenate([w_pos[::-1], w_pos])
        d, phase = phase_on_line(ks=ks, pot=POT, eigenvalues=())
        arg_zeta2 = -np.pi / 3 * np.sign(ks)
        arg_d = phase - phase[-1] + np.angle(d[-1]) - (arg_zeta2 - arg_zeta2[-1])
        xi_k = arg_d / np.pi
        if order == 12:
            winding = (arg_d[0] - np.angle(d[0])) / (2 * np.pi)
            jump = xi_k[ks > 0][0] - xi_k[ks < 0][-1]
            print(f"   arg D followed from +infinity to -infinity returns to 0: winding {winding:+.2e};"
                  f" xi_K({ks[ks > 0][0] ** 3:.1e}) - xi_K({ks[ks < 0][-1] ** 3:.1e}) = {jump:.6f} (2/3 in the limit)")
            assert abs(winding) < 1e-9 and abs(jump - 2 / 3) < 1e-2
            print("   xi_K at lam = -1000, -10, -0.1, 0.1, 10, 1000: "
                  + ", ".join(f"{float(np.interp(np.cbrt(t), ks, xi_k)):+.4f}"
                              for t in (-1000, -10, -0.1, 0.1, 10, 1000)))
        results[order] = [complex(np.sum(w * 3 * ks**2 * xi_k / (ks**3 - z))) + tail(z=z, big_k=big_k) for z in points]
    for j, z in enumerate(points):
        exact = jost(lam=z)[0]
        value = results[12][j]
        err = abs(np.exp(value) - exact) / abs(exact)
        print(f"   z = {z!s:>9}  int xi_K/(t - z) dt = {value:.9f}  (order 8 against 12: {abs(results[8][j] - value):.1e})"
              f"  log D(z) = {np.log(exact):.9f}  |exp(integral) - D| / |D| = {err:.1e}")
        assert err < 1e-6 and abs(results[8][j] - value) < 1e-5


def symmetric_conditions(v: np.ndarray, t: float) -> list[float]:
    """For even q_1 and p: psi is a multiple of chi iff psi'(0)/psi(0) is imaginary and psi''(0)/psi(0) is real."""
    u0, u1, u2 = jet_at_zero(lam=float(v[0]), pot=even_family(s=float(v[1]), t=t))
    return [float((u1 / u0).real), float((u2 / u0).imag)]


def jet_at_zero(lam: float, pot: Potential) -> np.ndarray:
    """The jet at x = 0 of the solution that is exp(zeta (x + a)) for x <= -a."""
    zeta = zeta_plus(lam)
    return jets_from(-A_SUPPORT, [0.0], lam, np.array([1.0, zeta, zeta**2], dtype=complex), pot)[:, 0]


def part_h() -> None:
    print("\n== H: an eigenvalue in the continuous spectrum, for q_1 = s bump(x/a), p = t bump(x/a)")
    t_final = 2.0
    v = np.array([-17.78, 35.69])
    for t in np.linspace(0.0, t_final, 5):
        found = root(symmetric_conditions, v, args=(float(t),), tol=1e-13)
        assert found.success, found.message
        v = found.x
        print(f"   t = {t:.1f}: lam = {v[0]:.10f}, s = {v[1]:.10f}")
    lam0, s0 = float(v[0]), float(v[1])
    pot = even_family(s=s0, t=t_final)
    # for even coefficients 3 zeta^2 D = psi(0)^2 (2 r^2 + 2i (w + r y)), psi'(0)/psi(0) = r + i y,
    # w = Im psi''(0)/psi(0)
    for lam in (-30.0, -5.0, 3.0, 12.0):
        u0, u1, u2 = jet_at_zero(lam=lam, pot=pot)
        r, y, w = (u1 / u0).real, (u1 / u0).imag, (u2 / u0).imag
        left, right = 3 * zeta_plus(lam) ** 2 * right_coefficients(lam=lam, pot=pot)[0], u0**2 * (
            2 * r * r + 2j * (w + r * y))
        print(f"   lam = {lam:5.1f}: 3 zeta^2 D = psi(0)^2 (2 r^2 + 2i (w + r y)) to {abs(left - right) / abs(left):.1e}")
        assert abs(left - right) < 1e-8 * abs(left)
    zeta = zeta_plus(lam0)
    d, alpha, beta = right_coefficients(lam=lam0, pot=pot)
    print(f"   on the right psi = d e^(zeta t) + alpha e^(ikt) + beta e^(-conj(zeta) t): |d/beta| = {abs(d / beta):.1e},"
          f" |alpha/beta| = {abs(alpha / beta):.1e}")
    assert abs(d / beta) < 1e-8 and abs(alpha / beta) < 1e-8
    grid = np.linspace(-A_SUPPORT, A_SUPPORT, 4001)
    psi = jost(lam=lam0, grid=grid, pot=pot)[1][0]
    chi = jost_right(lam=lam0, grid=grid, pot=pot)[0]
    ratio = float(np.max(np.abs(psi - beta * chi)) / np.max(np.abs(psi)))
    print(f"   psi = beta chi on [-a, a]: max |psi - beta chi| / max |psi| = {ratio:.1e}; so psi is square integrable")
    assert ratio < 1e-7
    # D'(lam_0) = -(i / (3 zeta^2)) int psi conj(chi) dx; outside [-a,
    # a] the integrand is beta |chi|^2 with chi explicit
    inner = simpson(values=psi * np.conj(chi), step=float(grid[1] - grid[0]))
    outer = beta * (1 + 1 / abs(beta) ** 2) / (2 * zeta.real)
    formula = -1j / (3 * zeta**2) * np.exp(-2 * A_SUPPORT * zeta) * (inner + outer)
    numeric = d_prime(lam=lam0, pot=pot)
    err = abs(formula - numeric) / abs(numeric)
    print(f"   D'(lam_0) = {numeric:.6e} by differences, {formula:.6e} from the eigenfunction  ({err:.1e})")
    assert err < 1e-6
    # the count of all eigenvalues: the continuous variation of arg D over the line is pi (N - 2/3)
    ks = np.concatenate([np.linspace(-16.0, -0.01, 200), np.linspace(0.01, 16.0, 200)])
    for name, potential, known in (("the potential of parts A to G", POT, ()), ("this potential", pot, (lam0,))):
        variation = continuous_variation(ks=ks, pot=potential, eigenvalues=known)
        count = variation / np.pi + 2 / 3
        print(f"   {name}: continuous variation of arg D = {variation:+.9f} = pi (N - 2/3) with N = {count:.9f}")
        assert abs(count - len(known)) < 1e-6, count


if __name__ == "__main__":
    part_a()
    part_b()
    part_c()
    part_d()
    part_e()
    part_f()
    part_g()
    part_h()
    print("\nALL PASS")
