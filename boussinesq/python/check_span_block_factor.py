"""The q-dependence of the ordinary blocks M_N(e,q) of notes/span-minimal.md, §4, is an explicit product.

Claim (Claude, 25 December 2026, conjectured for all N):

    det M_N(e,q) = c_N(e) * prod_{k=0}^{N-1} (k e + q + 1)^{k+1},

with c_N(e) an integer polynomial in e alone. The q-degree of the product, N(N+1)/2, is the bound of span-minimal §4,
so all q-dependence sits in factors positive for e >= 1, q >= 0. Nonvanishing on the required range then reduces to
c_N(e) != 0 for integers e >= 1, a one-variable question.

The block is rebuilt here from the formulas of span-minimal §4 alone (rows: N groups of the coefficients of
x^0..x^{N-1}; columns: curve monomials (k,f), 0 <= f <= N-k, with i = Ne - q - ef, and numerator monomials (k,f),
f < N-k), with exact integer determinants. Independent of check_span_blocks.py.

- N = 3: the closed form (6e+1)(18e^2-6e+1) prod(...) stated in span-minimal, at many points.
- N = 3, 4, 5: the identity as polynomials in (e,q), using more values of e and q than the degree bounds
  (e-degree of P(e,q)Pi(e,0) - P(e,0)Pi(e,q) at most 2N^2 + N(N+1)/2, q-degree at most N(N+1)/2).
- N = 6, 7: the ratio is independent of q (more q values than the q-degree) at e = 1, 2.
- The sign of c_N agrees with the sign column of span-minimal §4 at every tested e.
"""

from math import factorial, prod

from flint import fmpz_mat, fmpz_poly


def block(N, e, q):
    r = N*e
    L = r + 1
    X = fmpz_poly([0, 1])
    T = 1 + X
    J = 1 - r*X
    D = L**2 - N*e*e*(T + (N-1)*T*T)

    def A(i):
        return -T*(D - J*(i + e*(1 + (N-1)*T)))

    def coeffs(p):
        return [int(p[k]) if k <= p.degree() else 0 for k in range(N)]

    zero = fmpz_poly([0])
    cols = []
    for k in range(1, N+1):
        for f in range(N-k+1):
            i = r - q - e*f
            col = []
            for l in range(1, N+1):
                if l < k:
                    ent = zero
                elif l == k:
                    ent = X**f*T**(N-k-f)*A(i)
                else:
                    ent = factorial(l-k)*X**f*T**(2*N-l-f)*(D - (i+r)*J)
                col += coeffs(ent)
            cols.append(col)
        for f in range(N-k):
            col = []
            for l in range(1, N+1):
                col += coeffs(X**f*T**(N-k-f)*J*J if l == k else zero)
            cols.append(col)
    assert len(cols) == N*N
    return fmpz_mat(cols).transpose()


def product(N, e, q):
    return prod((k*e + q + 1)**(k+1) for k in range(N))


def c_value(N, e, qs):
    """c_N(e), asserting that det/product is the same integer at every q in qs."""
    values = set()
    for q in qs:
        d = int(block(N, e, q).det())
        p = product(N, e, q)
        assert d % p == 0, (N, e, q)
        values.add(d // p)
    assert len(values) == 1, (N, e)
    return values.pop()


SIGN = {3: 1, 4: 1, 5: -1, 6: -1, 7: 1}   # sign column of span-minimal §4


def main():
    for e in range(1, 8):
        for q in range(8):
            target = (6*e+1)*(18*e*e-6*e+1)*product(3, e, q)
            assert abs(int(block(3, e, q).det())) == abs(target)
    print("N=3: closed form of span-minimal confirmed")
    for N in (3, 4, 5):
        dq = N*(N+1)//2
        de = 2*N*N + dq
        signs = set()
        for e in range(1, de + 2):
            c = c_value(N, e, range(dq + 2))
            signs.add((c > 0) - (c < 0))
        assert signs == {SIGN[N]}
        print(f"N={N}: identity as polynomials in (e,q) ({de+1} values of e, {dq+2} of q); sign of c_N {SIGN[N]:+d}")
    for N in (6, 7):
        dq = N*(N+1)//2
        for e in (1, 2):
            c = c_value(N, e, range(dq + 2))
            assert (c > 0) - (c < 0) == SIGN[N]
        print(f"N={N}: det/product independent of q at e = 1, 2; sign {SIGN[N]:+d}")
    print("ALL PASS")


if __name__ == "__main__":
    main()
