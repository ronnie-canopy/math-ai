"""Separate floating point test of the d = 3 certificate. Prepared for Lotfi Hermi.
Reads three_witnesses.json.gz only; imports nothing from certify_three.py."""
import gzip
import json
import os
from math import exp, pi, sqrt

import numpy as np
from scipy.integrate import quad
from scipy.special import spherical_jn

here = os.path.dirname(os.path.abspath(__file__))
data = json.load(gzip.open(os.path.join(here, "three_witnesses.json.gz")))
rng = np.random.default_rng(11)
Z, x, R = 1.685, 1.1, 2.046
IN = np.array([0, 6, 12, 16, 18, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30])
OUT = np.array([4, 8, 12, 17, 22, 28, 34, 40, 50, 60, 75, 95, 120, 160, 240, 360, 550])
s = np.r_[Z*IN**2/900, Z+OUT/100]
kn = Z*np.array([20, 22, 24, 26, 28, 30])**2/900
AL = np.array([np.where(s <= kn[0], Z-s, np.interp(s, kn, [Z*5/9, *[v/1000 for v in t], 0]))
               for t in ((720, 445, 270, 125), (779, 535, 320, 145), (560, 330, 200, 115))])
BE = np.maximum(s-Z, 0)
CS = [None, 5, 2.5, 1.4, .8, .4, .15, 0]
GAU = np.array([2, 5, 10, 15, 20, 25, 30, 40, 60, 100])/100
YUK = np.array([1, 2, 4, 6, 10, 15, 22, 30.])
BAL = np.arange(2, 41)*.15


def hat(z):
    return np.where(z < 1e-3, 1-z*z/10, 3*(np.sin(z)-z*np.cos(z))/np.maximum(z, 1e-9)**3)


# ---- the ball spectrum, frequencies below 60
lam, mult = [], []
for l in range(60):
    g = np.arange(max(l, .5), 60, .25)
    v = spherical_jn(l, g)
    i = np.where(v[1:]*v[:-1] < 0)[0]
    a, b, sg = g[i], g[i+1], np.sign(v[i])
    for _ in range(45):
        c = (a+b)/2
        t = spherical_jn(l, c)*sg > 0
        a, b = np.where(t, c, a), np.where(t, b, c)
    lam.append(a*a)
    mult.append(np.full(len(a), 2*l+1.))
lam, mult = np.concatenate(lam), np.concatenate(mult)


def ZB(t):
    return mult@np.exp(-t*lam)


def target(k):
    return .6*((4.5*pi*k)**(2/3)-(4.5*pi)**(2/3))+pi**2


# ---- 1. W >= psi by direct sampling of the integral
u = (np.arange(400)+.5)/200-1
rr = (np.arange(900)+.5)/900*sqrt(Z)


def W(l, K):
    al = np.interp(rr*rr, s[:16], AL[l][:16])[:, None]
    be = np.maximum(rr[:, None]**2+K*K+2*K*rr[:, None]*u-Z, 0)
    return ((al*be/(al+be+1e-300)).mean(1)*3*rr**2).sum()*sqrt(Z)/900


def psi(l, K):
    p = data["psi"][l]
    return (p["C0"]-np.dot(p["g"], np.exp(-GAU*K*K))-np.dot(p["y"], 1/(1+K*K/YUK**2))-np.dot(p["b"], hat(BAL*K)))/1e6


for l in range(3):
    Ks = np.r_[np.linspace(0, 8, 161), np.geomspace(8.1, 200, 60)]
    gap = [W(l, K)-psi(l, K) for K in Ks]
    print("weight %d: least W - psi = %.2e" % (l, min(gap)))
    assert min(gap) > -2e-5

# ---- 2. mean of psi for the ball, by quadrature over the displacement


def ov(d):
    return 1-.75*d+d**3/16 if d < 2 else 0.


def mean_psi(l, M):
    p = data["psi"][l]
    tot = p["C0"]
    for c, t in zip(p["g"], GAU):
        if c:
            q = 2*t/M
            tot -= c*quad(lambda r: 4*pi*r*r*(2*pi*q)**-1.5*exp(-r*r/2/q)*ov(r), 0, min(2, 12*sqrt(q)))[0]
    for c, m in zip(p["y"], YUK):
        if c:
            Y = m*sqrt(M)
            tot -= c*quad(lambda r: Y*Y*r*exp(-Y*r)*ov(r), 0, min(2, 40/Y))[0]
    for c, q in zip(p["b"], BAL):
        if c:
            D = q/sqrt(M)
            tot -= c*quad(lambda r: 3*r*r/D**3*ov(r), 0, D)[0]
    return tot/1e6


sig0 = 7/3
G = quad(lambda v: x**3/2*exp(-x*v)*(v/sig0)**3.5, sig0, 40)[0]
kap = G-x*x/2*exp(-x*sig0)
P = quad(lambda v: x**3/2*exp(-x*v)*(v-1)**2, 1, sig0)[0]+(4/3)**2*G
dens = np.concatenate([np.linspace(a, b, 400, endpoint=False)+(b-a)/800 for a, b in zip(s[:-1], s[1:])])
wd = np.repeat(np.diff(s)/400, 400)*1.5*np.sqrt(dens)


