"""Checks for notes/shifted-polya.md. Part 1 is decided in ball arithmetic, given the first zero located by SciPy.
Part 2 is floating point."""
# closed form at the second level of the ball: j_{d/2}^2 - j_{d/2-1}^2 >= 4 Gamma(1+d/2)^(4/d) ((d+1)^(2/d)-1);
# Arb decision near the sign change
from flint import arb, ctx, fmpq

ctx.prec = 200
import numpy as np
from scipy.optimize import brentq
from scipy.special import jv


def j1(n2):
    nu = n2/2
    x = nu+.3*max(nu, 1)**(1/3)
    while jv(nu, x) > 0:
        x += .05
    r = brentq(lambda s: jv(nu, s), x-.05, x, xtol=1e-14)
    lo, hi = arb(r-1e-9), arb(r+1e-9)
    h = arb(fmpq(n2, 2))
    assert lo.bessel_j(h) > 0 and hi.bessel_j(h) < 0
    return arb(r, 1.1e-9)


s = []
for d in range(2, 201):
    v = (j1(d)**2-j1(d-2)**2-4*(1+arb(fmpq(d, 2))).gamma()**arb(fmpq(4, d))*(arb(d+1)**arb(fmpq(2, d))-1))/j1(d-2)**2
    assert v > 0 or v < 0
    s.append((d, v > 0, float(v.mid())))
print([x for x in s if 26 <= x[0] <= 35])
print('positive for d in', [x[0] for x in s if x[1]][0], '..', max(x[0] for x in s if x[1]), 'all below positive:',
      all(x[1] for x in s if x[0] <= max(y[0] for y in s if y[1])))

# Part 2

from math import pi

from scipy.special import jn_zeros

j = jn_zeros(0, 1)[0]
s = 1-4/j**2


def rep(nm, ev, V, out):
    ev = np.sort(ev)
    k = np.arange(1, len(ev)+1)
    q = (ev-4*pi*k/V-s*ev[0])/ev[0]
    i = q[2:].argmin()+2
    out.append((q[i], nm, i+1, len(ev)))


out = []
X = 130
for nm, step, V, dbl in [('disc', 1, pi, True), ('half disc', 1, pi/2, False)]:
    ev = []
    for n in range(0, X):
        z = jn_zeros(n, 45)
        z = z[z < X]**2
        if nm == 'disc':
            ev += list(z)*(1 if n == 0 else 2)
        elif n > 0:
            ev += list(z)
    rep(nm, ev, V, out)


def zz(nu, X):
    x = np.linspace(max(nu, .3), X, int(25*X))
    f = jv(nu, x)
    i = np.where(f[:-1]*f[1:] < 0)[0]
    return np.array([brentq(lambda t: jv(nu, t), x[a], x[a+1]) for a in i])


for ang in (pi/6, pi/4, pi/3, pi/2, 2*pi/3, 1.5*pi, 2*pi):
    ev = []
    m = 1
    while m*pi/ang < 60:
        ev += list(zz(m*pi/ang, 60)**2)
        m += 1
    rep('sector %.3f' % ang, ev, ang/2, out)
M = np.arange(1, 900)
for a in np.concatenate([np.linspace(1, 3, 81), np.geomspace(3, 60, 60)]):
    m, n = np.meshgrid(M, np.arange(1, 160))
    ev = pi**2*((m/a)**2+n**2)
    L = min(pi**2*(900/a)**2, pi**2*160**2, pi**2*(1+3000/a))
    rep('rectangle %.3f' % a, ev[ev < L], a, out)
m, n = np.meshgrid(np.arange(1, 200), np.arange(1, 200))
e = (16*pi**2/9*(m*m+m*n+n*n)).ravel()
rep('equilateral', e[e < 16*pi**2/9*200**2], 3**.5/4, out)
e = (pi**2*(m*m+n*n))[m > n]
rep('right isosceles', e[e < pi**2*200**2], .5, out)
e = (16*pi**2/9*(m*m+m*n+n*n))[m > n]
rep('30-60-90', e[e < 16*pi**2/9*200**2], 3**.5/8, out)
out.sort()
print('d=2 smallest (lam_k-P_k-s lam1)/lam1:')
[print('  %.4f %s k=%d of %d' % t) for t in out[:9]]
