"""Separate floating point tests of notes/six-shift.md. Prepared for Lotfi Hermi · Claude.
No code shared with check_six_shift.py."""
from math import acos, exp, lgamma, log, pi, sqrt

import numpy as np
from scipy.integrate import quad
from scipy.special import jv

rng = np.random.default_rng(7)
d, p, s0 = 6, 3, 5/3


def om(n):
    return exp(n/2*log(pi)-lgamma(n/2+1))


lam, mu = [], []
for l in range(106):
    x = np.arange(l+2, 106, .4)
    v = jv(l+2, x)
    i = np.where(v[1:]*v[:-1] < 0)[0]
    a, b, sg = x[i], x[i+1], np.sign(v[i])
    for _ in range(48):
        c = (a+b)/2
        t = jv(l+2, c)*sg > 0
        a, b = np.where(t, c, a), np.where(t, b, c)
    # dimension of harmonic polynomials in six variables, by counting monomials

    def N(n):
        return 0 if n < 0 else round(exp(lgamma(n+6)-lgamma(n+1)-lgamma(6)))
    lam.append(a*a)
    mu.append(np.full(len(a), float(N(l)-N(l-2))))
lam, mu = np.concatenate(lam), np.concatenate(mu)
o = np.argsort(lam)
lam, mu = lam[o], mu[o]
lB, P1 = lam[0], (2*pi)**2/om(6)**(2/3)


def tar(k):
    return lB+.75*P1*(k**(1/3)-1)


def Z(t):
    return mu@np.exp(-t*lam)+exp(-.9*t*106**2)*om(6)/(.4*pi*t)**3


def heat_side(x, y):
    """Lower bound of the trace from the list y with mean 1, straight from the Riesz means."""
    y = np.asarray(y, float)

    def f(v):
        return x**3/2*exp(-x*v)*(np.maximum(v-y, 0)**2).sum()
    Qs = (np.maximum(s0-y, 0)**2).sum()
    pts = [v for v in sorted(set(y)) if 0 < v < s0]
    return quad(f, 0, s0, points=pts, limit=200)[0]+quad(lambda v: x**3/2*exp(-x*v)*Qs*(v/s0)**(p+2), s0, s0+60/x,
                                                         limit=200)[0]


# 1. the window for k = 4
M = tar(4)
r = .899
g = heat_side(5.92, [r]+[(4-r)/3]*3)-Z(5.92/M)
scan = [q for q in np.linspace(.85, .95, 101) if heat_side(5.92, [q]+[(4-q)/3]*3) > Z(5.92/M)]
print("k=4: heat margin at .899 %.2e, heat excludes y_1 <= %.3f; Krahn-Szego: y_2 >= %.5f, y_1 <= %.5f, lB/M = %.5f"
      % (g, max(scan), 2**(1/3)*lB/M, 4-3*2**(1/3)*lB/M, lB/M))
assert g > 0 and 2**(1/3)*lB/M > 1.0322 and lB/M > .81925

# 2. random directions: four mode cap, and the pointwise inequality on the quarter disk
e = rng.standard_normal((4_000_000, 4))
e /= np.linalg.norm(e, axis=1)[:, None]
G = (np.maximum(e[:, 0]-.6, 0)*(e[:, 0]+.4))**2


def kap(q):
    return (G*(e[:, 0]*cos_(q)+e[:, 1]*np.sin(q) > .6)).mean()/G.mean()


cos_ = np.cos
sl = min(.016+1.154*np.cos(q)**2-kap(q) for q in np.linspace(0, pi, 37))
L4 = ((1-e[:, 0]**2)*np.where(e[:, 0] > .6, 2*e[:, 0]-.2, 0)**2).mean()/G.mean()/3
R4 = (3.50036-.81925*.3045**(-1/3))/2.50036
print("cap slack %.4f, L %.4f, R_4 < %.5f, overlap > %.5f" % (sl, L4, R4, sqrt((1.0322-R4)/(1.0322-.899))))
X, Y = np.meshgrid(np.linspace(0, 2, 1501), np.linspace(0, 2, 1501))
ok = X*X+Y*Y <= 4
m0 = (X*Y-.44*Y*Y+1.78*(X-1.13)**2)[ok].min()
print("quarter disk inequality: least %.5f; mass bound %.5f > %.5f" % (m0, .44-1.78*(1+1.13**2-2.26*.946),
                                                                       2*sqrt(.009)))
assert sl > -1e-3 and m0 > 0

# 3. strip and variance on S^2 by quadrature
c, q = .15, .18
D0 = (1-c)**3/6
C = 3*c/(1-c)**3
X0 = C*(1-c*c/3)**2*(acos(q)-q*sqrt(1-q*q))/(2*pi)
Y0 = C*c*c/q*(sqrt(1-q*q)-q*acos(q))/pi
ph = (np.arange(4000)+.5)/4000*2*pi
vv = (np.arange(200)+.5)/200*c


def J(t):
    z = sqrt(1-t*t)*np.sqrt(1-vv*vv)[:, None]*np.cos(ph)+(t*vv)[:, None]-c
    return (np.maximum(z, 0)**2).mean()*c*3/(1-c)**3


