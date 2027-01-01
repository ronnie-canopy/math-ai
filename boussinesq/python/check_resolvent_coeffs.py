"""Coefficients of the high-energy expansion of the diagonal Green's function, by the formal WKB (Riccati) method.

For L = d^n + ... and a formal solution psi = exp(int chi), chi = zeta + sum_{k>=1} c_k zeta^(-k), the contribution of
one sheet to the diagonal Green's function is the (1, n) entry of the projector v_j w_j^T, where v_j is the jet of psi_j
and w_j the j-th row of the inverse jet matrix (the sign is the one fixed on the free operator in check_xi_m2.py).
Dividing by psi_1 ... psi_n it becomes a rational expression in the chi_j(x) = chi(omega^(j-1) zeta).

 1. n = 2, benchmark: for -d^2 + V the same formula must give G = i / (2 sqrt(E - V)) for constant V, and for the
    Lame potential V = 2 wp(x + omega_3) the finite-gap formula G^2 = -(E + wp)^2 / (4 (E + e1)(E + e2)(E + e3)).
 2. n = 3, L_3 = d^3 + q1 d + q1'/2 + q0: the sheet contribution is (1/3) sum_k a_k zeta^(-k); check a_2 = 1,
    a_3 = a_6 = 0, a_4 = q1/3, a_5 = 2 q0/3 (paper 1, Theorems 6.1 and 7.1), and that every a_k is free of omega.
    Take the log of G_H/G_0 = sum_k a_k z^(-(k-2)/3). Compare the resulting b_k = i^k d_k through k = 9
    with the polynomials for Part I, Lemma 4.6 and Theorem 4.7, also tested by the recursion in check_borg.py.
"""

import sys
from functools import lru_cache

import sympy as sp
from check_borg import EXPECTED
from check_borg import P as P_JETS
from check_borg import Q as Q_JETS

W = sp.Symbol("w")  # a primitive cube root of unity, reduced with w^2 = -1 - w


def jet(name: str, k: int) -> sp.Symbol:
    return sp.Symbol(f"{name}_{k}")


@lru_cache(maxsize=128)
def dx(expr: sp.Expr) -> sp.Expr:
    out = sp.Integer(0)
    for s in expr.free_symbols:
        if "_" in s.name:
            name, k = s.name.rsplit("_", 1)
            out += sp.diff(expr, s) * jet(name, int(k) + 1)
    return sp.expand(out)


def red(e: sp.Expr) -> sp.Expr:
    e = sp.expand(e)
    if not e.has(W):
        return e
    return sp.expand(sp.rem(sp.Poly(e, W), sp.Poly(W**2 + W + 1, W)).as_expr())


class Ser:
    """Truncated Laurent series in t: exponents <= TOP are kept."""

    TOP = 0

    def __init__(self, c: dict[int, sp.Expr]):
        self.c = {k: v for k, v in c.items() if k <= Ser.TOP and v != 0}

    def __add__(self, o: "Ser") -> "Ser":
        c = dict(self.c)
        for k, v in o.c.items():
            c[k] = red(c.get(k, 0) + v)
        return Ser(c)

    def __sub__(self, o: "Ser") -> "Ser":
        return self + o.scale(-1)

    def scale(self, s: sp.Expr) -> "Ser":
        return Ser({k: red(s * v) for k, v in self.c.items()})

    def __mul__(self, o: "Ser") -> "Ser":
        c: dict[int, sp.Expr] = {}
        for i, a in self.c.items():
            for j, b in o.c.items():
                if i + j <= Ser.TOP:
                    c[i + j] = c.get(i + j, 0) + a * b
        return Ser({k: red(v) for k, v in c.items()})

    def d(self) -> "Ser":  # x-derivative (t is constant)
        return Ser({k: dx(v) for k, v in self.c.items()})

    def low(self) -> int:
        return min(self.c)

    def inv(self) -> "Ser":
        lo = self.low()
        lead = self.c[lo]
        assert not lead.free_symbols - {W}, "leading coefficient must be constant"
        inv_lead = sp.nsimplify(1 / lead) if not lead.has(W) else None
        if inv_lead is None:  # invert a + b w using (a + b w)(a + b w^2) = a^2 - ab + b^2
            a, b = sp.Poly(lead, W).coeff_monomial(1), sp.Poly(lead, W).coeff_monomial(W)
            inv_lead = red((a + b * (-1 - W)) / (a**2 - a * b + b**2))
        # Solve (t^-lo self) b = 1 by convolution, then shift b back.
        tail = [(k - lo, v) for k, v in self.c.items() if k > lo]
        b = [inv_lead]
        for n in range(1, Ser.TOP + lo + 1):
            b.append(red(-inv_lead * sum(v * b[n - i] for i, v in tail if i <= n)))
        return Ser({i - lo: v for i, v in enumerate(b)})


