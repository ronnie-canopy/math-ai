"""Recompute the d = 633 cutoff of Geisinger and Weidl, arXiv:0909.1266, (42) against (6). Floating point,
needs mpmath."""
# volume 1. margin(t) = [e^{-t} - bound(42)/Kac] ; (42) implies (6) iff margin >= 0 for all t
from mpmath import besseljzero, beta, exp, gammainc, inf, loggamma, mp, mpf, nstr, pi, sqrt

mp.dps = 30


def setup(d):
    sg = mpf({2: '2.5', 3: '2'}.get(d, '1.5'))
    d = mpf(d)

    def G(p):
        return exp(p*loggamma(d/2+1)-loggamma((d+1)/2))
    lam = pi*besseljzero(d/2-1, 1)**2/exp(2*loggamma(d/2+1)/d)
    B = beta(mpf(1)/2, sg+(d+1)/2)
    return d, sg, lam, B/2*G((d-1)/d), pi**2*(d-1)*B/(96*(2*sg+d-1))*G((d-3)/d)


def Q(a, x):
    return gammainc(a, x, inf, regularized=True)


def margin(p, t):
    d, sg, lam, c1, c2 = p
    x = lam*t
    r = sqrt(4*pi*t)
    R = c1*r*Q(sg+(d+1)/2, x)-c2*r**3*Q(sg+(d-1)/2, x)
    return (exp(-t)-Q(sg+d/2+1, x)+max(R, 0))*exp(t)


def worst(d):
    p = setup(d)
    tc = (p[1]+p[0]/2+1)/p[2]
    g = [(margin(p, tc*mpf(k)/200), k) for k in range(1, 601)]
    m, k = min(g)
    lo, hi = tc*mpf(max(k-1, .5))/200, tc*mpf(k+1)/200

    def f(t):
        return margin(p, t)
    q = (sqrt(5)-1)/2
    for _ in range(60):
        a = hi-q*(hi-lo)
        b = lo+q*(hi-lo)
        if f(a) < f(b):
            hi = b
        else:
            lo = a
    interior = [x for x in g if x[1] > 5]
    return nstr(f((lo+hi)/2), 6), 't=', nstr((lo+hi)/2, 6), 'grid k', k, '| min away from 0:', nstr(
        min(interior)[0], 6), 'k', min(interior)[1], 'lam', nstr(p[2], 6)


for d in (2, 3, 4, 10, 100, 400, 600, 630, 632, 633, 634, 635, 640, 700, 1000):
    print(d, *worst(d), flush=True)
