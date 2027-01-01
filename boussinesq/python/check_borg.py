"""Two theorems of Borg type for H = i L_3 (Theorems V.5.1, V.5.2), and the coefficients d_6, d_7, d_8 (Lemma I.4.6).

Setting: q_1 real, q_0 = i p, smooth and bounded with all derivatives. kappa is the cube root of lam with
-2 pi/3 <= arg kappa <= -pi/3, and log(G_H / G_0) ~ sum_{j >= 2} d_j kappa^-j with real d_j (Corollary 4.3(iv)).

Lemma 4.6:   d_6 = (16 q_1^3 + 60 q_1 q_1'' + 45 q_1'^2 + 12 q_1'''' + 108 p^2) / 324,
             d_7 = (2/27) q_1 (p'' + q_1 p),
             d_8 = -(11/972) q_1^4 - (1/9) q_1^2 q_1'' - (55/324) q_1 q_1'^2 - (2/27) q_1 q_1'''' - (35/162) q_1' q_1'''
                   - (49/324) q_1''^2 - (1/81) q_1^(6) - (5/27) q_1 p^2 - (10/27) p p'' - (7/27) p'^2,
  and on the real axis, with s = sign(lam),
     xi = [terms to |lam|^(-5/3)] + (sqrt(3)/(27 pi)) q_1 (p'' + q_1 p) |lam|^(-7/3)
          - s (sqrt(3)/(2 pi)) d_8 |lam|^(-8/3) + O(|lam|^(-10/3)).
Theorem 6.1: q_1 = 0 and p constant  <=>  xi(lam, x) = xi_0(lam + c) for all x  <=>  xi - xi_0 = o(lam^(-5/3)) for all
x.
Theorem 6.2: q_1 and p constant  <=>  xi(lam, x) does not depend on x  <=>  xi(lam, x) - xi(lam, x') = o(lam^(-8/3)).
  The last step: if q_1 = c > 0 and p'' + c p = k, then p = k/c + A cos(sqrt(c) x + phi), and
     d_8 = constant + (4/9) c A^2 cos^2(sqrt(c) x + phi).

Part A (exact): the d_j, j <= 9, from the recursion of paper 1 (python/check2.py), and the last formula.
  d_9 = -(36 p^3 + 16 p q_1^3 + 60 p q_1 q_1'' + 45 p q_1'^2 + 12 p q_1'''' + 80 p' q_1 q_1' + 28 p' q_1''' + 36 p''
         q_1^2
         + 52 p'' q_1'' + 48 p''' q_1' + 24 p'''' q_1 + 4 p^(6)) / 162   (Theorem 4.7 for j = 2).
Part B (40 digits): constant coefficients, where G_H(lam + i0) = i sum 1/(3 k^2 - c) over the roots k of
  k^3 - c k - p = lam that lie in the upper half plane for lam + i0;
  the series to j = 9 leaves a remainder O(kappa^-10).
Part C (ODE integration, Weyl solutions as in check_boundary_xi.py): the three statements on examples.
"""

import importlib
import sys
from pathlib import Path

import mpmath as mp
import numpy as np
import sympy as sp
from check_boundary_xi import Potential, xi_minus_free

ROOT3: float = float(np.sqrt(3))
R = sp.Rational


def zero(x: float) -> float:
    return 0.0 * x


def nine(x: float) -> float:
    return 9.0 + 0.0 * x


def seven_tenths(x: float) -> float:
    return 0.7 + 0.0 * x


def coefficients() -> dict[int, sp.Expr]:
    """d_2, ..., d_9 as polynomials in Q_k = d^k q_1 and P_k = d^k p."""
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    check2 = importlib.import_module("check2")
    jetlib = importlib.import_module("jetlib")
    f1, _ = check2.recursion(1, 3)  # a_(3j+1)
    f2, _ = check2.recursion(2, 3)  # a_(3j+2); a_(3j) = 0
    a = {4: f1[1], 5: f2[1], 7: f1[2], 8: f2[2], 10: f1[3], 11: f2[3]}
    t = sp.Symbol("t")
    log_series = sp.series(sp.log(1 + sum(v * t ** (k - 2) for k, v in a.items())), t, 0, 10).removeO()
    rep = {jetlib.jet("q0", k): sp.I * P[k] for k in range(8)} | {jetlib.jet("q1", k): Q[k] for k in range(8)}
    return {j: sp.expand(sp.I ** (-j) * log_series.coeff(t, j).subs(rep, simultaneous=True)) for j in range(2, 10)}


