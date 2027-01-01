"""Paper VI. Test the norm of the averaged remainder before taking norms in time.

Use an exact two-level cancellation and finite Dirichlet boxes for random
Jacobi data and a variable potential on a grid, with the discrete H1 metric.
Both outside blocks must be retained. The finite tests cannot show divergence
or the category conclusion.
"""
import numpy as np
import sympy as sp
from numpy.linalg import eigh, norm


def box(line):
    rng = np.random.default_rng(335)
    n = 13
    step = 0.5 if line else 1.0
    x = step*np.arange(n)
    grad = np.diff(np.eye(n), axis=0)/step
    lap = grad.T@grad
    lap[0, 0] += step**-2
    lap[-1, -1] += step**-2
    hop = np.diag(rng.uniform(0.6, 1.4, n-1), 1)
    v = rng.uniform(-1, 1, n)
    h = (lap if line else hop+hop.T)+np.diag(v)
    e, u = eigh(h)
    inside = np.arange(4, 8)
    outside = np.delete(np.arange(n), inside)
    z = u.T@(x[:, None]*u)
    c = z[np.ix_(outside, inside)]
    diff = e[:, None]-e[inside]
    gap = np.min(np.abs(diff[outside]))
    center = (e[inside[0]]+e[inside[-1]])/2
    # Centered Sylvester solution, including opposite signs of the outer spectrum.
    d = c/diff[outside]
    assert norm(d, 2) <= norm(c, 2)/gap+1e-12
    assert norm((e[outside]-center)[:, None]*d-d*(e[inside]-center)-c) < 1e-12
    metric = np.eye(n)+(lap if line else 0)
    gram = u[:, inside].T@metric@u[:, inside]
    weights, basis = eigh(gram)
    inv = (basis/np.sqrt(weights))@basis.T
    bound = np.sqrt(1+max(abs(v))+e[inside[-1]]) if line else 1
    assert np.sqrt(max(weights)) <= bound+1e-12
    nodes, weights = np.polynomial.legendre.leggauss(64)
    worst = 0
    for start, length in [(-13, 6/gap), (0, 9/gap), (27, 12/gap)]:
        exact = (np.exp(1j*(start+length/2)*diff)*np.sinc(length*diff/(2*np.pi))-1)*z[:, inside]
        # Quadrature in the original basis, subdividing long oscillatory windows.
        avg = np.zeros_like(exact)
        pieces = int(np.ceil(length*np.max(abs(diff))/30))
        for j in range(pieces):
            for node, weight in zip(nodes, weights, strict=True):
                t = start+length*(j+(node+1)/2)/pieces
                evolution = (u*np.exp(-1j*t*e))@u.T
                moved = evolution.conj().T@(x[:, None]*evolution)-np.diag(x)
                avg += weight*(u.T@moved@u[:, inside])/(2*pieces)
        worst = max(worst, norm(avg-exact, 2))
        assert norm(avg@inv, 2)*bound >= (1-2/(length*gap))*norm(c, 2)-1e-11
        assert norm(avg[outside]+c, 2) <= 2*norm(c, 2)/(length*gap)+1e-11
    assert worst < 1e-11
    print("grid" if line else "Jacobi", "max quadrature error", worst)


def main():
    t = sp.Symbol("t", real=True)
    assert sp.integrate(sp.exp(sp.I*t)-1, (t, 0, 2*sp.pi)) == -2*sp.pi
    box(False)
    box(True)
    print("ALL PASS")


if __name__ == "__main__":
    main()
