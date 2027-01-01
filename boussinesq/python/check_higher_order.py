"""Test of Proposition 7.4 (the Green's differential of an operator L_p of any order). Exact arithmetic throughout.

Notation: L_p = d^p + u_{p-2} d^{p-2} + ... + u_0, r = psi_x / psi, B_0 = 1, B_{i+1} = B_{i,x} + r B_i (so that
psi^{(i)} = B_i psi), b_k = sum_{j>=k} binom(j, k) u_j B_{j-k}, Q = sum_{k>=1} b_k d^{k-1}, so psi^{-1} (L_p - z) psi =
Q d when R(r) = sum_j u_j B_j = z. f = psi psi^* = (1 / (p zeta^(p-1))) (1 + sum_s K_s zeta^-s), zeta^p = z.

1. Formal part, p = 3, 4, 5, coefficients symbolic functions of x. r is solved from R(r) = z with r = zeta + O(1/zeta),
   and f from Q^t f = 1 with leading term 1 / (p zeta^(p-1)), coefficient by coefficient (the triangular recursion of
   Proposition 7.4(ii)). Checked: K_1 = 0, K_2 = u_{p-2} / p, K_{s+1} = res L_p^{s/p} for s = 1, ..., 4 (residues of
   pseudo-differential operators computed independently), K_s = 0 for s = 1 mod p up to s = 6. For p = 3, K_2 = q_1/3
   as in Theorem 6.1 (a_4 = q_1/3). For p = 4 the formulas of Proposition 7.4(iii) recover u_2, u_1, u_0 from K_2, K_3,
   K_4.
2. Closed form: the rational operators L_p T = T d^p, T = d - 1/x (p = 4, 5, 6), with psi = (zeta - 1/x) e^(zeta x) and
   psi^* = (zeta + 1/x) e^(-zeta x) / (p zeta^(p+1)). Checked: L_p psi = z psi, L_p^t psi^* = z psi^*, the bilinear
   concomitant C(psi, psi^*) = 1, and Q^t f = C(psi, psi^*) with r = psi_x / psi and f = psi psi^*, the identity used in
   the proof; and f = (1 - 1/(x zeta)^2) / (p zeta^(p-1)).
3. A commuting pair with a nonsingular curve: the genus-6 pair (L_4, P_5) built as in check_anyp.py (random rational
   jets, seed 11). With (a_ij) = adj(y - J), on the curve, exactly modulo F:
   (i) rank one, a_{2k} a_{14} = a_{24} a_{1k}; the row recursion M_{j+1} = (r - d) M_j + u_{p-j-1} M_0 with
       M_j = a_{1, p-j}, r = a_{24} / a_{14}, j = 0, 1, 2 (d/dx of adj(y - J) from the jets of J);
   (ii) the expansion at P_infinity of a_{14} dz / F_y: K_0 = 1, K_1 = 0, and the formulas of (iii) for u_2, u_1, u_0
        at x = 0, K_5 = 0;
   (iii) K_s = e_s - sum_k c_{k,s-1} wp_{1k} for s = 2, ..., 5, with c_{k,r} and e_j as in (36) of the paper,
        kappa = 1/zeta: phi_{2g} dz / F_y = sum_j e_j zeta^-j d zeta, phi_k dz / F_y = sum_r c_{k,r} zeta^(-r-1) d zeta;
        the wp_{1k} are read off from a_{14} by Proposition 7.3. Checked: c_{k,r} = 0 for r < k,
        c_{k,k} = 1 (k = 1, 2, 3, 6), e_1 = 0, hence u_2 = 4 e_2 - 4 wp_11.
Not tested: the residue formula K_{s+1} = res L_p^{s/p} beyond p = 5,
s = 4 (see check_residue_orders.py for further tests). Run time: about 75 seconds.
"""

import random

import check_anyp as ca
import sympy as sp
from jetlib import dx, jet, jet_matrix, y, z
from operators import product

R = sp.Rational
x, t, zeta = sp.symbols("x t zeta")


# ---------------------------------------------------------------- 1. formal part
def trunc(e, hi):
    e = sp.expand(e)
    if e == 0:
        return e
    return sp.Add(*[term for term in sp.Add.make_args(e) if term.as_powers_dict().get(t, 0) <= hi])


def coeff(e, k):
    return sp.expand(e).coeff(t, k)