P = sp.symbols("P0:8", real=True)
Q = sp.symbols("Q0:8", real=True)
EXPECTED: dict[int, sp.Expr] = {
    2: -Q[0] / 3,
    3: -R(2, 3) * P[0],
    4: -Q[0] ** 2 / 18,
    5: R(2, 9) * (P[2] + Q[0] * P[0]),
    6: (16 * Q[0] ** 3 + 60 * Q[0] * Q[2] + 45 * Q[1] ** 2 + 12 * Q[4] + 108 * P[0] ** 2) / 324,
    7: R(2, 27) * Q[0] * (P[2] + Q[0] * P[0]),
    8: (-R(11, 972) * Q[0] ** 4 - Q[0] ** 2 * Q[2] / 9 - R(55, 324) * Q[0] * Q[1] ** 2 - R(2, 27) * Q[0] * Q[4]
        - R(35, 162) * Q[1] * Q[3] - R(49, 324) * Q[2] ** 2 - Q[6] / 81 - R(5, 27) * Q[0] * P[0] ** 2
        - R(10, 27) * P[0] * P[2] - R(7, 27) * P[1] ** 2),
    # d_9: Lemma 4.6 and Theorem 4.7 for j = 2; agrees with b_9 = i^9 d_9 of check_resolvent_coeffs.py 11
    9: -(36 * P[0] ** 3 + 16 * P[0] * Q[0] ** 3 + 60 * P[0] * Q[0] * Q[2] + 45 * P[0] * Q[1] ** 2 + 12 * P[0] * Q[4]
         + 80 * P[1] * Q[0] * Q[1] + 28 * P[1] * Q[3] + 36 * P[2] * Q[0] ** 2 + 52 * P[2] * Q[2] + 48 * P[3] * Q[1]
         + 24 * P[4] * Q[0] + 4 * P[6]) / 162,
}


def part_a() -> None:
    print("== A: the coefficients d_2, ..., d_9 (exact)")
    d = coefficients()
    for j, dj in d.items():
        assert sp.im(dj) == 0, f"d_{j} is real"
        assert sp.expand(dj - EXPECTED[j]) == 0, f"d_{j}"
    print("   d_j real and equal to the formulas of Corollary 4.3(iv) and Lemma 4.6, j = 2, ..., 9")
    x, c, k, amp, phi = sp.symbols("x c k A phi", positive=True)
    p = k / c + amp * sp.cos(sp.sqrt(c) * x + phi)
    assert sp.simplify(sp.diff(p, x, 2) + c * p - k) == 0
    on_solution = {Q[0]: c} | {Q[i]: 0 for i in range(1, 8)} | {P[i]: sp.diff(p, x, i) for i in range(8)}
    for j in (2, 4, 5, 7):
        assert sp.simplify(sp.diff(d[j].subs(on_solution), x)) == 0, f"d_{j} is constant on these solutions"
    rest = d[8].subs(on_solution) - R(4, 9) * c * amp**2 * sp.cos(sp.sqrt(c) * x + phi) ** 2
    assert sp.simplify(sp.diff(rest, x)) == 0
    print("   q_1 = c > 0, p = k/c + A cos(sqrt(c) x + phi): d_2, d_4, d_5, d_7 are constant,")
    print("   and d_8 = constant + (4/9) c A^2 cos^2(sqrt(c) x + phi)")


def part_b() -> None:
    print("\n== B: constant coefficients q_1 = c, p = p0, 40 digits: remainder of the series to j = 9, times |kappa|^10")
    mp.mp.dps = 40
    for c_exact, p_exact in ((R(3, 2), R(7, 10)), (R(-2), R(-1, 3))):
        c, p0 = mp.mpf(c_exact.p) / c_exact.q, mp.mpf(p_exact.p) / p_exact.q
        values = {Q[0]: c_exact, P[0]: p_exact} | {Q[i]: 0 for i in range(1, 8)} | {P[i]: 0 for i in range(1, 8)}
        exact = {j: sp.Rational(e.subs(values)) for j, e in EXPECTED.items()}
        d = {j: mp.mpf(e.p) / e.q for j, e in exact.items()}
        scaled: list[mp.mpf] = []
        for lam in (mp.mpf(10) ** 6, -mp.mpf(10) ** 6, mp.mpf(10) ** 9, -mp.mpf(10) ** 9):
            roots = mp.polyroots([1, 0, -c, -(lam + p0)], maxsteps=200, extraprec=200)
            # for lam + i0 the real root moves into the upper half plane, since 3 k^2 - c > 0 there
            upper = [r for r in roots if mp.im(r) > mp.mpf(10) ** -20 or abs(mp.im(r)) < mp.mpf(10) ** -20]
            assert len(upper) == 2
            green = mp.mpc(0, 1) * sum(1 / (3 * r**2 - c) for r in upper)
            kappa = abs(lam) ** (mp.mpf(1) / 3) * mp.expj(-2 * mp.pi / 3 if lam > 0 else -mp.pi / 3)
            log_ratio = mp.log(green / (mp.mpc(0, -1) / 3 * kappa**-2))  # G_0 = -(i/3) kappa^-2
            rem = log_ratio - sum(d[j] * kappa**-j for j in d)
            scaled.append(abs(rem) * abs(kappa) ** 10)
        print(f"   c = {mp.nstr(c, 4)}, p0 = {mp.nstr(p0, 4)}:  lam = 1e6, -1e6, 1e9, -1e9: {[mp.nstr(v, 6) for v in scaled]}")
        assert all(v < 5 for v in scaled) and abs(scaled[2] - scaled[0]) < 0.05 * scaled[0] + 1e-3


