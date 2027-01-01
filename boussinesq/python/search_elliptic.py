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

With --extended (2026-12-16, item 16 of CLAUDE.md: examples with q_0 not constant), about 2 minutes:
  (a) q_1 = -s wp + alpha gamma^2, q_0 = gamma (b wp + e gamma^2), with a parameter gamma of weight one (q_1 even and
      q_0 odd in gamma, so gamma imaginary gives q_1 real and q_0 imaginary, a self-adjoint H). At orders 4 and 5,
      b != 0 occurs only for s = 3 (the genus-one family of check_commuting.py); for s = 24, q_0 = 0.
  (b) q_0 = 0, s = 8 and s = 15: no commuting operator of order 7, 8, 10, 11 (and 13, 14 for s = 8). The control
      s = 24 gives one at orders 5 and 8 (P_5 and L_3 P_5).
So one pole per period gives no example of genus > 1 with q_0 not constant.
"""

import itertools
import sys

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


def search(m: int, s_value: sp.Expr | None, with_q0: bool) -> list[dict]:
    """Commuting operators of order m, homogeneous in the weights (wp: 2, wp': 3, g2: 4, g3: 6, gamma: 1)."""
    gam, al, b, e = sp.symbols("gamma alpha b e")
    q1 = (-s if s_value is None else -s_value) * w + (al * gam**2 if with_q0 else 0)
    q0 = gam * (b * w + e * gam**2) if with_q0 else sp.Integer(0)
    l3: Op = [red(d(q1) / 2 + q0), q1, sp.Integer(0), sp.Integer(1)]

    def monomials(wt: int) -> list[sp.Expr]:
        out = []
        for i, j, k, n6, gg in itertools.product(range(wt // 2 + 1), range(2), range(wt // 4 + 1), range(wt // 6 + 1),
                                                 range(wt + 1)):
            if 2 * i + 3 * j + 4 * k + 6 * n6 + gg == wt and (with_q0 or gg == 0):
                out.append(w**i * wp**j * g2**k * g3**n6 * gam**gg)
        return out

    unknowns: list[sp.Symbol] = []
    p_m: Op = [sp.Integer(0)] * m + [sp.Integer(1)]
    for k in range(m):
        ms = monomials(m - k)
        cs = list(sp.symbols(f"c{k}_0:{len(ms)}")) if ms else []
        unknowns += cs
        p_m[k] = sum((c * mm for c, mm in zip(cs, ms, strict=True)), sp.Integer(0))
    equations = []
    for c in commutator(a=p_m, b=l3):
        equations += [x for x in sp.Poly(c, w, wp, g2, g3, gam).coeffs() if x != 0]
    params = ([s] if s_value is None else []) + ([al, b, e] if with_q0 else [])
    sols = sp.solve(equations, params + unknowns, dict=True)
    return [{k: v for k, v in so.items() if k in params} | {"b": so.get(b, b)} for so in sols]


def extended() -> None:
    for m in (4, 5):
        values = {so.get(s) for so in search(m, None, True) if so["b"] != 0}
        assert values == {3}, values
    print("PASS (a): with gamma, b != 0 only for s = 3 at orders 4 and 5")
    for s_value, orders in ((8, (7, 8, 10, 11, 13, 14)), (15, (7, 8, 10, 11))):
        for m in orders:
            assert search(m, s_value, False) == [], (s_value, m)
    assert len(search(5, 24, False)) == 1 and len(search(8, 24, False)) == 1
    print("PASS (b): s = 8, 15 commute with nothing of orders 7..14 tested; control s = 24 at orders 5, 8")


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
if "--extended" in sys.argv:
    extended()
