"""For Lotfi Hermi. Exact checks of the highest-shift polynomials with SymPy."""
from sympy import Integer, Poly, Symbol, expand, factor, oo, rf
from sympy import Rational as Q

if not __debug__:
    raise RuntimeError("Enable assertions")

a = Symbol('a')


def top(n):
    # B(u) = V(u)/u. Solve B H' = -(a+n+1) B' H.
    B = [(-6)**j*rf(1, j)/rf(Q(5, 2), j) for j in range(n+1)]
    H = [Integer(1)]
    for k in range(1, n+1):
        H.append(expand(-sum((k+(a+n)*j)*B[j]*H[k-j] for j in range(1, k+1))/k))
    return Poly(H[n], a)


def check():
    from check_zeta_rate import P
    for n in range(1, 31):
        p = top(n)
        assert p.degree() == n and p.LC() == Q(12, 5)**n/rf(1, n)
        assert p.eval(-n-1) == 0
        if n <= 3:
            assert p == Poly(expand(P[n][n](a)), a)
        if n <= 5:
            print(n, factor(p.as_expr()))
        if n <= 22:
            assert all(c > 0 for c in p.all_coeffs())
        else:
            count = p.count_roots(0, oo)
            print(n, "positive roots", count,
                  "intervals", p.intervals(eps=Q(1, 10**8), inf=0))
        if n == 23:
            assert count == 1 and p.eval(0) < 0 < p.eval(Q(1, 2))
        if n == 30:
            assert count == 2 and p.eval(0) > 0 > p.eval(Q(1, 2)) and p.eval(1) > 0
    print("PASS")


def direct_check():
    # Inverse series from the differential equation of V, no Lagrange formula.
    # dV/du = (3u - V)/(2u(1+6u)).
    from sympy import Symbol, diff
    x = Symbol('x')
    u = x
    for m in range(2, 11):
        err = expand((3*u-x)*diff(u, x)-2*u*(1+6*u)).coeff(x, m)
        u -= err*x**m/(2*m+1)
    assert all(expand((3*u-x)*diff(u, x)-2*u*(1+6*u)).coeff(x, m) == 0 for m in range(1, 11))
    # A polynomial of degree n is determined by n+1 samples.
    for i in range(10):
        g = Poly(expand(u/x), x)

        def trim(poly):
            return poly.rem(Poly(x**10, x, domain='QQ'))
        power = Poly(1, x, domain='QQ')
        for _ in range(i):
            power = trim(power*g)
        val = trim(power*Poly(diff(u, x), x))
        for n in range(i, 10):
            assert val.nth(n) == top(n).eval(i)
    print("Inverse differential equation matches through n=9")


if __name__ == '__main__':
    direct_check()
    check()
