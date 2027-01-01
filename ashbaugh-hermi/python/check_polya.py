"""Numerical checks for polya-low-eigenvalues.tex. Run with Python, mpmath, numpy and scipy.
These do not replace the proofs."""
import math
from concurrent.futures import ProcessPoolExecutor

import mpmath as m
import numpy as np
from scipy.optimize import brentq
from scipy.special import ai_zeros, gammaincc, gammaln, jv, logsumexp

m.mp.dps = 50
pi, e = m.pi, m.e


def h(a):
    return (1+a)*m.log1p(a)-a*m.log(a)


def E(a):
    return 2*pi*e*(a+m.mpf(1)/2)**2


def G(d):
    return 2*e/d*m.exp(m.loggamma(1+m.mpf(d)/2)*2/d)


def q(a):
    return (a+m.mpf(1)/2)**2*m.exp(2-2*h(a))


def first_zero(nu):
    x = nu+m.mpf('1.8557571')*m.cbrt(nu)+m.mpf('1.033150')/m.cbrt(nu)
    return m.findroot(lambda t: m.besselj(nu, t), x)


def ranges(d):
    """log10 of 2F_d, range (a), range (b)."""
    nu = m.mpf(d)/2-1
    fk = m.log(2)+d*m.log(first_zero(nu)/2)-2*m.loggamma(1+m.mpf(d)/2)
    shift = m.mpf(d)/2*m.log(e**2/(12*(G(d)-1)))
    lo, hi = m.mpf('1e-30'), m.mpf(10)**9
    for _ in range(220):
        mid = m.sqrt(lo*hi)
        lo, hi = (mid, hi) if q(mid) > G(d) else (lo, mid)
    return [x/m.log(10) for x in (fk, shift, d*h(lo))]


def box(sides, top):
    s = np.zeros(1)
    for a in sides:
        n = np.arange(1, int(a*math.sqrt(top)/math.pi)+2)
        s = (s[:, None]+(math.pi*n/a)**2).ravel()
        s = s[s <= top]
    return np.sort(s)


def ball(d, top):
    r = math.exp(gammaln(1+d/2)/d)/math.sqrt(math.pi)
    cut, out, l = math.sqrt(top)*r, [], 0
    while l+d/2-1 < cut:
        nu = l+d/2-1
        x = np.linspace(nu+1e-9, cut, int(40*(cut-nu))+50)
        f = jv(nu, x)
        mult = math.comb(d+l-1, l)-(math.comb(d+l-3, l-2) if l > 1 else 0)
        for i in np.flatnonzero(f[:-1]*f[1:] < 0):
            out += [(brentq(lambda t: jv(nu, t), x[i], x[i+1])/r)**2]*mult
        l += 1
    return np.sort(out)


def log_psi(w, d):
    """Logarithm of psi_d in polya-low-eigenvalues.tex, with both parts of the integral."""
    c, q = 4/d, 3+d/2
    first = math.log(2)-w+np.log1p(-np.exp(-c*w)*(1+c*w+(c*w)**2/2))
    second = (2*np.log(c*w)-(2+d/2)*np.log(w*(1+c))+gammaln(q)
              + np.log(np.maximum(gammaincc(q, w*(1+c)), 1e-300)))
    return np.logaddexp(first, second)-math.log(2)+d/2*np.log(w)-gammaln(1+d/2)


def weyl(d):
    return 4*math.pi*math.exp(2/d*gammaln(1+d/2))


def rate_range(d):
    """log K from the criterion with the rate pi e d/6."""
    w = np.linspace(.02, 1.5, 6000)*(d/2+2)
    return d/2*math.log((math.e**2*w/(12*-log_psi(w, d))).max()/float(G(d)))


def log_trace(d, top, ts):
    """Upper bound for log Z_B(t), summing levels up to top and bounding the tail by Kac's inequality."""
    r = math.exp(gammaln(1+d/2)/d)/math.sqrt(math.pi)
    cut, level, logm, l = math.sqrt(top)*r, [], [], 0
    while l+d/2-1 < cut:
        nu = l+d/2-1
        x = np.linspace(nu+1e-9, cut, int(10*(cut-nu))+40)
        f = jv(nu, x)
        z = np.array([brentq(lambda s: jv(nu, s), x[i], x[i+1]) for i in np.flatnonzero(f[:-1]*f[1:] < 0)])
        # For nu > 1/2 the gaps decrease to pi, so a missed zero would show here. The first zero has an upper bound.
        gaps = np.diff(z)
        assert np.all(np.diff(gaps) < 1e-6) and np.all(gaps > math.pi-1e-6)
        first = nu+1.8557571*nu**(1/3)+1.05*nu**(-1/3)
        assert z.size == 0 and cut < first or z.size and z[0] < first
        if z.size:
            assert cut-z[-1] < (gaps[-1] if gaps.size else 4*nu**(1/3)+4)
            lm = math.log(2*l+d-2)-math.log(d-2)+gammaln(l+d-2)-gammaln(l+1)-gammaln(d-2)
            level += list((z/r)**2)
            logm += [lm]*z.size
        l += 1
    level, logm = np.array(level), np.array(logm)
    out = []
    for s in ts:
        tail = min(-(s-c)*top-d/2*math.log(4*math.pi*c) for c in s*np.linspace(.05, .95, 19))
        out.append(np.logaddexp(logsumexp(logm-s*level), tail))
    return np.array(out)


