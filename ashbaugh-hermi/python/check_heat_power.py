"""Tests of the power step and of the sharpness argument in heat-trace-bound.tex, Sections 1 and 2. Floating point,
needs mpmath."""
from math import comb

from mpmath import (
    besseljzero,
    coth,
    e,
    exp,
    expm1,
    findroot,
    floor,
    inf,
    log,
    loggamma,
    mp,
    mpf,
    nstr,
    nsum,
    pi,
    sinh,
    sqrt,
    tanh,
)

mp.dps = 40
K = pi*e


def dimdiff(D, l):
    return comb(D+l-1, l)-(comb(D+l-3, l-2) if l >= 2 else 0)


bad = 0
for D in range(3, 30):
    for l in range(0, 40):
        if dimdiff(D, l)*(D-2) != (2*l+D-2)*comb(l+D-3, l):
            bad += 1
print('multiplicity mismatches', bad)


def u_of(y):
    return findroot(lambda u: u*tanh(u)-y, sqrt(y) if y < 1 else y)


def logH(s):
    u = u_of(K*s)
    return u*coth(u)/2-log(2*sinh(u))


def h(a):
    return (1+a)*log(1+a)-a*log(a)


for s in map(mpf, ('0.001', '0.01', '0.1', '1')):
    y = K*s
    u = u_of(y)
    a = 1/expm1(2*u)
    print('s', nstr(s, 3), 'identity err', nstr(h(a)-2*y*(a+.5)**2-logH(s), 3), 'rival a:',
          all(h(a*q)-2*y*(a*q+.5)**2 < logH(s) for q in (.5, .9, 1.1, 2)))


def logM(D, l):
    return log(mpf(2*l+D-2)/(D-2))+loggamma(l+D-2)-loggamma(l+1)-loggamma(D-2)


def R2(D):
    return exp(2*loggamma(1+mpf(D)/2)/D)/pi


print('trial-space lower bound minus log H (should be <=0, ->0)')
for s in map(mpf, ('0.01', '0.1', '1')):
    y = K*s
    a = 1/expm1(2*u_of(y))
    o = []
    for p in (2, 3, 4, 6, 8, 10, 12):
        D = 10**p
        l = int(floor(a*D))
        eta = mpf(D)**(-mpf(1)/3)
        E = (pi**2/eta**2+((l+mpf(D-2)/2)**2-.25)/(1-eta)**2)/R2(D)
        o.append(nstr((logM(D, l)-s*E)/D-logH(s), 4))
    print(nstr(s, 3), o)
print('c forced: -L(s)/s for small s',
      [nstr(-(logH(mpf(10)**-k)+log(4*pi*mpf(10)**-k)/2)*10**k, 10) for k in (2, 4, 6)], 'pi e/6', nstr(K/6, 10))
mp.dps = 20
print('full ball spectrum: log Z/D - log H')
s = mpf('0.1')
for D in (3, 10, 30, 80):
    b = s/R2(D)
    tot = mpf(0)
    best = mpf(0)
    l = 0
    while True:
        nu = l+mpf(D-2)/2
        row = mpf(0)
        for k in range(1, 30):
            t = exp(-b*besseljzero(nu, k)**2)
            row += t
            if t < row*mpf(10)**-10:
                break
        t = row*exp(logM(D, l))
        tot += t
        best = max(best, t)
        if l > 3 and t < best*mpf(10)**-9:
            break
        l += 1
    print(D, 'lmax', l, nstr(log(tot)/D-logH(s), 8))


def R2(D):
    return exp(2*loggamma(1+mpf(D)/2)/D)/pi


def logM(D, l):
    return log(mpf(2*l+D-2)/(D-2))+loggamma(l+D-2)-loggamma(l+1)-loggamma(D-2)


def logball(D, s):
    b = s/R2(D)
    tot = mpf(0)
    best = mpf(0)
    l = 0
    while True:
        nu = l+mpf(D-2)/2
        row = mpf(0)
        for k in range(1, 200):
            t = exp(-b*besseljzero(nu, k)**2)
            row += t
            if t < row*mpf(10)**-10:
                break
        t = row*exp(logM(D, l))
        tot += t
        best = max(best, t)
        if l > 3 and t < best*mpf(10)**-9:
            break
        l += 1
    return log(tot)


K = pi*e


def logH(s):
    y = K*s
    u = findroot(lambda u: u*tanh(u)-y, sqrt(y) if y < 1 else y)
    return u*coth(u)/2-log(2*sinh(u))


print('interval as Omega: log Z, then ball root (1/m) log Z_{B_m}, then log H')
for s in map(mpf, ('0.03', '0.1', '0.4')):
    z = log(nsum(lambda k: exp(-s*pi**2*k*k), [1, inf]))
    print(nstr(s, 3), nstr(z, 7), [(m, nstr(logball(m, s)/m, 7)) for m in (3, 6, 12, 24, 48)], nstr(logH(s), 7))
