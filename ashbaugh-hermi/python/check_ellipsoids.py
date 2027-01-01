"""Checks for the ellipsoid comparison in tex/berezin-volume-shift.tex. Needs numpy, scipy and python-flint,
a few seconds.

1. Certified: 2 d^2 b^2 > (d+2)(b-a) a (a-d) for 2 <= d <= 15, where a and b are the squares of the first zeros of
   J_{d/2-1} and J_{d/2}. Arb decides signs at the ends of short brackets. That these are first zeros is classical.
2. Floating point: eigenvalues of planar ellipses of area pi by a polynomial Galerkin method, which test the first and
   second variations, and a search for orders sigma at which some ellipse beats the disc at some energy.
"""
import numpy as np
from flint import arb, ctx, fmpq
from numpy.polynomial import chebyshev as C
from scipy.linalg import eigh
from scipy.optimize import brentq
from scipy.special import jn_zeros, jv

if not __debug__:
    raise RuntimeError('Run without -O or PYTHONOPTIMIZE')
ctx.prec = 100


def square_of_zero(nu2):
    nu = nu2/2
    x = brentq(lambda t: jv(nu, t), nu+1e-3 if nu else 2, nu+1.86*max(nu, .5)**(1/3)+1.6)
    lo, hi = arb(x-1e-9), arb(x+1e-9)
    order = arb(fmpq(nu2, 2))
    assert lo.bessel_j(order) > 0 > hi.bessel_j(order)
    return lo.union(hi)**2


def inequality():
    for d in range(2, 16):
        a, b = square_of_zero(d-2), square_of_zero(d)
        left, right = 2*d**2*b**2, (d+2)*(b-a)*a*(a-d)
        assert left > right
        print(d, 'ratio', float((left/right).mid().str(8, radius=False)), end='; ')
    print()


def galerkin(n=12):
    g, w = np.polynomial.legendre.leggauss(40)
    r, w, m = (g+1)/2, w/2, 80
    th = 2*np.pi*np.arange(m)/m
    X, Y = np.outer(r, np.cos(th)).ravel(), np.outer(r, np.sin(th)).ravel()
    W, b = np.outer(w*r, np.full(m, 2*np.pi/m)).ravel(), 1-X**2-Y**2

    def cheb(k, x):
        c = np.zeros(k+1)
        c[k] = 1
        return C.chebval(x, c), C.chebval(x, C.chebder(c)) if k else 0*x
    F, P, Q = [], [], []
    for i in range(n+1):
        for j in range(n+1-i):
            p, dp = cheb(i, X)
            q, dq = cheb(j, Y)
            F.append(b*p*q)
            P.append(-2*X*p*q+b*dp*q)
            Q.append(-2*Y*p*q+b*p*dq)
    F, P, Q = map(np.array, (F, P, Q))
    return (P*W)@P.T, (Q*W)@Q.T, (F*W)@F.T


if __name__ == '__main__':
    inequality()
    K1, K2, M = galerkin()

    def levels(e):
        return eigh(np.exp(-2*e)*K1+np.exp(2*e)*K2, M, eigvals_only=True)[:12]
    a, b = jn_zeros(0, 1)[0]**2, jn_zeros(1, 1)[0]**2
    e, disc = 1e-3, levels(0)
    v = levels(e)
    print('first variation', (disc[1]-v[1])/e, b, ' second variation', (v[0]-disc[0])/e**2, a*(a/2-1))
    assert abs((disc[1]-v[1])/e-b) < .03*b and abs((v[0]-disc[0])/e**2-a*(a/2-1)) < .01*a
    es = np.concatenate([[.003, .01], np.arange(.02, .5, .02)])
    spectra = [levels(x) for x in es]
    zs = np.linspace(b*.9, disc[5]*1.05, 1200)

    def mean(ev, s):
        return (np.clip(zs[:, None]-ev, 0, None)**s).sum(1)
    best = {}
    for s in np.arange(1, 4.01, .05):
        base = mean(disc, s)
        gains = np.array([(mean(ev, s)/base-1).max() for ev in spectra])
        best[round(s, 2)] = gains.max()
        if gains.max() > 1e-6:
            top = s, es[gains.argmax()], gains.max()
    print('largest relative gain by order', {s: float(f'{best[s]:.2e}') for s in (1., 1.5, 2., 2.1, 2.2, 2.3, 2.5, 3.)})
    print('largest order found with a better ellipse', top)
    assert best[2.] > 1e-6
    print('ALL PASS')
