"""Floating point exploration for notes/higher-dimensions.md. Prepared for Lotfi Hermi.
Heat trace with dispersion, then cone averages, for the small k that are left."""
from math import exp, lgamma, log, pi

import numpy as np
from scipy.special import betainc, gammaincc, gammaln, jv


def om(n):
    return exp(n/2*log(pi)-lgamma(n/2+1))


def spec(d, R=45):
    from math import comb
    p = d/2
    L = []
    U = []
    for l in range(R):
        nu = l+p-1
        x = np.arange(max(nu, .4), R, .4)
        v = jv(nu, x)
        i = np.where(v[1:]*v[:-1] < 0)[0]
        a, b, s = x[i], x[i+1], np.sign(v[i])
        for _ in range(45):
            c = (a+b)/2
            t = jv(nu, c)*s > 0
            a, b = np.where(t, c, a), np.where(t, b, c)
        m = comb(l+d-1, d-1)-(comb(l+d-3, d-1) if l >= 2 else 0)
        L.append(a*a)
        U.append(np.full(len(a), float(m)))
    return np.concatenate(L), np.concatenate(U)


def F(x, p):
    s = 1+2/p
    u = 2/p
    return np.exp(-x)-np.exp(-s*x)*(1+x*u+(x*u)**2/2)+u*u*np.exp(gammaln(p+3)-p*np.log(x)
                                                                 - (p+2)*np.log(s))*gammaincc(p+3, s*x)/2


xs = np.linspace(1.5, 7, 56)


def cone(k):
    """best over s0,h of (L, beta) pairs"""
    out = []
    th = np.linspace(0, pi, 4001)
    w = np.sin(th)**(k-2)
    c = np.cos(th)
    for s0 in np.arange(.3, .85, .05):
        for h in (0, .2, .4, .8, 2):
            g = np.maximum(c-s0, 0)*(h+c)
            dg = np.where(c > s0, 2*c+h-s0, 0)
            G = (g*g*w).sum()
            Lam = ((1-c*c)*dg*dg*w).sum()/G
            q = []
            psi = np.linspace(0, pi/2, 31)
            I = np.where(c > s0)[0][1:]
            for a in psi:
                if a == 0:
                    q.append(1.)
                    continue
                t = np.clip((s0-c[I]*np.cos(a))/(np.sin(th[I])*np.sin(a)), -1, 1)
                # tail of first coordinate on S^(k-2)
                n = (k-2)/2
                tail = np.where(t >= 0, .5*betainc(n, .5, 1-t*t), 1-.5*betainc(n, .5, 1-t*t)) if k > 2 else 0
                q.append((g[I]**2*w[I]*tail).sum()/G)
            q = np.array(q)
            t2 = np.cos(psi)**2
            # minimise a+c/k over a,c>=0 with a+c t2>=q
            best = min((max((q-cc*t2).max(), 0)+cc/k) for cc in np.linspace(.9, 1.6, 71))
            out.append((Lam/(k-1), best, s0, h))
    return out


cones = {}
for d, ks in ((5, (4, 5)), (6, range(4, 9)), (7, range(4, 14)), (8, range(4, 22, 3))):
    p = d/2
    lam, mu = spec(d)
    lB = lam.min()
    P1 = (2*pi)**2/om(d)**(1/p*2)
    for k in ks:
        M = lB+p/(p+1)*P1*(k**(1/p)-1)
        Z = np.array([mu@np.exp(-x/M*lam) for x in xs])
        base = k*F(xs, p)-Z

        def ex(r):
            return (base+np.exp(-r*xs)+(k-1)*np.exp(-(k-r)/(k-1)*xs)-k*np.exp(-xs)).max()
        r = np.linspace(lB/M, 1, 400)
        ok = [v for v in r if ex(v) > 0]
        rho = max(ok) if ok else lB/M
        if k not in cones:
            cones[k] = cone(k)
        gap, L, b, s0, h = max((lB/M*b**(-1/p)-(rho+(1-rho)*max(L, 1)), L, b, s0, h) for L, b, s0, h in cones[k])
        print(d, k, 'lB/M %.3f' % (lB/M), 'KS second/M %.3f' % (2**(1/p)*lB/M), 'rho %.4f' % rho,
              'cone gap %.3f' % gap, 'L %.2f beta %.3f s0 %.2f h %.1f' % (L, b, s0, h), flush=True)
