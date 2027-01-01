"""Floating point exploration for notes/seven-shift.md. Prepared for Lotfi Hermi.
Joined from working scripts. Usage: explore_seven.py d   (d = 6 or 7, k = 4)"""
import sys
from math import comb, exp, lgamma, log, pi, sqrt

import numpy as np
from scipy.optimize import linprog
from scipy.special import betainc, gammaincc, gammaln, jv


def om(n):
    return exp(n/2*log(pi)-lgamma(n/2+1))


def spec(d, R=45):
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


xs = np.linspace(1.5, 8, 131)


def F(x, p):
    s = 1+2/p
    u = 2/p
    return np.exp(-x)-np.exp(-s*x)*(1+x*u+(x*u)**2/2)+u*u*np.exp(gammaln(p+3)-p*np.log(x)
                                                                 - (p+2)*np.log(s))*gammaincc(p+3, s*x)/2


def Kv(x, p):
    s = 1+2/p
    return np.exp(gammaln(p+3)-p*np.log(x)-(p+2)*np.log(s))*gammaincc(p+3, s*x)/2-x*x/2*np.exp(-s*x)


T = np.linspace(-1, 1, 161)


def caps(q, c, al=1., n=1500):
    """L and kappa(t) for g=(s-c)_+^al on S^(q-1)"""
    t0 = np.arccos(c)
    th = (np.arange(n)+.5)*t0/n
    s = np.cos(th)
    w = np.sin(th)**(q-2)
    g = (s-c)**al
    dg = al*(s-c)**(al-1)
    G = (g*g*w).sum()
    L = ((1-s*s)*dg*dg*w).sum()/G/(q-1)
    k = []
    for t in T:
        if t > 1-1e-9:
            k.append(1.)
            continue
        if t < -1+1e-9:
            k.append(0. if c >= 0 else np.nan)
            continue
        st = sqrt(1-t*t)
        z = np.clip((c-s*t)/(np.sin(th)*st), -1, 1)
        nn = (q-2)/2
        tail = np.where(z >= 0, .5*betainc(nn, .5, 1-z*z), 1-.5*betainc(nn, .5, 1-z*z)) if q > 2 else None
        k.append((g*g*w*tail).sum()/G)
    return L, np.array(k)


def beta(q, kap, b):
    # min a+c2/q+|b1| b, a+b1 t+c2 t^2>=kap
    o = linprog([1, 1/q, b, b], A_ub=-np.c_[np.ones(len(T)), T**2, T, -T], b_ub=-kap,
                bounds=[(None, None), (None, None), (0, None), (0, None)], method='highs')
    return o.fun, o.x


def state(d, k):
    p = d/2
    lam, mu = spec(d)
    lB = lam.min()
    P1 = (2*pi)**2/om(d)**(2/p)
    M = lB+p/(p+1)*P1*(k**(1/p)-1)
    Z = np.array([mu@np.exp(-x/M*lam) for x in xs])
    base = k*F(xs, p)-Z

    def ex(r):
        return (base+np.exp(-r*xs)+(k-1)*np.exp(-(k-r)/(k-1)*xs)-k*np.exp(-xs)+Kv(xs, p)*(1-r)**2*k/(k-1)).max()
    lo = lB/M
    hi = 1.
    if ex(lo) > 0:
        for _ in range(40):
            m = (lo+hi)/2
            if ex(m) > 0:
                lo = m
            else:
                hi = m
    f = lB/M
    ks = 2**(1/p)*f
    return p, f, ks, lo, min(1, k-(k-1)*ks)


import numpy as np
from scipy.special import eval_legendre

# q=3. g=(s-c)_+^al ; even part of kappa_c, and odd part through multipliers
x, w = np.polynomial.legendre.leggauss(4000)
ls = np.arange(1, 120, 2)
Pl = np.array([eval_legendre(l, x) for l in ls])


def leg(f):
    return np.array([(f*P*w).sum() for P in Pl])  # int_-1^1 f P_l


hem = np.array([(eval_legendre(l-1, 0)-eval_legendre(l+1, 0))/(2*l+1) for l in ls])  # int_0^1 P_l


def capcoef(c):
    return np.array([(eval_legendre(l-1, c)-eval_legendre(l+1, c))/(2*l+1) for l in ls])


def data(c, al=1.):
    L, kap = caps(3, c, al, n=3000)
    ev = (kap+kap[::-1])/2
    beta0 = linprog([1, 1/3], A_ub=-np.c_[np.ones(len(T)), T**2], b_ub=-ev, bounds=[(None, None)]*2, method='highs')
    g2 = np.where(x > c, np.maximum(x-c, 0)**(2*al), 0)
    D = (g2*w).sum()/2
    F = leg(g2)/D   # coefficient: m_e = int g2(e.w)/D dmu ; odd function in e
    r = capcoef(c)/hem
    # ||odd part||^2: sum (2l+1)/4 * F_l^2 * r^2 * |mu_l|^2 , mu_l<=1 ; l=1 term * |centroid|^2
    terms = (2*ls+1)/4*F**2*r**2
    return L, beta0.fun, terms, beta0.x


S = np.linspace(-1, 1, 401)


def Dmax(b):
    o = linprog(-3*S*abs(S), A_eq=[np.ones(401), S**2], b_eq=[1, 1/3], A_ub=[S, -S], b_ub=[b, b], method='highs')
    return -o.fun


bs = np.linspace(0, .5774, 60)
DM = np.array([Dmax(b) for b in bs])


def Es(b2, dm):
    """bound of E sigma^2 phi(Delta)/W^2"""
    if dm >= 1-1e-6:
        return 1e9
    r2 = 9*(.0125+.1875*b2)
    u = np.linspace(1e-3, dm, 400)
    ph = (1+u)/(1-u)
    best = 2/15*(1+dm)/(1-dm)
    for al in np.geomspace(1.02, 40, 40):
        be = max(((ph-al)/u**2).max(), 0)
        best = min(best, al*2/15+be*r2/4)
    return best


if __name__ == '__main__':
    d = int(sys.argv[1]) if len(sys.argv) > 1 else 7
    p, f, ks, rho, up = state(d, 4)
    cs = [(c, 1.) for c in np.arange(.2, .5, .04)]
    DD = {k: data(*k) for k in cs}
    print('d=%d f=%.5f KS=%.5f y_1 in [%.5f, %.5f]' % (d, f, ks, rho, up))
    for y1 in (rho, (rho+up)/2):
        W = 4-y1-3*ks
        y = (4-y1)/3
        for eta in (0, 1e-3, 3e-3, 6e-3, .01, .015, .02, .03, .04):
            b2 = min(1/3, eta/(3*(ks-y1)))
            dm = np.interp(sqrt(b2), bs, DM)
            fac = 1/sqrt(5)+sqrt(Es(b2, dm))
            A = (-9,)
            for k in cs:
                L, b0, tm, _ = DD[k]
                gg = (f/(y1+eta+L*(y-y1-eta)))**p-b0-sqrt(tm[1:].sum()+tm[0]*b2)*p*W*fac/(2*ks)
                if gg > A[0]:
                    A = (gg, k[0])
            print('y1 %.4f eta %.4f  gap %.4f at c=%.2f' % (y1, eta, *A), flush=True)
