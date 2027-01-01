"""Checks for the explanatory remarks of the first paper (why the formulas have their form).

A. (exact) For a trace-free p x p matrix J the adjugate adj(y - J) is a polynomial in y and J: for p = 3 it is
   y^2 + y J + J^2 + S, with det(y - J) = y^3 + S y - T; so [adj]_13 = y J_13 + (J^2)_13 (the numerator F y + alpha),
   while for p = 2, adj(y - J) = y + J and [adj]_12 = J_12 does not contain y;
   for p = 4 the off-diagonal entries have degree p - 2 = 2 in y.
B. (exact) Free operator d^p, z = zeta^p: the (1, p) entry of the spectral projector of the root k_j is
   1 / prod_{l != j} (k_j - k_l) (generic symbols, p = 2..4),
   and for k_j = w^j zeta this is 1 / (p k_j^(p-1)) = d zeta / dz,
   with sum zero (in Q(w)[zeta], modulo the cyclotomic polynomial, p = 2..8): so f dz = d zeta.
C. (exact) M = Pi - 1/3 for a rank-one idempotent Pi = w v (v w = 1): M^2 = M/3 + 2/9, S = -1/3, T = 2/27;
   and the trace-free matrix diag(2/3, -1/3, -1/3) + E_23 has the same S and T but M^2 != M/3 + 2/9 (the invariants do
   not force rank one).
D. (exact series) Constant coefficients, p = 3: the root k(zeta) of k^3 + q_1 k + q_0 = zeta^3 near zeta,
   f = 1/(3k^2 + q_1): 3 f = sum a_k zeta^-k with a_2 = 1, a_4 = q_1/3,
   a_5 = 2 q_0/3 (Theorem 6.1) and a_{3j} = 0 to order 30; the three sheets are
   k(w^j zeta) and f(zeta) + f(w zeta) + f(w^2 zeta) = 0 (the (1,3) entry of sum Pi_j = 1). For p = 2, u constant,
   f = 1/(2k) with k^2 + u = zeta^2 has only odd powers of zeta^-1.

E. The sign in Unterkofler (5.2) and the need for an adapted basis in (5.12) at x = 0.

Used in the remarks headed "Why" of the first paper (after Corollary 4.2, Theorems 4.4, 5.1, 6.1, 7.2).
Trap: sympy does not simplify sums of exp(2 pi i k/p) reliably; reduce modulo the cyclotomic polynomial instead.

Run from python/: python check_intuition.py   (about 40 s)
"""

import random

import sympy as sp

random.seed(5)
y = sp.Symbol("y")


def generic_tracefree(p):
    syms = sp.symbols(f"j0:{p * p}")
    J = sp.Matrix(p, p, syms)
    J[p - 1, p - 1] = -sum(J[i, i] for i in range(p - 1))
    return J


def part_a() -> None:
    J = generic_tracefree(3)
    cp = sp.expand((y * sp.eye(3) - J).det())
    S = cp.coeff(y, 1)
    T = -cp.coeff(y, 0)
    assert sp.expand(cp - (y**3 + S * y - T)) == 0
    adj = (y * sp.eye(3) - J).adjugate()
    assert (adj - (y**2 * sp.eye(3) + y * J + J * J + S * sp.eye(3))).applyfunc(sp.expand) == sp.zeros(3, 3)
    assert sp.expand(adj[0, 2] - (y * J[0, 2] + (J * J)[0, 2])) == 0
    J2 = generic_tracefree(2)
    adj2 = (y * sp.eye(2) - J2).adjugate()
    assert (adj2 - (y * sp.eye(2) + J2)).applyfunc(sp.expand) == sp.zeros(2, 2)
    J4 = generic_tracefree(4)
    adj4 = (y * sp.eye(4) - J4).adjugate().applyfunc(sp.expand)
    assert all(sp.degree(adj4[i, k], y) <= 2 for i in range(4) for k in range(4) if i != k)
    assert sp.degree(adj4[0, 3], y) == 2
    print("A. adj(y - J) = y^2 + yJ + J^2 + S (p = 3); y + J (p = 2); off-diagonal entries of degree p - 2 (p = 4): exact")


def part_b() -> None:
    # (1) for distinct roots k_0..k_{p-1}, the (1, p) entry of the projector onto the jet (1, k_j, ..., k_j^(p-1)) is
    #     1 / prod_{l != j} (k_j - k_l) (Lagrange; generic symbols, p = 2..4);
    for p in range(2, 5):
        ks = sp.symbols(f"k0:{p}")
        W = sp.Matrix([[kk**a for kk in ks] for a in range(p)])
        Winv = W.inv()
        for j in range(p):
            prod = sp.prod([ks[j] - ks[m] for m in range(p) if m != j])
            assert sp.simplify(W[0, j] * Winv[j, p - 1] - 1 / prod) == 0, (p, j)
    # (2) for k_l = w^l zeta (w a primitive p-th root of unity), prod_{l != j} (k_j - k_l) = p k_j^(p-1),
    # and the entries
    #     sum to 0: exact in Q(w)[zeta], reducing modulo the cyclotomic polynomial, p = 2..8.
    w, zeta = sp.symbols("w zeta")
    for p in range(2, 9):
        phi = sp.cyclotomic_poly(p, w)
        ks = [w**m * zeta for m in range(p)]
        for j in range(p):
            prod = sp.prod([ks[j] - ks[m] for m in range(p) if m != j])
            diff = sp.Poly(sp.expand(prod - p * ks[j] ** (p - 1)), w)
            assert sp.expand(diff.rem(sp.Poly(phi, w)).as_expr()) == 0, (p, j)
        # sum_j 1/(p k_j^(p-1)) = zeta^(1-p)/p * sum_j w^(-j(p-1)) = zeta^(1-p)/p * sum_j w^j
        tot = sp.Poly(sum(w ** ((-j * (p - 1)) % p) for j in range(p)), w)
        assert tot.rem(sp.Poly(phi, w)).is_zero
    print("B. free operator: projector entry 1/prod(k_j - k_l) = 1/(p zeta_j^(p-1)) = d zeta/dz on each sheet, "
          "summing to 0, p = 2..8: exact")


