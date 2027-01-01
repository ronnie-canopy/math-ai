"""#307. Simultaneous lift interpolation with one full turn.
Check the two interlacing Cauchy systems exactly and invert the Dirichlet
product at three real samples. On (0,pi) test both endpoint signs using a
nonconstant Gram determinant potential and direct integration, including
the angle. This does not test inverse spectral existence or the collar IFT.
"""
from math import pi

import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp
from scipy.optimize import root


def cauchy():
    for m in range(1, 9):
        e = [3*j for j in range(m)]
        for h in (1, 2):
            p = [x+h for x in e]
            mat = sp.Matrix([[sp.S.One/(v-x) for v in p] for x in e])
            w = sp.Matrix([sp.prod(v-x for x in e)*sp.S.One/sp.prod(v-z for z in p if z != v) for v in p])
            assert mat.det() != 0 and mat*w == sp.ones(m, 1) and all(x > 0 for x in w)
    print('exact positive weights for two grids through size 8')


def interpolate():
    e = np.array([-1., 0., 2.])
    goal = np.array([1.25, -.04, -.8])
    # Counts 0,3,5. The first root in each gap is variable.
    low = np.array([-1., -.6, -.2, 0., 1., 2., 4.])
    slots = [0, 3, 5]
    n = np.arange(18, 37)
    factor = ((n+36)/(2*n))**2
    size = np.prod(factor)
    ratios = np.prod((1-e[:, None]/(pi*(n+36)/2)**2)/(1-e[:, None]/(pi*n)**2), axis=1)
    assert max(abs(ratios-1)) < .01
    base = np.sinc(np.sqrt(e+0j)/pi).real
    normalizer = np.prod((pi*np.arange(1, 8))**2-e[:, None], axis=1)
    # Scale up finitely many more factors if unit-interval low roots
    # cause a very small derivative. Use a second disjoint high block.
    n = np.arange(125, 251)
    size *= np.prod(((n+250)/(2*n))**2)
    ratios *= np.prod((1-e[:, None]/(pi*(n+250)/2)**2)/(1-e[:, None]/(pi*n)**2), axis=1)
    prefactor = base*ratios/normalizer

    def residual(x):
        values = low-e[:, None]
        values[:, slots] += x/size
        # Form the small diagonal factor separately to avoid cancellation.
        values[np.arange(3), slots] = x
        return prefactor*np.prod(values, axis=1)-goal

    jac0 = np.diag(residual(np.ones(3))+goal)
    ans = root(residual, np.linalg.solve(jac0, goal))
    assert min(ans.x) > 0 and max(ans.x)/size < .1, (ans.x, size)
    assert max(abs(residual(ans.x))) < 1e-9
    print('Dirichlet product at three samples OK')


def endpoint():
    e = np.array([.25, 6.25])
    n = np.arange(1., 5.)
    alpha = 2*n**2/pi
    mat = 1/(n[None, :]**2-e[:, None])
    # A=sum alpha*c/(nu-E), B=sum beta*c/((1+c)*(nu-E)).
    target = np.array([.3, -.45, -.24, .41])
    level = 9.

    def changes(v):
        c = np.empty(4)
        c[::2] = v[:2]/alpha[::2]
        c[1::2] = v[2:]/(alpha[1::2]-v[2:])
        return c

    def residual(v):
        c = changes(v)
        return np.r_[mat@(alpha*c)-level, mat@(alpha*c/(1+c))+level]-target

    guess = np.r_[np.linalg.solve(mat[:, ::2], [level]*2),
                  np.linalg.solve(mat[:, 1::2], [-level]*2)]
    ans = root(residual, guess, tol=1e-12)
    c = changes(ans.x)
    assert min(1+c) > 0 and max(abs(residual(ans.x))) < 1e-10
    eye = np.eye(4)
    jac = np.column_stack([(residual(ans.x+h)-residual(ans.x-h))/2e-5 for h in 1e-5*eye])
    assert np.linalg.matrix_rank(jac) == 4

    def rhs(x, y):
        gram = x/pi*(np.sinc(np.subtract.outer(n, n)*x/pi)-np.sinc(np.add.outer(n, n)*x/pi))
        u = np.sqrt(2/pi)*np.sin(n*x)
        v = np.sqrt(2/pi)*n*np.cos(n*x)
        w = np.linalg.solve(np.diag(1/c)+gram, u)
        q = 2*(u@w)**2-4*v@w
        z = y.reshape(2, 2, 2)
        return np.stack((z[:, 1], (q-e)[:, None]*z[:, 0]), axis=1).ravel()

    sol = solve_ivp(rhs, [0, pi], np.tile(np.eye(2).ravel(), 2), method='DOP853',
                    rtol=2e-12, atol=1e-14, max_step=.01)
    assert sol.success
    paths = sol.y.reshape(2, 2, 2, -1)

    def shear(s):
        return np.array([[1., 0.], [s, 1.]])
    for i, k in enumerate(np.sqrt(e)):
        free = np.array([[0., 1/k], [-k, 0.]])
        observed = shear(level)@paths[i, :, :, -1]@shear(level)
        predicted = shear(target[2+i])@free@shear(-target[i])
        assert np.max(abs(observed-predicted)) < 1e-8
        angle = np.unwrap(np.arctan2(paths[i, 0, 1], paths[i, 1, 1]))
        assert int(angle[-1]//pi) == 2*i
    print('both endpoint corrections, joint rank and Dirichlet counts OK')


def obstruction():
    for t in [1., 10., 100., 1000.]:
        pair = np.array([[[1., s], [0., 1.]] for s in [-t, t]])
        assert np.all(pair[:, :, 0] == [1., 0.])
        angles = 2*pi+np.arctan2(pair[:, 0, 1], pair[:, 1, 1])
        gap = angles[1]-angles[0]
        assert pi-2/t < gap < pi
    print('shared horizontal jet and gaps approaching a half turn OK')


def main():
    cauchy()
    interpolate()
    endpoint()
    obstruction()
    print('ALL PASS')


if __name__ == '__main__':
    main()
