"""Theorem 4.6 (Part I) with j = 1 and j = 2 for coefficients that are not finite-gap.

For the periodic potential of check_boundary_xi.py, which has no curve,
    q_1 = 4 cos(2 pi x) + 2 sin(4 pi x),    p = 3 sin(2 pi x) + 1 + (3/2) cos(4 pi x),
the theorem says, at every x,
    lim_{R -> infinity} [ int_{-R}^{R} lam^j (xi - xi_0) dlam - D_j(R) ] = -d_(3j+3)(x),
    D_1(R) = (sqrt3 / 4 pi) q_1 R^(4/3) - (sqrt3 / 12 pi) q_1^2 R^(2/3),
    D_2(R) = (sqrt3 / 2 pi) (-(3/2) d_5 R^(4/3) + 3 d_7 R^(2/3)).
The earlier tests of this formula used finite-gap coefficients, where xi is known in closed form.

How the left side is computed. With a(lam) = (xi - xi_0)(lam), lam > 0, the odd part o = a(lam) - a(-lam) and the
even part e = a(lam) + a(-lam) have, by Corollary 4.3(iv) (eps_j^+ -/+ eps_j^-), the expansions
    o ~ (sqrt3/pi) (q_1/3 lam^(-2/3) - q_1^2/18 lam^(-4/3) - d_8 lam^(-8/3) + d_10 lam^(-10/3) - d_14 ... + d_16 ...),
    e ~ (sqrt3/pi) (-d_5 lam^(-5/3) + d_7 lam^(-7/3) - d_11 lam^(-11/3) + d_13 lam^(-13/3) - ...),
and, with t_j the terms that are integrated into D_j,
    limit = int_{-R0}^{R0} lam^j a dlam - D_j(R0) + int_{R0}^{infinity} lam^j (o or e - t_j) dlam.
 - |lam| < R0 = 300: xi from the monodromy matrix at lam + 1e-7 i.
 - R0 < lam < R1 = 1e5: from the two Weyl solutions (no monodromy matrix), Simpson's rule in log(lam).
 - lam > R1: the tail from the expansion, with d_8, d_10 (j = 1) and d_11 (j = 2) exact and the next two
   coefficients fitted on [R1/10, R1]. d_8 is Lemma 6.1; d_10 and d_11 are from the formal WKB method,
   check_resolvent_coeffs.py 13 (86 s; there b_k = i^k d_k, q0 = i p), which checks them against constant coefficients.
Double precision limits R1: an error eps in xi contributes eps R1^(j+1) / (j+1).
"""

import sys
import time

import numpy as np
import sympy as sp
from check_borg import EXPECTED
from check_boundary_xi import green_monodromy, periodic, xi_minus_free
from parallel import pmap

ROOT3: float = float(np.sqrt(3))
P = sp.symbols("P0:10", real=True)  # the same symbols as in check_borg for k < 8
Q = sp.symbols("Q0:10", real=True)

# d_10 and d_11, from b_10 and b_11 printed by check_resolvent_coeffs.py 13
EXTRA: dict[int, sp.Expr] = {
    10: -(1260 * P[0] ** 2 * Q[0] ** 2 + 2520 * P[0] * P[2] * Q[0] + 1260 * P[1] ** 2 * Q[0] + 360 * P[2] ** 2
          + 52 * Q[0] ** 5 + 540 * Q[0] ** 3 * Q[2] + 825 * Q[0] ** 2 * Q[1] ** 2 + 360 * Q[0] ** 2 * Q[4]
          + 1050 * Q[0] * Q[1] * Q[3] + 735 * Q[0] * Q[2] ** 2 + 60 * Q[0] * Q[6]) / 14580,
    11: (120 * P[0] ** 3 * Q[0] + 360 * P[0] ** 2 * P[2] + 504 * P[0] * P[1] ** 2 + 22 * P[0] * Q[0] ** 4
         + 216 * P[0] * Q[0] ** 2 * Q[2] + 330 * P[0] * Q[0] * Q[1] ** 2 + 144 * P[0] * Q[0] * Q[4]
         + 420 * P[0] * Q[1] * Q[3] + 294 * P[0] * Q[2] ** 2 + 24 * P[0] * Q[6] + 300 * P[1] * Q[0] ** 2 * Q[1]
         + 357 * P[1] * Q[0] * Q[3] + 840 * P[1] * Q[1] * Q[2] + 81 * P[1] * Q[5] + 76 * P[2] * Q[0] ** 3
         + 543 * P[2] * Q[0] * Q[2] + 450 * P[2] * Q[1] ** 2 + 186 * P[2] * Q[4] + 432 * P[3] * Q[0] * Q[1]
         + 270 * P[3] * Q[3] + 90 * P[4] * Q[0] ** 2 + 255 * P[4] * Q[2] + 144 * P[5] * Q[1] + 42 * P[6] * Q[0]
         + 6 * P[8]) / 729,
}


