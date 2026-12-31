"""The stationary equations [P, L_3] = 0 can be solved for the highest derivatives, for every order m.

Paper 2, Lemma 2.5. L_3 = d^3 + q_1 d + q_1'/2 + q_0, P_m = (L_3^(m/3))_+, m not divisible by 3, and
    [P_m, L_3] = E_1 d + E_0
with differential polynomials E_1 (weight m + 2) and E_0 (weight m + 3); the weights of q_1, q_0 and d are 2, 3, 1.

Claims checked here, exactly, for m = 1, 2, 4, 5, 7, 8:
 1. The linear part. For q_1 = Q1 e^(K x), q_0 = Q0 e^(K x), to first order in Q1, Q0,
        E_1 xi + E_0 = e^(K x) * remainder of  u(xi) ((xi + K)^m - xi^m)  modulo  (xi + K)^3 - xi^3   (in xi),
    with u(xi) = Q1 (xi + K/2) + Q0. (This is the formula of the proof: the first-order variation of L_3^(m/3) has
    the symbol u(xi) ((xi + K)^m - xi^m) / ((xi + K)^3 - xi^3).)
 2. So the linear part of E_1 is alpha_1 q_1^(m) + beta_1 q_0^(m-1), that of E_0 is alpha_2 q_1^(m+1) + beta_2 q_0^(m),
    and alpha_1 beta_2 - alpha_2 beta_1 = 3^(1 - m).
 3. The terms of degree two and more contain q_1 only up to the derivative of order m - 2 (in E_1) and m - 1 (in
    E_0), and q_0 only up to order m - 3 and m - 2.
Hence d E_1 / dx = 0, E_0 = 0 can be solved for q_1^(m+1) and q_0^(m) as polynomials in the lower derivatives, and a
smooth solution is real analytic. Lower flows c_r P_r, r < m, only add terms of lower order.

Also, for m = 2 with the lower flow c_1 P_1: the two equations are
    2 q_0' + c_1 q_1' = 0,     -(1/6) q_1''' - (2/3) q_1 q_1' + c_1 q_0' = 0.

Run from inside spectral/checks: python check_stationary_analytic.py
"""

import sympy as sp
from check_reality_flows import (
    L3,
    TRUNC,
    A,
    C,
    Series,
    cube_root,
    dx,
    multiply,
    positive,
    subtract,
)

XI, K, QH1, QH0, C1 = sp.symbols("xi K Q1 Q0 c1")


def commutator(p_op: Series) -> tuple[sp.Expr, sp.Expr]:
    """[P, L_3] = E_1 d + E_0."""
    flow = subtract(a=multiply(a=p_op, b=L3), b=multiply(a=L3, b=p_op))
    assert max(flow, default=0) <= 1, "the commutator has order at most one"
    return flow.get(1, sp.Integer(0)), flow.get(0, sp.Integer(0))


def linear_part(e: sp.Expr) -> sp.Expr:
    zero = dict.fromkeys((*A, *C), 0)
    out = sp.Integer(0)
    for jets in (A, C):
        for v in jets:
            out += sp.diff(e, v).subs(zero) * v
    return sp.expand(out)


def plane_wave(e: sp.Expr) -> sp.Expr:
    """A linear differential polynomial at q_1 = Q1 e^(K x), q_0 = i p = Q0 e^(K x), without the exponential."""
    wave = {**{A[j]: QH1 * K**j for j in range(len(A))}, **{C[j]: -sp.I * QH0 * K**j for j in range(len(C))}}
    return sp.expand(e.subs(wave))


def highest(e: sp.Expr, jets: tuple[sp.Symbol, ...]) -> int:
    return max((j for j, v in enumerate(jets) if e.has(v)), default=-1)


def check(m: int, p_m: Series) -> sp.Expr:
    e1, e0 = commutator(p_op=p_m)
    lin1, lin0 = linear_part(e=e1), linear_part(e=e0)
    # 1. the symbol formula
    numerator = (QH1 * (XI + K / 2) + QH0) * ((XI + K) ** m - XI**m)
    rem = sp.Poly(sp.rem(sp.expand(numerator), sp.expand((XI + K) ** 3 - XI**3), XI), XI)
    assert sp.expand(plane_wave(e=lin1) - rem.coeff_monomial(XI)) == 0, f"m = {m}: linear part of E_1"
    assert sp.expand(plane_wave(e=lin0) - rem.coeff_monomial(1)) == 0, f"m = {m}: linear part of E_0"
    # 2. the leading matrix (in terms of q_0 = i p: the coefficient of q_0^(j) is that of c_j divided by i)
    alpha1, beta1 = sp.diff(lin1, A[m]), sp.diff(lin1, C[m - 1]) / sp.I
    alpha2, beta2 = sp.diff(lin0, A[m + 1]), sp.diff(lin0, C[m]) / sp.I
    assert sp.expand(lin1 - alpha1 * A[m] - sp.I * beta1 * C[m - 1]) == 0
    assert sp.expand(lin0 - alpha2 * A[m + 1] - sp.I * beta2 * C[m]) == 0
    det = sp.nsimplify(alpha1 * beta2 - alpha2 * beta1)
    assert det == sp.Rational(3) ** (1 - m), f"m = {m}: the determinant of the leading matrix is 3^(1 - m)"
    # 3. the orders in the nonlinear part
    non1, non0 = sp.expand(e1 - lin1), sp.expand(e0 - lin0)
    orders = (highest(e=non1, jets=A), highest(e=non1, jets=C), highest(e=non0, jets=A), highest(e=non0, jets=C))
    bounds = (m - 2, m - 3, m - 1, m - 2)  # -1 means that the variable does not occur
    assert all(o <= max(b, -1) for o, b in zip(orders, bounds, strict=True)), (m, orders)
    print(f"   m = {m}: linear part = symbol formula;  E_1: ({alpha1}) q_1^({m}) + ({beta1}) q_0^({m - 1}),"
          f"  E_0: ({alpha2}) q_1^({m + 1}) + ({beta2}) q_0^({m});  det = {det};")
    print(f"          highest derivatives in the nonlinear part: q_1^({orders[0]}), q_0^({orders[1]}) in E_1 and"
          f" q_1^({orders[2]}), q_0^({orders[3]}) in E_0")
    return det


def main() -> None:
    root = cube_root()
    power: Series = {0: sp.Integer(1)}
    powers: dict[int, Series] = {}
    for m in range(1, 9):
        power = multiply(a=power, b=root)
        powers[m] = positive(a=power)
        assert m - 1 <= TRUNC - 1
        if m % 3:
            check(m=m, p_m=powers[m])

    print("   m = 2 with the lower flow c_1 P_1:")
    combo = {n: sp.expand(powers[2].get(n, 0) + C1 * powers[1].get(n, 0)) for n in set(powers[2]) | set(powers[1])}
    e1, e0 = commutator(p_op=combo)
    q0 = [sp.I * c for c in C]
    first = sp.expand(e1 - (2 * q0[1] + C1 * A[1]))
    second = sp.expand(e0 - dx(e1) / 2 - (-A[3] / 6 - sp.Rational(2, 3) * A[0] * A[1] + C1 * q0[1]))
    assert first == 0 and second == 0, (first, second)
    print("          [P_2 + c_1 P_1, L_3] = E_1 d + E_1'/2 + E,  E_1 = 2 q_0' + c_1 q_1',"
          "  E = -(1/6) q_1''' - (2/3) q_1 q_1' + c_1 q_0'")
    print("ALL PASS")


if __name__ == "__main__":
    main()
