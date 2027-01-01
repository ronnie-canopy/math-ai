"""Coefficients of compact support with an eigenvalue at a prescribed real energy (Proposition IV.2.3).

Let lam_0 != 0 be real, nu = -lam_0^(1/3) / 2 and kappa = sqrt(3) |nu|. Let s and t be smooth real functions with
s = kappa for x <= -a, s = -kappa for x >= a, and t = nu for |x| >= a. Put phi = exp(int (s + i t) dx) and
    q_1 = 3 t^2 - s^2 - 2 s',      p = -lam_0 - 2 s^2 t - 2 t^3 - 3 s t' - s' t - t''.
Then q_1 and p are smooth and real with support in [-a, a], H phi = lam_0 phi, and phi decays exponentially.

 A. Exact: the formulas solve H phi = lam_0 phi for arbitrary functions s, t;
    q_1 |phi|^2 = |phi'|^2 - 2 Re(phi'' conj(phi)), that is B(phi, phi) = 0; q_1 = p = 0 where s = +-kappa and t = nu;
    s = -kappa tanh(kappa x), t = nu gives the decaying soliton of Proposition 6.7.
 B. Numerical, independent of the formulas for phi: for three choices of (lam_0, s, t) with a = 3/2 the function D of
    Proposition 5.8 is computed by integrating H psi = lam psi. D(lam_0) = 0 and alpha(lam_0) = 0; the solution psi is a
    multiple of phi; and the number of eigenvalues from the Levinson-type formula of Proposition 5.12(v).
 C. Exact: the example of Deift, Tomei and Trubowitz (CPAM 35 (1982), Remark 2 after Theorem 1, (17)) in their
    convention L = i d^3 - i (2 q d + q') + p (so q = -q_1/2 and their p is -p here).
    The function e^(-i mu x) / cosh(sqrt3 mu x) is an eigenfunction with eigenvalue 8 mu^3 when q = -9 mu^2 / (2 cosh^2)
    and p = 9 mu^3 / cosh^2. The printed p = 9 mu^2 / cosh^2 fails; this is a misprint.
    It is the soliton case of A with nu = -mu.
"""

import math

import julia_transfer as jt
import numpy as np
import sympy as sp
from check_boundary_xi import Potential
from check_scattering import (
    A_SUPPORT,
    bump,
    continuous_variation,
    dbump,
    jost,
    right_coefficients,
    unused,
)


def part_a() -> None:
    print("== A: the coefficients from the eigenfunction, exact")
    x, lam0 = sp.symbols("x lambda_0", real=True)
    nu = sp.Symbol("nu", real=True)
    s, t = (fn(x) for fn in sp.symbols("s t", cls=sp.Function))
    ds, dt = sp.diff(s, x), sp.diff(t, x)
    q1 = 3 * t**2 - s**2 - 2 * ds
    p = -lam0 - 2 * s**2 * t - 2 * t**3 - 3 * s * dt - ds * t - sp.diff(t, x, 2)
    ratio = [sp.Integer(1)]  # phi^(j) / phi
    for _ in range(3):
        ratio.append(sp.expand(sp.diff(ratio[-1], x) + (s + sp.I * t) * ratio[-1]))
    equation = sp.I * ratio[3] + sp.I * q1 * ratio[1] + sp.I / 2 * sp.diff(q1, x) - p - lam0
    assert sp.expand(equation) == 0
    conj = ratio[2].subs(sp.I, -sp.I)
    square = ratio[1] * ratio[1].subs(sp.I, -sp.I)
    assert sp.expand(square - ratio[2] - conj - q1) == 0
    print("   H phi = lambda_0 phi for all s, t, and q_1 |phi|^2 = |phi'|^2 - 2 Re(phi'' conj(phi))")
    for sign in (1, -1):
        constant = {s: sign * sp.sqrt(3) * nu, t: nu}
        assert sp.expand(q1.subs(constant).doit()) == 0
        assert sp.expand(p.subs(constant).doit().subs(lam0, -8 * nu**3)) == 0
    print("   q_1 = p = 0 where s = +-sqrt(3) nu and t = nu, with lambda_0 = -8 nu^3")
    kap = sp.sqrt(3) * nu
    soliton = {s: -kap * sp.tanh(kap * x), t: nu}
    q_sol, p_sol = q1.subs(soliton).doit(), p.subs(soliton).doit().subs(lam0, -8 * nu**3)
    assert sp.simplify((q_sol - 3 * kap**2 / sp.cosh(kap * x) ** 2).rewrite(sp.exp)) == 0
    assert sp.simplify((p_sol - 3 * nu * kap**2 / sp.cosh(kap * x) ** 2).rewrite(sp.exp)) == 0
    print("   s = -kappa tanh(kappa x), t = nu: q_1 = 3 kappa^2 sech^2, p = 3 nu kappa^2 sech^2, the decaying soliton")