def coefficient(j: int, x0: float) -> float:
    """d_j(x0) for the periodic potential (d_2..d_9 checked exactly by check_borg.py, d_10, d_11 by WKB)."""
    x = sp.Symbol("x")
    q1 = 4 * sp.cos(2 * sp.pi * x) + 2 * sp.sin(4 * sp.pi * x)
    p = 3 * sp.sin(2 * sp.pi * x) + 1 + sp.Rational(3, 2) * sp.cos(4 * sp.pi * x)
    subs = {Q[k]: sp.diff(q1, x, k) for k in range(10)} | {P[k]: sp.diff(p, x, k) for k in range(10)}
    return float((EXPECTED | EXTRA)[j].subs(subs).subs(x, sp.Rational(str(x0))))


def simpson(f: np.ndarray, h: float) -> float:
    return float(h / 3 * (f[0] + f[-1] + 4 * np.sum(f[1:-1:2]) + 2 * np.sum(f[2:-1:2])))


def tail(lam: np.ndarray, rest: np.ndarray, exact: list[tuple[float, float]], fitted: list[float], r1: float,
         ) -> tuple[float, list[float]]:
    """int_{r1}^infinity of sum c lam^(-s) dlam: exact (c, s) pairs, then the powers in `fitted` fitted on [r1/10, r1]."""
    resid = rest - sum(c * lam ** (-s) for c, s in exact)
    use = lam >= r1 / 10
    coef = np.linalg.lstsq(np.stack([lam[use] ** (-s) for s in fitted], axis=1), resid[use], rcond=None)[0]
    pairs = exact + list(zip(coef.tolist(), fitted, strict=True))
    return sum(c * r1 ** (1 - s) / (s - 1) for c, s in pairs), coef.tolist()


def _xi_monodromy(args: tuple[float, float]) -> float:
    lam, x0 = args
    return float(np.angle(green_monodromy(lam=complex(lam, 1e-7), x0=x0, pot=periodic())) / np.pi)


def _xi_weyl(args: tuple[float, float]) -> float:
    lam, x0 = args
    return xi_minus_free(lam=lam, x0=x0, pot=periodic())


