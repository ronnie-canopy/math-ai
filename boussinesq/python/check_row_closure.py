"""Paper 0, arbitrary-order closure, adjugate inversion rows and triangular recovery.

Exact Taylor jets from independent column and dual ODEs, including common zeros
of both scalar factors. Only the available Taylor orders may be differentiated.
For the (4,5) commuting example compare the polar parts and the first regular
coefficient with a prediction using only the first inversion polynomial and
its x derivatives. No evaluation of periods or sigma, no test of the converse
by sampling. Check recovery separately with the formal recursion for Q* f.
"""

from math import factorial
from random import Random

import sympy as sp
from check_higher_order import build_pair, rf_series, t, x
from jetlib import y, z


def wronski(a, b):
    p = len(a)
    A, B = (sum(c * t**j for j, c in enumerate(row)) for row in (a, b))
    W = sp.expand(A * B.diff(t) - A.diff(t) * B)
    minors = sum((j-i) * (a[i]*b[j]-a[j]*b[i]) * t**(i+j-1) for j in range(p) for i in range(j))
    assert sp.expand(W - minors) == 0
    return W


def check_jets(p, free):
    # Ordinary Taylor coefficients, indexed from zero. Free data e_j, e_j^T
    # give f = (-1)^(p-1-j) x^(p-1)/(j! (p-1-j)!).
    rng = Random(100+p)
    n = p + 2
    U = [sp.zeros(p) for _ in range(n)]
    for i in range(p-1):
        U[0][i, i+1] = 1
    j = p // 2
    w = [sp.eye(p).col(j)]
    v = [w[0].T]
    if not free:
        for mat in U:
            mat[p-1, :] = sp.Matrix([[rng.randint(-5, 5) for _ in range(p)]])
        w[0] = sp.Matrix([i+1 for i in range(p)])
        v[0] = sp.ones(1, p) / sum(w[0])
    for k in range(n):
        w.append(sum((U[i]*w[k-i] for i in range(k+1)), sp.zeros(p, 1))/(k+1))
        v.append(-sum((v[k-i]*U[i] for i in range(k+1)), sp.zeros(1, p))/(k+1))
    P = [sum((w[i]*v[k-i] for i in range(k+1)), sp.zeros(p)) for k in range(n+1)]
    if free:
        assert P[p-1][0, -1] == sp.Rational((-1)**(p-1-j), factorial(j)*factorial(p-1-j))
        assert all(not P[k][0, -1] for k in range(p-1))
        assert P[0].row(0).is_zero_matrix and P[0].rank() == 1

    def rows(a):
        out = [a]
        for _ in range(p-1):
            a = [(k+1)*a[k+1] + sum((a[i]*U[k-i] for i in range(k+1)), sp.zeros(1, p))
                 for k in range(len(a)-1)]
            out.append(a)
        return out

    a = [m.row(0) for m in P]
    for row in a:
        row[0] = 0
    R = rows(a)
    for k in range(n-p+2):
        a[k][0] = (int(k == 0)-sum(R[i][k][i] for i in range(p)))/p
        assert a[k] == P[k].row(0)
    # The lost higher coefficients of a_1 cannot be set to zero before lifting.
    R = rows([m.row(0) for m in P])
    for i, row in enumerate(R):
        assert all(b == P[k].row(i) for k, b in enumerate(row))
    assert wronski(R[0][0], R[1][0]) == 0


def closure():
    f = sp.Function("f")(x)
    c = sp.Symbol("c")
    a = sp.Matrix([[(1-f.diff(x))/2, f]])
    W = wronski(a, a.diff(x)+a*sp.Matrix([[0, 1], [c, 0]]))
    assert sp.expand(4*W - (1-f.diff(x)**2+2*f*f.diff(x, 2)-4*c*f**2)) == 0
    for p in range(2, 9):
        for free in (True, False):
            check_jets(p, free)
        W = wronski(sp.symbols(f"a:{p}"), sp.symbols(f"b:{p}"))
        assert len(sp.Poly(W, t).terms()) == 2*p-3
    print("p=2 scalar identity, p=2..8 free zeros and nonconstant ODE jets, 2p-3 coefficients")


