"""Separate floating point tests of notes/planar-shift.md and notes/planar-gap.md (Claude). Not a proof.
The inequalities are tested on squares, rectangles, equal squares and the disc, all of area pi,
where everything is explicit."""
from math import exp, pi, sqrt

import numpy as np
from scipy.integrate import quad
from scipy.special import jn_zeros, jv

rng = np.random.default_rng(5)


def rect(r, n=60):                                     # sides sqrt(pi r), sqrt(pi/r)
    a, b = sqrt(pi*r), sqrt(pi/r)
    m = np.arange(1, n+1)
    lam = (pi*m[:, None]/a)**2+(pi*m[None]/b)**2
    o = np.argsort(lam, axis=None)
    return a, b, lam.ravel()[o], np.array(np.unravel_index(o, lam.shape)).T+1


def ft(m, a, k):                                       # int_0^a sqrt(2/a) sin(m pi x/a) exp(-ikx) dx
    q = m*pi/a

    def g(t):
        return a*np.exp(1j*t*a/2)*np.sinc(t*a/2/pi)
    return sqrt(2/a)*(g(q-k)-g(-q-k))/2j


# 1. the shifted gradient estimate (1), and the momentum identities behind (2)
worst = 9.
for _ in range(4000):
    a, b, lam, idx = rect(rng.choice([1, 1.3, 2, 5]))
    k = int(rng.integers(1, 41))
    M = lam[:k].mean()
    y = lam[:k]/M
    lo = rng.uniform(0, min(y[0], .999))
    B = sqrt(1-lo)
    c = rng.choice([0, rng.exponential(.5), rng.exponential(3)])
    r = rng.uniform(.02, 3)
    th = rng.uniform(0, 2*pi)
    xi = r*sqrt(M)*np.array([np.cos(th), np.sin(th)])
    f = np.array([abs(ft(m, a, xi[0])*ft(n, b, xi[1]))**2/pi for m, n in idx[:k]])
    A = 1+2*B*c+c*c
    q = (1+c/B)/A
    worst = min(worst, A/(r+c)**2-(f/(1+q*(y-1))).sum())
assert worst > 0
print("shifted gradient estimate: smallest gap over 4000 samples %.2e" % worst)

# 2. the heat bound (3) and the direct form of the audit, for spectra of real domains


def heat_lower(y, x):
    k = len(y)

    def J(t):
        return np.exp(-x)*(np.exp(-x*t)-1+x*t)
    K = exp(-3*x)*(1/(9*x)+1/3+x/2)
    P = exp(-x)+exp(-3*x)*(1/3+4/(9*x))
    D = ((y-1)**2).sum()
    l = 1-y[0]
    full = k*P+K*D+J(y-1).sum()
    return full, k*P+K*D+J(-l)+J(sqrt(max(D-l*l, 0)))


disc = np.sort(np.concatenate([np.repeat(jn_zeros(l, 60)**2, 1 if l == 0 else 2) for l in range(130)]))
disc = disc[disc < 130**2]
sq = rect(1)[2]
spectra = {"square": sq, "2:1": rect(2)[2], "8:1": rect(8)[2], "disc": disc,
                            "three squares": np.sort(np.repeat(3*sq, 3)),
           "forty squares": np.sort(np.repeat(40*sq, 40))}
gap = 9.
for name, lam in spectra.items():
    for k in range(2, 61):
        M = lam[:k].mean()
        y = lam[:k]/M
        assert y[-1] <= 3
        for x in (.5, .71, .76, 1., 1.5):
            Z = np.exp(-lam*x/M).sum()
            full, low = heat_lower(y, x)
            assert low <= full*(1+1e-12)
            gap = min(gap, (Z-full)/k)
assert gap > 0
print("heat bound: smallest gap per mode %.2e" % gap)

# 3. the multipliers against g from its defining equation y(1-y^2)g'+(1+4y^2)g=1 (series below 1, moments above)


def g(y):
    if y <= 1:
        return 1-4*y*y/3+8*y**4/15
    s, c = 0, 1/6
    for j in range(400):
        s += c*y**(-2*j-2)
        c *= (j+.5)/(4+j)
    return s


for x in np.concatenate([np.linspace(1e-3, 12, 4000), np.geomspace(12, 1e4, 200)]):
    v = g(sqrt(3*x/4))
    assert v <= 7/25/(1+x)+18/25*exp(-x) and v <= .1/(1+x/4)+.9*exp(-13*x/12) and v <= .5/(1+x)+.5*exp(-x)
print("three multipliers: ok")

# 4. disc losses by direct integration, z = 4k+sqrt k


def J1(r):
    return 4*jv(1, r)**2/r**2


for k in (27, 33):
    z = 4*k+sqrt(k)
    t = 13/(36*z)
    heat = 1-quad(lambda r: r*np.exp(-r*r*t)*J1(r)/2, 0, 60, limit=800)[0]
    assert heat >= 2*sqrt(t/pi)*(1-t/2)-1e-6
    print("k=%d heat loss %.5f, bound %.5f" % (k, heat, 2*sqrt(t/pi)*(1-t/2)))

# 5. the claims themselves on the test domains
a = jn_zeros(0, 1)[0]**2-2
low = min((lam[:k].mean()-2*k-a, name, k) for name, lam in spectra.items() for k in range(1, 61))
assert low[0] > -1e-12
print("smallest mean - 2k - a*: %.2e for %s, k=%d" % low)
print("next, k from 22 to 33: %.3f for %s, k=%d" % min((lam[:k].mean()-2*k-a, name, k) for name, lam in spectra.items()
                                                       for k in range(22, 34)))
print("PASS")
