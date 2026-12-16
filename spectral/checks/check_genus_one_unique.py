"""Exact identities behind Proposition 6.5 of paper 2: xi at one point, for coefficients of genus zero and one.

Notation: L_3 = d^3 + q_1 d + q_1'/2 + q_0, q_0 = i p, H = i L_3.

 A. An operator of order at most two that commutes with L_3. For Q = alpha(x) d^2 + b_1(x) d + b_0(x) the commutator
    [Q, L_3] has order four, and its three highest coefficients are -3 alpha', then (with alpha constant) -3 b_1', then
    (with b_1 constant) 2 alpha q_1' - 3 b_0'. So Q = alpha (d^2 + (2/3) q_1) + b_1 d + c_0 with constants: a
    combination of P_2, P_1 and 1. With alpha = 0 and b_1 != 0 the rest of the commutator is
    b_1 (q_1' d + q_1''/2 + q_0'), so q_1 and q_0 are constant.
 B. The stationary equations of P_2 + i gamma P_1 with q_0 = i p (they are checked against the commutator in
    check_stationary_analytic.py) reduce to p = -(gamma/2) q_1 + p_0 and, for q_1 = -3 w + (3/4) gamma^2,
    to w''' = 12 w w'.
 C. The curve of the genus-one example (EX2 of check_commuting.py, Q = P_2 + i gamma d) is
        F_Q = eta^3 + eta (A - 3 gamma lam) + lam^2 + b lam + C,
        A = -g_2/4 + (3/16) gamma^4 - 3 gamma p_0,   b = gamma^3 + 2 p_0,
        C = (3/16) g_2 gamma^2 - g_3/4 - (11/64) gamma^6 + gamma^3 p_0 + p_0^2.
    With mu = lam + (b - 3 gamma eta)/2 and eta = y + (3/4) gamma^2 it is mu^2 = -(y^3 - (g_2/4) y - g_3/4), so it is
    nonsingular exactly when 4 y^3 - g_2 y - g_3 has three distinct roots.
 D. If F~(lam, alpha eta + beta) = alpha^3 F(lam, eta) for two such curves with real parameters and g_2 > 0, then
    beta = 0, alpha^3 = 1, gamma~ = alpha^2 gamma, A~ = alpha^2 A; and for alpha = 1 the parameters
    (gamma, p_0, g_2, g_3) are equal (they are recovered from the coefficients one after the other).
 E. The curve for constant coefficients q_1 = c, p = k and Q = -i d is lam = eta^3 - c eta - k: rational.

Run from inside spectral/checks: python check_genus_one_unique.py
"""

import sympy as sp
from check_commuting import (
    EX2,
    Op,
    commutator,
    eta,
    exact_part,
    g2,
    g3,
    gam,
    jet_matrix,
    lam,
    p0,
)

x = sp.Symbol("x", real=True)
y, mu = sp.symbols("y mu")


def apply_op(op: list[sp.Expr], f: sp.Expr) -> sp.Expr:
    """sum_k op[k] d^k f, for coefficients that are functions of x."""
    return sum((c * sp.diff(f, x, k) for k, c in enumerate(op)), sp.Integer(0))


def commutator_x(a: list[sp.Expr], b: list[sp.Expr]) -> list[sp.Expr]:
    """Coefficients (index = power of d/dx) of [a, b], for operators whose coefficients are functions of x."""
    f = sp.symbols("f", cls=sp.Function)(x)
    diff = sp.expand(apply_op(op=a, f=apply_op(op=b, f=f)) - apply_op(op=b, f=apply_op(op=a, f=f)))
    order = len(a) + len(b) - 2
    out: list[sp.Expr] = []
    for k in range(order, -1, -1):
        c = diff.coeff(sp.Derivative(f, (x, k))) if k > 0 else diff
        diff = sp.expand(diff - c * sp.diff(f, x, k)) if k > 0 else sp.Integer(0)
        out.append(sp.simplify(c / f) if k == 0 else sp.simplify(c))
    return out[::-1]


def part_a() -> None:
    q1, q0, alpha, b1, b0 = (fn(x) for fn in sp.symbols("q1 q0 alpha b1 b0", cls=sp.Function))
    l3 = [sp.diff(q1, x) / 2 + q0, q1, sp.Integer(0), sp.Integer(1)]
    c = commutator_x(a=[b0, b1, alpha], b=l3)
    assert sp.simplify(c[4] + 3 * sp.diff(alpha, x)) == 0
    a_c, b_c, c_0 = sp.symbols("alpha_c b_c c_0")
    c = commutator_x(a=[b0, b1, a_c], b=l3)
    assert c[4] == 0 and sp.simplify(c[3] + 3 * sp.diff(b1, x)) == 0
    c = commutator_x(a=[b0, b_c, a_c], b=l3)
    assert c[4] == 0 and c[3] == 0 and sp.simplify(c[2] - 2 * a_c * sp.diff(q1, x) + 3 * sp.diff(b0, x)) == 0
    c = commutator_x(a=[c_0, b_c, sp.Integer(0)], b=l3)
    assert c[4] == 0 and c[3] == 0 and c[2] == 0
    assert sp.simplify(c[1] - b_c * sp.diff(q1, x)) == 0
    assert sp.simplify(c[0] - b_c * (sp.diff(q1, x, 2) / 2 + sp.diff(q0, x))) == 0
    print("A. [alpha d^2 + b_1 d + b_0, L_3]: the coefficients of d^4, d^3, d^2 are -3 alpha', -3 b_1', 2 alpha q_1' - 3 b_0'")
    print("   (each with the earlier ones constant); [b_1 d + c_0, L_3] = b_1 (q_1' d + q_1''/2 + q_0')")