js = [J(t)-(X0*(1-t*t)-Y0*(1-t/2)**2) for t in np.linspace(-1, 1, 81)]
print("strip bound: least slack %.5f; strip at t=0: %.4f against %.4f" % (min(js), J(0), X0-Y0))
assert min(js) > 0
u = (np.arange(200000)+.5)/100000-1
F = (np.maximum(u-c, 0)**2-np.maximum(-u-c, 0)**2)/D0
assert abs((F*F).mean()-36/(5*(1-c))) < 1e-3 and abs((u*F).mean()-(3+c)/2) < 1e-4

# hemisphere estimate and variance bound on random discrete measures with second moment I/3


def frame(n):
    w = rng.standard_normal((n, 3))*rng.choice([1, 3], (n, 1))
    r2 = rng.random(n)
    for _ in range(400):                      # reach int omega omega^T = I/3
        w /= np.linalg.norm(w, axis=1)[:, None]
        S = (w*r2[:, None]).T@w/r2.sum()*3
        ev, U = np.linalg.eigh(S)
        w = w@(U/np.sqrt(ev))@U.T
    w /= np.linalg.norm(w, axis=1)[:, None]
    return w, r2/r2.sum()


E3 = rng.standard_normal((40000, 3))
E3 /= np.linalg.norm(E3, axis=1)[:, None]


def g2(z):
    return np.maximum(z-c, 0)**2/D0


worst = 9
for n in (3, 4, 5, 8, 20):
    for _ in range(6):
        w, ww = frame(n)
        z = E3@w.T
        me, mm = g2(z)@ww, g2(-z)@ww
        cen = np.linalg.norm(ww@w)
        a1 = 3*((3+c)/2)**2
        worst = min(worst, (36/(5*(1-c))-a1+a1*cen**2)/((me-mm)**2).mean())
print("variance bound: least ratio bound/true %.3f" % worst)
assert worst > .98

# 4. the final contradiction with a fine scan
W, B, rho, f, m = .0044, 1.0322, .899, .81925, .009
best = 9
for eta in np.linspace(0, .14, 2801):
    b = sqrt(eta/(3*(B-.904)))
    a1 = 3*((3+c)/2)**2
    V = 36/(5*(1-c))-a1+a1*b*b
    dl = 3*W*sqrt(V)/(4*B)*(1/sqrt(5)+sqrt(2/(15*m)))
    S = X0-Y0-Y0*b-(X0+Y0/4)/3
    L = (1+c/2)/(1-c)
    best = min(best, (f/(rho+eta+L*((4-rho)/3-rho-eta)))**3-(.5+dl-S))
print("k=4 contradiction: least gap %.5f" % best)
assert best > .004

# 5. all other k: heat for each k from 9 to 80000, and the start of the high range
least = (9, 0)
for lo, hi, x in ((9, 60, 4.8), (60, 500, 3), (500, 80000, 2)):
    one = heat_side(x, [1.])
    ks = np.arange(lo, hi+1) if hi < 1000 else np.unique(np.r_[np.arange(500, 1500), np.arange(1500, 80001, 25), 80000])
    for k in ks:
        least = min(least, (1-Z(x/tar(k))/(k*one), int(k)))
print("heat: least relative slack %.2e at k=%d" % least)
assert least[0] > 0
for k, x, rh in ((5, 5.56, .895), (6, 5.28, .89), (7, 5.08, .9), (8, 4.9, .92)):
    y = (k-rh)/(k-1)
    gap = heat_side(x, [rh]+[y]*(k-1))-Z(x/tar(k))
    n = 3_000_000
    e = rng.standard_normal((n, k))
    e /= np.linalg.norm(e, axis=1)[:, None]
    z = e[:, 0]
    G = (np.maximum(z-.58, 0)*(z+.1))**2
    L = ((1-z*z)*np.where(z > .58, 2*z-.48, 0)**2).mean()/G.mean()/(k-1)
    a, b = {5: (.011695, 1.133571), 6: (.007058, 1.100407), 7: (.004408, 1.077237), 8: (.00282, 1.060588)}[k]
    sl = min(a+b*np.cos(q)**2-(G*(z*np.cos(q)+e[:, 1]*np.sin(q) > .58)).mean()/G.mean() for q in np.linspace(0, pi, 25))
    fin = lB/tar(k)*(a+b/k)**(-1/3)-(rh+(1-rh)*L)
    print("k=%d: heat gap %.5f, cap slack %.4f, final gap %.4f" % (k, gap, sl, fin))
    assert gap > 0 and sl > -2e-3 and fin > 0
wt, h = .93, .7
c6 = 2*pi**3/2


def ov(t):
    return om(5)/om(6)*quad(lambda v: (1-v*v/4)**2.5, 0, min(t, 2))[0]


def excess(k):
    P = P1*k**(1/3)
    z = P+.8*sqrt(P)
    sd = sqrt(2*h/z)
    L = wt*quad(lambda t: c6*t**5*exp(-t*t/2)/(2*pi)**3*ov(sd*t), 0, 11)[0]
    return z-z*(z/P)**3/4*(1-L)-.75*P-lB+.75*P1


ex = [excess(k) for k in (80000, 160000, 8e5, 8e6, 8e8)]
print("high range excess:", np.round(ex, 3))
assert ex[0] > 0 and (np.diff(ex) > 0).all()
print("PASS")
