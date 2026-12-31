"""X.5.1(iv): periodic step trace, constant lift, intersection parity.

Compare the two exact quarter-period matrices with the hyperbolic trace.
Check the elliptic trace numerically for one pair and exactly at the limit.
Test the variable conjugation and signs of the lifted perturbations.
"""
from itertools import product

import sympy as sp


def main():
    a, b = sp.symbols('a b', positive=True)

    def quarter(k):
        return sp.Matrix([[0, 1/k], [-k, 0]])

    assert sp.simplify((quarter(a)*quarter(b)).trace() + a/b + b/a) == 0

    def lower(k):
        w = sp.sqrt(k**2 - 1)
        t = sp.pi*w/(2*k)
        return sp.Matrix([[sp.cos(t), sp.sin(t)/w], [-w*sp.sin(t), sp.cos(t)]])

    c = sp.sqrt(2)
    assert sp.trigsimp((lower(c)**2).trace() - 2*sp.cos(sp.pi/c)) == 0
    trace = float((lower(c)*lower(c+sp.Rational(1, 10))).trace().evalf(40))
    assert abs(trace) < 1.9
    print(f'lower trace {trace:.8f}')
    z = sp.Symbol('z')
    for k in range(2, 8):
        l = k - 2
        left = sp.Poly((-1)**l * (1-z)**l * z * (z**4+1) * (1+z)**l, z)
        assert left.degree() == 2*k+1 and left.all_coeffs()[:2] == [1, 0]
        assert left.nth(1) == (-1)**l
        # Relative orthogonal matrices with both orientations, after a
        # non-diagonal rational change of orthonormal basis.
        y = sp.Matrix(range(1, k+1))
        q = sp.eye(k) - 2*y*y.T/y.dot(y)
        for signs in product((-1, 1), repeat=k):
            a = q * sp.diag(*signs) * q.T
            assert a.det() == (-1)**(sp.eye(k)-a).rank()
        print(f'n={2*k+1}, {2**k} exact parity tests')
    print('ALL PASS')


if __name__ == '__main__':
    main()
