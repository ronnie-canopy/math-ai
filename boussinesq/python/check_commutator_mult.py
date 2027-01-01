"""Check of Part II, Proposition 4.2 (prop:velmult): multiplicity one for periodic H when -3 d^2 - q_1 >= 0.

H = i(d^3 + q_1 d + q_1'/2) - p, period one. The proof integrates the identity (I, eq:convexjet)
    (|u|^2)'' = 3|u'|^2 - q_1|u|^2 + B(u, u)
over a period for a Bloch solution with a multiplier of modulus one, which gives
    B(psi, psi) = -<3|psi'|^2 - q_1|psi|^2>,
and uses B-orthogonality of Bloch solutions with distinct unimodular multipliers and the signature (1, 2) of B.

Tested here:
 (A) the identity for an arbitrary smooth complex u, exactly (sympy, real and imaginary parts as symbols);
 (B) the period formula for B and the B-orthogonality on the three Bloch solutions of the potential of
     Proposition II.2.1 (q_1 = 12 + 2 cos 2 pi x + sin 4 pi x, p = 3/2 sin 2 pi x + 1/2 cos 4 pi x + 3/10) at two
     energies of multiplicity three; exactly one Bloch solution has B > 0 (no closed form for these coefficients);
 (C) two examples with q_1 positive on an interval but m_* >= 0, certified by a positive periodic supersolution
     w = exp(a cos 2 pi x) (ground state representation; the positivity of -3w''/w - q_1 is checked exactly), and
     no detected multiplicity three: g(lambda) = max_j |log|rho_j|| stays away from 0 on a grid and after
     local minimization at the best grid points (g = 0 also at collisions with all multipliers unimodular);
 (D) the published special case, Theorem 1.3 of Badanin and Korotyaev (J. Differential Equations 253 (2012)):
     H_eps = i d^3 + eps(i P d + i d P + Q), mean-zero P,
     for small nonzero eps has a multiplicity-three interval near 0 if h = (2/3) sum (|P_n|^2/(2 pi n)^2 - 3|Q_n|^2/(2
     pi n)^4) > 0, and none if h < 0. In our notation q_1 = 2 eps P, p = -eps Q.
     With P = cos 2 pi x: Q = 0 (h > 0) gives multiplicity three near 0, Q = 6 cos 2 pi x (h < 0) gives none,
     although in both cases m_* < 0 (q_1 has mean zero). So m_* >= 0 is sufficient, not necessary;
 (E) the cutoff identity of the remark after the proposition: 3|(eta psi)'|^2 - q_1|eta psi|^2 minus
     (2 eta'^2 - eta eta'')|psi|^2 + eta^2 B(psi, psi) is an exact derivative for arbitrary smooth eta, psi, q_1
     (all Euler-Lagrange expressions vanish).
Traps: the multiplicity-three intervals of (D) have width about 4 h^(3/2) eps^3, so they are found by minimizing
g, not by a grid; distinct multipliers are needed for B-orthogonality (energies chosen away from collisions).
"""

import time

import numpy as np
import sympy as sp
from lax3 import TWO_PI, floquet, lagrange_form, monodromy
from scipy.integrate import solve_ivp
from scipy.optimize import minimize_scalar


def part_a() -> None:
    x = sp.symbols("x", real=True)
    a, b, q1 = (sp.Function(n, real=True)(x) for n in ("a", "b", "q1"))
    u = a + sp.I * b
    ub = a - sp.I * b
    mod2 = sp.expand(u * ub)
    B = sp.diff(u, x, 2) * ub - sp.diff(u, x) * sp.diff(ub, x) + u * sp.diff(ub, x, 2) + q1 * u * ub
    rhs = 3 * sp.diff(u, x) * sp.diff(ub, x) - q1 * u * ub + B
    assert sp.simplify(sp.expand(sp.diff(mod2, x, 2) - rhs)) == 0
    print("(A) (|u|^2)'' = 3|u'|^2 - q1|u|^2 + B(u,u) for arbitrary smooth u: exact")


def pot_per():
    def q1(x):
        return 12 + 2 * np.cos(TWO_PI * x) + np.sin(2 * TWO_PI * x)

    def dq1(x):
        return -TWO_PI * 2 * np.sin(TWO_PI * x) + 2 * TWO_PI * np.cos(2 * TWO_PI * x)

    def p(x):
        return 1.5 * np.sin(TWO_PI * x) + 0.5 * np.cos(2 * TWO_PI * x) + 0.3
    return (q1, dq1, p, lambda x: 0.0)