def mesh(a, w, tb):
    q = np.r_[-1+np.arange(28)/40, -.3+np.arange(57)/80, .4+14*np.arange(11)/150, a-1, min(a+w, 1)-1, tb]
    q = np.unique(np.round(q[q >= a-1-1e-12], 12))
    return q


def ratios(y):
    out = [R*y-1, 2.985*y-1, 3.662*y-1]
    j = 5
    while True:
        c = (int(26/15*(j-1)**(2/3)*1000)+2)/1000
        if c*y-1 > .2 or j > 40:
            break
        out.append(c*y-1)
        j += 1
    return [min(v, 4/3) for v in out]


def dual(w_):
    a, wd_ = w_["a"][0]/w_["a"][1], w_["w"][0]/w_["w"][1]
    tb = np.array(ratios(min(a+wd_, 1)))
    TT = mesh(a, wd_, tb)
    mu = np.array(w_["mu"])/1e6
    assert len(TT) == len(mu), (len(TT), len(mu))
    b = sqrt(1-a)
    q = np.array([0 if c is None else (1+c/b)/(1+2*b*c+c*c) for c in CS])
    N = np.array(w_["N"])/1e6
    L, sg, nu = np.array(w_["lam"])/1e6, w_["sig"]/1e6, w_["nu"]/1e6

    def H(T):
        T = np.asarray(T, float)[:, None]
        h = .985+.02*T
        br = (L@AL)*(2*h-h*h)-L.sum()*BE*h*h-np.interp(T, TT, mu)*(s-1-T)
        for j in range(8):
            br = br+N[j]/(1+q[j]*T)
        T = T[:, 0]
        return kap*T*T+exp(-x)*(np.exp(-x*T)-1+x*T)+sg*T+br.min(1)
    cap = 0
    for j, c in enumerate(CS):
        A = 1 if c is None else 1+2*b*c+c*c
        F = 1 if c is None else A/(np.sqrt(dens)+c)**2
        cap += (np.interp(dens, s, N[j])*F*wd).sum()
    area = [(np.interp(dens, s, v)*wd).sum() for v in AL]

    def Rp(M, k):
        return ZB(x/M)-k*P+2*M**1.5/(9*pi)*(cap+sum(l_*(ar-mean_psi(i, M)) for i, (l_, ar) in enumerate(zip(L, area))
                                                    if l_ > 0))
    return a, wd_, tb, nu, H, Rp


# ---- 3. inequality (1) recomputed on dense grids: all tight bins and a random sample
Rm = []
res = []
bins = data["bins"]
pick = set(rng.choice(len(bins), 90, replace=False))
for i, w_ in enumerate(bins):
    a = w_["a"][0]/w_["a"][1]
    if i not in pick and not (174 <= w_["k"][0] <= 190 and .22 <= a <= .34):
        continue
    a, wd_, tb, nu, H, Rp = dual(w_)
    T = np.linspace(a-1, 4/3, 6001)
    v = H(T)
    gam = [1+1/R, 1, 1]
    m1 = (v-nu*(7+1/R)*T)[T <= min(a+wd_, 1)-1+1e-9].min()
    ms = [(v+(nu*gam[j] if j < 3 else 0)*T)[T <= t].min() for j, t in enumerate(tb)]
    for k in (w_["k"][0], w_["k"][1]):
        m = m1+sum(ms)+(k-1-len(tb))*v.min()-4*nu-Rp(target(k), k)
        res.append((m, k, a))
print("(1) on %d bin and index pairs: least margin %.4f at k=%d, a=%.2f" % (len(res), *min(res)))
assert min(res)[0] > 0

# ---- 4. the dual inequality on true spectra, where it must hold: sum H(T_i) <= R'(M)
worst = (9e9,)


def box(sd, n):
    j = np.arange(1, 60)
    e = np.sort((j[:, None, None]**2/sd[0]**2+j[None, :, None]**2/sd[1]**2+j[None, None, :]**2/sd[2]**2).ravel())
    return pi**2*e[:n]


V = 4*pi/3
spectra = [("ball", np.sort(np.repeat(lam, mult.astype(int))))]
for sd in ((1, 1, 1), (1, 1.3, 1.7), (1, 3, 5), (1, 8, 9), (1, 1, 14)):
    c = (V/np.prod(sd))**(1/3)
    spectra.append(("box %s" % (sd,), box(np.array(sd)*c, 400)))
two = np.sort(np.repeat(lam, 2*mult.astype(int)))*2**(2/3)
spectra.append(("two balls", two))
count = 0
for name, ev in spectra:
    for w_ in bins[::23]:
        k = w_["k"][0]
        M = ev[:k].mean()
        y = ev[:k]/M
        a = w_["a"][0]/w_["a"][1]
        if y[0] < a or y[-1] > sig0:
            continue
        _, _, _, _, H, Rp = dual(w_)
        gap = Rp(M, k)-H(y-1).sum()
        count += 1
        worst = min(worst, (gap, name, k, a))
print("dual inequality on true spectra: %d cases, least slack %.2f (%s, k=%d, a=%.2f)" % (count, *worst))
assert worst[0] > 0
print("PASS")
