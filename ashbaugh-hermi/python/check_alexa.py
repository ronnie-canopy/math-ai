"""Checks for notes/alexa-conflict.md. Needs numpy, scipy and python-flint, a few seconds.

1. Certified (Arb): a rectangle of area 1 has a smaller sum of its first two eigenvalues than the disc of area 1.
2. Certified (Arb): the second variation of the sum of the first five disc eigenvalues under r = 1 + e cos(2 theta)
   is negative.
3. Floating point: the same variation from a general Bessel formula and from Galerkin spectra of ellipses.
4. Floating point: terms of the series (26) for the ground state do not tend to zero.
"""
from math import pi, sqrt
import numpy as np
from flint import arb, ctx
from scipy.linalg import eigh
from scipy.special import jn_zeros, jv, jvp
from check_ellipsoids import galerkin

if not __debug__:
    raise RuntimeError('Run without -O or PYTHONOPTIMIZE')
ctx.prec = 100


def square(m, s):
    """Enclose the square of a zero of J_m near the s-th SciPy zero."""
    x = jn_zeros(m, s)[-1]
    lo, hi = arb(x-1e-9), arb(x+1e-9)
    assert s == 1 and m in (0, 1, 2)
    if m == 0:
        # J0'=-J1 and J1(x) >= (x/2)(1-x^2/8) up to hi.
        assert lo > 2 and hi**2 < 8
        # For sqrt(x) J0 the coefficient is <= 17/16 past 2.
        assert (lo+4*arb.pi()/arb(17).sqrt())**2 > 28
    else:
        # Positive through m. Subsequent zeros are more than pi apart.
        assert lo > m and hi-m < arb.pi()
        assert (lo+arb.pi())**2 > 28
    assert lo.bessel_j(arb(m)) > 0 and hi.bessel_j(arb(m)) < 0
    return lo.union(hi)**2


def second(k, m, n):
    """Second-order coefficient of the eigenvalue k^2 with angular index m, mode n, averaged over its pair."""
    total = 0
    for q in (m+n, m-n):
        total += 1/k if m and abs(q) == m else jvp(q, k)/jv(q, k)
    return k*k+k**3/2*total


if __name__ == '__main__':
    a, b, c = square(0, 1), square(1, 1), square(2, 1)
    rectangle, disc = 2*arb.pi()**2*arb(10).sqrt(), arb.pi()*(a+b)
    assert rectangle < disc
    print('first two eigenvalues, area 1: rectangle', rectangle.str(8, radius=False), 'disc', disc.str(8, radius=False))

    assert a < b < c < 28
    # First order-three root is above sqrt(28). Higher orders increase.
    assert arb(28).sqrt()-3 < arb.pi() and arb(28).sqrt().bessel_j(3) > 0
    S = a**2/2-a+b**2/4-c**2/3-2*c
    assert S < 0
    print('second variation of the first five', S.str(8, radius=False))

    k0, k1, k2 = jn_zeros(0, 1)[0], jn_zeros(1, 1)[0], jn_zeros(2, 1)[0]
    direct = second(k0, 0, 2)+2*second(k1, 1, 2)+2*second(k2, 2, 2)
    assert abs(direct-float(S.mid())) < 1e-6
    # A translation is the mode n = 1 to this order, so every coefficient must vanish.
    assert max(abs(second(z, m, 1)) for m in range(9) for z in jn_zeros(m, 5)) < 1e-8

    K1, K2, M = galerkin(14)
    levels = lambda e: eigh(np.exp(-2*e)*K1+np.exp(2*e)*K2, M, eigvals_only=True)[:8]
    base, z = levels(0), 28.
    assert abs(base[4]-k2**2) < 1e-6 and base[4] < z < base[5]
    riesz = lambda ev: np.clip(z-ev, 0, None).sum()
    for e in (.003, .01, .02, .04):
        v = levels(e)
        print('ellipse', e, 'gain at energy 28:', riesz(v)-riesz(base), ' divided by e^2', (riesz(v)-riesz(base))/e**2)
        assert riesz(v) > riesz(base)
        if e == .003:
            assert abs((riesz(v)-riesz(base))/e**2+direct) < 2

    j = jn_zeros(2, 400)**2
    terms = 4*k0**2*j/(j-k0**2)
    print('series (26), ground state, mode 2: terms 1, 10, 400', terms[[0, 9, 399]], 'limit', 4*k0**2)
    print('ALL PASS')