def period_average(lam: float, jet: np.ndarray, pot) -> tuple[float, float]:
    """<3|psi'|^2 - q1|psi|^2> and <|psi|^2> over [0, 1] for the solution with the given jet at 0."""
    q1, dq1, p, _ = pot
    z = -1j * lam

    def f(x, s):
        v = s[:3]
        dv = [v[1], v[2], (z - 1j * p(x) - 0.5 * dq1(x)) * v[0] - q1(x) * v[1]]
        return np.array(dv + [3 * abs(v[1]) ** 2 - q1(x) * abs(v[0]) ** 2, abs(v[0]) ** 2], dtype=complex)
    s = solve_ivp(f, (0, 1), np.concatenate([jet, [0, 0]]).astype(complex), rtol=1e-12, atol=1e-13,
                  method="DOP853")
    return float(s.y[3, -1].real), float(s.y[4, -1].real)


def part_b() -> None:
    pot = pot_per()
    worst = 0.0
    for lam in (5.0, -7.0):
        rho, jets = floquet(lam, 0.0, pot)
        assert np.allclose(np.abs(rho), 1, atol=1e-9), rho
        assert min(abs(rho[i] - rho[j]) for i in range(3) for j in range(i)) > 1e-2
        Bs = []
        for j in range(3):
            v = jets[:, j]
            B = lagrange_form(v, v, pot[0](0.0))
            Q, _ = period_average(lam, v, pot)
            assert abs(B.imag) < 1e-9
            worst = max(worst, abs(B.real + Q) / max(1.0, abs(Q)))
            Bs.append(B.real)
            for k in range(j):
                worst = max(worst, abs(lagrange_form(v, jets[:, k], pot[0](0.0))))
        assert sum(b > 0 for b in Bs) == 1 and sum(b < 0 for b in Bs) == 2, Bs
    assert worst < 1e-8, worst
    print(f"(B) potential of Prop. II.2.1, lambda = 5, -7: B = -<3|psi'|^2 - q1|psi|^2>, B-orthogonality; "
          f"signs (+,-,-); max error {worst:.1e}")


def trig(c0, a, P=0.0, b=0.0):
    """q1 = c0 + a cos 2 pi x, p = P + b sin(2 pi x + 0.4)."""
    return (lambda x: c0 + a * np.cos(TWO_PI * x), lambda x: -TWO_PI * a * np.sin(TWO_PI * x),
            lambda x: P + b * np.sin(TWO_PI * x + 0.4), lambda x: 0.0)


def g(lam: float, pot) -> float:
    return float(np.max(np.abs(np.log(np.abs(np.linalg.eigvals(monodromy(lam, 0.0, pot, rtol=1e-10)))))))


def min_g(pot, lo: float, hi: float, n: int) -> tuple[float, float]:
    grid = np.linspace(lo, hi, n)
    vals = np.array([g(t, pot) for t in grid])
    best, arg = float(vals.min()), float(grid[vals.argmin()])
    step = grid[1] - grid[0]
    for i in np.argsort(vals)[:5]:
        r = minimize_scalar(lambda t: g(t, pot), bounds=(grid[i] - step, grid[i] + step), method="bounded",
                            options={"xatol": 1e-10})
        if r.fun < best:
            best, arg = float(r.fun), float(r.x)
    return best, arg