def part_c() -> None:
    two_pi, r2 = 2 * np.pi, float(np.sqrt(2))
    print("\n== C1 (Theorem 6.1): q_1 = 0, p = 0.7: xi(lam, x) = xi_0(lam + 0.7)")
    shifted: Potential = (zero, zero, seven_tenths, zero)
    worst = 0.0
    for lam in (-50.0, -5.0, -0.3, 0.5, 5.0, 50.0):
        xi = xi_minus_free(lam=lam, x0=0.3, pot=shifted) + (5 / 6 if lam > 0 else 1 / 6)
        worst = max(worst, abs(xi - (5 / 6 if lam + 0.7 > 0 else 1 / 6)))
    print(f"   6 values of lam, among them -0.3, where xi_0(lam) = 1/6 and xi = 5/6: largest difference {worst:.1e}")
    assert worst < 1e-8

    print("\n== C2 (Theorem 6.1): q_1 = 0, p = sin(2 pi x) + 0.5 cos(2 sqrt(2) pi x):")
    print("   (xi - xi_0) lam^(5/3) -> -(sqrt(3)/(9 pi)) p''(x), which is not zero")
    wave: Potential = (zero, zero,
                       lambda x: np.sin(two_pi * x) + 0.5 * np.cos(two_pi * r2 * x),
                       lambda x: -(two_pi**2) * np.sin(two_pi * x) - two_pi**2 * np.cos(two_pi * r2 * x))
    for x0 in (0.1, 0.3, 0.8):
        limit = -ROOT3 / (9 * np.pi) * wave[3](x0)
        vals = [xi_minus_free(lam=lam, x0=x0, pot=wave) * lam ** (5 / 3) for lam in (1e3, 1e4, 1e5)]
        print(f"   x = {x0}: lam = 1e3, 1e4, 1e5: {np.round(vals, 5)}   limit {limit:.5f}")
        assert abs(vals[-1] - limit) < 2e-3 * abs(limit) and abs(vals[-1] - limit) < abs(vals[0] - limit)

    print("\n== C3 (Theorem 6.2): q_1 = 9, p = 0.5 + 2 cos(3 x), so p'' + q_1 p = 4.5 is constant:")
    print("   (xi(lam, 0) - xi(lam, pi/6)) |lam|^(8/3) -> -s (sqrt(3)/(2 pi)) (4/9) c A^2 = -s 4.41064")
    cosine: Potential = (nine, zero, lambda x: 0.5 + 2 * np.cos(3 * x), lambda x: -18 * np.cos(3 * x))
    limit = ROOT3 / (2 * np.pi) * 4 / 9 * 9 * 4
    for sgn in (1, -1):
        vals = []
        for lam in (1e3, 1e4, 1e5):
            diff = xi_minus_free(lam=sgn * lam, x0=0.0, pot=cosine) - xi_minus_free(lam=sgn * lam, x0=np.pi / 6,
                                                                                    pot=cosine)
            vals.append(diff * lam ** (8 / 3))
        print(f"   s = {sgn:+d}: |lam| = 1e3, 1e4, 1e5: {np.round(vals, 4)}   limit {-sgn * limit:+.4f}")
        assert abs(vals[-1] + sgn * limit) < 0.03 * limit and abs(vals[-1] + sgn * limit) < abs(vals[0] + sgn * limit)


if __name__ == "__main__":
    part_a()
    part_b()
    part_c()
    print("\nALL PASS")
