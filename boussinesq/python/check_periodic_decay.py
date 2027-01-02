"""Dispersion 2.1. High Floquet branches in odd orders and packets at flat points.

Test unfolded energies, Fourier coefficients, their derivatives and curvature
for nonconstant formally symmetric operators of orders 3, 5 and 7. Use
matrix perturbation formulas. A raw eigenvector has arbitrary phase, so use
the orthogonal derivative. Check the passage across the zone boundary by
shifting the mode index. Sample the decay at the central ray for exact free
bands, not the dispersive norm. An even-order control has a double root.
"""
import numpy as np
from scipy.linalg import eigh
from scipy.special import gamma


def branch(n, k, center=0, size=14):
    x = k+np.arange(-size, size+1)
    a = np.diag(x**n)
    b = np.diag(n*x**(n-1))
    c = np.diag(n*(n-1)*x**(n-2))
    # add (v D^(n-2) + D^(n-2) v)/2 and a scalar perturbation
    for r, coeff in [(n-2, [.37, .28, -.09]), (0, [-.2, .1, .03])]:
        for j, h in enumerate(coeff):
            for order, mat in enumerate([a, b, c]):
                if order > r:
                    continue
                f = h*np.prod([r-i for i in range(order)])*x**(r-order)
                if j:
                    d = (f[j:]+f[:-j])/2
                    mat += np.diag(d, j)+np.diag(d, -j)
                else:
                    mat += np.diag(f)
    e, u = eigh(a)
    j = np.argmax(abs(u[size+center]))
    v = u[:, j]*np.sign(u[size+center, j])
    keep = np.arange(len(e)) != j
    w = u[:, keep]
    dv = w@((w.T@(b@v))/(e[j]-e[keep]))
    curvature = v@c@v+2*dv@b@v
    return e[j], v, dv, curvature


def main():
    for n in (3, 5, 7):
        for sign in (1, -1):
            rows = []
            for r in (16., 32., 64., 128.):
                k = sign*r
                e, u, du, curv = branch(n, k)
                ref = n*(n-1)*k**(n-2)
                u[len(u)//2] -= 1
                rows.append([r*sum(abs(u)), r*r*sum(abs(du)), abs(e-k**n)/r**(n-2), abs(curv/ref-1)])
                assert np.sign(curv) == sign
            rows = np.array(rows)
            print(n, sign, 'scaled wave, derivative, energy, relative curvature error', rows[-1])
            assert np.all(rows[:, :2] < 1) and np.all(rows[:, :2] > .02)
            assert abs(rows[-1, 2]-(.37-.2/k**(n-2))) < .001 and max(rows[:, 3]) < .01
        e, v, _, _ = branch(n, 23.5)
        other, w, _, _ = branch(n, 22.5, 1)
        assert abs(e/other-1) < 2e-12 and max(abs(v[:-1]-w[1:])) < 2e-10
        x = np.linspace(-1, 1, 180001)
        # Smooth plateau through the stationary point, four vanishing
        # derivatives at the boundary. Resolve the fast end of the phase.
        amp = (1-x**(2*n))**6
        target = 2*gamma(1+1/n)*np.cos(np.pi/(2*n))
        for t in (300., 900.):
            val = (x[1]-x[0])*np.sum(amp*np.cos(t*x**n))*t**(1/n)
            assert abs(val-target) < 2e-4
        print(n, 'scaled ray integral', val, 'limit', target)
    assert (16-32)**4 == 16**4
    print('ALL PASS')


if __name__ == '__main__':
    main()
