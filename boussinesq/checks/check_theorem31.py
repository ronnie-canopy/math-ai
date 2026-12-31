"""Theorem 3.1: adj(y-J), det(y-J), S' and T' for arbitrary F and G (no assumption that E1 = E2 = 0)."""

import sympy as sp
from check1 import t_dgu
from jetlib import dx, jet, jet_matrix, y, z

R = sp.Rational
q1, q0, F, G = (jet(name, 0) for name in ("q1", "q0", "F", "G"))


def is_zero(label: str, expr: sp.Expr) -> None:
    ok: bool = sp.expand(expr) == 0
    print(f"{label}: {ok}")
    assert ok, label


H: sp.Expr = dx(F, 2) / 6 + R(2, 3) * q1 * F - dx(G)
J: sp.Matrix = jet_matrix(top_row=[H, G - dx(F) / 2, F], u=[q0 + dx(q1) / 2, q1, sp.Integer(0)])

E1: sp.Expr = 2 * dx(G, 3) + 2 * q1 * dx(G) + dx(q1) * G - 3 * (z - q0) * dx(F) + 2 * dx(q0) * F
E2: sp.Expr = (
    dx(F, 5) / 6 + R(5, 6) * q1 * dx(F, 3) + R(5, 4) * dx(q1) * dx(F, 2)
    + (R(3, 4) * dx(q1, 2) + R(2, 3) * q1**2) * dx(F) + (dx(q1, 3) / 6 + R(2, 3) * q1 * dx(q1)) * F
    + 3 * (z - q0) * dx(G) - dx(q0) * G
)
alpha: sp.Expr = G**2 + q1 * F**2 / 3 + F * dx(F, 2) / 3 - dx(F) ** 2 / 4
beta: sp.Expr = (
    R(2, 3) * q1 * F * G - (z - q0) * F**2 + F * dx(G, 2) - dx(F) * dx(G) / 2 + dx(F, 2) * G / 6
)
S: sp.Expr = (
    -dx(F, 4) * F / 6 + dx(F, 3) * dx(F) / 6 - dx(F, 2) ** 2 / 12 - R(5, 6) * q1 * dx(F, 2) * F
    - R(5, 12) * dx(q1) * dx(F) * F + R(5, 12) * q1 * dx(F) ** 2 - (dx(q1, 2) / 2 + q1**2) * F**2 / 3
    + 2 * dx(G, 2) * G - dx(G) ** 2 + q1 * G**2 - 3 * (z - q0) * F * G
)

is_zero("trace of J", J.trace())
adj: sp.Matrix = (y * sp.eye(3) - J).adjugate()
is_zero("(i)   a13 = F y + alpha", adj[0, 2] - F * y - alpha)
is_zero("(i)   (a12 + a23)/2 = G y - beta", (adj[0, 1] + adj[1, 2]) / 2 - G * y + beta)

char: sp.Poly = sp.Poly(sp.expand((y * sp.eye(3) - J).det()), y)
T = t_dgu(F, G)
is_zero("(ii) constant term from DGU (2.24)", char.coeff_monomial(1) + T - E1 * alpha / 2)
# The single-entry correction removes the derivative of E1 and preserves the three cofactors.
e1, e2, e3 = (sp.eye(3)[:, i] for i in range(3))
U = sp.Matrix([[0, 1, 0], [0, 0, 1], [z - q0 - dx(q1) / 2, -q1, 0]])
fixed = J + E1 / 2 * e3 * e1.T
defect = fixed.applyfunc(dx) + fixed * U - U * fixed
target = E2 * e3 * e1.T - E1 / 2 * (e2 * e1.T + e3 * e2.T)
assert (defect - target).applyfunc(sp.expand) == sp.zeros(3)
mat = y * sp.eye(3) - fixed
assert all(sp.expand(mat.cofactor(j, i) - adj[i, j]) == 0 for i, j in [(0, 2), (0, 1), (1, 2)])
is_zero("corrected determinant", mat.det() - (y**3 + S * y - T))
is_zero("(ii)  coefficient of y = S + E1 F/2", char.coeff_monomial(y) - S - E1 * F / 2)
is_zero("(iii) S' = G E1 - F E2", dx(S) - G * E1 + F * E2)
is_zero("(iii) T' = beta E1 + alpha E2", dx(T) - beta * E1 - alpha * E2)
