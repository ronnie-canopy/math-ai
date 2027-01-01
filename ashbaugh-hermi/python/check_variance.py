"""Independent diagnostics for (U), (V), the network identity and the many-root limit."""
from math import exp, log, sqrt

import numpy as np
from scipy.special import expit, logsumexp, roots_hermitenorm

if not __debug__:
    raise SystemExit("Enable assertions")


def duality(p, s, b):
    # Direct integration at one intermediate time. Inputs are deliberately asymmetric.
    q = 1/p
    r = 1+(p-1)*exp(2*s)
    eta, xi = 1-q, 1-1/r
    nodes, weights = roots_hermitenorm(140)
    w = weights/sqrt(2*np.pi)
    lw = np.log(w)
    y = exp(-s)*nodes[:, None]+sqrt(1-exp(-2*s))*nodes[None, :]

    def f(x):
        return 1+.45*np.sin(x)+.25*np.sin(2*x)

    def tilt(x, c):
        return x*c-c*c/2
    bi = b*exp(s)/(q*r)

    def logpt(values):
        return logsumexp(lw+values, axis=-1)
    np.testing.assert_allclose(logpt(q*tilt(y, bi)), tilt(nodes, b)/r, atol=1e-10)
    # A nested quadrature is unnecessary for the two overlap inequalities.
    v = logpt(q*np.log(f(y)))
    ln = logpt(v*r)/r
    assert ln <= 1e-11
    fs = r*(v-ln)
    g = tilt(nodes, b)
    h0 = 2-2*exp(logpt(.5*(np.log(f(nodes))+tilt(nodes, bi))))
    hs = 2-2*exp(logpt(.5*(fs+g)))
    assert h0 <= 2*(1-exp(ln))/min(q, eta)+8*hs+1e-10
    if p <= 2:
        mid = np.logaddexp(g, fs)-log(2)
        for u in (fs, g):
            d = (w*np.exp(u))@(u-mid)
            assert logpt(u*(1-xi)+xi*mid) >= -xi*d-1e-11
    else:
        np.testing.assert_allclose(logpt(xi*tilt(y, b)), eta*tilt(nodes, bi), atol=1e-10)


def network(n, rng):
    # A path has series resistance. Check equality and arbitrary shifts.
    conductance = rng.uniform(.4, 2., n-1)
    incidence = np.diff(np.eye(n), axis=0)
    lap = incidence.T@np.diag(conductance)@incidence
    roots = rng.uniform(.3, 2., n)
    r = rng.uniform(.1, 3.)
    resistance = np.sum(1/conductance)
    voltage = np.r_[0., np.cumsum(1/conductance)]/resistance
    precision = (lap+np.diag(roots))/(2*r)
    variances = np.diag(np.linalg.inv(precision))
    theta = variances*roots/(2*r)
    means = rng.normal(size=n)
    for i, m in enumerate((voltage, means)):
        gap = .5*(m@precision@m-theta@(m*m/variances))
        assert (m[0]-m[-1])**2 <= 4*r*resistance*gap+1e-10
        if i == 0:
            assert abs(4*r*resistance*gap-1) < 1e-10
    # Gaussian inputs with separate shifts and variances in standard coordinates.
    v = rng.uniform(.3, 2., n)
    target = .5*((np.diag(lap)/roots)@(v-1-np.log(v)))
    target += .5*(means/np.sqrt(roots))@lap@(means/np.sqrt(roots))
    for h in (1e-3, 1e-5):
        a = np.linalg.inv(np.eye(n)+h*lap/np.sqrt(np.outer(roots, roots)))
        t = np.diag(a)
        u = np.sqrt(t)*means/v
        mat = np.linalg.inv(a)+np.diag(1/v-1)
        gap = .5*(t@(np.log(v)+means**2/v)+np.linalg.slogdet(a@mat)[1]
                  - u@np.linalg.solve(mat, u))
        assert abs(gap/h-target) < 100*h*(1+target)
    energies = np.linalg.eigvalsh(lap)

    def average(mu):
        return expit(r*(mu-energies)).sum()
    occupation = expit(r*(1-energies))
    slope = (average(1+1e-5)-average(1-1e-5))/2e-5
    assert abs(slope-r*occupation@(1-occupation)) < 1e-8


if __name__ == "__main__":
    for p in (1.001, 1.1, 1.5, 2., 2.1, 8., 60.):
        for s in (.02, .12, .3):
            for b in (-.8, 0., .5):
                duality(p, s, b)
    rng = np.random.default_rng(723)
    for n in (2, 3, 6, 12):
        for _ in range(25):
            network(n, rng)
    print("PASS 63 smoothing cases, 100 weighted paths, 200 many-root limits, 100 Fermi responses")
