"""Separate floating point tests of notes/four-multiplier.md and heat-range.md (d = 4).
Prepared for Lotfi Hermi · Claude. No code shared with Codex's checkers."""
from math import exp, pi, sqrt

import numpy as np
from scipy.integrate import quad
from scipy.special import gamma, gammaincc, jn_zeros, jv

j11 = jn_zeros(1, 1)[0]**2

# 1. the multiplier, straight from its definition as a two dimensional integral


def g_direct(y, n=1500):
    """(1/W) int over a>0 of a (if b>0) or a^2/(a-b); p = (v, r) with weight 4 pi r^2."""
    x, w = np.polynomial.legendre.leggauss(n)
    v, wv = x[:, None], w[:, None]
    m, wm = np.polynomial.legendre.leggauss(400)
    R = np.sqrt(1-v*v)
    tot = 0
    # split r at the sphere b = 0
    c2 = 1-(v+2*y)**2
    cut = np.sqrt(np.clip(c2, 0, None))
    cut = np.minimum(cut, R)
    for lo, hi in ((0*R, cut), (cut, R)):
        r = lo+(hi-lo)*(m+1)/2
        a, b = 1-v*v-r*r, c2-r*r
        val = np.where(b > 0, a, a*a/np.where(b > 0, 1, a-b))
        tot += (val*4*pi*r*r*wv*wm*(hi-lo)/2).sum()
    return tot/(pi**2/6)


def poly(u):
    return 1-u/2+u*u/10-u**3/140


for y in (.05, .3, .6, .9, .999):
    assert abs(g_direct(y)-poly(4*y*y)) < 2e-5, y
for y in (1.01, 1.3, 2, 5, 20):
    assert g_direct(y) <= 4/(7*4*y*y)*(1+1e-6), y
print("multiplier matches its definition")

# 2. the comparison (1) on a fine grid
w, h, c, r = 5/8, 17/50, 7/200, 23/8


def rhs(u):
    return w*8*jv(2, r*np.sqrt(u))/(r*r*u)+h*np.exp(-u/5)+c


u = np.linspace(1e-6, 4, 400001)
s1 = ((rhs(u)-poly(u))/u).min()
u = np.linspace(4, 4000, 4000001)
s2 = (u*rhs(u)-4/7).min()
print("least slack over u: %.5f, times u beyond 4: %.5f" % (s1, s2))
assert s1 > 0 and s2 > 0

# 3. L(z) against the ball, by Monte Carlo free quadrature of the displacement


def lossball(s):
    return 8/(3*pi)*quad(lambda v: max(1-v*v/4, 0)**1.5, 0, min(s, 2))[0]


def L_exact(z):
    A = quad(lambda t: 4*t**3*lossball(r*t/sqrt(z)), 0, 1)[0]
    sig = sqrt(2/(5*z))
    B = quad(lambda t: t**3/2*exp(-t*t/2)*lossball(sig*t), 0, 12)[0]
    return w*A+h*B


def L(z):
    return 8/(3*pi*np.sqrt(z))*(w*(.8*r-r**3/(14*z))+h*1.5*sqrt(pi/5)*(1-1/(4*z)))


for z in (100, 306.5, 2000):
    assert 0 < L_exact(z)-L(z) < 1e-3, (z, L_exact(z), L(z))
print("L(306.5) = %.6f, exact overlap %.6f" % (L(306.5), L_exact(306.5)))

# 4. high range at each index


def high(k):
    P = 8*sqrt(k)
    z = np.linspace(P, P+2*sqrt(P), 4001)
    return (z-z**3/(3*P*P)*(1-L(z))-2*P/3).max()


A4 = j11-16/3
ks = [k for k in range(500, 4000) if high(k) > A4]
assert ks == list(range(ks[0], 4000)) and ks[0] <= 1360
b = 23/(2*sqrt(295))


def f(P):
    return (lambda z: z-z**3/(3*P*P)*(1-L(z))-2*P/3)(P+b*np.sqrt(P))


Ps = np.linspace(295, 5000, 50000)
assert (np.diff(f(Ps)) > 0).all() and f(295.) > A4
print("high range starts at k = %d; at P=295 the margin is %.4f" % (ks[0], f(295.)-A4))

# 5. heat range, every index, own root list and a scan in x
lam, mult = [], []
for l in range(0, 110):
    z = jn_zeros(l+1, 40)
    z = z[z < 110]
    lam += list(z**2)
    mult += [(l+1)**2]*len(z)
lam, mult = np.array(lam), np.array(mult, float)


def F(x):
    p, s, uu = 2, 2, 1
    return exp(-x)-exp(-s*x)*(1+x*uu+(x*uu)**2/2)+uu*uu*gamma(p+3)*gammaincc(p+3, s*x)/(2*x**p*s**(p+2))


def Z(t):
    return mult@np.exp(-t*lam)


least = {}
for k in range(5, 1362):
    T = 16/3*(sqrt(k)-1)+j11
    least[k] = max((k*F(x)-Z(x/T))/(k*F(x)) for x in ((2.4, 2.7, 3., 3.3) if k <= 30 else (1.405, 2.)))
kk = min(least, key=least.get)
assert least[kk] > 0
print("heat range 5..1361: least relative slack %.2e at k=%d; at 1361: %.2e" % (least[kk], kk, least[1361]))
for k in (1362, 1370, 1400):
    T = 16/3*(sqrt(k)-1)+j11
    print("  beyond:", k, "%.1e" % max((k*F(x)-Z(x/T))/(k*F(x)) for x in np.linspace(1.2, 1.7, 51)))
print("PASS")