def part_b() -> None:
    wf = sp.symbols("w", cls=sp.Function)(x)
    gamma, p_0 = sp.symbols("gamma p_0", real=True)
    q1 = -3 * wf + sp.Rational(3, 4) * gamma**2
    p = -gamma / 2 * q1 + p_0
    q0, c1 = sp.I * p, sp.I * gamma
    first = 2 * sp.diff(q0, x) + c1 * sp.diff(q1, x)
    second = -sp.diff(q1, x, 3) / 6 - sp.Rational(2, 3) * q1 * sp.diff(q1, x) + c1 * sp.diff(q0, x)
    assert sp.expand(first) == 0
    assert sp.expand(second - (sp.diff(wf, x, 3) / 2 - 6 * wf * sp.diff(wf, x))) == 0
    print("B. with p = -(gamma/2) q_1 + p_0 and q_1 = -3 w + (3/4) gamma^2 the stationary equations of P_2 + i gamma P_1")
    print("   are 0 = 0 and w'''/2 - 6 w w' = 0")


def curve(gamma: sp.Expr, p_0: sp.Expr, g_2: sp.Expr, g_3: sp.Expr, eta_: sp.Expr) -> sp.Expr:
    a = -g_2 / 4 + sp.Rational(3, 16) * gamma**4 - 3 * gamma * p_0
    b = gamma**3 + 2 * p_0
    c = sp.Rational(3, 16) * g_2 * gamma**2 - g_3 / 4 - sp.Rational(11, 64) * gamma**6 + gamma**3 * p_0 + p_0**2
    return eta_**3 + eta_ * (a - 3 * gamma * lam) + lam**2 + b * lam + c


def part_c() -> None:
    _, char = exact_part(ex=EX2)
    f_q = curve(gamma=gam, p_0=p0, g_2=g2, g_3=g3, eta_=eta)
    assert sp.expand(char - f_q) == 0, "the curve of the genus-one example"
    b = gam**3 + 2 * p0
    shifted = f_q.subs(lam, mu - (b - 3 * gam * eta) / 2).subs(eta, y + sp.Rational(3, 4) * gam**2)
    assert sp.expand(shifted - (mu**2 + y**3 - g2 / 4 * y - g3 / 4)) == 0
    print("C. the curve of P_2 + i gamma d is eta^3 + eta (A - 3 gamma lam) + lam^2 + b lam + C, and in the coordinates")
    print("   mu = lam + (b - 3 gamma eta)/2, y = eta - (3/4) gamma^2 it is mu^2 + y^3 - (g_2/4) y - g_3/4 = 0")


def part_d() -> None:
    alpha, beta = sp.symbols("alpha beta")
    gt, pt, g2t, g3t = sp.symbols("gamma_t p0_t g2_t g3_t", real=True)
    lhs = curve(gamma=gt, p_0=pt, g_2=g2t, g_3=g3t, eta_=alpha * eta + beta)
    rhs = alpha**3 * curve(gamma=gam, p_0=p0, g_2=g2, g_3=g3, eta_=eta)
    coeffs = sp.Poly(sp.expand(lhs - rhs), eta, lam).as_dict()
    assert sp.expand(coeffs[(2, 0)] - 3 * alpha**2 * beta) == 0, "eta^2: 3 alpha^2 beta"
    assert sp.expand(coeffs[(0, 2)] - (1 - alpha**3)) == 0, "lam^2: 1 - alpha^3"
    assert sp.expand(coeffs[(1, 1)] - (-3 * gt * alpha + 3 * gam * alpha**3)) == 0, "eta lam: gamma~ = alpha^2 gamma"
    # gamma = gamma~ = 0: the coefficient of eta is alpha (A~ - alpha^2 A) with A = -g_2/4
    at_zero = sp.expand(coeffs[(1, 0)].subs({beta: 0, gt: 0, gam: 0}))
    assert sp.expand(at_zero - alpha * (-g2t / 4 + alpha**2 * g2 / 4)) == 0
    # alpha = 1, beta = 0: the parameters are recovered one after the other
    same = {k: sp.expand(v.subs({alpha: 1, beta: 0})) for k, v in coeffs.items()}
    step1 = sp.solve(same[(1, 1)], gt)
    assert step1 == [gam]
    step2 = sp.solve(same[(0, 1)].subs(gt, gam), pt)
    assert step2 == [p0]
    step3 = sp.solve(same[(1, 0)].subs({gt: gam, pt: p0}), g2t)
    assert step3 == [g2]
    step4 = sp.solve(same[(0, 0)].subs({gt: gam, pt: p0, g2t: g2}), g3t)
    assert step4 == [g3]
    print("D. F~(lam, alpha eta + beta) = alpha^3 F(lam, eta): beta = 0, alpha^3 = 1, gamma~ = alpha^2 gamma,")
    print("   A~ = alpha^2 A if gamma = 0; for alpha = 1: gamma~ = gamma, p_0~ = p_0, g_2~ = g_2, g_3~ = g_3")


def part_e() -> None:
    c, k = sp.symbols("c k", real=True)
    h: Op = [sp.I * (sp.I * k) - lam, sp.I * c, sp.Integer(0), sp.I]  # H - lam for q_1 = c, q_0 = i k
    q: Op = [sp.Integer(0), -sp.I]
    assert all(v == 0 for v in commutator(a=q, b=h))
    char = sp.expand((eta * sp.eye(3) - jet_matrix(q=q, h=h)).det())
    assert sp.expand(char - (eta**3 - c * eta - k - lam)) == 0
    print("E. constant coefficients q_1 = c, p = k, Q = -i d: the curve is lam = eta^3 - c eta - k")


def main() -> None:
    part_a()
    part_b()
    part_c()
    part_d()
    part_e()
    print("\nALL PASS")


if __name__ == "__main__":
    main()
