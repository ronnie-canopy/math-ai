"""Diagnostics for the Hermite blocks, root-set entropy, and moving Gaussian trap."""
from itertools import combinations
from math import cosh, exp, log, pi, sinh, tanh

import numpy as np
from scipy.integrate import quad, solve_bvp, solve_ivp
from scipy.linalg import eigvalsh
from scipy.optimize import brentq

if not __debug__:
    raise SystemExit("Enable assertions")


def verified_factor(matrix):
    # Use explicit inner products. Check reconstruction on every mesh.
    a = np.zeros_like(matrix)
    for i in range(len(a)):
        for j in range(i+1):
            value = matrix[i, j]-np.dot(a[i, :j], a[j, :j])
            a[i, j] = np.sqrt(value) if i == j else value/a[j, j]
    np.testing.assert_allclose(np.einsum('ij,kj->ik', a, a), matrix, atol=1e-12, rtol=1e-12)
    return a


def gaussian_term(cov, diagonal, linear):
    # Factor the positive symmetric form after whitening the Gaussian.
    root = verified_factor(cov)
    mat = np.eye(len(cov))+np.einsum('ji,j,jk->ik', root, diagonal, root)
    factor = verified_factor(mat)
    u = np.einsum('ji,j->i', root, linear)
    z = np.zeros_like(u)
    for i in range(len(z)):
        z[i] = (u[i]-np.dot(factor[i, :i], z[:i]))/factor[i, i]
    np.testing.assert_allclose(np.einsum('ij,j->i', factor, z), u, atol=1e-12)
    return 2*np.log(factor.diagonal()).sum()-np.dot(z, z)


def finite(n, rng):
    # Enumerate root sets by multiplying the counts of eligible cuts in each gap.
    lap = 2*np.eye(n)-np.roll(np.eye(n), 1, axis=0)-np.roll(np.eye(n), -1, axis=0)
    x = np.exp(rng.uniform(-3, 3, n))
    p = np.exp(rng.uniform(-1, 1, n))
    b = rng.normal(size=n)
    sets, weights = [], []
    for k in range(1, n+1):
        for sites in combinations(range(n), k):
            gaps = np.diff([*sites, n+sites[0]])
            sets.append(np.isin(np.arange(n), sites))
            weights.append(gaps.prod()*x[list(sites)].prod())
    sets = np.array(sets, dtype=float)
    prob = np.array(weights)/sum(weights)
    other = prob*np.exp(sets@np.log(p))
    other /= other.sum()
    kl = prob@np.log(prob/other)
    M = lap/np.sqrt(np.outer(x, x))
    A = np.linalg.inv(M+np.eye(n))
    theta = A.diagonal()
    np.testing.assert_allclose(prob@sets, theta)
    cov = sets.T@(prob[:, None]*sets)-np.outer(theta, theta)
    np.testing.assert_allclose(cov, np.diag(theta)-A**2, atol=1e-12)
    v = cov.sum(axis=1)
    rho = A/np.sqrt(np.outer(theta, theta))
    for k in range(2, 9):
        block = np.diag(theta)-np.outer(theta, theta)*rho**k
        smallest = eigvalsh(block, np.diag(v))[0]
        assert smallest >= 1-1e-10
        if k == 2:
            assert abs(smallest-1) < 1e-10
    # Gaussian integration directly in standardized coordinates.
    shift = theta*p*b
    loss2 = gaussian_term(rho, theta*(p-1), shift)+theta@(p*b*b-np.log(p))
    w = np.sqrt(theta)*b
    h = np.linalg.solve(M+np.diag(p), p*w)
    np.testing.assert_allclose(loss2, kl+h@M@h+p@((w-h)**2), atol=1e-11)


