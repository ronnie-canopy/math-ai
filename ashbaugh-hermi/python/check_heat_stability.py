"""Diagnostics for Gaussian loop stability in heat-trace-bound.tex. Not a proof."""
import math

import numpy as np
from scipy.special import logsumexp, roots_hermitenorm

if not __debug__:
    raise SystemExit("Enable assertions")


def params(u):
    beta = u/math.tanh(u)
    y = .5/(1+(u/math.pi)**2)
    a = y/beta
    q = (1-y)/(1-a)
    p = 1/q
    r = beta*p
    assert 0 < a < 1 and 1 < p < r
    assert math.isclose(r, 1+(p-1)/a, rel_tol=1e-12)
    return beta, y, a, q, p, r


def cycle(u, m):
    beta, y, a, q, p, r = params(u)
    v = np.arange(m)/m
    c = np.cosh(u*(1-2*v))/np.cosh(u)
    vals = np.fft.rfft(c).real
    bm = m*math.tanh(u/m)/math.tanh(u)
    assert math.isclose(vals[0], m/bm)
    gap = 1/(1+(math.sinh(u/m)/math.sin(math.pi/m))**2)
    assert abs(1-vals[1]/vals[0]-gap) < 1e-11
    a = gap/(2*bm)
    vals[0] -= m*a
    assert min(vals) > -1e-10
    assert max(vals) == vals[0]
    assert math.isclose(vals[0]/(1-a), m*(1-bm*a)/(bm*(1-a)))
    assert (1-bm*a)/(1-a) > 0


def width(u, variance):
    # f is the likelihood ratio of N(0,variance) to a standard Gaussian.
    # The oscillator frequency becomes u/sqrt(variance).
    beta, y, a, q, p, r = params(u)
    j = math.sinh(u)/math.sinh(u/math.sqrt(variance))*variance**(-beta/2)
    b = q*(1/variance-1)
    c = 1+b*(1-a)
    norm = variance**(-q/2)/math.sqrt(c)*(1+r*b*a/c)**(-.5/r)
    overlap = variance**(-q/2)/math.sqrt(1+b)
    assert overlap <= norm+1e-10 and norm <= 1+1e-10
    assert j <= norm**r+1e-10
    if variance == 1:
        assert abs(j-1)+abs(norm-1) < 1e-11
    else:
        assert j < 1


def overlap_transfer(p, s):
    # Direct Gaussian quadrature for a non-Gaussian input and several translations.
    z, w = roots_hermitenorm(96)
    w /= math.sqrt(2*math.pi)
    rho = math.exp(-s)
    r = 1+(p-1)/rho**2

    def h(x):
        return 1.1+.35*np.cos(2*x)+.25*np.sin(x)
    v = h(rho*z[:, None]+math.sqrt(1-rho**2)*z[None, :])@w
    for b in (-1., 0., .45, 1.):
        def tilt(c):
            return c*z-.5*c*c
        logw = np.log(w)
        lhs = logsumexp(logw+np.log(v)+(1-1/r)*tilt(b))
        rhs = logsumexp(logw+np.log(h(z))+(1-1/p)*tilt(b*rho*(1-1/r)/(1-1/p)))
        assert abs(lhs-rhs) < 2e-10


def graph(m, kind):
    i, j = np.triu_indices(m, 1)
    mask = {'path': j == i+1, 'star': i == 0, 'complete': j > i}[kind]
    w = np.zeros((m, m))
    w[i[mask], j[mask]] = (1+i[mask]+2*j[mask])/m
    w += w.T
    L = np.diag(w.sum(axis=1))-w
    x = np.linspace(.25, 2., m)
    lam = x/x.sum()
    inv = np.linalg.inv(L+np.diag(x))
    A = inv*np.sqrt(np.outer(x, x))
    theta = A.diagonal()
    y = .5*(1-np.linalg.eigvalsh(A)[-2])
    residual = np.linalg.eigvalsh(A-y*np.sqrt(np.outer(lam, lam)))
    assert residual[0] > 0 and abs(residual[-1]-(1-y)) < 1e-11
    # Units with 2r = 1
    sigma = np.sqrt(inv.diagonal())
    tau = y/x.sum()
    a = tau/sigma**2
    q = (1-y)/(1-a)
    R = theta/(q*lam)
    assert np.all((theta <= q+1e-12) & (q < 1))
    np.testing.assert_allclose(R, 1+(1/q-1)/a)
    np.testing.assert_allclose(sigma*np.sqrt(a)*(1-1/R)/(1-q), math.sqrt(tau)/y)
    # Compare the small-mass determinant with the pinned Laplacian.
    eps = 1e-6
    tree = np.linalg.det(L[1:, 1:])
    assert math.isclose(np.linalg.det(L+eps*np.diag(lam))/eps, tree, rel_tol=1e-5)


if __name__ == '__main__':
    for u in (.05, .3, 1, 3, 8, 30):
        for m in (3, 7, 64, 1024):
            cycle(u, m)
        for variance in (.125, .5, .94, 1., 1.06, 1.5, 8):
            width(u, variance)
    for p in (1.15, 1.5, 2, 4):
        for s in (.05, .2, .7):
            overlap_transfer(p, s)
    for m in (2, 3, 5, 11):
        for kind in ('path', 'star', 'complete'):
            graph(m, kind)
    print('PASS: 12 weighted graphs, 24 cycles, 42 Gaussian widths, 48 dual overlap tests')
