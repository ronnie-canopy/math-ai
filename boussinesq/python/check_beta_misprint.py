"""The integrating factor beta of Dickson, Gesztesy and Unterkofler, Math. Nachr. 198 (1999), after (5.15).

The printed text multiplies (5.13) by (2/3) q1 F G - (z - q0) F^2 and (5.14) by alpha, and integrates the sum to T.
Paper 1 (after Theorem 3.1) says three terms are missing:
beta = (2/3) q1 F G - (z - q0) F^2 + F G'' - F' G'/2 + F'' G/6.
Test: the combination is an exact x-derivative (all Euler-Lagrange expressions vanish) with the full beta only.
"""

import sympy as sp
from sympy.calculus.euler import euler_equations

x, z = sp.symbols("x z")
F, G, q0, q1 = (sp.Function(n)(x) for n in ("F", "G", "q0", "q1"))
R = sp.Rational


def d(f, k=1):
    return sp.diff(f, x, k)


E13 = 2 * d(G, 3) + 2 * q1 * d(G) + d(q1) * G - 3 * (z - q0) * d(F) + 2 * d(q0) * F  # (5.13)
E14 = (R(1, 6) * d(F, 5) + R(5, 6) * q1 * d(F, 3) + R(5, 4) * d(q1) * d(F, 2)
       + (R(3, 4) * d(q1, 2) + R(2, 3) * q1**2) * d(F)
       + (R(1, 6) * d(q1, 3) + R(2, 3) * q1 * d(q1)) * F + 3 * (z - q0) * d(G) - d(q0) * G)  # (5.14)
alpha = R(1, 3) * d(F, 2) * F - R(1, 4) * d(F) ** 2 + R(1, 3) * q1 * F**2 + G**2
beta_printed = R(2, 3) * q1 * F * G - (z - q0) * F**2
beta_full = beta_printed + F * d(G, 2) - R(1, 2) * d(F) * d(G) + R(1, 6) * d(F, 2) * G


def exact(expr):
    return all(sp.simplify(e.lhs) == 0 for e in euler_equations(sp.expand(expr), [F, G, q0, q1], x))


print("S: F (5.14) - G (5.13) exact:", exact(F * E14 - G * E13))
print("T with the printed beta exact:", exact(alpha * E14 + beta_printed * E13))
print("T with the full beta exact:   ", exact(alpha * E14 + beta_full * E13))
assert exact(F * E14 - G * E13) and exact(alpha * E14 + beta_full * E13) and not exact(alpha * E14 + beta_printed * E13)
print("PASS: the printed beta is a misprint; the full beta is right")
