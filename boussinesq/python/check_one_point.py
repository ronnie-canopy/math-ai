"""xi at one point does not see a reflection (Proposition V.2.1).

The antiunitary map (U f)(x) = conj(f(2 x0 - x)) carries H = i L_3 with coefficients (q_1, p) to the operator with
(q_1(2 x0 - x), p(2 x0 - x)). So G_H(x0, x0, lam) and xi(lam, x0) are the same for both, and every d_j is even under
q_1^(r) -> (-1)^r q_1^(r), p^(r) -> (-1)^r p^(r).

 A. exact: d_2, ..., d_9 from the recursion of the companion paper (check_borg.coefficients) are even;
 B. numerical: for the periodic potential of check_boundary_xi.py, which is not symmetric about any point tested,
    G_H(x, x, lam) for the reflected coefficients equals G_H(2 x0 - x, 2 x0 - x, lam) for the original ones, at complex
    and near-real lam; and G_H(x0, x0, .) differs from G_H(x1, x1, .) for x1 != x0, so the test is not empty.
"""

import numpy as np
import sympy as sp
from check_borg import P, Q, coefficients
from check_boundary_xi import Potential, green_monodromy, periodic


def part_a() -> None:
    d = coefficients()
    flip = {Q[r]: (-1) ** r * Q[r] for r in range(8)} | {P[r]: (-1) ** r * P[r] for r in range(8)}
    for j, dj in sorted(d.items()):
        assert sp.expand(dj.subs(flip, simultaneous=True) - dj) == 0, j
    print(f"A. d_2, ..., d_{max(d)} are even under the reflection of the derivatives: exact")


def reflected(pot: Potential, x0: float) -> Potential:
    q1, dq1, p, d2p = pot
    return (lambda x: q1(2 * x0 - x), lambda x: -dq1(2 * x0 - x), lambda x: p(2 * x0 - x), lambda x: d2p(2 * x0 - x))


def part_b() -> None:
    pot = periodic()
    worst, smallest_other = 0.0, np.inf
    for x0 in (0.0, 0.3):
        ref = reflected(pot, x0)
        for lam in (0.5 + 0.3j, -3 + 1j, 12 + 0.5j, 2 + 1e-3j, -40 + 1e-2j):
            for x in (x0, x0 + 0.17):
                g_ref = green_monodromy(lam=lam, x0=x, pot=ref)
                g = green_monodromy(lam=lam, x0=2 * x0 - x, pot=pot)
                worst = max(worst, abs(g_ref - g) / abs(g))
            other = green_monodromy(lam=lam, x0=x0 + 0.17, pot=pot)
            smallest_other = min(smallest_other, abs(other - green_monodromy(lam=lam, x0=x0, pot=pot)) / abs(other))
        sym = max(abs(pot[0](x0 + t) - pot[0](x0 - t)) + abs(pot[2](x0 + t) - pot[2](x0 - t))
                  for t in np.linspace(0, 0.5, 11))
        print(f"   x0 = {x0}: the coefficients are not symmetric about x0 (largest |f(x0 + t) - f(x0 - t)| = {sym:.2f})")
        assert sym > 0.5
    print(f"B. G_H for the reflected coefficients against G_H at the reflected point: relative difference {worst:.1e};"
          f" between two points of the same operator at least {smallest_other:.1e}")
    assert worst < 1e-8 and smallest_other > 1e-3


if __name__ == "__main__":
    part_a()
    part_b()
    print("PASS")