def main() -> None:
    x0: float = float(sys.argv[1]) if len(sys.argv) > 1 else 0.3
    pot = periodic()
    q1_0 = pot[0](x0)
    d = {j: coefficient(j=j, x0=x0) for j in (5, 6, 7, 8, 9, 10, 11)}
    print(f"x = {x0}: q_1 = {q1_0:.6f}, d_6 = {d[6]:.6f}, d_9 = {d[9]:.4f}")
    print("   d_8, d_10, d_11 =", ", ".join(f"{d[j]:.6e}" for j in (8, 10, 11)))

    r0, r1 = 300.0, 1e5
    t0 = time.time()
    u = np.linspace(-np.arcsinh(r0 / 2), np.arcsinh(r0 / 2), 8001)
    lams = 2 * np.sinh(u)  # dense near 0, where xi has structure
    xi = pmap(_xi_monodromy, [(float(v), x0) for v in lams])
    w = 2 * np.cosh(u) * (u[1] - u[0])
    w[0] /= 2
    w[-1] /= 2
    xi_free = xi - np.where(lams > 0, 5 / 6, 1 / 6)
    print(f"   xi on |lam| < {r0:.0f} from the monodromy matrix   ({time.time() - t0:.0f} s)")

    s = np.linspace(np.log(r0), np.log(r1), 801)
    lam = np.exp(s)
    both = pmap(_xi_weyl, [(float(v), x0) for v in np.concatenate([lam, -lam])])
    plus, minus = both[: len(lam)], both[len(lam):]
    print(f"   xi on {r0:.0f} < |lam| < {r1:.0e} from the Weyl solutions   ({time.time() - t0:.0f} s)")
    k = ROOT3 / np.pi

    # ---- j = 1
    print("\n== j = 1")
    d1 = ROOT3 / (4 * np.pi) * q1_0 * r0 ** (4 / 3) - ROOT3 / (12 * np.pi) * q1_0**2 * r0 ** (2 / 3)
    rest1 = lam * (plus - minus - k * (q1_0 / 3 * lam ** (-2 / 3) - q1_0**2 / 18 * lam ** (-4 / 3)))
    exact1 = [(-k * d[8], 5 / 3), (k * d[10], 7 / 3)]
    check1 = rest1[-1] * r1 ** (5 / 3) / exact1[0][0]
    tail1, fit1 = tail(lam, rest1, exact1, [11 / 3, 13 / 3], r1)
    low1 = float(np.sum(w * lams * xi_free))
    middle1 = simpson(rest1 * lam, s[1] - s[0])
    total1 = low1 - d1 + middle1 + tail1
    print(f"   parts: {low1:.5f}, -D_1 = {-d1:.5f}, {middle1:.5f}, tail {tail1:.5f};"
          f"   lam^(5/3) times the remainder at {r1:.0e} over c_8: {check1:.6f}; fitted {fit1[0]:.3e}, {fit1[1]:.3e}")
    print(f"   left side {total1:.6f},   -d_6 = {-d[6]:.6f},   difference {total1 + d[6]:+.1e}"
          f"  (relative {abs(total1 + d[6]) / abs(d[6]):.1e})")
    assert abs(check1 - 1) < 2e-3, "the coefficient of lam^(-8/3) in the odd part of xi"
    assert abs(total1 + d[6]) < 1e-5 * abs(d[6])

    # ---- j = 2
    print("\n== j = 2")
    d2 = ROOT3 / (2 * np.pi) * (-1.5 * d[5] * r0 ** (4 / 3) + 3 * d[7] * r0 ** (2 / 3))
    rest2 = lam**2 * (plus + minus - k * (-d[5] * lam ** (-5 / 3) + d[7] * lam ** (-7 / 3)))
    exact2 = [(-k * d[11], 5 / 3)]
    check2 = rest2[-1] * r1 ** (5 / 3) / exact2[0][0]
    tail2, fit2 = tail(lam, rest2, exact2, [7 / 3, 11 / 3], r1)
    low2 = float(np.sum(w * lams**2 * xi_free))
    middle2 = simpson(rest2 * lam, s[1] - s[0])
    total2 = low2 - d2 + middle2 + tail2
    print(f"   parts: {low2:.3f}, -D_2 = {-d2:.3f}, {middle2:.3f}, tail {tail2:.3f};"
          f"   lam^(5/3) times the remainder at {r1:.0e} over c_11: {check2:.6f}; fitted {fit2[0]:.3e}, {fit2[1]:.3e}")
    print(f"   left side {total2:.3f},   -d_9 = {-d[9]:.3f},   difference {total2 + d[9]:+.1e}"
          f"  (relative {abs(total2 + d[9]) / abs(d[9]):.1e})")
    assert abs(check2 - 1) < 2e-3, "the coefficient of lam^(-11/3) in the even part of xi"
    assert abs(total2 + d[9]) < 1e-4 * abs(d[9])
    print("\nALL PASS")


if __name__ == "__main__":
    main()