def rf_series(u, N, M):
    """Solve R(r) = t^-N and Q^t f = 1 coefficientwise, t = 1/zeta."""
    # B[j][s] is [t^s] t^j B_j. Scaling makes the Bell recursion triangular:
    # t^(j+1) B_(j+1) = t D(t^j B_j) + (t r) (t^j B_j).
    B = [[sp.Integer(0)] * (M + 2) for _ in range(N + 1)]
    for row in B:
        row[0] = sp.Integer(1)
    r = [sp.Integer(1), sp.Integer(0)]
    for s in range(1, M + 2):
        for j in range(N):
            B[j + 1][s] = sp.expand(sp.diff(B[j][s - 1], x) + B[j][s]
                                    + sum(r[i] * B[j][s - i] for i in range(2, s)))
        # The unknown [t^s] t r contributes j times to this column of row j.
        residual = sum(u[j] * B[j][s + j - N] for j in range(max(0, N - s), N + 1))
        if s == 1:
            assert residual == 0  # monic operator with u[N-1] = 0
        else:
            r.append(sp.expand(-residual / N))
            for j in range(1, N + 1):
                B[j][s] = sp.expand(B[j][s] + j * r[s])

    # b[k][s] is the coefficient of t^s after scaling b_k by t^(N-1)/N.
    b = {k: [sum(sp.binomial(j, k) * u[j] * B[j-k][s+j-k-N+1]
                 for j in range(max(k, N-1+k-s), N+1)) / sp.Integer(N)
             for s in range(M + 1)] for k in range(1, N + 1)}
    F = [sp.Integer(1)]

    def adjoint(s):
        return sp.expand(sum((-1)**(k-1) * sp.diff(
            sum(row[s-i] * F[i] for i in range(min(s+1, len(F)))), x, k-1)
            for k, row in b.items()))

    for s in range(1, M + 1):
        F.append(-adjoint(s))
    assert all(adjoint(s) == int(s == 0) for s in range(M + 1)), "Q^t f = 1 not solved"
    return sum(v * t**(i-1) for i, v in enumerate(r)), F


def pmul(A, B, lo):
    """product of pseudo-differential operators {power: coefficient}, powers below lo dropped"""
    return product(A, B, lo, lambda e: sp.diff(e, x))


def residues(u, N, smax):
    """res L^{s/N} for s = 1..smax, with L^{1/N} = d + ... solved from (L^{1/N})^N = L"""
    Q = {1: sp.Integer(1)}
    # Each further multiplication by Q raises order by at most one.
    # Thus Q^s at order -1 needs Q only through order -s.
    for k in range(1, smax + 1):
        P = {0: sp.Integer(1)}
        for j in range(1, N + 1):
            P = pmul(P, Q, j - 1 - k)
        target = u[N - 1 - k] if 0 <= N - 1 - k else 0
        Q[-k] = sp.expand((target - P.get(N - 1 - k, 0)) / N)
    out = {}
    P = {0: sp.Integer(1)}
    for s in range(1, smax + 1):
        P = pmul(P, Q, s - 1 - smax)
        out[s] = sp.expand(P.get(-1, 0))
    return out


def part_formal():
    a, b, c, d = [sp.Function(n)(x) for n in "abcd"]
    for N in (3, 4, 5):
        if N == 3:
            q1, q0 = sp.Function("q1")(x), sp.Function("q0")(x)
            u = [q1.diff(x) / 2 + q0, q1, 0, 1]
        elif N == 4:
            u = [c, b, a, 0, 1]
        else:
            u = [d, c, b, a, 0, 1]
        M = 6
        _, K = rf_series(u, N, M)
        res = residues(u, N, M - 1)
        assert K[1] == 0 and sp.simplify(K[2] - u[N - 2] / N) == 0
        for s in range(1, M - 1):
            assert sp.simplify(K[s + 1] - res[s]) == 0, (N, s, K[s + 1], res[s])
        for s in range(1, M + 1):
            if s % N == 1:
                assert K[s] == 0, (N, s, K[s])
        if N == 4:
            K4 = {2: a / 4, 3: (b - a.diff(x)) / 2,
                  4: 3 * c / 4 - 3 * a**2 / 32 + a.diff(x, 2) / 16 - 3 * b.diff(x) / 8}
            assert all(sp.simplify(K[s] - v) == 0 for s, v in K4.items())
            aa = 4 * K[2]
            bb = aa.diff(x) + 2 * K[3]
            cc = R(4, 3) * K[4] + aa**2 / 8 - aa.diff(x, 2) / 12 + bb.diff(x) / 2
            assert all(sp.simplify(e) == 0 for e in (aa - a, bb - b, cc - c))
        print(f"1. p = {N}: K_1 = 0, K_2 = u_(p-2)/p, K_(s+1) = res L^(s/p) for s = 1..{M - 2}, K_s = 0 for s = 1 mod p, s <= {M}"
              + ("; inversion formulas recover u_2, u_1, u_0" if N == 4 else ""))


