"""Velocity note, Theorem 9.8. Test the obstruction to an inverse-time rate.

Exact free and period-two checks, the sharp lattice variance constant,
then compressed position and the spectral-cut argument in a random box.
For rational almost Mathieu samples compare Bloch projection derivatives
against the divided current, and the time integral against direct quadrature.
The momentum gauge must distribute the twist over all bonds: physical
position includes the site inside the cell. The time limit is taken at a
fixed partition before refinement. These tests do not establish a Cantor
limit or the Baire category assertion.
"""

import numpy as np
import sympy as sp
from numpy.linalg import eigh, norm


def exact():
    k, h = sp.symbols("k h", real=True, positive=True)
    # Free momentum representation: J and A are scalar, no off-block part.
    assert sp.diff(2*sp.cos(k), k) == -2*sp.sin(k)
    # Alternating +/-h, hopping one. The norm squared of A between bands
    # divided by the squared gap is h^2 sin(k)^2 / E^4.
    j = sp.Matrix([[h, 2*sp.cos(k)], [2*sp.cos(k), -h]])
    a = j.diff(k)
    e = sp.sqrt(h*h+4*sp.cos(k)**2)
    p = (sp.eye(2)+j/e)/2
    c = (sp.eye(2)-p)*a*p/(2*e)
    assert sp.simplify((c.T*c).trace()-h*h*sp.sin(k)**2/e**4) == 0
    assert sp.simplify((c.T*c).trace().subs(k, sp.pi/2)) == h**-2
    # Uniform probability on consecutive sites attains the variance bound.
    n, r = sp.symbols("n r", integer=True, positive=True)
    assert sp.simplify(sp.summation((r-(n+1)/2)**2, (r, 1, n))/n-(n*n-1)/12) == 0
    print("free, two-band and lattice constant exact")


def variance_bound(alpha):
    return (alpha**-2-1)/12


def box():
    rng = np.random.default_rng(9432)
    size = 31
    hopping = rng.uniform(0.65, 1.35, size-1)
    b = rng.uniform(-0.6, 0.6, size)
    j = np.diag(b)+np.diag(hopping, 1)+np.diag(hopping, -1)
    x = np.diag(np.arange(size))
    e, u = eigh(j)
    eye = np.eye(size)
    t = 7.1
    evolution = (u*np.exp(-1j*t*e)) @ u.T
    z = evolution.conj().T @ x @ evolution-x
    current = 1j*(j@x-x@j)
    assert norm(j@z-z@j+1j*(evolution.conj().T@current@evolution-current), 2) < 2e-12
    groups = np.array_split(np.arange(size), 7)
    gap = min(e[g[0]]-e[g[0]-1] for g in groups[1:])
    length = 8/gap
    diff = e[:, None]-e[None, :]
    xhat = u.T@x@u
    for indices in groups:
        v = u[:, indices]
        p = v@v.T
        c = (eye-p)@x@p
        alpha = np.diag(p).max()
        centers, vectors = eigh(v.T@x@v)
        states = v@vectors
        var = np.sum(abs(x@states-states*centers)**2, axis=0)
        assert var.min()+1e-11 >= variance_bound(alpha)
        assert var.max() <= norm(c, 2)**2+1e-11
        assert norm((eye-p)@z@p - (evolution.conj().T@c@evolution-c), 2) < 1e-11
        others = np.setdiff1d(np.arange(size), indices)
        sub = np.ix_(others, indices)
        for s in (-5.1*length, 0., 1.9*length):
            mean = np.exp(1j*(s+length/2)*diff)*np.sinc(length*diff/(2*np.pi))
            avg = mean*xhat
            assert norm(avg[sub], 2) <= 2*np.sqrt(2)*norm(c, 2)/(length*gap)+1e-11
            assert norm(avg[sub]) <= 2*norm(c)/(length*gap)+1e-11
            assert norm((avg-xhat)[sub], 2) >= (
                (1-2*np.sqrt(2)/(length*gap))*np.sqrt(variance_bound(alpha))-1e-11
            )
            # Sum the squared action on all inputs in the chosen block.
            action = 2*(1-mean.real)*abs(xhat)**2
            assert action[:, indices].sum() >= (
                (1-2/(length*gap))*variance_bound(alpha)*len(indices)-1e-10
            )

    # Two separated initial sites recover the neighbouring one on a
    # spectral window missing the zeros of the transfer coefficient.
    unit0, unit1 = eye[:, 0], eye[:, 1]
    start, end = 4, 10
    d = end-start
    prev, this = (0., 1.), (1., 0.)  # coefficients of delta_{start+1}, delta_start
    poly = np.polynomial.Polynomial
    for i in range(1, d):
        factor = poly([-b[start+i], 1.])
        nxt = tuple((factor*this[l]-hopping[start+i-1]*prev[l])/hopping[start+i] for l in (0, 1))
        prev, this = this, nxt
    p, q = this
    chosen = np.flatnonzero(abs(p(e)) > 0.4)
    assert 0 < len(chosen) < size

    def spectral(values):
        return (u[:, chosen]*values)@u[:, chosen].T

    recovered = spectral(1/p(e[chosen]))@np.roll(unit0, end)
    recovered -= spectral(q(e[chosen])/p(e[chosen]))@np.roll(unit0, start)
    assert norm(recovered-spectral(1)@np.roll(unit1, start)) < 1e-12
    print("random box: 7 cuts and localized recurrence passed")