def genus_six():
    F, A, Ax, u = build_pair()
    # Use the actual derivative Ax and one further derivative via transport.
    U = sp.eye(4).extract([1, 2, 3, 0], range(4))
    U[3, :] = sp.Matrix([[z-u[0][0], -u[1][0], -u[2][0], 0]])
    Ux = sp.zeros(4)
    Ux[3, :] = sp.Matrix([[-u[0][1], -u[1][1], -u[2][1], 0]])
    assert (Ax - U*A + A*U).applyfunc(sp.expand).is_zero_matrix
    Axx = Ux*A - A*Ux + U*Ax - Ax*U
    C = [A[0, 3], A[0, 2], A[0, 1]-3*u[2][0]*A[0, 3]/4]
    assert u[2][0] != 0
    assert sp.expand(C[1]+Ax[0, 3]/2 - (A[1, 3]+A[0, 2])/2) == 0

    sym3 = A[0, 1]+A[1, 2]+A[2, 3]-u[2][0]*C[0]/4
    assert sp.expand(sym3-3*C[2]-3*Ax[0, 2]-Axx[0, 3]) == 0

    # t=1/zeta. Scale out the maximal weights before taking Taylor coefficients.
    Y = sp.Symbol("Y")
    curve = sp.expand(F.subs({z: t**-4, y: Y*t**-5}) * t**20)
    yy = sp.Integer(1)
    for k in range(1, 5):
        yy -= t**k * sp.expand(curve.subs(Y, yy)).coeff(t, k)/4
    den = sp.expand(curve.diff(Y).subs(Y, yy))

    def series(b):
        num = sp.expand(4*t**12*b.subs({z: t**-4, y: yy*t**-5}))
        return sp.series(num/den, t, 0, 3).removeO().expand()

    # H_s1 from wp_1k and its spatial derivatives. Avoid any choice of
    # unprescribed rows of the quadratic form in sigma.
    def wp1(M, k):
        return -sp.Poly(M[0, 3], z, y).coeff_monomial({1: y**2, 2: z*y, 3: z**2}[k])

    e = sp.series(4/den, t, 0, 5).removeO().expand()
    c13 = sp.series(4*yy**2/den, t, 0, 3).removeO().expand().coeff(t, 2)
    H = [wp1(A, 1), (wp1(A, 2)-wp1(Ax, 1))/2,
         (wp1(A, 3)+c13*wp1(A, 1))/3-wp1(Ax, 2)/2+wp1(Axx, 1)/6]
    for s, b in enumerate(C, 1):
        val = series(b)
        assert val == t**(1-s) + (e.coeff(t, s+1)/s-H[s-1])*t**2, (s, val, H)
    for s, b in [(2, A[1, 3]+A[0, 2]), (3, sym3)]:
        shift = 0 if s == 2 else c13*wp1(A, 1)
        assert series(b) == s*t**(1-s) + (e.coeff(t, s+1)-wp1(A, s)-shift)*t**2
    print("(4,5) polar parts and first regular coefficients, s=1,2,3. H_s1 =", H)


def recovery():
    for p in range(2, 6):
        u = [sp.Function(f"u{i}")(x) for i in range(p-1)] + [0, 1]
        _, K = rf_series(u, p, p)
        for s in range(2, p+1):
            rest = sp.expand(K[s]-sp.Rational(s-1, p)*u[p-s])
            assert not rest.has(*u[:p-s+1]), (p, s, rest)
    print("nonconstant formal K_s triangular for 2 <= s <= p <= 5")


def main():
    closure()
    genus_six()
    recovery()
    print("ALL PASS")


if __name__ == "__main__":
    main()
