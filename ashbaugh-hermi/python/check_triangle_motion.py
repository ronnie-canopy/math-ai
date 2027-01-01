"""Independent floating point diagnostics for Lotfi Hermi. Requires NumPy.
Check the two-time density and the folded-loop comparisons in moving-domains.
"""
from math import pi

import numpy as np
from numpy.polynomial.legendre import leggauss


def triangle(D, s, n):
    # Integrate out the midpoint using the two killed kernels directly.
    x, w = leggauss(n)
    m = np.arange(1, 70)

    def density(r):
        a = (D-r)*(x+1)/2
        v = np.sin(np.outer(a, m)*pi/D)*np.sin(np.outer(a+r, m)*pi/D)
        g = (m*m-1)*pi**2/D**2
        return (D-r)*4/D**2 * (w@((v@np.exp(-s*g))*(v@np.exp(-(1-s)*g))))/sum(np.exp(-g))
    mass = D/2*sum(wi*density(D*(1+xi)/2) for xi, wi in zip(x, w))
    np.testing.assert_allclose(mass, 1, atol=1e-11, rtol=0)
    return np.array([density(r) for r in np.linspace(.02, .95, 40)])


def boundary(widths, c, n):
    """Two times the upper boundary density at every site of the free-end chain."""
    x, w = leggauss(n)
    x = np.r_[x, 1.]
    w = np.r_[w, 0.]
    pos = np.outer(widths, x)
    wt = np.outer(widths, w)
    kernels = np.exp(-c[:, None, None]*(pos[:-1, :, None]-pos[1:, None, :])**2)
    left = np.ones_like(pos)
    right = np.ones_like(pos)
    for i, k in enumerate(kernels):
        left[i+1] = (wt[i]*left[i])@k
    for i in reversed(range(len(kernels))):
        right[i] = kernels[i]@(wt[i+1]*right[i+1])
    return 2*left[:, -1]*right[:, -1]/(left*right*wt).sum(axis=1)


def moment(D, h, steps, n):
    # Original sampled loop, before folding. Use both signs of the field.
    x, w = leggauss(n)
    x *= D/2
    field = np.r_[0., h, 0., -h[::-1]]

    def trace(a):
        product = np.eye(n)
        for delta, force in zip(np.r_[steps, steps[::-1]], field):
            kernel = np.exp(-(x[:, None]-x[None, :])**2/(4*delta))
            product = product@((w*np.exp(a*force*x))[:, None]*kernel)
        return np.trace(product)
    return trace(1)/trace(0)


def run(n):
    rng = np.random.default_rng(47)
    for s in (.18, .25, .5, .77):
        ratio = triangle(1.65, s, n)/triangle(1., s, n)
        if np.min(np.diff(ratio)) <= 0:
            raise ArithmeticError('displacement ratio')
    out = []
    for _ in range(30):
        steps = rng.uniform(.075, .175, 4)
        steps *= .5/steps.sum()
        c = 1/(8*steps)
        w = rng.uniform(.4, 1.8, 5)
        base = boundary(w, c, n)
        if np.max(boundary(w+.2, c, n)-base) > 1e-11:
            raise ArithmeticError('common expansion')
        for j in range(len(w)):
            change = boundary(w+.2*np.eye(len(w))[j], c, n)-base
            if np.min(np.delete(change, j)) < -1e-11:
                raise ArithmeticError('mixed partial')
        h = rng.uniform(0, 2, len(steps)-1)
        values = [moment(D, h, steps, n) for D in (.4, 1., 2., 4.)]
        if np.min(np.diff(values)) <= 0:
            raise ArithmeticError('folded moment')
        out.append(values)
    return np.array(out)


if __name__ == '__main__':
    a, b = run(48), run(80)
    np.testing.assert_allclose(a, b, rtol=1e-10)
    print('4 displacement ratios, 30 chains, 30 loop profiles passed at both resolutions')
    print('Maximum absolute moment discrepancy', np.max(np.abs(a-b)))