def part_c() -> None:
    for _ in range(5):
        w = sp.Matrix([sp.Rational(random.randint(-5, 5), random.randint(1, 4)) for _ in range(3)])
        v = sp.Matrix([[sp.Rational(random.randint(-5, 5), random.randint(1, 4)) for _ in range(3)]])
        if (v * w)[0] == 0:
            continue
        v = v / (v * w)[0]
        M = w * v - sp.eye(3) / 3
        assert M * M - M / 3 - sp.Rational(2, 9) * sp.eye(3) == sp.zeros(3, 3)
        cp = sp.Poly((y * sp.eye(3) - M).det(), y)
        assert cp.all_coeffs() == [1, 0, sp.Rational(-1, 3), sp.Rational(-2, 27)]
    N = sp.diag(sp.Rational(2, 3), sp.Rational(-1, 3), sp.Rational(-1, 3))
    N[1, 2] = 1
    cp = sp.Poly((y * sp.eye(3) - N).det(), y)
    assert cp.all_coeffs() == [1, 0, sp.Rational(-1, 3), sp.Rational(-2, 27)]
    assert N * N - N / 3 - sp.Rational(2, 9) * sp.eye(3) != sp.zeros(3, 3)
    print("C. rank-one idempotent: M^2 = M/3 + 2/9, S = -1/3, T = 2/27; a Jordan block with the same S, T violates it: exact")


def series_root(eqn_coeffs, p, order):
    """Root k = zeta (1 + sum c_i zeta^-i) of k^p + sum_{j<p-1} e_j k^j = zeta^p, as a series in t = 1/zeta."""
    t = sp.Symbol("t")
    cs = sp.symbols(f"c1:{order + 1}")
    k_over = 1 + sum(c * t ** (i + 1) for i, c in enumerate(cs))  # k / zeta
    # zeta^-p (k^p + sum e_j k^j) - 1 = 0, with k = k_over / t
    expr = k_over**p + sum(e * k_over**j * t ** (p - j) for j, e in eqn_coeffs.items()) - 1
    ser = sp.expand(sp.series(expr, t, 0, order + 1).removeO())
    sol = {}
    for i in range(1, order + 1):
        coeff = sp.expand(ser.coeff(t, i).subs(sol))
        ci = cs[i - 1]
        val = sp.solve(coeff, ci)[0]
        sol[ci] = sp.expand(val)
    return t, sp.expand(k_over.subs(sol))


def part_d() -> None:
    q1, q0 = sp.symbols("q1 q0")
    order = 30
    t, kz = series_root({1: q1, 0: q0}, 3, order)  # k = kz / t
    f3 = sp.expand(sp.series(3 / (3 * kz**2 + q1 * t**2) * t**2, t, 0, order + 1).removeO())  # 3 f = sum a_k t^k
    a = [f3.coeff(t, i) for i in range(order + 1)]
    assert a[0] == 0 and a[1] == 0 and a[2] == 1
    assert sp.expand(a[4] - q1 / 3) == 0 and sp.expand(a[5] - 2 * q0 / 3) == 0
    assert all(sp.expand(a[i]) == 0 for i in range(3, order + 1, 3))
    # f(w^j zeta) is f3 with t -> t w^-j; reduce modulo w^2 + w + 1 (exact in Q(w))
    w = sp.Symbol("w")
    tot = sp.expand(sum(f3.subs(t, t * w ** (3 - j)) for j in range(3)))
    tot = sp.Poly(tot, w).rem(sp.Poly(w**2 + w + 1, w)).as_expr()
    assert sp.expand(tot) == 0
    u = sp.Symbol("u")
    t2, kz2 = series_root({0: u}, 2, order)
    f2 = sp.expand(sp.series(t2 / (2 * kz2), t2, 0, order + 1).removeO())
    assert all(sp.expand(f2.coeff(t2, i)) == 0 for i in range(0, order + 1, 2))
    print(f"D. constant coefficients: 3f = zeta^-2 + (q1/3) zeta^-4 + (2 q0/3) zeta^-5 + ..., a_3j = 0 to order {order}, "
          "f(zeta) + f(w zeta) + f(w^2 zeta) = 0; for p = 2 only odd powers: exact")


def part_e():
    z = sp.Symbol("zeta", nonzero=True)
    w = (-1 + sp.sqrt(3) * sp.I) / 2
    jets = sp.Matrix([[k**i for k in (z * w, z / w, z)] for i in range(3)])
    for factor in (1, 2):
        basis = jets.copy()
        basis[:, 2] += (factor - 1) * basis[:, 0]
        ratio = -basis[:2, :2].det() * basis[0, 2] / basis.det()
        assert sp.simplify(ratio + factor / (3 * z**2)) == 0
    print("E. Free Wronskian at 0: replacing column 3 by 3 + 1 doubles the answer, exactly")


def main() -> None:
    part_e()
    part_a()
    part_b()
    part_c()
    part_d()
    print("ALL PASS")


if __name__ == "__main__":
    main()
