"""Compare e2(J), e3(J) with (2.22), (2.24) of DGU 1999 for free F, G; test the m = 4 formulas."""

import sympy as sp
from jetlib import dx, e2, e3, jet, jet_matrix, y, z

R = sp.Rational
q1, q0 = jet("q1", 0), jet("q0", 0)
U = [q0 + R(1, 2) * jet("q1", 1), q1, sp.Integer(0)]


def first_row(f: sp.Expr, g: sp.Expr) -> list[sp.Expr]:
    h = R(1, 6) * dx(f, 2) + R(2, 3) * q1 * f - dx(g)
    return [h, g - R(1, 2) * dx(f), f]


def s_dgu(F: sp.Expr, G: sp.Expr) -> sp.Expr:
    F1, F2, F3, F4 = (dx(F, k) for k in (1, 2, 3, 4))
    G1, G2 = dx(G), dx(G, 2)
    a, b = dx(q1), dx(q1, 2)
    return sp.expand(
        -R(1, 6) * F4 * F + R(1, 6) * F3 * F1 - R(1, 12) * F2**2 - R(5, 6) * q1 * F2 * F
        - R(5, 12) * a * F1 * F + R(5, 12) * q1 * F1**2 - R(1, 3) * (b / 2 + q1**2) * F**2
        + 2 * G2 * G - G1**2 + q1 * G**2 - 3 * (z - q0) * F * G
    )


def t_dgu(F: sp.Expr, G: sp.Expr) -> sp.Expr:
    F1, F2, F3, F4 = (dx(F, k) for k in (1, 2, 3, 4))
    G1, G2 = dx(G), dx(G, 2)
    a, b = dx(q1), dx(q1, 2)
    w = z - q0
    return sp.expand(
        R(1, 18) * F4 * F2 * F - R(1, 24) * F4 * F1**2 + R(1, 36) * F3 * F2 * F1 - R(1, 108) * F2**3
        - R(1, 36) * F * F3**2 + R(1, 18) * q1 * F4 * F**2 - R(1, 18) * a * F3 * F**2
        - R(1, 9) * q1 * F3 * F1 * F + R(1, 18) * b * F2 * F**2 + R(2, 9) * a * F2 * F1 * F
        - R(7, 72) * q1 * F2 * F1**2 + R(7, 36) * q1 * F2**2 * F + R(5, 18) * q1**2 * F2 * F**2
        - R(1, 24) * b * F1**2 * F - R(7, 48) * a * F1**3 + R(1, 12) * a * q1 * F1 * F**2
        - R(1, 6) * q1**2 * F1**2 * F
        + (R(2, 27) * q1**3 - R(1, 36) * a**2 + R(1, 18) * b * q1 + w**2) * F**3
        + w * G**3 + R(1, 6) * F4 * G**2 - R(1, 3) * F3 * G1 * G + F * G2**2
        + R(1, 3) * F2 * (G1**2 + G2 * G) - F1 * G2 * G1 - q1 * w * F**2 * G + R(2, 3) * q1**2 * F * G**2
        + R(5, 6) * q1 * F2 * G**2 - R(4, 3) * q1 * F1 * G1 * G + R(7, 12) * a * F1 * G**2
        + R(1, 3) * q1 * F * G1**2 + R(4, 3) * q1 * F * G2 * G + R(1, 6) * b * F * G**2
        - R(1, 3) * a * F * G1 * G + w * F1 * F * G1 - R(1, 4) * w * F1**2 * G - 2 * w * F**2 * G2
    )


if __name__ == "__main__":
    F, G = jet("F", 0), jet("G", 0)
    J = jet_matrix(first_row(F, G), U)
    print("trace:", sp.expand(J.trace()))
    S, T = e2(J), e3(J)
    print("e2(J) - (2.22):", sp.factor(sp.expand(S - s_dgu(F, G))))
    print("e3(J) - (2.24):", sp.factor(sp.expand(T - t_dgu(F, G))))

    # defect row r of J' = [U, J] + e_p r^T
    Um = sp.Matrix([[0, 1, 0], [0, 0, 1], [z - U[0], -U[1], 0]])
    D = (J.applyfunc(dx) + J * Um - Um * J).applyfunc(sp.expand)
    print("defect rows 0,1 zero:", D[:2, :] == sp.zeros(2, 3))
    E1 = 2 * dx(G, 3) + 2 * q1 * dx(G) + dx(q1) * G - 3 * (z - q0) * dx(F) + 2 * dx(q0) * F
    E2 = (R(1, 6) * dx(F, 5) + R(5, 6) * q1 * dx(F, 3) + R(5, 4) * dx(q1) * dx(F, 2)
          + (R(3, 4) * dx(q1, 2) + R(2, 3) * q1**2) * dx(F)
          + (R(1, 6) * dx(q1, 3) + R(2, 3) * q1 * dx(q1)) * F + 3 * (z - q0) * dx(G) - dx(q0) * G)
    print("r2:", D[2, 2])
    print("r1 + E1:", sp.expand(D[2, 1] + E1), "| r1 - E1 zero:", sp.expand(D[2, 1] - E1) == 0)
    for c1 in (1, -1):
        for c2 in (R(1, 2), -R(1, 2)):
            print("r0 -", c1, "E2 -", c2, "E1' zero:", sp.expand(D[2, 0] - c1 * E2 - c2 * dx(E1)) == 0)

    adj = (y * sp.eye(3) - J).adjugate()
    lhs = dx(sp.expand((y * sp.eye(3) - J).det(method="berkowitz")))
    rhs = sp.expand(-(D[2, :] * adj[:, 2])[0])
    print("d/dx det(y-J) = -r adj e_p:", sp.expand(lhs - rhs) == 0)
    print("adj last column:", [sp.collect(sp.expand(adj[i, 2]), y) for i in range(3)])

    # m = 4
    c1, d1 = sp.symbols("c1 d1")
    F4, G4 = q1 / 3 + c1, z + q0 / 3 + d1
    J4 = jet_matrix(first_row(F4, G4), U)
    S4, T4 = e2(J4), e3(J4)
    for nm, P in (("S4", S4), ("T4", T4)):
        pz = sp.Poly(P, z)
        for k in range(pz.degree(), -1, -1):
            print(nm, "z^", k, ":", pz.coeff_monomial(z**k))
    hom = {c1: 0, d1: 0}
    s11 = sp.Poly(S4.subs(hom), z).coeff_monomial(z)
    t12 = sp.Poly(T4.subs(hom), z).coeff_monomial(z**2)
    g_s11 = R(4, 3) * q0 * q1 + R(2, 3) * dx(q0, 2) - R(1, 6) * dx(q1, 3)
    g_t12 = (-R(2, 3) * q0**2 + R(4, 27) * q1**3 - R(2, 3) * q1 * dx(q0) - R(1, 3) * dx(q0, 3)
             + R(1, 6) * dx(q1)**2 + R(1, 3) * q1 * dx(q1, 2) + R(1, 18) * dx(q1, 4))
    print("s11 true:", s11, "\n  Gemini minus true:", sp.expand(g_s11 - s11))
    print("t12 true:", t12, "\n  Gemini minus true:", sp.expand(g_t12 - t12))
