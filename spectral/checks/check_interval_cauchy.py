"""XI.4.1. Two positive-real differences, and reconstruction of all three sheets.

Symbolic boundary identities. Numerical interior checks for the positive
differential computed independently by the slit solver of #266.
"""
import numpy as np
import sympy as sp
from check_infinite_intervals import Slits


def symbolic():
    a, b = sp.symbols('a b', positive=True)
    c = sp.Symbol('c', real=True)
    for x, y, z in [(a+b, -a, -b), (a+sp.I*c, a-sp.I*c, -2*a),
                    (a+sp.I*c, -2*a, a-sp.I*c)]:
        f, g = x-y, x-z
        assert sp.re(f).is_nonnegative and sp.re(g).is_nonnegative
        for diff in (3*x-f-g, 3*y-g+2*f, 3*z-f+2*g):
            assert sp.expand(diff) == 0


def splice():
    """Independent real-energy flux isometries and all four half-line choices."""
    form = sp.diag(1, -1, -1)
    for j in range(1, 9):
        t = sp.Rational(j, 10)
        c, s = (1+t*t)/(1-t*t), 2*t/(1-t*t)
        left = sp.Matrix([[c, s, 0], [s, c, 0], [0, 0, 1]])
        right = sp.Matrix([[c, 0, s], [0, 1, 0], [s, 0, c]])
        for m in (left, right):
            assert m.T*form*m == form
        for a in (0, 1):
            for b in (0, 1):
                v = left*sp.Matrix([1, 1-a, 0])
                u = right*sp.Matrix([1, 0, 1-b])
                d = (u.T*form*v)[0]
                assert d != 0
                density = (v*u.T+u*v.T)/d-form
                assert density.rank() == 1+a+b


def check(s, energy):
    roots = np.roots([1, 0, -s.c, s.d-energy])
    roots = roots[np.argsort(roots.imag)]
    assert roots[0].imag < 0 < roots[1].imag
    w = s.field(roots)/(3*roots**2-s.c)
    assert abs(w.sum()) < 1e-8
    assert min((w[0]-w[1:]).real) > 0
    return max(abs(w))


if __name__ == '__main__':
    symbolic()
    splice()
    count = 0
    for m in (0, 1, 3, 8, 16):
        # Accumulation at -1, away from both endpoints of (0,1).
        s = Slits(0, 1, [(-1-2./k, -1-2./k+0.3/k**2) for k in range(1, m+1)], n=36)
        for t in np.linspace(-4, 2, 31):
            for h in (0.3, 1., 4.):
                check(s, t+1j*h)
                count += 1
    print('ALL PASS 32 exact splice ranks, 3 symbolic boundary cases and', count, 'interior fibres')
