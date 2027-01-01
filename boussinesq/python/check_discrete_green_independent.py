"""Independent trigonal Green check via variation of a Bloch determinant.

The commuting partner is the period shift, not a stationary recurrence.
Use Gaussian rationals and exact reduction modulo 257. Testing a projected zero
requires the sheet coordinate as well. Never conjugate a left eigenline.
Only the independent finite-section comparison uses floating point.
"""

from itertools import combinations

import numpy as np
import sympy as sp

z, w, h, u = sp.symbols("z w h u")
I = sp.I
b = [1+I, -1, 2, I, -2-I]
c = [2, 1-I, -1, 1+I, 3]
d = [1, 2, -I, 1+I, -2]


def transfer(n):
    return sp.Matrix([[z-b[n], -c[n], -d[n]], [1, 0, 0], [0, 1, 0]])


def bloch(N):
    # psi(n+N)=w psi(n). Direct N by N matrix, including wrapped entries.
    L = sp.zeros(N)
    for n in range(N):
        for j, a in [(1, 1), (0, b[n]), (-1, c[n]), (-2, d[n])]:
            k, col = divmod(n+j, N)
            L[n, col] += a*w**k
    return z*sp.eye(N)-L


def poly(f):
    return sp.Poly(f, z, domain=sp.QQ_I)


def finite_section(N, F, A):
    # Each row and column has absolute sum < 10. At |Z|>24 the
    # first 71 powers are unchanged by the cut, far below roundoff.
    Z = 24+7j
    width = 71
    L = np.zeros((2*width+1, 2*width+1), complex)
    for i in range(len(L)):
        n = (i-width) % N
        for j, a in [(1, 1), (0, b[n]), (-1, c[n]), (-2, d[n])]:
            if 0 <= i+j < len(L):
                L[i, i+j] = complex(a)
    e = np.eye(len(L))[:, width]
    val = np.linalg.solve(L-Z*np.eye(len(L)), e)[width]
    roots = np.roots([complex(a) for a in sp.Poly(F.subs(z, Z), w).all_coeffs()])
    assert sum(abs(r) > 1 for r in roots) == 1
    branches = [complex((-A/sp.diff(F, w)).subs({z: Z, w: r})) for r in roots]
    error = abs(val-branches[np.argmax(abs(roots))])
    assert error < 1e-13 and abs(sum(branches)) < 1e-12
    return error


def all_triples(res, a, beta, F):
    """Reconstruct all 20 marked operators independently modulo 257.

    Map i to 16. The sextic splits completely with distinct roots there.
    The determinant and the diagonal minor are recomputed for each lift.
    This certifies the nonvanishing conditions in characteristic zero by
    symmetry of the product of the twenty remainder coefficients.
    """
    p = 257

    def red(x):
        return int(sp.sympify(x).subs(I, 16)) % p

    def mod(f):
        return sp.Poly(f, z, modulus=p)

    def inv(v):
        return pow(int(v), -1, p)

    assert a.as_expr() == z**2-z-1 and beta.as_expr() == 2
    assert sp.expand(F - (w**3 + (-z**3+(2+I)*z**2+(3-2*I)*z+2)*w**2
                          + (-(1+3*I)*z+I)*w-2*I)) == 0
    k = red(-beta.nth(0))
    am = mod(a.as_expr())
    sextic = mod(res.as_expr().subs(I, 16))*(-inv(k))
    roots = (6, 12, 58, 127, 141, 192)
    assert sextic.degree() == 6 and all(sextic.eval(x) == 0 for x in roots)
    original = sp.Poly(F.subs(I, 16), z, w, modulus=p)
    assert mod(sp.discriminant(F, w).subs(I, 16)).is_sqf
    bs = red(b[0])
    results = set()
    remainders = []

    def side(triple):
        cubic = mod(sp.prod(z-x for x in triple))
        rem = cubic.rem(am)
        slope = int(rem.nth(1)) % p
        assert slope
        coord = -int(rem.nth(0))*inv(slope) % p
        q = (cubic*(k*inv(slope))-mod(k*(z-coord))).exquo(am)
        return coord, int(q.nth(1)) % p, int(q.eval(coord)) % p, slope

    for triple in combinations(roots, 3):
        b2, d0, v0, lead = side(triple)
        b1, d2, v1, _ = side(set(roots)-set(triple))
        remainders.append(lead)
        assert (b1+b2) % p == 1
        c2 = (b1*b2+1) % p
        c0, c1, d1 = [x*inv(c2) % p for x in (v0, v1, k)]
        assert d0*d1*d2
        matrix = sp.Matrix([[bs, 1+d0/w, c0/w], [c1, b1, 1+d1/w], [w+d2, c2, b2]])
        H = z*sp.eye(3)-matrix
        assert sp.Poly(sp.expand(-w**2*H.det()), z, w, modulus=p) == original
        assert sp.Poly(sp.expand(w*H[1:, 1:].det()-w*am.as_expr()+k), z, w, modulus=p).is_zero
        results.add((bs, b1, b2, c0, c1, c2, d0, d1, d2))
    assert len(results) == 20
    assert tuple(map(red, b[:3]+c[:3]+d[:3])) in results
    print("20 distinct lifts; product of remainders mod 257:", int(sp.prod(remainders)) % p)


