"""Floating point exploration of the sharp shift in dimension d. Prepared for Lotfi Hermi.
  explore_dimensions.py d R    R: radius up to which the ball spectrum is used
Heat range as in notes/heat-range.md, high range with an optimised mixture of
balls, Gaussians and an atom as in notes/four-multiplier.md. Nothing is certified.
"""
import sys
from math import exp, lgamma, pi

import numpy as np
from scipy.optimize import linprog
from scipy.special import comb, gammaincc, gammaln, jv

d = int(sys.argv[1])
p = d/2


def om(n):
    return exp(n/2*np.log(pi)-lgamma(n/2+1))


def Pk(k):
    return (2*pi)**2*(k/om(d)**2)**(1/p)


# spectrum of the ball
R = float(sys.argv[2])
lam = []
mu = []
l = 0
while l+p-1 < R:
    nu = l+p-1
    x = np.arange(max(nu, .5), R, .5)
    v = jv(nu, x)
    i = np.where(v[1:]*v[:-1] < 0)[0]
    a, b, fa = x[i].copy(), x[i+1].copy(), v[i].copy()
    for _ in range(45):
        c = (a+b)/2
        fc = jv(nu, c)
        s = fc*fa > 0
        a = np.where(s, c, a)
        b = np.where(s, b, c)
    m = comb(l+d-1, d-1, exact=True)-(comb(l+d-3, d-1, exact=True) if l >= 2 else 0)
    lam += list(a*a)
    mu += [float(m)]*len(a)
    l += 1
lam = np.array(lam)
mu = np.array(mu)
lam1 = lam.min()
A = lam1-p/(p+1)*Pk(1)


def target(k):
    return p/(p+1)*Pk(k)+A


def Z(t):
    return mu@np.exp(-t*lam)+np.exp(-.9*t*R*R)*om(d)/(.4*pi*t)**p


def F(x):
    s = 1+2/p
    u = 2/p
    return np.exp(-x)-np.exp(-s*x)*(1+x*u+(x*u)**2/2)+u*u*np.exp(gammaln(p+3)-p*np.log(x)
                                                                 - (p+2)*np.log(s))*gammaincc(p+3, s*x)/2


xs = np.linspace(.5, 6, 111)


def heat(k):
    T = target(k)
    return max(1-Z(x/T)/(k*F(x)) for x in xs)


# high range: LP over mixtures
u = np.r_[np.linspace(1e-3, 8, 500), np.linspace(8, 60, 500), np.geomspace(60, 4000, 300)]
y = np.sqrt(u)/2
# g by the recurrence is awkward for odd d: use quadrature PV


def g(yy):
    e = (d-1)/2+2
    th = np.linspace(0, pi, 20001)[1:-1]
    v = np.cos(th)
    rho = np.sin(th)**(2*e+1)
    n = rho.sum()
    r0 = np.maximum(1-yy*yy, 0)**(e+.5) if yy < 1 else 0
    # subtract the singular part: PV int dtheta/(y-cos)=0 for |y|<1
    den = yy-v
    den = np.where(abs(den) < 1e-9, 1e-9, den)
    return ((rho-r0)/den).sum()/n/((d+4)*yy)


gg = np.array([g(v) for v in y])
rad = np.linspace(.3, 8, 40)
gau = np.geomspace(.02, 2, 24)


def balltr(z):
    return np.exp(lgamma(p+1)+p*np.log(2/z))*jv(p, z)


Phi = np.c_[np.array([balltr(r*np.sqrt(u)) for r in rad]).T, np.array([np.exp(-t*u) for t in gau]).T, np.ones(len(u))]
S = np.linspace(0, 2, 2001)
cum = np.r_[0, np.cumsum((lambda f: (f[1:]+f[:-1])/2)((1-S*S/4)**((d-1)/2)))*(S[1])]*om(d-1)/om(d)


def loss(s):
    return np.interp(s, S, cum)


tt = np.linspace(0, 1, 2001)[1:]
tw = d*tt**(d-1)
tw /= tw.sum()
gr = np.linspace(0, 12, 2001)[1:]
gw = np.exp((d-1)*np.log(gr)-gr**2/2)
gw /= gw.sum()


def high(k):
    P = Pk(k)
    best = -9e9
    for q in (.3, .45, .6, .75, .9):
        z = P+q*np.sqrt(P)*1.0
        L = np.r_[[tw@loss(r*tt/np.sqrt(z)) for r in rad], [gw@loss(np.sqrt(2*t/z)*gr) for t in gau], 0]
        o = linprog(1-L, A_ub=-Phi, b_ub=-gg-1e-6, bounds=(0, None), method='highs')
        val = z-z*(z/P)**p/(p+1)*o.fun-p/(p+1)*P-A
        best = max(best, val)
    return best


def edge(f, lo, hi, sign):  # f>0 on one side
    while hi/lo > 1.002:
        m = (lo*hi)**.5
        if (f(m) > 0) == sign:
            lo = m
        else:
            hi = m
    return lo


kh = edge(heat, 3*d+10, 1e14, True)
ku = edge(high, 3, 1e14, False)
two = 2**(1/p)


def ks(k):
    return lam1*(1+(k-1)*two)/k >= target(k)      # Faber-Krahn and Krahn-Szego


small = [k for k in range(2, 4*d+20) if k < kh and not ks(k) and heat(k) <= 0]
kk = np.unique(np.geomspace(4*d, kh/1.01, 60).astype(int))
gaps = [int(k) for k in kk if heat(k) <= 0]
print('d=%d A=%.4f heat to %.4g, multiplier from %.4g, ratio %.3f, small k left: %s%s'
      % (d, A, kh, ku, ku/kh, small, ', sampled gaps %s' % gaps if gaps else ''), flush=True)
