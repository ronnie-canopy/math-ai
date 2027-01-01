"""Diagnostics for Lotfi Hermi on simultaneous changes of width and amplitude.

At each point set a=lambda/D^3. Differentiate the width there at fixed a.
The transfer product for piecewise constant acceleration uses exact time steps
in a finite sine basis. There is no certified spatial truncation error.
"""
from math import exp

import numpy as np
from check_finite_motion import matrices
from scipy.linalg import eigh


def scaled(data, width, lam, profile, log_ratio=0.):
    """Return L, its log-length derivative and their limiting values at z=1."""
    gamma, position = data
    z = exp(log_ratio)
    h = np.diag(gamma)/z**2
    dt = 1/(len(profile)*width**2)
    product = np.eye(len(gamma))
    dot_product = np.zeros_like(product)
    top = top_dot = 0.
    for q in profile:
        v = lam*z*q*position
        levels, modes = eigh(v-h)
        top += levels[-1]/len(profile)
        perturb = modes.T@(v+2*h)@modes
        top_dot += perturb[-1, -1]/len(profile)
        # Remove the largest eigenvalue before exponentiation. The derivative
        # below is that of the ORIGINAL exponential divided by the same scale.
        w = (levels-levels[-1])*dt
        gap = np.abs(w[:, None]-w[None, :])
        divided = np.divide(-np.expm1(-gap), gap, out=np.ones_like(gap), where=gap != 0)
        divided *= np.exp(np.maximum(w[:, None], w[None, :]))
        block = (modes*np.exp(w))@modes.T
        dot_block = modes@(divided*perturb*dt)@modes.T
        product, dot_product = product@block, dot_product@block + product@dot_block
    static = np.exp(-gamma/(z*width)**2)
    tr = np.trace(product)
    if tr <= 0:
        raise ArithmeticError('Check the spatial cutoff')
    value = top + width**2*np.log(tr/static.sum())
    slope = width**2*np.trace(dot_product)/tr - 2*(static@gamma)/(z*z*static.sum())
    return np.array([value, slope, top, top_dot])


def check():
    data = [matrices(n) for n in (48, 80)]
    ratios = []
    err = []
    for q in ((1, -1), (2, -1, -1), (1, 0, -1, 0)):
        for lam in (.01, .1, 1., 10., 100., 300.):
            for D in (.02, .1, .4, 1.):
                first, second = [scaled(pair, D, lam, q) for pair in data]
                if np.any(first <= 0) or np.any(second <= 0):
                    raise ArithmeticError((D, lam, q, first, second))
                err.append(np.max(abs(first/second-1)))
                if D == .02:
                    ratios.append(second[1]/second[3])
                if D == .4:
                    h = 1e-4
                    lo, hi = [scaled(data[-1], D, lam, q, s*h)[0] for s in (-1, 1)]
                    np.testing.assert_allclose((hi-lo)/(2*h), second[1], rtol=2e-4)
    print(len(err), 'positive scaled derivatives at both cutoffs')
    print('Largest relative cutoff difference', max(err))
    print('Slope relative to limiting slope at width .02', min(ratios), max(ratios))
    np.testing.assert_allclose(ratios, 1, rtol=.005)
    if max(err) > .001:
        raise ArithmeticError('Check cutoff convergence')


if __name__ == '__main__':
    check()
