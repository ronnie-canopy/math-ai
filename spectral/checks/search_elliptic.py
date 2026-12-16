"""Search: for which s does L_3 = d^3 + q_1 d + q_1'/2 with q_1 = -s wp(x) commute with an operator of order 4 or 5?

This is the search that found the genus-4 example of check_commuting.py. The operator P_m is taken homogeneous for
the weights d: 1, wp: 2, wp': 3, g2: 4, g3: 6, with unknown rational coefficients, and [P_m, L_3] = 0 is solved for
s and the coefficients, using wp'' = 6 wp^2 - g2/2 and wp'^2 = 4 wp^3 - g2 wp - g3.

Result (2026-12-15):
  order 4: only s = 3, where P_4 is the square of P_2 = d^2 - 2 wp up to a constant (genus 1);
  order 5: s = 3 again, and s = 24 with
           P_5 = d^5 - 40 wp d^3 - 60 wp' d^2 + (40 wp^2 + 38 g2) d + 160 wp wp'   (genus 4).
The indicial exponents of L_3 u = z u at a pole of q_1 = -s wp are 1 and 1 +- sqrt(1 + s), so s = n^2 - 1 is
necessary for meromorphic solutions; s = 8 and s = 15 do not occur at these orders.
"""

import sympy as sp

w, wp, g2, g3, s = sp.symbols("w wp g2 g3 s")
Op = list[sp.Expr]  # coefficients of a differential operator, index = power of d/dx


def red(f: sp.Expr) -> sp.Expr:
    out = sp.Integer(0)
    for (k,), c in sp.Poly(sp.expand(f), wp).terms():
        out += c * (4 * w**3 - g2 * w - g3) ** (k // 2) * wp ** (k % 2)
    return sp.expand(out)


def d(f: sp.Expr) -> sp.Expr:
    return sp.expand(sp.diff(f, w) * wp + sp.diff(f, wp) * (6 * w**2 - g2 / 2))


def compose(a: Op, b: Op) -> Op:
    out: Op = [sp.Integer(0)] * (len(a) + len(b) - 1)
    for i, ai in enumerate(a):
        for j, bj in enumerate(b):
            der = bj
            for k in range(i + 1):  # d^i b_j = sum_k C(i, k) b_j^(k) d^(i - k)
                out[i - k + j] += sp.binomial(i, k) * ai * der
                der = d(der)
    return [red(c) for c in out]


def commutator(a: Op, b: Op) -> Op:
    return [red(x - y) for x, y in zip(compose(a=a, b=b), compose(a=b, b=a), strict=True)]


Q1: sp.Expr = -s * w
L3: Op = [red(d(Q1) / 2), Q1, sp.Integer(0), sp.Integer(1)]
a1, a2, a3, a4, a5 = sp.symbols("a1:6")
ANSATZ: dict[int, Op] = {
    4: [a3 * w**2 + a4 * g2, a2 * wp, a1 * w, sp.Integer(0), sp.Integer(1)],
    5: [a4 * w * wp, a2 * w**2 + a3 * g2, a5 * wp, a1 * w, sp.Integer(0), sp.Integer(1)],
}
found: dict[int, set[sp.Expr]] = {}
for m, p_m in ANSATZ.items():
    equations: list[sp.Expr] = []
    for c in commutator(a=p_m, b=L3):
        equations += [e for e in sp.Poly(c, w, wp, g2, g3).coeffs() if e != 0]
    solutions = sp.solve(equations, [s, a1, a2, a3, a4, a5], dict=True)
    found[m] = {sol[s] for sol in solutions if sol.get(s, 0) != 0}
    for sol in solutions:
        if sol.get(s, 0) != 0:
            print(f"order {m}: s = {sol[s]}, P_{m} = {[c.subs(sol) for c in reversed(p_m)]}  (coefficients of d^{m}, ..., d^0)")
assert found == {4: {sp.Integer(3)}, 5: {sp.Integer(3), sp.Integer(24)}}, found
print("PASS: order 4 gives only s = 3; order 5 gives s = 3 and s = 24")