def ddbump(t: float) -> float:
    if abs(t) >= 1:
        return 0.0
    u = 1 - t * t
    return bump(t) * ((2 * t / u**2) ** 2 - 2 / u**2 - 8 * t * t / u**3)


def dddbump(t: float) -> float:
    """The third derivative, from bump = exp(1 - 1/u), through the logarithmic derivative m = -2 t / u^2."""
    if abs(t) >= 1:
        return 0.0
    u = 1 - t * t
    m = -2 * t / u**2
    dm = -2 / u**2 - 8 * t**2 / u**3
    ddm = -24 * t / u**3 - 48 * t**3 / u**4
    return bump(t) * (m**3 + 3 * m * dm + ddm)


def step(tau: float) -> tuple[float, float, float]:
    """S(tau) = tanh(tau / (1 - tau^2)), smooth, equal to -1 and 1 outside (-1, 1); with S' and S''."""
    if abs(tau) >= 1 - 1e-9:
        return math.copysign(1.0, tau), 0.0, 0.0
    u = 1 - tau * tau
    y, dy, ddy = tau / u, (1 + tau * tau) / u**2, (6 * tau + 2 * tau**3) / u**3
    if abs(y) > 300:
        return math.copysign(1.0, tau), 0.0, 0.0
    th, sech2 = math.tanh(y), 1 / math.cosh(y) ** 2
    return th, sech2 * dy, sech2 * (ddy - 2 * th * dy * dy)


class Prescribed:
    """The coefficients for s = -kappa S(x / a) + b_s bump'(x / a), t = nu + b_t bump(x / a)."""

    def __init__(self, lam0: float, b_s: float, b_t: float) -> None:
        self.lam0, self.b_s, self.b_t = lam0, b_s, b_t
        self.nu = -float(np.cbrt(lam0)) / 2
        self.kappa = math.sqrt(3) * abs(self.nu)

    def s_jet(self, x: float) -> tuple[float, float, float]:
        tau = x / A_SUPPORT
        st, dst, ddst = step(tau=tau)
        return (-self.kappa * st + self.b_s * dbump(tau), (-self.kappa * dst + self.b_s * ddbump(tau)) / A_SUPPORT,
                (-self.kappa * ddst + self.b_s * dddbump(tau)) / A_SUPPORT**2)

    def t_jet(self, x: float) -> tuple[float, float, float]:
        tau = x / A_SUPPORT
        return self.nu + self.b_t * bump(tau), self.b_t * dbump(tau) / A_SUPPORT, self.b_t * ddbump(tau) / A_SUPPORT**2

    def q1(self, x: float) -> float:
        s, ds, _ = self.s_jet(x=x)
        return 3 * self.t_jet(x=x)[0] ** 2 - s**2 - 2 * ds

    def dq1(self, x: float) -> float:
        s, ds, dds = self.s_jet(x=x)
        t, dt, _ = self.t_jet(x=x)
        return 6 * t * dt - 2 * s * ds - 2 * dds

    def p(self, x: float) -> float:
        s, ds, _ = self.s_jet(x=x)
        t, dt, ddt = self.t_jet(x=x)
        return -self.lam0 - 2 * s**2 * t - 2 * t**3 - 3 * s * dt - ds * t - ddt

    def potential(self) -> Potential:
        return jt.attach_table((lambda x: self.q1(x), self.dq1, self.p, unused), -A_SUPPORT, A_SUPPORT, 200)

    def phi(self, grid: np.ndarray) -> np.ndarray:
        """exp(int (s + i t)) on an equidistant grid with an odd number of points, at every second point (Simpson)."""
        rate = np.array([self.s_jet(x=float(x))[0] + 1j * self.t_jet(x=float(x))[0] for x in grid])
        h = grid[1] - grid[0]
        pieces = h / 3 * (rate[0:-2:2] + 4 * rate[1:-1:2] + rate[2::2])
        return np.exp(np.concatenate([[0], np.cumsum(pieces)]))


