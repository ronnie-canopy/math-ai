"""Exploration for notes/claude-planar-review.md: the cap of planar-gap.md combined with the boundary loss.
Floating point. The disc is ASSUMED to be the worst domain for the combined weight. This is not proved,
so nothing here is a certificate."""
from concurrent.futures import ProcessPoolExecutor
from math import exp, pi, sqrt

import numpy as np
from scipy.special import jn_zeros, jv

Hs = (.4, .5)
A = jn_zeros(0, 1)[0]**2-2
E = np.concatenate([np.repeat(jn_zeros(l, 40)**2, 1 if l == 0 else 2) for l in range(80)])
E = E[E < 6400]


def panels(e, n):
    x, w = np.polynomial.legendre.leggauss(n)
    e = np.array(e)
    a, b = e[:-1, None], e[1:, None]
    return ((a+b)/2+(b-a)/2*x).ravel(), ((b-a)/2*w).ravel()


def setup(k, Z):
    M = 2*k+A
    R = sqrt(Z)
    r, wr = panels(np.linspace(0, R, 16), 6)
    q, wq = panels(np.concatenate([R+np.array([0, .02, .05, .1, .17, .25, .35, .5, .7, .95, 1.3, 1.8, 2.5, 3.5, 5,
                                               7])]), 6)
    th, wt = panels(np.concatenate([[0, .03, .08, .15, .25], np.linspace(.4, pi, 12)]), 10)
    Kp = np.sqrt(np.maximum(r[:, None, None]**2+q[None, :, None]**2-2*r[:, None, None]*q[None, :, None]*np.cos(th),
                            1e-14))*sqrt(M)
    dens = (jv(1, Kp)**2/Kp**2*wt).sum(-1)*2/pi*M     # d^2K J1^2/(pi K^2), d^2q=M rho drho dth
    return r, wr, q, wq, dens


def job(t):
    k, Z = t
    r, wr, q, wq, dens = setup(k, Z)
    s = r*r
    aa = Z-s
    bb = q*q-Z
    M = 2*k+A
    best = (-9,)
    T = np.linspace(0, 1, 26)
    th = T[:, None, None]
    g = (dens*q*wq*(th*aa[:, None]*bb/(th*aa[:, None]+bb+1e-300))).sum(-1)
    cs = np.concatenate([[0], np.geomspace(.003, 300, 200)])[:, None]
    for H in Hs:
        tots = {}
        for j in range(0, 241, 8):
            a = j/400
            b = sqrt(1-a)
            Ac = 1+2*b*cs+cs*cs
            F = Ac/(r+cs)**2
            qq = (1+cs/b)/Ac
            net = np.stack([g[i]+(1-u)*aa*(1-np.minimum(1, np.where((1-u)*aa*qq <= H, F, 9).min(0)))
                            for i, u in enumerate(T)])
            tots[j] = ((aa-net.max(0))*2*r*wr).sum(), T[net.argmax(0)[::15]].round(2).tolist()
        for x in (.72, .76, .80, .84, .88):
            av = np.exp(-E*x/M).sum()-k*(exp(-x)+exp(-3*x)*(3*x+4)/(9*x))
            K = exp(-3*x)*(1/(9*x)+1/3+x/2)

            def J(u):
                return exp(-x)*(exp(-x*u)-1+x*u)
            w = (9,)
            for j in tots:
                L = (1-j/400-.0025) if j < 240 else 0
                U = 1-j/400
                Zp = Z-(1-j/400)
                if K*L*L+J(-L) > av:
                    continue
                p = max(0, Z-1-M*tots[j][0]/(4*k))
                d0 = p/(H*(1-p/Zp))
                D = max(4*k*d0*d0, L*L+max(0, 2*k*d0-U)**2/(k-1))
                m = K*D+J(-L)+J(sqrt(max(D-L*L, 0)))-av
                if m < w[0]:
                    w = (round(m, 5), j, round(d0, 4), tots[j][1])
            if w[0] > best[0]:
                best = (w[0], w[1:], Z, H, x)
    return k, best


if __name__ == '__main__':
    ks = range(25, 33)
    ts = [(k, Z) for k in ks for Z in (2.15, 2.2)]
    with ProcessPoolExecutor(5) as ex:
        R = list(ex.map(job, ts))
    for k in ks:
        b = max((r for r in R if r[0] == k), key=lambda r: r[1][0])[1]
        print('k=%d worst margin %+.4f (Z=%.2f H=%.1f x=%.2f)' % (k, b[0], *b[2:]))
