"""Two-site OU pair diagnostic. Floating quadrature, not a certificate."""
from itertools import product

import numpy as np
from numpy.polynomial.hermite_e import hermegauss


def audit(n):
    z, w = hermegauss(n)
    w /= np.sqrt(2*np.pi)
    ratios = []
    for x, y, edge in product([1., 4.], [1., 2.], [.05, 1., 20.]):
        X = np.diag([x, y])
        A = np.sqrt(X) @ np.linalg.inv(X+edge*np.array([[1, -1], [-1, 1]])) @ np.sqrt(X)
        t = A.diagonal()
        v = (A-A@A).diagonal()
        rho = A[0, 1]/np.sqrt(t.prod())
        second = rho*z[:, None]+np.sqrt(1-rho*rho)*z[None, :]
        for a, b in product([-.45, .1, .4], repeat=2):
            def density(u, amp, k):
                return (1+amp*np.cos(k*u))/(1+amp*np.exp(-k*k/2))
            f, g = density(z, a, 1), density(z, b, 2)
            Z = w @ (f[:, None]**t[0]*density(second, b, 2)**t[1]) @ w

            def H(h, k):
                return w @ (np.sqrt(h)-np.sqrt(k))**2
            B = 2*(v[0]*H(f, 1)+v[1]*H(g, 1))+A[0, 1]**2*H(f, g)
            p = np.abs([a, b])
            ratio = np.prod(((1+p)/(1-p))**t)
            assert 0 < Z < 1 and 0 <= B <= (ratio+2)*(-np.log(Z))
            ratios.append(B/((ratio+2)*(-np.log(Z))))
    return np.array(ratios)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    r = audit(160)
    print(len(r), 'cases, maximum ratio', max(r), 'mesh difference', max(abs(r-audit(120))))