def sheet(chi: Ser, j: int) -> Ser:
    """chi(omega^j zeta): t = 1/zeta -> omega^(-j) t."""
    return Ser({k: red(v * W ** ((-j * k) % 3)) for k, v in chi.c.items()})


def riccati(n: int, eq, order: int) -> Ser:
    """chi = 1/t + sum c_k t^k solving eq(chi) = zeta^n, order by order."""
    chi = Ser({-1: sp.Integer(1)})
    for k in range(1, order + 1):
        r = eq(chi)
        coeff = r.c.get(k - n + 1, sp.Integer(0))  # c_k enters first at t^(k - n + 1), with factor n
        chi = chi + Ser({k: sp.expand(-coeff / n)})
    rest = eq(chi)
    assert all(v == 0 for e, v in rest.c.items() if -n < e <= order - n + 1), "Riccati not solved"
    return chi


# ---------------------------------------------------------------- 1. n = 2 benchmark
V = [jet("V", k) for k in range(12)]
ORDER2 = 9
Ser.TOP = ORDER2


def eq2(chi: Ser) -> Ser:  # psi'' = (V - E) psi = (V + zeta^2) psi:  chi' + chi^2 - V = zeta^2
    return chi.d() + chi * chi - Ser({0: V[0]})


chi2 = riccati(2, eq2, ORDER2)
Ser.TOP = ORDER2 - 1
c1, c2 = sheet(chi2, 0), Ser({k: v * (-1) ** (k % 2) for k, v in chi2.c.items()})  # second sheet: zeta -> -zeta
f2 = (c2 - c1).inv().scale(-1)  # (P_1)_12 = -psi_1 psi_2 / W(psi_1, psi_2)
# G_S = -f(decaying sheet), zeta = i sqrt(E): expand in s = 1/sqrt(E), t = 1/zeta = -i s
s = sp.Symbol("s")
g_s = sp.expand(-sum(v * (-sp.I * s) ** k for k, v in f2.c.items()))
# (a) constant V: G = i / (2 sqrt(E - V)) exactly
const = g_s.subs({V[k]: 0 for k in range(1, 12)})
exact = sp.series(sp.I * s / 2 / sp.sqrt(1 - V[0] * s**2), s, 0, 9).removeO()
assert sp.expand(const - exact) == 0
# (b) Lame, V = 2 wp(x + omega_3): G^2 = -(E + wp)^2 / (4 (E^3 - g2 E/4 + g3/4)) (finite-gap formula, checked
#     numerically in check_hill_benchmark.py); wp'' = 6 wp^2 - g2/2, wp'^2 = 4 wp^3 - g2 wp - g3
P, P1, g2, g3 = sp.symbols("P P1 g2 g3")
wjets = [P, P1]
for _ in range(10):  # d/dx of a polynomial in P, P1 with P' = P1, P1' = 6 P^2 - g2/2
    e = wjets[-1]
    wjets.append(sp.expand(sp.diff(e, P) * P1 + sp.diff(e, P1) * (6 * P**2 - g2 / 2)))


def lame_reduce(e: sp.Expr) -> sp.Expr:
    e = sp.expand(e.subs({V[k]: 2 * wjets[k] for k in range(11)}))
    return sp.expand(sp.rem(sp.Poly(e, P1), sp.Poly(P1**2 - (4 * P**3 - g2 * P - g3), P1)).as_expr())


lhs = lame_reduce(sp.expand(g_s**2))
lhs = sum(lhs.coeff(s, k) * s**k for k in range(10))
rhs = sp.series(-((1 + P * s**2) ** 2) * s**2 / (4 * (1 - g2 * s**4 / 4 + g3 * s**6 / 4)), s, 0, 10).removeO()
print("1. n = 2: G for -d^2 + V by the sheet formula, against i/(2 sqrt(E - V)) (constant V) and the Lame")
print("   finite-gap formula for G^2 through E^(-4):", "agree" if sp.expand(lhs - rhs) == 0 else sp.expand(lhs - rhs))
assert sp.expand(lhs - rhs) == 0
print("   G = (i/2 sqrt E)(1 + sum r_k E^(-k)):", [sp.factor(sp.expand(g_s.coeff(s, 2 * k + 1) / (sp.I / 2)))
                                                  for k in range(1, 4)])

# ---------------------------------------------------------------- 2. n = 3
Q1 = [jet("q1", k) for k in range(16)]
Q0 = [jet("q0", k) for k in range(16)]
K = int(sys.argv[1]) if len(sys.argv) > 1 else 11  # a_2 .. a_K, hence b_1 .. b_(K-2)
ORDER3 = K + 1
Ser.TOP = ORDER3