# ---------------------------------------------------------------- 2. rational operators
def apply_l(u, N, h):
    return sum(u[j] * sp.diff(h, x, j) for j in range(N + 1))


def apply_lt(u, N, h):
    return sum((-1) ** j * sp.diff(u[j] * h, x, j) for j in range(N + 1))


def apply_t(h):
    return sp.diff(h, x) - h / x


def part_rational():
    for N in (4, 5, 6):
        u = {N: sp.Integer(1), N - 1: sp.Integer(0)}
        for k in range(2, N + 1):
            u[N - k] = (-1) ** (k - 1) * N * sp.factorial(N - 2) / sp.factorial(N - k) * x**-k
        g = sp.Function("g")(x)
        assert sp.simplify(apply_l(u, N, apply_t(g)) - apply_t(sp.diff(g, x, N))) == 0
        psi = (zeta - 1 / x) * sp.exp(zeta * x)
        psis = (zeta + 1 / x) * sp.exp(-zeta * x) / (N * zeta ** (N + 1))
        assert sp.simplify(apply_l(u, N, psi) - zeta**N * psi) == 0 and sp.simplify(apply_lt(u, N, psis)
                                                                                    - zeta**N * psis) == 0
        C = 0  # v L u - u L^t v = d C(u, v)
        for j in range(1, N + 1):
            for m in range(j):
                C += (-1) ** m * sp.diff(u[j] * psis, x, m) * sp.diff(psi, x, j - 1 - m)
        assert sp.simplify(C - 1) == 0
        f = sp.simplify(psi * psis)
        assert sp.simplify(f - (1 - 1 / (x**2 * zeta**2)) / (N * zeta ** (N - 1))) == 0
        r = sp.simplify(sp.diff(psi, x) / psi)
        B = [sp.Integer(1)]
        for _ in range(N):
            B.append(sp.simplify(sp.diff(B[-1], x) + r * B[-1]))
        assert sp.simplify(sum(u[j] * B[j] for j in range(N + 1)) - zeta**N) == 0
        bk = {k: sum(sp.binomial(j, k) * u[j] * B[j - k] for j in range(k, N + 1)) for k in range(1, N + 1)}
        Qtf = sum((-1) ** (k - 1) * sp.diff(bk[k] * f, x, k - 1) for k in range(1, N + 1))
        assert sp.simplify(Qtf - C) == 0
    print("2. rational operators L_p T = T d^p, p = 4, 5, 6: R(r) = z, C(psi, psi*) = 1 = Q^t f, f = (1 - 1/(x zeta)^2)/(p zeta^(p-1))")


# ---------------------------------------------------------------- 3. genus-6 commuting pair
def build_pair():
    random.seed(11)
    c = {3: R(random.randint(-5, 5), 3), 2: R(random.randint(-5, 5), 2), 1: R(random.randint(-5, 5), 4)}
    p_op = ca.operators(c)
    comm = ca.add((1, ca.mul(p_op, ca.L_OP, 0)), (-1, ca.mul(ca.L_OP, p_op, 0)))
    equations = {9 - k: v for k, v in comm.items()}
    j0 = jet_matrix(top_row=ca.top_row(p_op), u=[jet("u0", 0), jet("u1", 0), jet("u2", 0), sp.Integer(0)])
    j_sym = j0 - sp.expand(j0.trace() / 4) * sp.eye(4)
    derivs = [j_sym, j_sym.applyfunc(dx)]
    need = max(max(ca.weight(s) for d in derivs for e in d for s in e.free_symbols if "_" in s.name), 6)
    values = ca.solve_jets(equations, need)
    j_num = [d.applyfunc(lambda e: sp.expand(e.subs(values))) for d in derivs]
    eps = sp.Symbol("eps")
    a_mat = y * sp.eye(4) - j_num[0] - eps * j_num[1]
    f_poly = sp.expand(sp.Poly(sp.expand(a_mat.det(method="berkowitz")), eps).coeff_monomial(1))
    adj = a_mat.adjugate()
    A0 = adj.applyfunc(lambda e: sp.expand(sp.Poly(sp.expand(e), eps).coeff_monomial(1)))
    A1 = adj.applyfunc(lambda e: sp.expand(sp.Poly(sp.expand(e), eps).coeff_monomial(eps)))  # d/dx adj(y - J)
    u = {k: {o: sp.sympify(jet(f"u{k}", o)).subs(values) for o in range(3)} for k in range(3)}
    return f_poly, A0, A1, u


