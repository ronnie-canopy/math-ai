"""Numerical diagnostics for (F), the loop limit and the fermion shell bounds."""
from itertools import product
from math import comb, exp, gamma, log, pi, sqrt, tanh, sinh

import numpy as np

if not __debug__:
    raise SystemExit("Enable assertions")


def check_graph(lam, x):
    # Work in a Laplacian eigenbasis. The constant mode has index 0.
    t = x/(x+lam)
    slow = x/(x+4*lam)
    b, bp = t.sum(), slow.sum()
    var = t @ (1-t)
    delta = b-bp
    k = min((lam[1]+x/4)/(lam[1]+x), b/(b+delta))
    a = k*bp/b
    q = (1-k)/(1-a)
    r = b/(bp*q)
    assert .75*var <= delta+1e-12 and delta <= 3*var+1e-12
    rest = t-k*slow
    assert min(rest) >= -1e-12 and max(rest) <= 1-k+1e-12
    assert .5-1e-10 <= q < 1 and 1-q >= .075*var/(b-1)-1e-10
    assert abs(r-1-(1/q-1)/a) < 1e-9
    for v in (.25, .8, 1.0001, 1.4, 9):
        gap = (b*log(v)+np.log1p((1/v-1)*t).sum())/2
        u = q*(1/v-1)
        c = 1+u*(1-a)
        norm = -q*log(v)/2-log(c)/2-log(1+r*a*u/c)/(2*r)
        assert gap+1e-10 >= -b*norm/q >= -1e-10
        if v == 1.0001:
            assert abs(4*gap/(v-1)**2-var) < 5e-4*var+1e-7
    return b, var


def spectra():
    for m in (3, 6, 24, 128):
        yield np.sort(4*np.sin(np.pi*np.arange(m)/m)**2)  # cycle
        yield np.r_[0., np.full(m-1, m)]  # complete graph
        yield np.r_[0., np.full(2*m-2, m), 2*m]  # complete bipartite
    for d in (2, 4, 7):
        yield np.sort([2.*sum(bits) for bits in product((0,1), repeat=d)])


def fermions():
    for d in range(1, 11):
        assert (4*gamma(1+d/2)**(2/d)/(d+2) > exp(1)/3) == (d <= 6)
    for a in (1, 2, 5, 10):
        h = (1+a)*log(1+a)-a*log(a)
        limiting = 2*pi*exp(1)*(a+.5)**2 - 2*pi*exp(2*h-1)
        assert limiting > pi*exp(1)/6
        previous = float("inf")
        for d in (10, 50, 250, 1250):
            m = a*d
            rank = comb(m+d, d)
            # Average excitation md/(d+1) by symmetry of the slack variable.
            upper = 2*pi*exp(1)*(.5+m/(d+1))**2-2*pi*exp(2*log(rank)/d-1)
            assert limiting < upper < previous
            previous = upper


for spectrum in spectra():
    for mass in np.geomspace(.001, 1000, 13):
        check_graph(spectrum, mass)
for u in (.1, 1, 4, 12):
    m = 8192
    b, var = check_graph(4*np.sin(np.pi*np.arange(m)/m)**2, 4*sinh(u/m)**2)
    target = u/tanh(u)
    assert abs(b-target) < 1e-5
    assert abs(var-(target-(u/sinh(u))**2)/2) < 2e-5
fermions()
print("PASS 195 graph and mass pairs, four cycle limits, ten Gaussian tests and 16 shells")