def eq3(chi: Ser) -> Ser:  # chi'' + 3 chi chi' + chi^3 + q1 chi + q1'/2 + q0 = zeta^3
    return (chi.d().d() + (chi * chi.d()).scale(3) + chi * chi * chi + chi.scale(Q1[0])
            + Ser({0: Q1[1] / 2 + Q0[0]}))


chi3 = riccati(3, eq3, ORDER3)
print("\n2. n = 3: chi =", {k: v for k, v in sorted(chi3.c.items()) if k <= 3}, "...")
# Normalize the jet rows by t and t^2. All products now have nonnegative
# powers, and the cofactor/determinant quotient acquires a factor t^2.
Ser.TOP = K - 2
x1, x2, x3 = sheet(chi3, 0), sheet(chi3, 1), sheet(chi3, 2)
linear = [Ser({k + 1: v for k, v in x.c.items()}) for x in (x1, x2, x3)]
quadratic = [r * r + Ser({k + 1: v for k, v in r.d().c.items()}) for r in linear]
det = Ser({})
for p, sgn in (((0, 1, 2), 1), ((1, 2, 0), 1), ((2, 0, 1), 1), ((0, 2, 1), -1), ((2, 1, 0), -1), ((1, 0, 2), -1)):
    term = linear[p[1]] * quadratic[p[2]]
    det = det + (term if sgn == 1 else term.scale(-1))
f3 = (linear[2] - linear[1]) * det.inv()  # (P_1)_13 = psi_1 * cofactor / det; cofactor of (3,1) = psi_2 psi_3 (chi_3 - chi_2)
a = {k: sp.factor(3 * f3.c.get(k - 2, 0)) for k in range(2, K + 1)}
for k in range(2, K + 1):
    assert not a[k].has(W), f"a_{k} depends on omega"
    print(f"   a_{k} = {a[k]}")
assert a[2] == 1 and all(a[k] == 0 for k in range(3, K + 1, 3))
# benchmark: constant coefficients, where the sheet contribution is exactly 1/(3k^2 + c), k^3 + c k + q0 = zeta^3
cc, q0c = sp.symbols("c q0c")
es = sp.symbols(f"e1:{K + 3}")
tt = sp.Symbol("t")
kser = 1 / tt + sum(e * tt ** (n + 1) for n, e in enumerate(es))
sol: dict = {}
eqk = sp.expand((kser**3 + cc * kser + q0c - 1 / tt**3) * tt**3)
for n, e in enumerate(es):
    co = sp.expand(eqk.coeff(tt, n + 2).xreplace(sol))
    sol[e] = sp.solve(co, e)[0]
fconst = sp.expand(sp.series(1 / (3 * kser.subs(sol) ** 2 + cc), tt, 0, K + 1).removeO())
const_sub = {Q1[0]: cc, Q0[0]: q0c} | {Q1[j]: 0 for j in range(1, 16)} | {Q0[j]: 0 for j in range(1, 16)}
for k in range(2, K + 1):
    assert sp.expand(a[k].subs(const_sub) - 3 * fconst.coeff(tt, k)) == 0, f"a_{k} fails for constant coefficients"
print(f"   constant coefficients: a_2..a_{K} agree with the exact 1/(3k^2 + c) expansion")
assert sp.expand(a[4] - Q1[0] / 3) == 0 and sp.expand(a[5] - 2 * Q0[0] / 3) == 0

# b_k is the coefficient of u^k in log(G_H/G_0), u = z^(-1/3).
u = sp.Symbol("u")
ratio = 1 + sum(a[k] * u ** (k - 2) for k in range(3, K + 1))
logser = sp.expand(sp.series(sp.log(ratio), u, 0, K - 1).removeO())
b = {k: sp.factor(logser.coeff(u, k)) for k in range(1, K - 1)}
print("\n   b_k (coefficient of z^(-k/3) in log(G_H/G_0)):")
for k, v in b.items():
    print(f"   b_{k} = {v}")
assert b[1] == 0 and sp.expand(b[2] - Q1[0] / 3) == 0 and sp.expand(b[3] - 2 * Q0[0] / 3) == 0
assert sp.expand(b[4] + Q1[0] ** 2 / 18) == 0
jets = {Q0[j]: sp.I * p for j, p in enumerate(P_JETS)} | {Q1[j]: q for j, q in enumerate(Q_JETS)}
for k in range(2, min(K - 2, 9) + 1):
    assert sp.expand(sp.I**(-k) * b[k].xreplace(jets) - EXPECTED[k]) == 0, f"d_{k} from WKB"
print(f"PASS: WKB agrees with d_2..d_{min(K - 2, 9)} after q0 = i p and b_k = i^k d_k")