def check(N):
    H = bloch(N)
    F = sp.expand(-w**2*H.det(method="berkowitz"))
    A = sp.expand(w*H.minor_submatrix(0, 0).det(method="berkowitz"))
    # Independent transfer computation on the jet based at 1.
    M = sp.eye(3)
    for i in range(1, N+1):
        M = (transfer(i % N)*M).expand()
    B = w*sp.eye(3)-M
    assert sp.expand(F-B.det()) == 0
    assert sp.expand(A-B.cofactor(0, 1)) == 0
    # First two large-energy coefficients of A/F_w on the physical sheet.
    a = poly(A.coeff(w, 1))
    beta = poly(A.coeff(w, 0))
    assert a.degree() == N-1 and a.LC() == 1
    assert a.nth(N-2)+sum(b[:N]) == b[0]
    disc = poly(sp.discriminant(F, w))
    assert disc.degree() == 3*N and disc.is_sqf
    genus = (3*N-3)//2
    e1 = sp.eye(3)[:, 0]
    e2 = sp.eye(3)[1, :]
    right = poly(sp.Matrix.vstack(e2, e2*M, e2*M*M).det())
    left = poly(sp.Matrix.hstack(e1, M*e1, M*M*e1).det())
    res = poly(sp.resultant(F, A, w))
    assert res.degree() == 2*genus and res.is_sqf
    assert right.degree() == left.degree() == genus
    assert res.monic() == (right*left).monic()
    assert res.gcd(disc*a).degree() == 0
    if N == 3:
        assert beta.degree() == 0
        all_triples(res, a, beta, F)
    # On D, w=-beta/a. Multiply by a before reducing each basis element.
    # The space with poles <= (2N-1)P + (N-2)Q has basis
    # 1,...,z^((N-3)/2) and w,...,z^(N-1)w.
    basis = [a*poly(z**j) for j in range((N-1)//2)]
    basis += [-beta*poly(z**j) for j in range(N)]
    C = sp.Matrix([[v.rem(right).nth(i) for v in basis] for i in range(genus)])
    coefs = [beta.nth(j) for j in range((N-1)//2)] + list(reversed(a.all_coeffs()))
    assert sp.expand(C[:, :-1].det(method="berkowitz")) != 0
    assert (C*sp.Matrix(coefs)).expand() == sp.zeros(genus, 1), (a, beta, C)
    err = finite_section(N, F, A)
    print(f"period {N}, genus {genus}: {2*genus} simple projections, error {err:.2e}")


def main():
    for N in (3, 5):
        check(N)
    # Period two: two distinct analytic small roots w~d_j/z at infinity.
    F2 = sp.expand(-w**2*bloch(2).det())
    assert sp.expand(F2.subs({z: 1/h, w: u*h})).coeff(h, 0) == sp.expand(-(u-d[0])*(u-d[1]))
    # The two signed speeds of sin(theta) + sin(2 theta)/4 at zero.
    th = sp.Symbol("theta")
    E = sp.sin(th)+sp.sin(2*th)/4
    assert [E.diff(th).subs(th, t) for t in [0, sp.pi]] == [sp.Rational(3, 2), -sp.Rational(1, 2)]
    print("ALL PASS")


if __name__ == "__main__":
    main()