def fibres(q, p, theta, lam=0.83):
    forward = np.roll(np.eye(q), 1, axis=1)*np.exp(1j*theta/q)
    potential = 2*lam*np.cos(2*np.pi*(np.arange(q)*p/q+0.137))
    j = forward + forward.conj().T + np.diag(potential)
    return *eigh(j), 1j*(forward-forward.conj().T)


def bands(p, q, nodes):
    weights = np.zeros((q, q))
    spread = np.zeros(q)
    maxima = np.zeros(q)
    worst = 0.
    gap = np.inf
    upper = np.full(q, -np.inf)
    lower = np.full(q, np.inf)
    for idx in range(nodes):
        theta = 2*np.pi*idx/nodes
        e, u, a = fibres(q, p, theta)
        gap = min(gap, np.diff(e).min())
        upper = np.maximum(upper, e)
        lower = np.minimum(lower, e)
        weights += abs(u)**2/nodes
        diff = e[:, None]-e[None, :]
        ag = u.conj().T@a@u
        off = ag-np.diag(ag.diagonal())
        divided = off/(diff+np.eye(q))
        squares = np.sum(abs(divided)**2, axis=0)
        spread += 2*squares/nodes
        maxima = np.maximum(maxima, squares)
        if idx in (nodes//7, nodes//3):
            # Derivative in physical momentum k=theta/q.
            step = 1e-6
            up = fibres(q, p, theta+q*step)[1]
            um = fibres(q, p, theta-q*step)[1]
            for k in range(q):
                dp = (np.outer(up[:, k], up[:, k].conj())-np.outer(um[:, k], um[:, k].conj()))/(2*step)
                worst = max(worst, abs(norm(dp, 2)**2-squares[k])/(1+squares[k]))
            # Average of the residual with inputs restricted to half the bands.
            time = 6.7
            groups = slice(0, q//2)
            predicted = 2*abs(divided)**2*(1-np.sinc(diff*time/np.pi))
            times, w = np.polynomial.legendre.leggauss(60)
            result = 0.
            for s, weight in zip((times+1)*time/2, w/2, strict=True):
                z = off*np.expm1(1j*s*diff)/(1j*(diff+np.eye(q)))
                result += weight*norm(z[:, groups])**2
            assert abs(result-predicted[:, groups].sum()) < 2e-11
    assert gap > 1e-6 and min(lower[1:]-upper[:-1]) > 1e-6
    assert worst < 3e-6
    alpha = weights.max(axis=0)
    assert np.all(spread >= variance_bound(alpha)-1e-8)
    assert np.all(maxima >= variance_bound(alpha)-1e-8)
    print(f"period {q}, nodes {nodes}: min gap {gap:.4g}, derivative error {worst:.3g}, "
          f"mean spread {spread.mean():.7g}, lower {variance_bound(alpha).mean():.7g}")
    return spread


def main():
    exact()
    box()
    for p, q in ((2, 5), (5, 8), (8, 13)):
        first = bands(p, q, 512)
        second = bands(p, q, 1024)
        assert np.max(abs(first-second)/(1+second)) < 0.001
    print("ALL PASS")


if __name__ == "__main__":
    main()