def moving(u):
    # Compare an ODE and a forced periodic boundary-value problem to the cycle.
    def p(s):
        return np.exp(.7*np.sin(2*pi*s)+.25*np.cos(4*pi*s))

    def b(s):
        return .3+np.cos(2*pi*s)+.7*np.sin(6*pi*s)
    beta = u/tanh(u)

    def ode(s, y):
        return (2*u*np.array([[0., 1.], [p(s), 0.]])@y.reshape(2, 2)).ravel()
    flow = solve_ivp(ode, (0, 1), np.eye(2).ravel(), rtol=2e-12, atol=1e-13)
    assert flow.success
    Z = (flow.y[0, -1]+flow.y[3, -1]-2)/(2*(cosh(2*u)-1))
    # The projective slope is periodic on the positive eigenvector.
    matrix = flow.y[:, -1].reshape(2, 2)
    growth = np.arccosh(np.trace(matrix)/2)
    initial = 2*u*(exp(growth)-matrix[0, 0])/matrix[0, 1]

    def riccati(s, y):
        z = y[0]
        w = 2*u*np.sqrt(p(s))
        return [w*w-z*z, z, w, .5*(z-w)**2/z, w*w, (z-growth)**2]
    ric = solve_ivp(riccati, (0., 1.), [initial, 0, 0, 0, 0, 0], rtol=1e-11, atol=1e-13)
    assert ric.success
    end, avg, low, gap, upper, variance = ric.y[:, -1]
    np.testing.assert_allclose([end, avg, low+gap, upper-variance],
                               [initial, growth, growth, growth**2], rtol=2e-9)
    mesh = np.linspace(0, 1, 161)

    def forced(s, y):
        return np.vstack((y[1], 4*u*u*p(s)*(y[0]-b(s))))
    path = solve_bvp(forced, lambda left, right: left-right, mesh, np.zeros((2, len(mesh))),
                     tol=1e-8, max_nodes=20000)
    assert path.success

    def cost(s):
        h, velocity = path.sol(s)
        return p(s)*(h-b(s))**2+velocity**2/(4*u*u)-log(p(s))
    exact = log(Z)+beta*quad(cost, 0, 1, epsabs=1e-10)[0]
    errors = []
    for m in (32, 64, 128, 256):
        s = np.arange(m)/m
        row = np.cosh(u*(1-2*s))/cosh(u)
        C = row[(np.arange(m)[:, None]-np.arange(m)) % m]
        theta = tanh(u/m)/tanh(u)
        sampled = (gaussian_term(C, theta*(p(s)-1), theta*p(s)*b(s))
                   + theta*sum(p(s)*b(s)**2-np.log(p(s))))
        errors.append(float(abs(sampled-exact)))
    print('u', u, 'twice the loss', exact, 'errors', errors)
    assert errors[-1] < .025*errors[0] and errors[-1] < .002


def cumulants(u):
    # Second and third derivatives of log Z under uniform tilting.
    def v(r):
        return .5*(r/tanh(r)-(r/sinh(r))**2)
    third = (v(u*exp(.0005))-v(u*exp(-.0005)))/.002
    assert third > 0

    def ratio(t):
        loss = log(sinh(u*exp(t/2))/sinh(u))-t*u/tanh(u)/2
        return loss/(2-2/cosh(t/2)**.5)
    t = .002
    assert ratio(-t) < 2*v(u) < ratio(t)
    np.testing.assert_allclose((ratio(t)-ratio(-t))/(2*t), 2*third/3, rtol=2e-4)


if __name__ == '__main__':
    rng = np.random.default_rng(749)
    for n in range(3, 9):
        for _ in range(10):
            finite(n, rng)
    for u in (.4, 1., 3., 6.):
        moving(u)
        cumulants(u)
    root = brentq(lambda u: .5*(1-2*u/sinh(2*u))-pi*pi/(pi*pi+u*u), pi, 4.)
    print('PASS 60 weighted cycles, 420 Hermite blocks, 16 moving cycles, 4 skewness tests')
    print('Crossover', root)