def part_pair():
    N = 4
    f_poly, A0, A1, u = build_pair()
    Fp = sp.Poly(f_poly, y)
    assert Fp.LC() == 1 and Fp.degree() == N

    def red(e):
        return sp.rem(sp.expand(e), f_poly, y)
    M = [A0[0, N - 1 - j] for j in range(N)]
    dM = [A1[0, N - 1 - j] for j in range(N)]
    for k in range(N):
        assert red(A0[1, k] * A0[0, N - 1] - A0[1, N - 1] * A0[0, k]) == 0
    uu = [u[0][0], u[1][0], u[2][0], 0]
    for j in range(N - 1):  # a_14 M_{j+1} = a_24 M_j - a_14 M_j' + u_{N-j-1} a_14 M_0
        lhs = A0[0, N - 1] * M[j + 1]
        rhs = A0[1, N - 1] * M[j] - A0[0, N - 1] * dM[j] + uu[N - j - 1] * A0[0, N - 1] * M[0]
        assert red(lhs - rhs) == 0, j
    print("3. genus-6 pair (L_4, P_5): rank one and M_(j+1) = (r - d) M_j + u_(p-j-1) M_0, j = 0, 1, 2, exactly modulo F")

    order = 8
    ys = t**-5  # y = zeta^5 (1 + ...) at P_infinity, t = 1/zeta, z = zeta^4
    csym = sp.Symbol("c")
    for k in range(1, order + 1):
        val = sp.expand(f_poly.subs({z: t**-4, y: ys + csym * t ** (k - 5)}) * t**20)
        ys = ys + sp.solve(val.coeff(t, k), csym)[0] * t ** (k - 5)
    assert sp.series(f_poly.subs({z: t**-4, y: ys}) * t**20, t, 0, order + 1).removeO() == 0
    Fy = sp.diff(f_poly, y)

    def expand_diff(num):
        """num dz / F_y = sum_s (coefficient of t^s) zeta^-s d zeta; dz = 4 zeta^3 d zeta"""
        ser = sp.series((num / Fy).subs({z: t**-4, y: ys}) * 4 * t**-3, t, 0, order).removeO()
        return sp.Poly(sp.expand(ser), t)

    pk = expand_diff(A0[0, N - 1])
    K = {s: pk.coeff_monomial(t**s) for s in range(order)}
    assert K[0] == 1 and K[1] == 0
    a, a1, a2, b, b1, c = u[2][0], u[2][1], u[2][2], u[1][0], u[1][1], u[0][0]
    assert a == 4 * K[2] and b == a1 + 2 * K[3]
    assert c == R(4, 3) * K[4] + a**2 / 8 - a2 / 12 + b1 / 2
    assert K[5] == 0
    print("   a_14 dz/F_y = (1 + sum K_s zeta^-s) d zeta: K_1 = 0, u_2 = 4 K_2, u_1 = u_2' + 2 K_3,"
          " u_0 = 4/3 K_4 + u_2^2/8 - u_2''/12 + u_1'/2, K_5 = 0 (exact)")

    mons = sorted((4 * aa + 5 * bb, aa, bb) for aa in range(8) for bb in range(4) if 4 * aa + 5 * bb <= 10)
    gaps = [11 - w for w, _, _ in mons]
    assert sorted(gaps) == [1, 2, 3, 6, 7, 11]
    entry = sp.Poly(A0[0, N - 1], z, y)
    assert entry.coeff_monomial(z**3) == 1
    wp = {11 - w: -entry.coeff_monomial(z**aa * y**bb) for w, aa, bb in mons}
    e = expand_diff(z**3)
    cks = {11 - w: expand_diff(z**aa * y**bb) for w, aa, bb in mons}
    for k, ser in cks.items():
        assert all(ser.coeff_monomial(t**s) == 0 for s in range(min(k + 1, order))), k
        if k + 1 < order:
            assert ser.coeff_monomial(t ** (k + 1)) == 1, (k, ser.coeff_monomial(t ** (k + 1)))
    assert e.coeff_monomial(t) == 0
    for s in range(2, 6):
        pred = e.coeff_monomial(t**s) - sum(cks[k].coeff_monomial(t**s) * wp[k] for k in cks)
        assert pred == K[s], (s, pred, K[s])
    assert a == 4 * e.coeff_monomial(t**2) - 4 * wp[1]
    print("   K_s = e_s - sum_k c_(k,s-1) wp_1k, s = 2..5; c_(k,r) = 0 for r < k, c_(k,k) = 1 (k < 7); e_1 = 0; u_2 = 4 e_2 - 4 wp_11;"
          " e_2, e_3, e_4 =", [e.coeff_monomial(t**s) for s in (2, 3, 4)])


def main():
    part_formal()
    part_rational()
    part_pair()
    print("ALL PASS")


if __name__ == "__main__":
    main()
