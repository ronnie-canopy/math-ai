"""Three-point kernel of XII.7.2. Exact Fourier and positivity tests, notes/slope-cycles.md."""
from itertools import permutations
from math import comb, factorial

import sympy as sp

z, u, v = sp.symbols("z u v")


def check(r):
    P = sp.Poly(sp.prod(z+j*j for j in range(1, r+1)), z)
    # (x^(2n+1)-y^(2n+1))/(x-y) in z=(x-y)^2 and w=xy.
    h = [sum(P.nth(n)*sp.Rational(2*n+1, 2*n+1-k)*comb(2*n+1-k, k)*z**(n-k)
             for n in range(k, r+1)) for k in range(r+1)]
    assert sp.expand(h[0]-P.as_expr()) == 0
    for k in range(1, r+1):
        q = sp.Poly(h[k], z)
        for i in range(1, r-k+2):
            q, rem = sp.div(q, sp.Poly(z+i*i, z))
            assert rem.nth(0) > 0
        assert q.is_zero
    # Independent sector integral. u,v are exponentials of the negative gaps.

    def B(t):
        return sum((-1)**(j+1)*sp.Rational(comb(2*r, r+j), comb(2*r, r))*t**j
                   for j in range(1, r+1))
    terms = sp.Poly(B(u)*B(v)+B(u*v)*(1-B(u)-B(v)), u, v).terms()
    for x, y in [(0, 0), (2, 2), (3, -1), (1, 4)]:
        # Real part suffices by reversal. Frequencies at left and right cuts.
        direct = sum(c*sp.Rational(a*b+l*t, (a*a+l*l)*(b*b+t*t))
                     for l, _, t in permutations((x, -y, y-x)) for (a, b), c in terms)
        d = (x-y)**2
        predicted = P.nth(0)**2*sum(q.subs(z, d)*(x*y)**k for k, q in enumerate(h[1:]))
        predicted /= P.eval(x*x)*P.eval(y*y)*P.eval(d)
        assert direct == predicted
        if x != y and x*y:
            assert sum(q.subs(z, d)*(x*y)**k for k, q in enumerate(h)) == (
                x*P.eval(x*x)-y*P.eval(y*y))/(x-y)


if __name__ == "__main__":
    for order in range(1, 13):
        check(order)
    for k in range(1, 14):
        for j in range(14):
            moment = sum(sp.Rational((-1)**i*comb(k-1, i), 2*j+2*i+1) for i in range(k))
            assert 2*moment/(factorial(k)*factorial(k-1)*factorial(2*j)) == sp.Rational(
                4**k*comb(j+k, k), factorial(2*j+2*k))
    print("PASS orders 3 through 25, Newton coefficients, Fourier integrals and beta moments")
