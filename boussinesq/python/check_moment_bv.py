"""IV #347. Flux identities, threshold samples and a real-energy trace check."""
import numpy as np
import sympy as sp
from check_resonant_moments import determinant, model
from scipy.integrate import solve_ivp


def identities():
    r = sp.Symbol('r', positive=True)
    d = sp.diag(1, r, r**2)
    b = sp.Matrix([[0, 0, 1], [0, -1, 0], [1, 0, 0]])
    assert d.T*b*d == r**2*b
    g = sp.Matrix([[1, 2, 3], [0, 4, 5], [0, 0, 6]])
    assert all(t.is_polynomial(r) for t in d.inv()*g*d)
    row = sp.Matrix([sp.symbols('a:3')])
    assert r**2*d.inv()*b*row.H == b*(row*d).H
    omega = (-1+sp.I*sp.sqrt(3))/2
    roots = [r, r*omega, r*omega**2]

    def jet(x):
        return sp.Matrix([1, x, x*x])

    for j, x in enumerate(roots):
        for k, y in enumerate(roots):
            assert sp.expand((jet(x).T*b*jet(-y))[0] - (3*x*x if j == k else 0)) == 0


def trace():
    def pair(x):
        bump = np.exp(-1/(1-(x/4)**2)) if abs(x) < 4 else 0.
        return bump, x*bump/3

    def root(e):
        return e**(1/3)*np.exp(-1j*np.pi/6)

    z = root(1.)
    length = 48.

    def solution(theta, start):
        def rhs(x, w):
            q, p = pair(x)
            u, v, t = w
            return [v-theta*u, t-q*u/2-theta*v, (theta**3-1j*p)*u-q*v/2-theta*t]

        result = solve_ivp(rhs, (start, -start), [1.+0j, theta, theta**2],
                           method='DOP853', rtol=1e-12, atol=1e-14,
                           max_step=.2, dense_output=True)
        assert result.success
        return result.sol

    left, right = solution(z, -length), solution(-z.conjugate(), length)
    x, weights = np.polynomial.legendre.leggauss(32)
    nodes = np.arange(-length+.5, length)[:, None]+x/2
    u = left(nodes.ravel())[0]*right(nodes.ravel())[0].conj()
    value = determinant(pair, z, length)
    integral = ((u.reshape(nodes.shape)-value) @ weights).sum()*1j/(6*z*z)
    step = 1e-5
    derivative = (determinant(pair, root(1+step), length)
                  - determinant(pair, root(1-step), length))/(2*step)
    print('trace residual before division by D', abs(integral+derivative))
    assert abs(integral+derivative) < 1e-7


def threshold():
    pair = model()
    c = 4*np.exp(1j*np.pi/3)
    target = (c+c.conjugate()/c+1/c.conjugate())/3
    for sign in (-1, 1):
        values = [determinant(pair, r*np.exp(sign*1j*np.pi/6), 16/r)
                  for r in 2.**(-np.arange(3, 12))]
        variation = abs(np.diff(values)).reshape(2, 4).sum(axis=1)
        print(sign, 'successive four-step variations', variation)
        assert variation[1] < .6*variation[0] and abs(values[-1]-target) < .05


if __name__ == '__main__':
    identities()
    trace()
    threshold()
    print('PASS')
