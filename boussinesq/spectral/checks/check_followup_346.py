"""IV, VIII, X and XI #346. Exact identities and finite geometric models."""
import math

import numpy as np
import sympy as sp


def flux():
    b = sp.Matrix([[0, 0, 1], [0, -1, 0], [1, 0, 0]])
    lower = sp.Matrix([[1, 0, 0], [1, 1, 0], [sp.Rational(1, 2), 1, 1]])
    v = lower[:, 0]
    assert lower.T*b*lower == b and lower.det() == 1
    assert sp.Matrix.hstack(v, sp.diag(1, -1, 1)*v).rank() == 2
    # Non-unit complex scaling of a null vector with determinant correction.
    a = 2+3*sp.I
    g = lower*sp.diag(a, a.conjugate()/a, 1/a.conjugate())
    assert (g.H*b*g-b).applyfunc(sp.simplify).is_zero_matrix
    assert sp.simplify(g.det()) == 1 and g[:, 0] == a*v


def tails():
    for length in [2, 5]:
        previous = 1
        for k in range(9):
            gram = sp.Matrix(k+1, k+1, lambda i, j, size=length: sp.Rational(size**(i+j+1), i+j+1))
            det = gram.det()
            assert det/previous == length**(2*k+1)/((2*k+1)*sp.binomial(2*k, k)**2)
            previous = det
    t = sp.Symbol('t')
    for m in range(1, 7):
        kernel = t**(3*m-1)/sp.factorial(3*m-1)
        assert sp.integrate(kernel*(1-t)**2/2, (t, 0, 1)) == 1/sp.factorial(3*m+2)
        assert sp.integrate(kernel**2*(1-t), (t, 0, 1)) == (
            1/(sp.factorial(3*m-1)**2*(6*m-1)*6*m))


def sections():
    # Model singular set x=y=0 in a three-dimensional parameter cube.
    for n in (16, 32, 64):
        x = (np.arange(n)+.5)*2/n-1
        r = np.hypot(x[:, None], x)
        cover = r < (4+math.sqrt(2))/n
        assert np.all(r[cover]+math.sqrt(2)/n < 8/n)
        assert cover.sum()*n <= 32*n


def endpoints():
    a = np.array([[2., 1., 0.], [0., 1., 1.]])
    inverse = np.linalg.pinv(a)
    assert np.allclose(a @ inverse, np.eye(2))
    n = np.arange(1000, 301000)
    rng = np.random.default_rng(346)
    v = rng.random(2)
    p = np.rint(n[:, None]*v).astype(int)
    costs = np.linalg.norm((p-n[:, None]*v) @ inverse.T, axis=1)
    gauge = .6*n**(-.2)
    assert gauge.max()*np.linalg.norm(a, axis=1).max() < .5
    hit = (np.gcd(*p.T) == 1) & (costs < gauge)
    estimate = np.pi*np.linalg.det(a @ a.T)**.5*6/np.pi**2*(gauge**2).sum()
    ratio = (costs[hit] < gauge[hit]/2).mean()
    print('primitive visits, leading term, half-cost fraction', hit.sum(), estimate, ratio)
    assert abs(hit.sum()/estimate-1) < .15 and abs(ratio-.25) < .05


if __name__ == '__main__':
    flux()
    tails()
    sections()
    endpoints()
    print('PASS')
