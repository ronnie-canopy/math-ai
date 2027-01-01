"""Recovery III #352. KdV, parity, sharp offset cost and a nonconstant operator.

Test the derivative correction independently by solving the scaled fourth-order
equation on a long interval with free decaying boundary spaces. The resolvent
source jumps the third derivative by +1. Do not differentiate the moving
source as if it were a fixed end point. Truncation is tested by moving both ends.
"""
from math import cos, pi, sin

import numpy as np
from scipy.integrate import quad, solve_bvp
from scipy.special import beta


def moment(n, j):
    a = (j+1)/n
    return beta(a, 2-a)/n


def integral(f):
    return quad(f, 0, 1, epsabs=1e-11)[0]+quad(f, 1, 200, epsabs=1e-11, limit=300)[0]


def check(n, j):
    if n % 2:
        def f(t):
            return t**j/(t**n-1j)**2
        if j % 2:
            assert integral(lambda t: f(t).imag) > 0
        else:
            assert integral(lambda t: f(t).real) < 0
    else:
        assert moment(n, j+2) <= moment(n, j)+1e-13
        for c in (.25, 1.):
            def weight(t, c=c):
                return (sin(c*t)/c if j % 2 else cos(c*t))*t**j/(1+t**n)**2
            bound = 5*moment(n, j+1)/6 if j % 2 else moment(n, j)/2
            assert integral(weight) > bound



def variable(h, length, c):
    # D^4+cos(x)D^2 with midpoint pi/2. Fold at source -c/2.
    roots = np.exp(1j*pi*np.array([1, 3, 5, 7])/4)
    basis = roots[None, :]**np.arange(4)[:, None]
    right = np.linalg.inv(basis)[roots.real > 0]
    left = np.linalg.inv(basis)[roots.real < 0]

    def bc(v, w):
        jump = v[4:]-v[:4]-np.array([0., 0., 0., 1.])
        return np.r_[jump, (left @ w[:4])[0].real, (left @ w[:4])[0].imag,
                     (right @ w[4:])[0].real, (right @ w[4:])[0].imag]

    def rhs(t, v):
        def jet(s, y):
            return np.vstack((y[1:], -y[0]-h*h*np.sin(h*(s-c/2))*y[2]))
        return np.vstack((-jet(-t, v[:4]), jet(t, v[4:])))

    mesh = np.linspace(0, length, 201)
    sol = solve_bvp(rhs, bc, mesh, np.zeros((8, len(mesh))), tol=2e-11, max_nodes=30000)
    assert sol.success
    return sol.sol(c)[4]


def moving_kernel():
    c = .8
    free = np.exp(-c/np.sqrt(2))*(cos(c/np.sqrt(2))+sin(c/np.sqrt(2)))/(2*np.sqrt(2))
    target = -integral(lambda t: sin(c*t)*t/(1+t**4)**2)/pi
    errors = []
    for h in [.12, .06, .03]:
        value = variable(h, 22, c)
        assert abs(value-variable(h, 26, c)) < 2e-11
        errors.append(abs((value-free)/h**3-target))
    print('B3 errors', errors)
    assert errors[2] < .4*errors[1] < .16*errors[0] and errors[-1] < 1e-4
    for c in [.1, .01, .001]:
        slope = integral(lambda t, c=c: sin(c*t)*t/(1+t**4)**2)/c
        assert abs(slope-moment(4, 2)) < c*c*moment(4, 4)/5


def square():
    # Constant antisymmetric part b D. Average opposite frequencies before
    # subtracting the free diagonal to avoid cancellation of the odd term.
    for n in [4, 6, 8]:
        target = beta(3/n, 3-3/n)/(n*pi)
        for h in [.2, .1]:
            def normalized(t, n=n, h=h):
                a = 1+t**n
                return t**2/(a*(a*a-h**(2*n-2)*t*t))
            actual = integral(normalized)/pi
            assert abs(actual-target) < 2e-6
    # Distinct nodes invert all weights 2 through n.
    for n in range(2, 10):
        nodes = np.linspace(1., 2., n-1)
        mat = nodes[:, None]**np.arange(2, n+1)
        coeffs = 1/np.arange(2, n+1)
        assert np.max(abs(np.linalg.solve(mat, mat @ coeffs)-coeffs)) < 1e-6


def main():
    assert abs(moment(2, 0)/pi-.25) < 1e-12
    for n in range(2, 17):
        for j in range(n-1):
            check(n, j)
    moving_kernel()
    square()
    print('ALL PASS KdV, 120 pivots and variable fourth order')


if __name__ == '__main__':
    main()
