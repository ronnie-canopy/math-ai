"""Floating-point scan for notes/shifted-polya.md. Smallest (lam_k - P_k)/lam_1 over spherical shells and k >= 2,
compared with 1 - 1/W_d."""
from math import comb, gamma, pi

import numpy as np
from scipy.optimize import brentq
from scipy.special import jv, yv


def mult(l, d):
    return comb(l+d-1, d-1)-(comb(l+d-3, d-1) if l >= 2 else 0)


def first(nu):
    x = np.linspace(max(nu, .1), nu+12, 3000)
    f = jv(nu, x)
    i = np.where(f[:-1]*f[1:] < 0)[0][0]
    return brentq(lambda t: jv(nu, t), x[i], x[i+1])


def spec(d, e, K):
    out = []
    for l in range(60):
        nu = l+d/2-1

        def f(k):
            return jv(nu, k)*yv(nu, k*e)-jv(nu, k*e)*yv(nu, k)
        x = np.linspace(max(nu, 1.)*.999, K, 900) if nu < K else []
        if len(x) == 0:
            break
        v = f(x)
        for i in np.where(v[:-1]*v[1:] < 0)[0]:
            out += [brentq(f, x[i], x[i+1])**2]*mult(l, d)
    return np.array(sorted(out))


for d in range(2, 8):
    j = first(d/2-1)
    W = j*j/(4*gamma(1+d/2)**(4/d))
    c = 1-1/W
    best = (9,)
    for e in np.concatenate([[.001, .003, .01, .02, .03], np.arange(.04, .6, .01)]):
        s = spec(d, e, 14+d)
        V = pi**(d/2)/gamma(1+d/2)*(1-e**d)
        k = np.arange(1, len(s)+1)
        P = 4*pi*(gamma(1+d/2)*k/V)**(2/d)
        g = (s-P)/s[0]
        g = g[1:]
        i = g.argmin()
        if e == .001:
            ball = (g[i], i+2)
        best = min(best, (g[i], i+2, round(float(e), 3)))
    print("d", d, "needed %.5f" % c, "tiny hole %.5f at k=%d" % ball, "shell min %.5f at k=%d inner %.3f" % best,
          "FAILS" if best[0] < c else "ok", flush=True)