def part_c() -> None:
    x = sp.Symbol("x", real=True)
    mu = sp.Symbol("mu", positive=True)
    c = sp.cosh(sp.sqrt(3) * mu * x)
    phi = sp.exp(-sp.I * mu * x) / c

    def residual(q, p):
        lphi = sp.I * sp.diff(phi, x, 3) - sp.I * (2 * q * sp.diff(phi, x) + sp.diff(q, x) * phi) + p * phi
        return sp.simplify(((lphi - 8 * mu**3 * phi) / phi).rewrite(sp.exp))

    q = -sp.Rational(9, 2) * mu**2 / c**2
    assert residual(q, 9 * mu**3 / c**2) == 0
    printed = residual(q, 9 * mu**2 / c**2)
    assert printed != 0 and abs(complex(printed.subs({x: 0.3, mu: 0.7}).evalf())) > 0.1
    # Our formulas of Proposition IV.2.3 with nu = -mu, kappa = sqrt3 mu, s = -kappa tanh(kappa x), t = nu.
    nu, kappa = -mu, sp.sqrt(3) * mu
    s_ = -kappa * sp.tanh(kappa * x)
    q1 = kappa**2 - s_**2 - 2 * sp.diff(s_, x)
    p_ours = nu * (2 * kappa**2 - 2 * s_**2 - sp.diff(s_, x))
    assert sp.simplify(q1 + 2 * q) == 0 and sp.simplify(p_ours + 9 * mu**3 / c**2) == 0
    print("C. Deift-Tomei-Trubowitz (17): eigenvalue 8 mu^3 with p = 9 mu^3/cosh^2 (printed mu^2 fails); same as the soliton of A")


def part_b() -> None:
    print("\n== B: D(lambda) from the differential equation alone, support [-3/2, 3/2]")
    for lam0, b_s, b_t in ((-8.0, 0.0, 0.0), (3.0, 0.0, 0.0), (-2.0, 0.4, 0.7)):
        case = Prescribed(lam0=lam0, b_s=b_s, b_t=b_t)
        pot = case.potential()
        edge = max(abs(f(sign * A_SUPPORT)) for f in (case.q1, case.p) for sign in (1.0, -1.0))
        xs = np.linspace(-A_SUPPORT, A_SUPPORT, 2001)
        for x in (-0.9, -0.2, 0.55):  # q_1' against a difference quotient of q_1
            assert abs((case.q1(x=x + 1e-5) - case.q1(x=x - 1e-5)) / 2e-5
                       - case.dq1(x=x)) < 1e-5 * (1 + abs(case.dq1(x=x)))
        d, alpha, beta = right_coefficients(lam=lam0, pot=pot)
        near = abs(right_coefficients(lam=lam0 * 1.01, pot=pot)[0] / beta)
        psi = jost(lam=lam0, grid=xs, pot=pot)[1][0][::2]
        phi = case.phi(grid=xs)
        shape = float(np.max(np.abs(psi / psi[0] - phi)) / np.max(np.abs(phi)))
        ks = np.concatenate([np.linspace(-16.0, -0.01, 200), np.linspace(0.01, 16.0, 200)])
        count = continuous_variation(ks=ks, pot=pot, eigenvalues=(lam0,)) / np.pi + 2 / 3
        size_q, size_p = (max(abs(f(float(x))) for x in xs) for f in (case.q1, case.p))
        print(f"   lam_0 = {lam0:+.1f}, (b_s, b_t) = ({b_s}, {b_t}): max |q_1| = {size_q:.3f}, max |p| = {size_p:.3f}, at +-a {edge:.0e};"
              f" |D/beta| = {abs(d / beta):.1e} (at 1.01 lam_0: {near:.1e}), |alpha/beta| = {abs(alpha / beta):.1e};"
              f" psi against phi {shape:.1e}; number of eigenvalues {count:.9f}")
        assert abs(d / beta) < 1e-9 and abs(alpha / beta) < 1e-9 and near > 1e-4 and shape < 1e-8 and edge < 1e-12
        assert abs(count - round(count)) < 1e-6 and round(count) >= 1, count


if __name__ == "__main__":
    part_a()
    part_b()
    part_c()
    print("\nALL PASS")