def ball_range(d):
    """log of the end of the interval of k, starting at one, where the criterion holds with the ball trace."""
    top = weyl(d)*2*d*(1+12/math.sqrt(d))
    grid = np.linspace(0, d/2*math.log(2*d), 1200)
    ts = np.geomspace(.1*d/(2*weyl(d)*2*d), 4*(d/2+2)/weyl(d), 400)
    left = log_trace(d, top, ts)+d/2*np.log(4*math.pi*ts)
    good = [np.max(log_psi(ts*weyl(d)*math.exp(2*k/d), d)-left) > 1e-6 for k in grid]
    assert good[0] and not good[-1]
    return grid[good.index(False)-1]


def theta(x):
    """Laplace transform limit from Theorem 6 of heat-trace-bound.tex."""
    a = ai_zeros(3000)[0]
    return math.exp(-x/6)*math.sqrt(8*math.pi*x)*np.exp(a*(2*x)**(1/3)).sum()


if __name__ == '__main__':
    grid = [m.mpf(10)**(m.mpf(i)/8) for i in range(-40, 33)]
    margin = [E(a)-2*pi/e*m.exp(2*h(a))-pi*e/6 for a in grid]
    assert min(margin) > 0 and margin[-1] < 1e-7
    assert all(x > y for x, y in zip(margin, margin[1:]))
    assert all(q(x) > q(y) > 1 for x, y in zip(grid, grid[1:]))
    for a in grid[::6]:  # duality: h(a) = s E(a) + log H(s) at the matching s
        u = m.log1p(1/a)/2
        s = u*m.tanh(u)/(pi*e)
        assert abs(s*E(a)+u*m.coth(u)/2-m.log(2*m.sinh(u))-h(a)) < 1e-35
    for d in list(range(1, 300))+[10**j for j in range(3, 9)]:
        low = m.root(pi*d, d)
        assert low < G(d) < low*m.exp(m.mpf(1)/(3*d*d))
        if d >= 10:
            assert (G(d)-1)*d/m.log(pi*d) < e**2/6
        if d >= 2:
            assert 1/G(d) < m.mpf(d)/(d+2)
    assert G(4) > e**2/4 > G(5)
    print('analytic checks pass')
    for name, d, s in [('square', 2, box([1, 1], 3e4)), ('box 4,1/2,1/2', 3, box([4, .5, .5], 3e3)),
                       ('cube', 5, box([1]*5, 500)), ('disk', 2, ball(2, 1e4)), ('ball', 3, ball(3, 2500)),
                       ('ball', 5, ball(5, 500)), ('ball', 8, ball(8, 230))]:
        k = np.arange(1, len(s)+1)
        gap = s-(2*math.pi*d/math.e*k**(2/d)+math.pi*math.e*d/6)
        a = np.maximum(np.sqrt(s/d/(2*math.pi*math.e))-.5, 0)
        assert s[0] > math.pi*math.e*d/2 and gap.min() > 0
        assert (d*((1+a)*np.log1p(a)-a*np.log(a))-np.log(k)).min() > 0
        r2 = np.array([((z-s[s < z])**2).sum()/z**(2+d/2) for z in np.linspace(s[0], s[-1], 800)])
        assert np.all(np.diff(r2) > -1e-12*r2.max())
        for t in np.geomspace(25/s[-1], 3/s[0], 20):  # truncating Z only makes this test harder
            phi = log_psi(t*s, d)+gammaln(1+d/2)-d/2*np.log(t*s)
            assert np.all(np.log(np.exp(-t*s).sum()) > np.log(k)+phi)
        print(f'{name} d={d} eigenvalues {len(s)} smallest gap in second bound {gap.min():.3f}')
    table = {d: ranges(d) for d in [5, 10, 14, 15, 16, 20, 50, 100, 1000]}
    for d, r in table.items():
        print(d, *[m.nstr(x, 9) for x in r])
    assert table[15][2] < table[15][0] and table[16][2] > table[16][0]
    prev = [ranges(d) for d in range(16, 61)]
    assert all(r[2] > r[0] and r[2] > r[1] for r in prev)
    for d in list(range(1, 200))+[10**3, 10**4, 10**5]:
        assert log_psi(np.array([d/2]), d)[0] > -2
        assert math.log(2+4/d)-(1+d/2)*math.log1p(4/d) > math.log(2)-2
        assert rate_range(d) > d/2*math.log(math.e**2*d/(48*float(G(d))))
    xs = brentq(lambda x: theta(x)-2*math.exp(-2), .1, 6)
    print('X*', xs, 'C*', math.e**2/(4*xs))
    dims = [3, 4, 5, 6, 8, 10, 15, 20, 30, 50, 100]
    with ProcessPoolExecutor(4) as pool:
        for d, b in zip(dims, pool.map(ball_range, dims)):
            print(d, 'log10 of criterion ranges, rate and ball', round(rate_range(d)/math.log(10), 5),
                  round(b/math.log(10), 5), flush=True)
            assert b > ranges(d)[0]*math.log(10)
    print('ALL PASS')
