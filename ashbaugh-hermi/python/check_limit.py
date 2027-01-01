"""Diagnostics for the high-dimensional limit of Riesz means in tex/berezin-volume-shift.tex. Needs numpy and scipy,
about 10 s.

For balls the normalized means rho_sigma(z) at z = pi e d^2/(2 tau) are computed from Bessel zeros and compared with
Theta(tau). Unit cubes test the upper bound kappa_sigma Theta(tau). No finite sample proves the limit.
"""
import math

import numpy as np
from scipy.special import ai_zeros, gammaln, jv

AL = -ai_zeros(400)[0]
TAUS, ORDERS = (.5, .91, 2.), (0, 1, 2, 4)


def theta(x):
    return math.exp(-x/6)*math.sqrt(8*math.pi*x)*np.exp(-(2*x)**(1/3)*AL).sum()


def zeros(nu, cut):
    if cut <= nu:
        return np.empty(0)
    x = np.linspace(nu*(1+1e-12)+1e-9, cut, int(2*(cut-nu))+20)      # spacing of zeros exceeds pi
    v = jv(nu, x)
    i = np.where(v[:-1]*v[1:] < 0)[0]
    a, b, s = x[i], x[i+1], np.sign(v[i])
    for _ in range(40):
        m = (a+b)/2
        left = np.sign(jv(nu, m)) == s
        a, b = np.where(left, m, a), np.where(left, b, m)
    return (a+b)/2


def normalized(levels, logm, d, z):
    p, k, out = d/2, levels < z, []
    for s in ORDERS:
        log_l = -p*math.log(4*math.pi)+gammaln(s+1)-gammaln(p+s+1)
        out.append(np.exp(logm[k]+s*np.log(z-levels[k])-log_l-(p+s)*math.log(z)).sum())
    return np.array(out)


def ball(d):
    p = d/2
    r2 = math.exp(gammaln(1+p)/p)/math.pi
    cut, ev, lm, l = math.sqrt(math.pi*math.e*d*d/2/min(TAUS)*r2), [], [], 0
    while p-1+l < cut:
        j = zeros(p-1+l, cut)
        ev.append(j**2/r2)
        lm.append(np.full(len(j), math.log(2*(l+p-1))+gammaln(l+d-2)-gammaln(l+1)-gammaln(d-1)))
        l += 1
    return np.concatenate(ev), np.concatenate(lm)


def cube(d, zmax):
    """Levels pi^2 m with the number of ways to write m as an ordered sum of d positive squares."""
    top = int(zmax/math.pi**2)+1
    log_scale, poly = 0., np.zeros(top+1)
    poly[0] = 1
    squares = [n*n for n in range(1, int(math.sqrt(top))+1)]
    for _ in range(d):
        new = np.zeros(top+1)
        for q in squares:
            new[q:] += poly[:top+1-q]
        c = new.max() or 1.
        poly, log_scale = new/c, log_scale+math.log(c)
    m = np.nonzero(poly)[0]
    return math.pi**2*m, np.log(poly[m])+log_scale


if __name__ == '__main__':
    kappa = np.array([(s**s if s else 1)*math.exp(2-s)/2/math.gamma(s+1) if s < 2 else 1 for s in ORDERS])
    print('orders', ORDERS, 'kappa', kappa.round(4))
    for d in (20, 60, 100):
        ev, lm = ball(d)
        zc = [math.pi*math.e*d*d/2/t for t in TAUS]
        ce, cm = cube(d, max(zc))
        for t, z in zip(TAUS, zc):
            b, c, th = normalized(ev, lm, d, z), normalized(ce, cm, d, z), theta(t)
            print(f'd={d} tau={t} Theta={th:.4f} ball', b.round(4), 'cube', c.round(4))
            assert abs(b[2]-th) < 1.1/d**.8                     # order two approaches Theta
            assert (c[2:] <= b[2:]+1e-12).all()                 # cube below the ball at orders two and four
            assert (c <= kappa*th).all()
    print('ALL PASS')
