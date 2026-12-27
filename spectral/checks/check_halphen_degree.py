"""Exact checks for notes/halphen-degree.md.

Test the leading coefficient by rational degeneration independently of the elliptic
recursion. Check both residue classes with the full equianharmonic matching equations
and the sigma series of check_elliptic_weight. Keep Q^2 = 4P^3-g3 throughout.
A drop in the second equation's degree is allowed when the first is monic.
"""
from math import factorial

import sympy as sp
from check_elliptic_weight import exponential, reduced
from check_halphen_modular import X, equations, g2, g3, lam


def rational(n, order=3):
    # X=1. The derivatives of exp(x)/x have coefficient p!^(-1)/(j+p+1) at x^p.
    b = {0: sp.Integer(1)}
    pole = n - 1 if order == 3 else n
    for i in range(order, n + 2, order):
        if order == 2:
            b[i] = b[i - 2] * lam / (i * (i - 2*n - 1))
            continue
        b[i] = b[i - 3] * lam / (i * (i - n) * (i - 2 * n))

    def error(p):
        return sum(v * (-1) ** j / (factorial(j) * factorial(p) * (j + p + 1))
                   for i, v in b.items() if (j := pole - 1 - i) >= 0) - b.get(pole + p, 0)

    if order == 2:
        assert sp.gcd(error(0), error(1)) == 1
        return
    a, b2 = error(0), error(2)
    assert sp.degree(a, lam) == (n - 1) // 3
    assert sp.degree(b2, lam) == ((n + 1) // 3 if n % 3 == 2 else (n - 2) // 3)
    assert sp.gcd(a, b2) == 1


def elliptic(n, coeffs):
    pair = [v.subs(g2, 0) for v in equations(n)]
    w = sp.Poly(sp.resultant(*pair, lam), X)
    degree = (n * n - 1) // 3
    assert w.degree() == degree and w.LC().is_number
    target = reduced(w.as_expr() / w.LC()).subs(g2, 0)
    series = [reduced(f.subs(g2, 0)).subs(g2, 0) for f in exponential(degree)]
    for j, c in enumerate(coeffs):
        d = degree - 6 * j
        for k in range(d + 1):
            target -= c * g3 ** j * sp.ff(d, k) * series[k] * X ** (d - k)
    assert sp.expand(target) == 0


def main():
    for n in range(1, 51):
        rational(n, 2)
        if n == 1:
            continue
        if n % 3:
            rational(n)
    elliptic(8, [1, -528, -69360, 588160])
    elliptic(10, [1, -3168, -2016960, -1043440640, -44316940800, 1234887413760])
    print("ALL PASS rational leading terms through n=50 and full sigma identities at n=8,10")


if __name__ == "__main__":
    main()
