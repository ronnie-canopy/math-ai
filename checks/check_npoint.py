"""Test of the remark after Theorem 7.2: the N-point functions of the spectral projector adj(y - J)/F_y in genus one.

Dubrovin (arXiv:1807.11258, Main Theorem; matrix polynomials whose leading coefficient has distinct eigenvalues) and
Zhou (arXiv:2603.07636, Theorem 1; Gelfand-Dickey hierarchies) proved that

    W_N = (-1)^(N+1)/N sum_{s in S_N} tr(Pi(P_s1) ... Pi(P_sN)) / prod_i (z_si - z_s(i+1)) dz_1 ... dz_N
        = sum d^N log theta(u) omega_k1(P_1) ... omega_kN(P_N)        (N >= 3),

and for N = 2 the same plus Fay's normalized bidifferential, which does not depend on x. In the sigma normalization of
paper 1 (du = -dz/F_y in genus one, log sigma = log theta + quadratic), with u(x) = u_0 + s x e_1 and
wp_11(u(x)) = e_2 - u_{p-2}/p (Proposition 7.4(iii)), this predicts, with Pi = adj(y - J)/F_y:

    d/dx W_2 = (u_{p-2,x}/p) (dz_1/F_y)(dz_2/F_y),
    W_N = (-1)^N s^(N-2) u_{p-2}^{(N-2)}/p prod_i dz_i/F_y   (N = 3, 4).

Tested exactly (sympy), as polynomial identities modulo F(z_i, y_i) = 0 at each point, for
  p = 2: L = d^2 + u, P_3 = d^3 + 3/2 u d + 3/4 u_x, u_xxx = -6 u u_x (genus one, KdV);
  p = 3: L_3 = d^3 + q_1 d + q_1,x/2 + q_0, P_2 = d^2 + 2/3 q_1, q_0 constant, q_1,xxx = -4 q_1 q_1,x (genus one).
J is built from the first row (the remainder of P on division by L - z) by rho_{i+1} = rho_i' + rho_i U, made traceless;
J' = [U, J] and the x-independence of the curve are checked. N = 3 fixes s; it is s = 1 in both cases, as in the proof of
Theorem 7.2 (x moves u(D(x)) by the unit vector of u_1). Not tested: genus g >= 2 (it needs all wp_klm, not only the
wp_1k of Theorem 7.2 and Proposition 7.3). Run time: about 20 seconds.
"""

import itertools

import sympy as sp

R = sp.Rational
z, y = sp.symbols("z y")


def setup(p):
    """J, the curve F, the derivation d on jets (with the stationary equation), and the jets of u_{p-2}"""
    js = sp.symbols("j0:8")  # jets of u (p = 2) or of q_1 (p = 3)

    def d(e):
        return sum(sp.diff(e, js[k]) * js[k + 1] for k in range(7))

    if p == 2:
        high = {js[3]: -6 * js[0] * js[1]}
        U = sp.Matrix([[0, 1], [z - js[0], 0]])
        first = sp.Matrix([[-js[1] / 4, z + js[0] / 2]])
    else:
        q0 = sp.Symbol("c0")
        high = {js[3]: -4 * js[0] * js[1]}
        U = sp.Matrix([[0, 1, 0], [0, 0, 1], [z - js[1] / 2 - q0, -js[0], 0]])
        first = sp.Matrix([[R(2, 3) * js[0], 0, 1]])
    for k in range(4, 7):
        high[js[k]] = sp.expand(d(high[js[k - 1]]).subs(high))
    rows = [first]
    for _ in range(p - 1):
        rows.append(sp.expand((rows[-1].applyfunc(d) + rows[-1] * U).subs(high)))
    J = sp.Matrix.vstack(*rows).applyfunc(lambda e: sp.expand(e.subs(high)))
    J = J - sp.expand(J.trace() / p) * sp.eye(p)
    Jx = J.applyfunc(lambda e: sp.expand(d(e).subs(high)))
    assert (Jx - (U * J - J * U)).applyfunc(sp.expand) == sp.zeros(p), "J' = [U, J] fails"
    F = sp.expand((y * sp.eye(p) - J).det())
    for e in sp.Poly(F, z, y).coeffs():
        assert sp.expand(d(e).subs(high)) == 0, "the curve depends on x"
    return J, F, d, high, js


def check(p, nmax=4):
    J, F, d, high, u = setup(p)
    zs, ys = sp.symbols(f"z1:{nmax + 1}"), sp.symbols(f"y1:{nmax + 1}")
    A = [(ys[i] * sp.eye(p) - J.subs(z, zs[i])).adjugate().applyfunc(sp.expand) for i in range(nmax)]
    Fi = [F.subs({z: zs[i], y: ys[i]}) for i in range(nmax)]

    def red(e, n):
        e = sp.expand(e)
        for i in range(n):
            e = sp.rem(e, Fi[i], ys[i])
        return sp.expand(e)

    T2 = sp.expand((A[0] * A[1]).trace())
    assert red(sp.expand(d(T2).subs(high)) - u[1] / p * (zs[0] - zs[1]) ** 2, 2) == 0
    print(f"p = {p}: N = 2: d/dx W_2 = (u_(p-2),x / p) (dz/F_y)^2 on the curve")
    s_found = None
    for N in range(3, nmax + 1):
        D = sp.Mul(*[(zs[i] - zs[j]) for i in range(N) for j in range(i + 1, N)])
        tot = 0
        for perm in itertools.permutations(range(N)):
            M = sp.eye(p)
            for k in perm:
                M = M * A[k]
            cyc = sp.Mul(*[(zs[perm[k]] - zs[perm[(k + 1) % N]]) for k in range(N)])
            q, r = sp.div(sp.Poly(D, *zs[:N]), sp.Poly(cyc, *zs[:N]))
            assert r.is_zero
            tot += M.trace() * q.as_expr()
        tot = sp.expand(R((-1) ** (N + 1), N) * tot)
        signs = [s for s in (1, -1) if red(tot - (-1) ** N * s ** (N - 2) * u[N - 2] / p * D, N) == 0]
        if N == 3:
            assert signs == [1], signs
            s_found = 1
        else:
            assert s_found in signs, signs
        print(f"        N = {N}: W_N = (-1)^N s^(N-2) u_(p-2)^({N - 2}) / p prod dz_i/F_y, s = {s_found}")


def main():
    check(2)
    check(3)
    print("ALL PASS")


if __name__ == "__main__":
    main()
