"""Spectral diagnostics for Lotfi Hermi. No interval certification.

Period one, piecewise constant q=b''/2 with mean zero. There is a unique
periodic H² profile up to additive constants. Symmetric matrix exponentials
on each piece avoid discretizing time. Differentiate in log length.
"""
from math import pi

import numpy as np
from scipy.linalg import eigh


def matrices(n):
    j = np.arange(1, n+1, dtype=float)
    i, k = j[:, None], j[None, :]
    x = np.zeros((n, n))
    odd = (i+k) % 2 == 1
    x[odd] = -8*(i*k)[odd]/(pi**2*((i*i-k*k)[odd])**2)
    return pi**2*(j*j-1), x


def factor(h, dh):
    # Divided differences of exp, including its diagonal limit.
    w, v = eigh(h)
    gap = abs(w[:, None]-w[None, :])
    mult = np.divide(-np.expm1(-gap), gap, out=np.ones_like(gap), where=gap != 0)
    mult *= np.exp(np.maximum(w[:, None], w[None, :]))
    return (v*np.exp(w))@v.T, v@(mult*(v.T@dh@v))@v.T


def saving(data, D, a, q):
    gamma, x = data
    if sum(q) != 0:
        raise ValueError('The acceleration must have mean zero')
    h = np.diag(gamma/D**2)
    m, dm = np.eye(len(x)), np.zeros_like(x)
    for r in q:
        force = a*r*D*x
        p, dp = factor((force-h)/len(q), (force+2*h)/len(q))
        m, dm = m@p, dm@p + m@dp
    z = np.exp(-gamma/D**2)
    value = np.log(np.trace(m)/sum(z))
    slope = np.trace(dm)/np.trace(m) - 2*np.dot(gamma/D**2, z)/sum(z)
    return value, slope


def check():
    p = (15-pi**2)/(48*pi**4)
    data = [matrices(n) for n in (36, 72)]
    gamma, x = data[-1]
    np.testing.assert_allclose(np.sum(x[0, 1:]**2/gamma[1:]), p, rtol=1e-10)
    count = 0
    ratios = []
    for q in ((1, -1), (2, -1, -1), (1, 0, -1, 0)):
        for a in (.25, 1., 3.):
            for D in (.08, .2, .8, 1.5, 3., 5., 8.):
                slopes = [saving(pair, D, a, q)[1] for pair in data]
                if min(slopes) <= 0:
                    raise ArithmeticError((q, a, D, slopes))
                np.testing.assert_allclose(*slopes, rtol=.002)
                if D == .08:
                    ratios.append(slopes[-1]/(4*a*a*D**4*p*np.mean(np.square(q))))
                if D == 1.5:
                    h = 1e-4
                    values = [saving(data[-1], D*np.exp(s*h), a, q)[0] for s in (-1, 1)]
                    np.testing.assert_allclose((values[1]-values[0])/(2*h), slopes[-1], rtol=1e-5)
                count += 1
    print(count, 'positive saving derivatives at both cutoffs')
    print('Narrow derivative / predicted leading term', min(ratios), max(ratios))


if __name__ == '__main__':
    check()
