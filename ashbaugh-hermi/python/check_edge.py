"""Diagnostics for notes/edge-correction.md. The optimization uses the limiting
Airy profile, so this tests the gamma calculation and the scaling, not the
O(1/d) error for the actual ball trace. Requires SciPy and NumPy.
"""
from math import exp, log, log1p, pi, sqrt

import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq, minimize_scalar
from scipy.special import ai_zeros, ndtr

roots = -ai_zeros(200)[0]
H = 2*exp(-2)


def theta(x):
    return sqrt(8*pi*x)*exp(-x/6)*np.exp(-(2*x)**(1/3)*roots).sum()


xstar = brentq(lambda x: theta(x)-H, .8, 1., xtol=1e-15)
v = (2*xstar)**(1/3)*roots
B = xstar/6-.5 + np.average(v, weights=np.exp(-v))/3


def psi(p, a):
    w = 1-a/sqrt(p)
    # Stable Stirling form for the short integral prefactor.
    s = 1/(12*p)-1/(360*p**3)+1/(1260*p**5)
    short = exp(p*(log1p(-a/sqrt(p))+a/sqrt(p))-s)/sqrt(2*pi*p)
    short *= 1-exp(-2*w)*(1+2*w+2*w*w)
    A = 2*(1+1/p)*exp(-(p+1)*log1p(2/p))
    # Integrate the standardized density directly. This avoids loss of
    # precision in incomplete gamma routines at very large shapes.
    q = p+3

    def density(y):
        u = y/sqrt(q)
        return exp(q*(log1p(u)-u)-log1p(u)-1/(12*q)+1/(360*q**3))/sqrt(2*pi)
    tail = quad(density, -14, (-1-a*(p+2)/sqrt(p))/sqrt(q), epsabs=1e-16)[0]
    return short+A*(1-tail)


def trial(p):
    L = sqrt(log(p)-2*log(B*sqrt(2*pi)))
    mills = sqrt(p)*ndtr(-L)/B
    main = 1-(L+mills)/sqrt(p)
    corrected = main-(2/3)*log(p)/p
    G2 = exp(log(2*pi*p)/p+1/(6*p**2))

    def deficit(a):
        target = psi(p, a)
        x = brentq(lambda y: theta(y)-target, .6, 2.0, xtol=1e-15)
        return 1-(1-a/sqrt(p))*xstar/(G2*x)

    result = minimize_scalar(deficit, bounds=(L-.5, L+.5), method="bounded",
                             options={"xatol": 1e-8})
    assert result.success and abs(result.x-L) < .45
    opt = 1-result.fun
    print(f"{p:10}  {L:.6f}  {result.x:.6f}  {p*(opt-main)/log(p): .6f}  {p*(opt-corrected): .6f}")
    return p*(opt-corrected)


if __name__ == '__main__':
    print('X*, B', xstar, B)
    print('         p  L         a_opt     raw/log p  corrected (scaled by p)')
    for n in range(4, 10):
        error = trial(10**n)
        assert abs(error) < 5


def correction(beta):
    y = beta**(1/3)*roots
    r = beta/12-2*y/3
    return np.average(r*r-beta/6+2*y/9-r+3*beta/4-beta**2/80-.8*y*y,
                      weights=np.exp(-y))


def ball_test(d, beta, count):
    from ball import zeros
    from scipy.special import gammaln, logsumexp
    p = d/2
    center = sqrt(d**3/(2*beta))-p+1
    radius = 6*d/sqrt(beta)
    ell = np.arange(int(center-radius), int(center+radius)+1)
    lm = np.log(2*ell+d-2)+gammaln(ell+d-2)-gammaln(ell+1)-gammaln(d-1)
    b = beta/d**2
    levels = zeros(ell[:, None]+p-1, count)**2
    logT = logsumexp(lm[:, None]-b*levels)+p*log(4*b)+gammaln(p+1)
    return d*(exp(logT)/theta(beta/2)-1)


if __name__ == '__main__':
    beta = 2*xstar
    J = correction(beta)
    const = 1+1/B+2/3+(1-5*exp(-2))/H-log(2*pi)-2/3*log(B*sqrt(2*pi))-J/(2*B)
    print('predicted relative trace correction, threshold constant', J, const)
    for d in (240, 400, 800):
        result = ball_test(d, beta, 20)
        print('ball', d, result, flush=True)
        assert abs(result-J) < 1/d
