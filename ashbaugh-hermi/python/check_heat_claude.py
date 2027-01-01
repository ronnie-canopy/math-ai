"""Separate check of dimension monotonicity H_d(t) < H_{d+1}(t) for the unit ball (notes/claude-heat-review.md).
Prepared for Lotfi Hermi · Claude. Floating point, not a certificate.
H_d(t) = Gamma(1+d/2) (48t/d^2)^(d/2) Tr exp(-12 t L_d/d^2). Zeros of J_nu by a sign grid and Brent's method;
eigenvalues above X are dropped. The dominant orders sit near nu = d^1.5/(2 sqrt(6t)) (angular multiplicity),
so X = 2.3 of that at t = 1, plus 20; main() repeats the first dimension with X enlarged by 30% as a cutoff test.
Usage: check_heat_claude.py DMIN DMAX"""
import sys
from math import log

import numpy as np
from scipy.optimize import brentq
from scipy.special import gammaln, jv


def spectrum(d, X):
    out = []                                   # (log multiplicity, eigenvalue)
    l = 0
    while True:
        nu = l + d/2 - 1
        if nu > X:
            break
        if d == 1:
            lm = 0.0                           # interval (-1,1): even and odd sectors, nu = -1/2, 1/2
        else:                                  # dim of harmonics of degree l in R^d
            lm = log(2*l + d - 2) + gammaln(l + d - 2) - gammaln(l + 1) - gammaln(d - 1) if l or d > 2 else 0.0
            if d == 2 and l > 0:
                lm = log(2)
        x = np.arange(max(nu, 1e-9) + 1e-9, X, 0.04)
        y = jv(nu, x)
        for i in np.nonzero(y[:-1]*y[1:] < 0)[0]:
            z = brentq(lambda s: jv(nu, s), x[i], x[i+1], xtol=1e-14)
            out.append((lm, z*z))
        if d == 1 and l == 1:
            break
        l += 1
    return np.array(out)


def logH(d, spec, t):
    lm, lam = spec[:, 0], spec[:, 1]
    e = lm - 12*t*lam/d**2
    m = e.max()
    return gammaln(1 + d/2) + d/2*np.log(48*t/d**2) + m + np.log(np.exp(e - m).sum())


def J(x):
    u = 1.0
    for _ in range(60):
        u -= (u*np.tanh(u) - 6*x)/(np.tanh(u) + u/np.cosh(u)**2)
    return u/np.tanh(u) - 1 + 0.5*np.log(u/np.tanh(u)/np.cosh(u)**2)


if __name__ == '__main__':
    lo, hi = (int(a) for a in sys.argv[1:3]) if len(sys.argv) > 2 else (13, 40)
    worst = 9
    S = {}
    for d in range(lo, hi + 2):
        S[d] = spectrum(d, 2.3*d**1.5/(2*np.sqrt(6)) + 20)
    big = spectrum(lo, 1.3*(2.3*lo**1.5/(2*np.sqrt(6)) + 20))
    err = abs(logH(lo, big, 1.0) - logH(lo, S[lo], 1.0))
    print('cutoff test at d=%d, t=1: change %.1e' % (lo, err))
    assert err < 1e-9
    for d in range(lo, hi + 1):
        ts = np.geomspace(1, max(1.01, (d + 1)/3), 40)
        g = np.array([logH(d + 1, S[d + 1], t) - logH(d, S[d], t) for t in ts])
        worst = min(worst, (g/(4*ts/(d*(d + 1)))).min())
        if d % 9 == 4 or d == hi:
            i = len(ts)//2
            print('d=%d min gap/(4t/d^2) %.3f   at t=%.2f gap %.3e, J(t/d) %.3e'
                  % (d, (g/(4*ts/(d*(d+1)))).min(), ts[i], g[i], J(ts[i]/d)), flush=True)
    print('smallest log gap over 4t/(d(d+1)):', round(worst, 3))
    assert worst > 0
    print('PASS')
