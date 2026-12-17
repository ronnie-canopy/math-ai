"""The structure of J(F, G) for L_3 (Section 3 of the first paper, the remark after Theorem 3.1), in exact algebra.

For arbitrary functions F, G, q_0, q_1 of x, with J built from the first row (H, G - F_x / 2, F), where
H = F_xx / 6 + 2 q_1 F / 3 - G_x, by rho_{i+1} = rho_i' + rho_i U:
1. tr J = 0, and this condition alone fixes H: the trace is 3H + 3(G - F_x/2)_x + F_xx - 2 q_1 F.
2. J_12 = G - F_x / 2 and J_23 = G + F_x / 2, so G = (J_12 + J_23) / 2 and F_x / 2 is half their difference.
3. The Lagrange form B = [[q_1, 0, 1], [0, -1, 0], [1, 0, 0]] pairs the jets w of L_3 psi = z psi with the jets v of the
   transposed equation L_3^t chi = z chi, i.e. of L_3 with q_0 -> -q_0 at -z: B_x + B U + Uhat^T B = 0, where
   Uhat = U(q_0 -> -q_0, z -> -z). So v^T B w is constant.
4. B J(F, G) + Jhat^T B = -E_1 e_1 e_1^T with Jhat = J(-F, G) at q_0 -> -q_0, z -> -z, and E_1 of (eq:E1). So when
   E_1 = 0 the matrix J is skew for this pairing up to F -> -F: F is odd and G even under transposition, and the
   transposition about the antidiagonal exchanges J_12 = G - F_x/2 and J_23 = G + F_x/2.
Run from inside checks/. Takes a few seconds.
"""

import sympy as sp

x, z = sp.symbols("x z")
q1, q0, F, G, H0 = (sp.Function(n)(x) for n in ("q1", "q0", "F", "G", "H0"))


def u_matrix(q0f: sp.Expr, zz: sp.Expr) -> sp.Matrix:
    return sp.Matrix([[0, 1, 0], [0, 0, 1], [zz - sp.diff(q1, x) / 2 - q0f, -q1, 0]])


def j_matrix(ff: sp.Expr, gg: sp.Expr, q0f: sp.Expr, zz: sp.Expr, h: sp.Expr | None = None) -> sp.Matrix:
    u = u_matrix(q0f, zz)
    if h is None:
        h = sp.diff(ff, x, 2) / 6 + sp.Rational(2, 3) * q1 * ff - sp.diff(gg, x)
    r1 = sp.Matrix([[h, gg - sp.diff(ff, x) / 2, ff]])
    r2 = sp.diff(r1, x) + r1 * u
    r3 = sp.diff(r2, x) + r2 * u
    return sp.Matrix.vstack(r1, r2, r3).applyfunc(sp.expand)


def main() -> None:
    j_general = j_matrix(F, G, q0, z, h=H0)
    trace = sp.expand(j_general.trace())
    expected = sp.expand(3 * H0 + 3 * sp.diff(G - sp.diff(F, x) / 2, x) + sp.diff(F, x, 2) - 2 * q1 * F)
    assert sp.expand(trace - expected) == 0
    h_solved = sp.solve(trace, H0)[0]
    assert sp.expand(h_solved - (sp.diff(F, x, 2) / 6 + sp.Rational(2, 3) * q1 * F - sp.diff(G, x))) == 0
    print("1. tr J = 3H + 3(G - F_x/2)_x + F_xx - 2 q_1 F; tr J = 0 gives H = F_xx/6 + 2 q_1 F/3 - G_x")

    j = j_matrix(F, G, q0, z)
    assert j.trace() == 0
    assert sp.expand(j[0, 1] - (G - sp.diff(F, x) / 2)) == 0
    assert sp.expand(j[1, 2] - (G + sp.diff(F, x) / 2)) == 0
    print("2. J_12 = G - F_x/2, J_23 = G + F_x/2")

    b = sp.Matrix([[q1, 0, 1], [0, -1, 0], [1, 0, 0]])
    assert (sp.diff(b, x) + b * u_matrix(q0, z) + u_matrix(-q0, -z).T * b).applyfunc(sp.expand) == sp.zeros(3, 3)
    print("3. B_x + B U + Uhat^T B = 0 (Uhat: q_0 -> -q_0, z -> -z)")

    e1 = (2 * sp.diff(G, x, 3) + 2 * q1 * sp.diff(G, x) + sp.diff(q1, x) * G - 3 * (z - q0) * sp.diff(F, x)
          + 2 * sp.diff(q0, x) * F)
    lhs = (b * j + j_matrix(-F, G, -q0, -z).T * b).applyfunc(sp.expand)
    target = sp.zeros(3, 3)
    target[0, 0] = -e1
    assert (lhs - target).applyfunc(sp.expand) == sp.zeros(3, 3)
    for sf, sg in ((1, 1), (1, -1), (-1, -1)):
        other = (b * j + j_matrix(sf * F, sg * G, -q0, -z).T * b).applyfunc(sp.expand)
        assert (other - target).applyfunc(sp.expand) != sp.zeros(3, 3)
    print("4. B J(F, G) + J(-F, G)^T B = -E_1 e_1 e_1^T at q_0 -> -q_0, z -> -z (and for no other choice of signs)")
    print("ALL PASS")


if __name__ == "__main__":
    main()
