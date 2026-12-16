"""Theorem 4.6 with j = 1 for coefficients that are not finite-gap.

For the periodic potential of check_boundary_xi.py, which has no curve,
    q_1 = 4 cos(2 pi x) + 2 sin(4 pi x),    p = 3 sin(2 pi x) + 1 + (3/2) cos(4 pi x),
the theorem says, at every x,
    lim_{R -> infinity} [ int_{-R}^{R} lam (xi - xi_0) dlam - D_1(R) ] = -d_6(x),
    D_1(R) = (sqrt3 / 4 pi) q_1 R^(4/3) - (sqrt3 / 12 pi) q_1^2 R^(2/3),
    d_6 = (108 p^2 + 16 q_1^3 + 60 q_1 q_1'' + 45 q_1'^2 + 12 q_1'''') / 324.
The earlier tests of this formula used finite-gap coefficients, where xi is known in closed form.

How the left side is computed. With o(lam) = (xi - xi_0)(lam) - (xi - xi_0)(-lam) for lam > 0, and its first two
terms t(lam) = (sqrt3 / 3 pi) q_1 lam^(-2/3) - (sqrt3 / 18 pi) q_1^2 lam^(-4/3), whose integral against lam is D_1,
    limit = int_{-R0}^{R0} lam (xi - xi_0) dlam - D_1(R0) + int_{R0}^{infinity} lam (o - t) dlam.
 - |lam| < R0 = 300: xi from the monodromy matrix at lam + 1e-7 i.
 - R0 < lam < R1 = 2e4: o from the two Weyl solutions (no monodromy matrix), Simpson's rule in log(lam).
 - lam > R1: lam (o - t) = c_8 lam^(-5/3) + c_10 lam^(-7/3) + ..., with c_8 = -(sqrt3 / pi) d_8 known from Lemma 6.1
   and c_10 fitted at R1.
Double precision limits R1: an error eps in xi contributes eps R1^2 / 2.
"""

import sys
import time

import numpy as np
import sympy as sp
from check_borg import EXPECTED, P, Q
from check_boundary_xi import green_monodromy, periodic, xi_minus_free

ROOT3: float = float(np.sqrt(3))


def coefficient(j: int, x0: float) -> float:
    """d_j(x0) for the periodic potential, from the formulas of Lemma 6.1 (checked exactly by check_borg.py)."""
    x = sp.Symbol("x")
    q1 = 4 * sp.cos(2 * sp.pi * x) + 2 * sp.sin(4 * sp.pi * x)
    p = 3 * sp.sin(2 * sp.pi * x) + 1 + sp.Rational(3, 2) * sp.cos(4 * sp.pi * x)
    subs = {Q[k]: sp.diff(q1, x, k) for k in range(8)} | {P[k]: sp.diff(p, x, k) for k in range(8)}
    return float(EXPECTED[j].subs(subs).subs(x, sp.Rational(str(x0))))


def main() -> None:
    x0: float = float(sys.argv[1]) if len(sys.argv) > 1 else 0.3
    pot = periodic()
    q1_0 = pot[0](x0)
    d6, d8 = coefficient(j=6, x0=x0), coefficient(j=8, x0=x0)
    print(f"x = {x0}: q_1 = {q1_0:.6f}, d_6 = {d6:.6f}, d_8 = {d8:.4f}")

    def d1(r: float) -> float:
        return ROOT3 / (4 * np.pi) * q1_0 * r ** (4 / 3) - ROOT3 / (12 * np.pi) * q1_0**2 * r ** (2 / 3)

    def rest(lam: float) -> float:
        """lam (o - t)(lam) for lam > 0."""
        odd = xi_minus_free(lam=lam, x0=x0, pot=pot) - xi_minus_free(lam=-lam, x0=x0, pot=pot)
        t = ROOT3 / (3 * np.pi) * q1_0 * lam ** (-2 / 3) - ROOT3 / (18 * np.pi) * q1_0**2 * lam ** (-4 / 3)
        return lam * (odd - t)

    r0, r1 = 300.0, 2e4
    t0 = time.time()
    u = np.linspace(-np.arcsinh(r0 / 2), np.arcsinh(r0 / 2), 8001)
    lams = 2 * np.sinh(u)  # dense near 0, where xi has structure
    xi = np.array([np.angle(green_monodromy(lam=complex(lam, 1e-7), x0=x0, pot=pot)) / np.pi for lam in lams])
    w = 2 * np.cosh(u) * (u[1] - u[0])
    w[0] /= 2
    w[-1] /= 2
    low = float(np.sum(w * lams * (xi - np.where(lams > 0, 5 / 6, 1 / 6))))
    print(f"   |lam| < {r0:.0f}: integral {low:.5f}, D_1 = {d1(r0):.5f}   ({time.time() - t0:.0f} s)")

    s = np.linspace(np.log(r0), np.log(r1), 401)
    f = np.array([rest(lam=float(np.exp(v))) * float(np.exp(v)) for v in s])
    h = s[1] - s[0]
    middle = float(h / 3 * (f[0] + f[-1] + 4 * np.sum(f[1:-1:2]) + 2 * np.sum(f[2:-1:2])))
    c8 = -ROOT3 / np.pi * d8
    last = f[-1] / r1  # rest(r1)
    c10 = (last - c8 * r1 ** (-5 / 3)) * r1 ** (7 / 3)
    tail = c8 * 1.5 * r1 ** (-2 / 3) + c10 * 0.75 * r1 ** (-4 / 3)
    print(f"   {r0:.0f} < lam < {r1:.0e}: {middle:+.5f};   lam (o - t) at {r1:.0e}, times lam^(5/3): {last * r1 ** (5 / 3):.2f}"
          f" against c_8 = {c8:.2f};   tail {tail:+.5f} (its c_10 part {c10 * 0.75 * r1 ** (-4 / 3):+.5f})   ({time.time() - t0:.0f} s)")
    total = low - d1(r0) + middle + tail
    print(f"   left side {total:.5f},   -d_6 = {-d6:.5f},   difference {total + d6:+.1e}  (relative {abs(total + d6) / abs(d6):.1e})")
    assert abs(last * r1 ** (5 / 3) - c8) < 0.15 * abs(c8), "the coefficient of lam^(-8/3) in the odd part of xi"
    assert abs(total + d6) < 2e-3 * abs(d6)
    print("\nALL PASS")


if __name__ == "__main__":
    main()
