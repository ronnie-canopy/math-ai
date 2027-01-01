"""Finite algebra checks for the oblique finite-regularity example in V.

All polynomial weights are compared in X=sqrt(3)*Y. Verify the majorant
product, inverse derivative sum, shifted factorial comparison, edge divisor
and first term directly. No finite loop proves convergence. The companion
check_oblique_counterexample.py integrates nonconstant examples separately.
"""

from math import factorial

import sympy as sp


def main():
    weights = [[factorial(d)//factorial(j) for j in range(d+1)] for d in range(61)]
    for d in range(31):
        for e in range(31):
            prod = [0]*(d+e+1)
            for j, u in enumerate(weights[d]):
                for l, v in enumerate(weights[e]):
                    prod[j+l] += u*v
            assert all(u <= v for u, v in zip(prod, weights[d+e], strict=True))
        p = weights[d].copy()
        solution = [0]*(d+1)
        while p:
            for j, u in enumerate(p):
                solution[j] += u
            p = [j*u for j, u in enumerate(p) if j]
        assert all(u <= v for u, v in zip(solution, weights[d+1]))
    for k in range(2, 10):
        for n in range(2, 65):
            for j in range(1, n+1):
                assert factorial((k+2)*j-2)*factorial((k+2)*(n+1-j)-2) <= factorial(k)*factorial((k+2)*n-2)
    # A continuous exponent would allow zero divisors. Integer powers do not.
    assert {abs(sp.cos(sp.pi*j/3)) for j in range(6)} == {sp.Integer(1), sp.Rational(1, 2)}
    a = (-1-sp.I*sp.sqrt(3))/2
    g = sp.conjugate(a)
    y = sp.Symbol("y")
    # Free line has both ratios zero. Solve its first forced polynomial exactly.
    for k in range(2, 8):
        p = sum(sp.diff(y**k, y, j)/(1-g)**(j+1) for j in range(k+1))/3
        assert sp.simplify(sp.together(sp.diff(p, y)-(1-g)*p+y**k/3)) == 0
        assert sp.simplify(p.subs(y, 0)-factorial(k)/(3*(1-g)**(k+1))) == 0
    print("ALL PASS")


if __name__ == "__main__":
    main()
