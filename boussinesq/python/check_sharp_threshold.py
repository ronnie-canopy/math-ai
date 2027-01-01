"""I.4.8. Exact critical multiplicity threshold with a variable scalar shift.

In modified jets, test the full affine identity, the rank-one corner,
and the other three vertices over Q(sqrt(3),i). Check both signs and
both shifts. Compare the integrated identity on a nonconstant example
against the unweighted ordinary-jet equation in lax3. Only the analytic
argument passes from the matrix inequality to spectral multiplicity.
"""
from itertools import product

import lax3
import numpy as np
import sympy as sp

I, Q = sp.I, sp.Rational
R = sp.sqrt(3)
C = 1+2/(3*R)
J = sp.diag(1, -1, 1)
A = sp.Matrix([[0, Q(5, 6), 1+2*I/R], [Q(5, 6), -1, 1], [1-2*I/R, 1, 0]])
V = sp.Matrix([1, 2*I*R, 6])


def form(sign, direction):
    f = A if sign == 1 else A.conjugate()
    return f if direction == 1 else -J*f.conjugate()*J


def shift(q, p, sign):
    return (1+sign*p)*Q(1, 4)+(1-q)*Q(1, 8)


def gram(q, p, sign, direction):
    b = -Q(1, 2)*q
    n = sp.Matrix([[0, 1, 0], [b, 0, 1], [-I*(sign*C+p), b, 0]])
    n -= direction*shift(q, p, sign)*sp.eye(3)
    f = form(sign, direction)
    return (f*n+n.H*f).applyfunc(sp.expand)


def exact():
    q, p, k = sp.symbols('q p k', real=True)
    # Constant corner, double root and a third, distinct real root.
    assert sp.expand((k+1/R)**2*(k-2/R)-(k**3-k+1-C)) == 0
    assert A.det() == 4
    for sign, direction in product((1, -1), repeat=2):
        interpolated = sp.zeros(3)
        for a, b in product((1, -1), repeat=2):
            g = gram(a, b, sign, direction)
            interpolated += (1+a*q)*(1+b*p)*g/4
            if (a, sign*b) == (1, -1):
                v = V if sign == 1 else V.conjugate()
                if direction == -1:
                    v = J*v.conjugate()
                assert (18*g-v*v.H).applyfunc(sp.simplify).is_zero_matrix
                assert shift(a, b, sign) == 0
                continue
            minors = [sp.expand(g[:j, :j].det()) for j in (1, 2, 3)]
            assert all(value > 1 for value in minors)
            if (sign, direction) == (1, 1):
                print((a, b), 'minors', minors)
        assert (gram(q, p, sign, direction)-interpolated).applyfunc(sp.expand).is_zero_matrix
    print('signed corners and interpolation exact')


def variable():
    # q = .6 cos x, p = .4 sin x. Integral from 0 to x of the shift.
    pot = (lambda x: .6*np.cos(x), lambda x: -.6*np.sin(x),
           lambda x: .4*np.sin(x), lambda x: .4*np.cos(x))
    e = float(C)
    nodes, weights = np.polynomial.legendre.leggauss(16)
    worst = 0.
    for sign in (1, -1):
        def jet(x, sign=sign):
            u = lax3.monodromy(sign*e, 0., pot, period=x, rtol=1e-13) if x else np.eye(3)
            change = np.eye(3)
            change[2, 0] = pot[0](x)/2
            return change@u

        points = [(1+t, weight, jet(1+t)) for t, weight in zip(nodes, weights, strict=True)]
        for direction in (1, -1):
            def factor(x, sign=sign, direction=direction):
                return np.exp(-direction*(3*x/8+sign*.1*(1-np.cos(x))-.075*np.sin(x)))

            f = np.array(form(sign, direction), complex)
            start, end = jet(0), factor(2)*jet(2)
            boundary = end.conj().T@f@end-start.conj().T@f@start
            integral = np.zeros((3, 3), complex)
            for x, weight, y in points:
                q, p = pot[0](x), pot[2](x)
                g = np.array(gram(q, p, sign, direction), complex)
                integral += weight*factor(x)**2*(y.conj().T@g@y)
            assert np.linalg.eigvalsh(boundary).min() > 0
            worst = max(worst, np.linalg.norm(integral-boundary)/np.linalg.norm(boundary))
    print('relative integrated identity error', worst)
    assert worst < 1e-10


def main():
    exact()
    variable()
    print('ALL PASS')


if __name__ == '__main__':
    main()
