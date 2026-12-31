"""#299 fixed-order threshold. Exact bisection and weighted pair identity.
Check the extremal constant polynomial by Sturm counting on either tail
and sample variable periodic coefficients at the new frequency. The
bisection is exact, but monodromy uses floating point near the endpoint.
"""
from fractions import Fraction as Q

import numpy as np
import sympy as sp
from check_odd_golden import periodic


def root(n):
    def budget(q):
        return q*q*(1-q**(n-1))/(1-q)

    lo, hi = Q(1, 2), Q(3, 4)
    assert budget(lo) < 1 < budget(hi)
    for _ in range(90):
        mid = (lo+hi)/2
        if budget(mid) < 1:
            lo = mid
        else:
            hi = mid
    assert 1-budget(lo) > 0 >= 1-budget(hi)
    assert lo+lo**2 > 1
    return 1/hi, 1/lo


def main():
    a, b, u, x = sp.symbols("a b u x")
    assert sp.expand((a+b)*u-a-b*u**2-(1-u)*(b*u-a)) == 0
    last = 1
    for n in (5, 7, 9, 11, 17, 31, 51, 101):
        lower, upper = root(n)
        assert last < lower < upper
        last = upper
        r = float(upper)
        print(n, r)
        if n <= 17:
            for sign in (-1, 1):
                # Use outward-rounded rational frequency for root counting.
                p = x**n-sum(x**j for j in range(n-1))-sign*sp.Rational(upper)**n
                assert sp.Poly(p, x).count_roots(-sp.oo, sp.oo) == 1
                periodic(n, sign, r)
        rho = np.linspace(.1, 1, 501)
        total = sum(r**(j-n)*rho**(2*j) for j in range(n-1))
        assert np.all(total <= np.maximum(.75, rho)**2+1e-12)
    print("ALL PASS")


if __name__ == "__main__":
    main()
