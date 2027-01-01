"""Separate floating point check of notes/critical-zeta.md and notes/odd-zeta.md (Claude). Not a proof.
Uses quadrature and the ball spectrum, not the Taylor and Airy enclosures of check_critical_zeta.py."""
from math import e, exp, gamma, lgamma, log, pi, sqrt

import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
from scipy.special import ai_zeros, gammaln, jv, logsumexp, zeta

al = -ai_zeros(400)[0]


# e^-z E exp(-sqrt(24 z) A), excursion area through Airy zeros; small z by moments
def H(z):
    x = sqrt(24*z)
    if x < .6:                         # E A^k: sqrt(pi/8), 5/12, 15 sqrt(2 pi)/128, 221/1008, 565 sqrt(2 pi)/8192 ...
        m = [1, sqrt(pi/8), 5/12, 15*sqrt(2*pi)/128, 221/1008, 565*sqrt(2*pi)/8192, 82825/576576]
        s = sum((-x)**k*c/gamma(k+1) for k, c in enumerate(m))
    else:
        s = sqrt(2*pi)*x*np.exp(-al*x**(2/3)*2**(-1/3)).sum()
    return exp(-z)*s


def I(f, a, b):
    return quad(f, a, b, epsabs=1e-11, epsrel=1e-11, limit=400)[0]


c = .36/24


def F(a):
    return (I(lambda u: 2*u**(2*a-1)*H(u*u), 0, sqrt(c)) + I(lambda z: z**(a-1)*H(z), c, 40))/gamma(a)


D = np.euler_gamma + I(lambda u: 2*(H(u*u)-1)/u, 1e-9, sqrt(c)) + I(lambda z: (H(z)-1)/z, c,
                                                                    1) + I(lambda z: H(z)/z, 1, 40)
got = F(.5), F(1), D
want = .325982946431279, .151839504945065, -2.951146091607813
print("limit ratios and derivative", got)
assert max(abs(a-b) for a, b in zip(got, want)) < 2e-6

# the normalised ball function F_d(a) from true Bessel zeros; the part z < z0 lies between H_d = 0 and e^-z


def spectrum(d, zmin):
    p = d/2
    R = exp(lgamma(1+p)/d)/sqrt(pi)
    b = pi*e*d/6
    X = sqrt(b*(38+p)/zmin)*R   # cut where the exponent is below -38-p
    E, M = [], []
    l = 0
    while l+p-1 < X:
        nu = l+p-1
        x = np.arange(max(nu, .3), X, .05)
        y = jv(nu, x)
        s = np.where(y[:-1]*y[1:] < 0)[0]
        for i in s:
            E.append((brentq(lambda t: jv(nu, t), x[i], x[i+1])/R)**2)
            M.append(gammaln(l+d-2)-gammaln(l+1)-gammaln(d-2)+log((2*l+d-2)/(d-2)) if l else 0.)
        l += 1
    return p, b, np.array(E), np.array(M)


prev = 1
for d in (4, 12, 24, 60, 120):
    z0 = .5
    p, b, E, M = spectrum(d, z0)

    def Hd(z):
        return exp(p*log(4*pi*z/b)+logsumexp(M-z*E/b))
    row = [(z, Hd(z), H(z), exp(-z)) for z in (.5, 1., 2., 3.)]
    assert all(r[1] <= r[3] for r in row)
    maj = sqrt(24*z0)*sqrt(pi/2)*log(2)+12*z0*pi**2/12   # E M = sqrt(pi/2) log 2, E M^2 = pi^2/12 (Kolmogorov)
    assert 1-Hd(z0) <= maj
    gap = max(abs(r[1]-r[2]) for r in row)
    assert gap < prev
    prev = gap
    print("d=%d" % d, " ".join("H_d(%g)=%.4f (limit %.4f)" % r[:3] for r in row))

# interval identities of odd-zeta.md
assert abs(pi**2*(I(lambda x: (1/x+x/3-1/np.tanh(x))/x**3 if x > .05 else 1/45-2*x*x/945+x**4/4725, 0, 60)
                  + I(lambda x: (1/x+x/3-1)/x**3, 60, np.inf))-zeta(3)) < 1e-8
for n, m in ((2, 1), (2, 2), (3, 4), (4, 2)):
    cm = 2*gamma(m)/(sqrt(pi)*gamma(m-.5))
    lam = (pi*np.arange(1, 2001))**2
    v = cm*I(lambda x: (lam**-(n+1.-m)*(lam+x*x)**-float(m)).sum(), 0, np.inf)
    assert abs(v-pi**-(2*n+1)*zeta(2*n+1)) < 1e-7
print("PASS")