def part_c() -> None:
    x = sp.symbols("x", real=True)
    for c0, a in ((sp.Rational(-1, 2), 2), (sp.Rational(-1, 10), 3)):
        # w = exp(s cos 2 pi x) with 3 s (2 pi)^2 = a cancels the cosine: -3w''/w - q1 = -c0 - 3 s^2 (2 pi)^2 sin^2
        s = sp.Rational(a, 3) / (2 * sp.pi) ** 2
        w = sp.exp(s * sp.cos(2 * sp.pi * x))
        expr = sp.simplify(-3 * sp.diff(w, x, 2) / w - (c0 + a * sp.cos(2 * sp.pi * x)))
        target = -c0 - 3 * s**2 * (2 * sp.pi) ** 2 * sp.sin(2 * sp.pi * x) ** 2
        assert sp.simplify(expr - target) == 0
        margin = -c0 - 3 * s**2 * (2 * sp.pi) ** 2  # minimum over x
        assert margin > 0, margin
        pot = trig(float(c0), float(a), 0.0, 1.5)
        L = 2 * (float(c0 + a) / 3) ** 1.5 + 1.5 + 1
        best, arg = min_g(pot, -L, L, 201)
        assert best > 1e-3, (best, arg)
        print(f"(C) q1 = {c0} + {a} cos 2 pi x (max {float(c0 + a)} > 0), p = 1.5 sin(2 pi x + 0.4): "
              f"-3w''/w - q1 >= {float(margin):.4f} > 0 exactly; min g on [-{L:.2f}, {L:.2f}] = {best:.3e} > 0")


def part_d() -> None:
    eps = 0.3
    for Q, expect3 in ((0.0, True), (6.0, False)):
        h = (2 / 3) * (0.25 / TWO_PI**2 - 3 * (Q / 2) ** 2 / TWO_PI**4)
        assert (h > 0) == expect3
        pot = (lambda x: 2 * eps * np.cos(TWO_PI * x), lambda x: -2 * eps * TWO_PI * np.sin(TWO_PI * x),
               lambda x, Q=Q: -eps * Q * np.cos(TWO_PI * x), lambda x: 0.0)
        best, arg = min_g(pot, -0.05, 0.05, 101)
        width = 4 * abs(h) ** 1.5 * eps**3
        if expect3:
            assert best < 1e-7, best
            # measure the interval: g = 0 inside (up to ~1e-9), positive outside; bisect each end
            ends = []
            for sgn in (1, -1):
                inside, outside = arg, arg + sgn * 10 * width
                assert g(outside, pot) > 1e-3
                for _ in range(40):
                    mid = (inside + outside) / 2
                    inside, outside = (mid, outside) if g(mid, pot) < 1e-7 else (inside, mid)
                ends.append(inside)
            measured = ends[0] - ends[1]
            assert abs(measured / width - 1) < 0.15, (measured, width)
            print(f"(D) Badanin-Korotyaev Thm 1.3, eps = {eps}, Q = 0: h = {h:.4f} > 0, multiplicity three on an "
                  f"interval of width {measured:.3e} about {arg:.1e}; their (1.19) predicts 4 h^1.5 eps^3 = "
                  f"{width:.3e}; m_* < 0 since <q1> = 0")
        else:
            assert best > 1e-4, best
            print(f"(D) Q = 6 cos 2 pi x: h = {h:.4f} < 0, min g near 0 = {best:.2e} > 0 on the tested points, "
                  f"although m_* < 0. So m_* >= 0 is not necessary")


def part_e() -> None:
    from sympy.calculus.euler import euler_equations
    x = sp.symbols("x", real=True)
    a, b, eta, q1 = (sp.Function(n, real=True)(x) for n in ("a", "b", "eta", "q1"))
    psi, psib = a + sp.I * b, a - sp.I * b

    def d(f, k=1):
        return sp.diff(f, x, k)
    B = d(psi, 2) * psib - d(psi) * d(psib) + psi * d(psib, 2) + q1 * psi * psib
    lhs = 3 * d(eta * psi) * d(eta * psib) - q1 * eta**2 * psi * psib
    rhs = (2 * d(eta) ** 2 - eta * d(eta, 2)) * psi * psib - eta**2 * B
    y = psi * psib
    primitive = eta*d(eta)*y + eta**2*d(y)
    assert sp.expand(lhs - rhs - d(primitive)) == 0
    eqs = euler_equations(sp.expand(lhs - rhs), [a, b, eta, q1], x)
    assert all(sp.simplify(e.lhs) == 0 for e in eqs)
    assert sp.simplify(sp.diff(sp.expand(lhs - rhs), q1)) == 0
    print("(E) cutoff identity: difference is an exact derivative (Euler-Lagrange expressions vanish)")


def main() -> None:
    t0 = time.time()
    part_a()
    part_b()
    part_c()
    part_d()
    part_e()
    print(f"ALL PASS ({time.time() - t0:.1f} s)")


if __name__ == "__main__":
    main()
