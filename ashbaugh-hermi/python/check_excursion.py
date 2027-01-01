"""Compare truncated ball traces with the two Airy approximations of Section 6.

This is a diagnostic without certified tails. Run beside ball.py with SciPy.
"""
import numpy as np
from ball import zeros
from scipy.optimize import brentq
from scipy.special import ai_zeros, gammaln, logsumexp


def direct(d, tau, width, modes):
    kappa = np.pi*np.e
    r2 = np.exp(2*gammaln(1+d/2)/d)/np.pi
    y = tau/d
    u = brentq(lambda w: w*np.tanh(w)-y, 0, 5, xtol=1e-15)
    log_h = u/np.tanh(u)/2-np.log(2*np.sinh(u))
    center = round(d/np.expm1(2*u))
    radius = int(width*np.sqrt(d/(4*y)))
    ell = np.arange(max(0, center-radius), center+radius+1)
    logm = np.log(2*ell+d-2)+gammaln(ell+d-2)-gammaln(ell+1)-gammaln(d-1)
    b = y/(kappa*r2)
    roots = zeros(ell[:, None]+d/2-1, modes)
    actual = logsumexp(logm[:, None]-b*roots**2)
    airy = ai_zeros(100)[0]
    target = d*log_h+.5*np.log(8*np.pi*tau)+logsumexp(airy*(2*tau)**(1/3))
    saddle = u/b
    refined = (np.log(2*np.sinh(2*u))-d*np.log(2*np.sinh(u))+u*saddle
               - .5*np.log(2)+logsumexp(airy*b*(2*saddle**2)**(2/3)))
    return np.array([actual-target, actual-refined])


if __name__ == '__main__':
    x = (30*2**(1/3)*-ai_zeros(1)[0][0])**.6
    for d in (100, 400, 1600):
        for tau in (2, d**.6, x*d**.6):
            first = direct(d, tau, 9, 12)
            second = direct(d, tau, 12, 18)
            print(d, round(tau, 4), second, abs(first-second).max(), flush=True)
            assert abs(first-second).max() < 1e-6
    print('ALL PASS')
