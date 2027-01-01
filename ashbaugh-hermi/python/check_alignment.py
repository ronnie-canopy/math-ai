"""Diagnostics for (A), (C) and a moving trap. These are not proofs."""
from math import exp, pi, sinh, tanh

import numpy as np
from scipy.integrate import quad
from scipy.linalg import eigvalsh

if not __debug__:
    raise SystemExit("Enable assertions")


def graph(w, x, rng):
    n = len(x)
    lap = np.diag(w.sum(axis=1))-w
    ax = np.linalg.inv(lap+np.diag(x))
    a = ax*np.sqrt(np.outer(x, x))
    theta = a.diagonal()
    v = np.diag(a-a@a)
    ell = np.sqrt(x/theta)
    q = (np.eye(n)-a)*np.sqrt(np.outer(theta, theta))
    gap = 1-eigvalsh(a)[-2]
    lam = eigvalsh(q, np.diag(v))[1]
    assert lam >= gap-1e-9
    b = rng.normal(size=(n, 3))
    y = b/ell[:, None]
    h = ax@(x[:, None]*y)
    network = np.sum(x[:, None]*(y-h)**2)+np.sum(h*(lap@h))
    np.testing.assert_allclose(network, np.sum(b*(q@b)), atol=2e-12)
    z = ((v*ell)@b)/(v@ell**2)
    assert network+1e-10 >= lam*np.sum(v[:, None]*(b-ell[:, None]*z)**2)

    # Joint law relative to a standard Gaussian with nontrivial mean and covariance.
    d = np.linalg.cholesky(a)
    c = d/np.sqrt(theta[:, None])
    mean = rng.normal(size=n)
    u = rng.normal(size=(n, n))
    cov = .4*np.eye(n)+u@u.T/n
    joint = cov-np.eye(n)
    local_var = np.diag(c@cov@c.T)
    local_slope = (local_var-1)/local_var
    # Each column corresponds to an independent normal, plus one constant column.
    root = np.linalg.cholesky(cov)
    U = np.column_stack((np.linalg.solve(cov, joint@root), mean))
    scores = np.column_stack((local_slope[:, None]*(c@root), c@mean))
    lhs = np.sum(U**2)-theta@np.sum(scores**2, axis=1)
    rhs = np.sum((U-c.T@(theta[:, None]*scores))**2)+np.sum(scores*(q@scores))
    np.testing.assert_allclose(lhs, rhs, atol=2e-12)
    # Check the weights in the iteration.
    ak = a.copy()
    total = 0.
    for _ in range(40):
        new = ak@ak
        total += np.trace(ak-new)
        ak = new
        if np.max(abs(ak-np.outer(np.sqrt(x), np.sqrt(x))/x.sum())) < 1e-9:
            break
    assert abs(total-(theta.sum()-1)) < 1e-7


def motion(u, j):
    beta = u/tanh(u)
    target = beta/4*(pi*j)**2/(u*u+(pi*j)**2)
    errors = []
    for n in (64, 128, 256):
        x = 4*sinh(u/n)**2
        count = n*tanh(u/n)/tanh(u)
        b = np.sin(2*pi*j*np.arange(n)/n)
        corr = np.cosh(u*(1-2*np.arange(n)/n))/np.cosh(u)
        var = b@np.fft.ifft(np.fft.fft(b)*np.fft.fft(corr)).real
        cost = .5*(count/n*(b@b)-(count/n)**2*var)
        mode = 4*np.sin(pi*j/n)**2
        np.testing.assert_allclose(cost, count/4*mode/(mode+x), atol=1e-12)
        errors.append(abs(cost-target))
    assert errors[-1] < .08*errors[0]


def dissipation(a, mass):
    # Mixture (1-mass) gamma + mass N(a,1), compared to gamma.
    # The squared distance stays bounded even for a very remote extra component.
    def integrals(s):
        shift = a*exp(-s)

        def term(y, fisher):
            g = exp(-y*y/2)/np.sqrt(2*pi)
            bump = mass*exp(-(y-shift)**2/2)/np.sqrt(2*pi)
            f = (1-mass)*g+bump
            if fisher:
                return .5*np.sqrt(f*g)*(shift*bump/f)**2
            return (np.sqrt(f)-np.sqrt(g))**2
        return [quad(term, -12, shift+12, args=(flag,), epsabs=1e-13)[0]
                for flag in (False, True)]
    s, step = .3, 1.e-5
    numerical = (integrals(s-step)[0]-integrals(s+step)[0])/(2*step)
    np.testing.assert_allclose(numerical, integrals(s)[1], atol=2e-9, rtol=1e-6)


if __name__ == '__main__':
    rng = np.random.default_rng(408)
    for n in (2, 3, 6, 12):
        for _ in range(30):
            w = np.triu(rng.random((n, n)), 1)
            graph(w+w.T, np.exp(rng.uniform(-3, 3, n)), rng)
    for u in (.2, 1, 3, 10, 30):
        for j in (1, 2, 5):
            motion(u, j)
    for a in (.4, 3, 8, 16):
        for mass in (.001, .1, .5):
            dissipation(a, mass)
    print('PASS 120 networks and Fisher identities, 15 moving modes and 12 mixture checks')
