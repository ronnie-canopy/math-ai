"""End-to-end diagnostic for notes/edge-correction.md.

Combines the ball trace at finite d with the exact gamma side, optimizes over
time, and compares the threshold with the expansion through order 1/p.
Floating point, with truncated Bessel sums. This is not a certificate.
Usage: python python/check_threshold.py [dimensions]
"""
import sys
from math import e, exp, log, log1p, pi, sqrt

import numpy as np
from ball import zeros
from scipy.optimize import brentq, minimize_scalar
from scipy.special import ai_zeros, gammaincc, gammaln, logsumexp, ndtr

airy = -ai_zeros(200)[0]
H = 2*exp(-2)


def theta(x):
    return sqrt(8*pi*x)*exp(-x/6)*np.exp(-(2*x)**(1/3)*airy).sum()


X = brentq(lambda x: theta(x)-H, .8, 1, xtol=1e-15)
beta0 = 2*X
y = beta0**(1/3)*airy
r = beta0/12-2*y/3
weights = np.exp(-y)
B = X/6-.5+np.average(y, weights=weights)/3
J = np.average(r*r-beta0/6+2*y/9-r+.75*beta0-beta0**2/80-.8*y*y, weights=weights)
K = (1+1/B+2/3+(1-5*exp(-2))/H-log(2*pi)-2/3*log(B*sqrt(2*pi))-J/(2*B))


def threshold(d):
    """Return C_test/C*, the optimizing a and L."""
    p = d/2
    low = max(0, int(sqrt(d**3/6)-p-5*d))
    high = int(sqrt(d**3/3.2)-p+1+6*d/sqrt(1.6))
    ell = np.arange(low, high+1)
    mult = np.log(2*ell+d-2)+gammaln(ell+d-2)-gammaln(ell+1)-gammaln(d-1)
    squares = zeros(ell[:, None]+p-1, 16)**2

    def log_trace(beta):
        return (logsumexp(mult[:, None]-beta/d**2*squares)
                + p*log(4*beta/d**2)+gammaln(p+1))

    grid = np.linspace(1.6, 3.2, 25)
    fit = np.polynomial.Chebyshev.fit(grid, [log_trace(v) for v in grid], 12)
    G2 = (e/p*exp(gammaln(1+p)/p))**2

    def psi(w):
        A = 2*(1+1/p)*exp(-(p+1)*log1p(2/p))
        head = exp(p*log(w*p)-w*p-gammaln(p+1))
        return (1-exp(-2*w)*(1+2*w+2*w*w))*head+A*gammaincc(p+3, (p+2)*w)

    def passing(a):
        w = 1-a/sqrt(p)
        beta = brentq(lambda v: fit(v)-log(psi(w)), 1.6, 3.2, xtol=1e-14)
        return w*beta0/(beta*G2)

    best = minimize_scalar(lambda a: -passing(a), bounds=(.9, 4.5),
                           method='bounded', options={'xatol': 1e-7})
    return -best.fun, best.x, sqrt(log(p)-2*log(B*sqrt(2*pi)))


if __name__ == '__main__':
    print('   d  C_test    expansion  p*(residual/C*)  a_opt  L')
    for d in [int(v) for v in sys.argv[1:]] or [100, 200, 400, 1600]:
        p = d/2
        value, a, L = threshold(d)
        mills = ndtr(-L)*sqrt(p)/B
        predicted = 1-(L+mills)/sqrt(p)-2*log(p)/(3*p)+K/p
        residual = p*(value-predicted)
        print(f'{d:5} {value*e*e/(4*X):.6f}  {predicted*e*e/(4*X):.6f}'
              f'  {residual: .4f}  {a:.3f}  {L:.3f}', flush=True)
        if not abs(residual) < 1:
            raise SystemExit('residual larger than expected')
    print('PASS')
