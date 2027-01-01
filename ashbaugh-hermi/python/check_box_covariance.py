"""Codex. Rational checks for Memory and independent spectral diagnostics."""
from fractions import Fraction as F
from math import gamma, pi

import numpy as np
from check_reflected_diffusion import closed_form, insulated_ball
from scipy.special import jn_zeros, jnp_zeros


def bessel_bounds(order, x):
    # Factor out (x/2)^order for orders zero and one.
    term = total = F(1)
    for k in range(1, 16):
        term *= -x*x/(4*k*(k+order))
        total += term
    return total, total-term


def constants():
    for order, left, sign in [(0, 24048, 1), (1, 38317, 1), (1, 70155, -1)]:
        for i in range(2):
            assert min(sign*(-1)**i*v for v in
                       bessel_bounds(order, F(left+i, 10000))) > 0
    low, high = F('2.4048')**2, F('2.4049')**2
    G = F('3.8317')**2/high-1
    Gmax = F('3.8318')**2/low-1
    b = F('7.0155')**2/high-1
    bmax = F('7.0156')**2/low-1
    W = 16*(1+bmax)/(high*bmax**4)
    assert G > F('1.538') and bmax-G < 6
    assert (b-Gmax)*W/((high-2)/3) > F('.034')
    lower, upper = F('3.14159'), F('3.14160')
    A, B = (lower**2-6)/12, 256/(81*upper**2)
    assert A*F('3.11') > 1 and (1-3*A)/B < F('.104')
    assert 4*A > (high-2)/3 and A*G > F('.48')
    k = F('3.11')
    for h in [0, F(1, 4)]:
        assert 16*(1+k*h) > k**4*(F(3, 8)+9*h/4)*(F(7, 24)+h/12)
    assert 16*(1+k/3) > (k/3)**4*upper**2*(upper**2-F(3, 2))/3


def planar(reflect):
    if reflect:
        gaps = jnp_zeros(1, 160)**2
        weights = 4/(gaps*(gaps-1))
    else:
        J = jn_zeros(0, 1)[0]**2
        gaps = jn_zeros(1, 160)**2/J-1
        weights = 16*(1+gaps)/(J*gaps**4)
    t = np.r_[0., np.geomspace(1e-5, 10, 120)]
    ball = weights @ np.exp(-np.outer(gaps, t))
    for aspect in [1., 1.01, 1.2, 1.5, 2., 4., 10.]:
        sides = np.array([1., aspect])
        if reflect:
            sides *= np.sqrt(pi/aspect)
            m = np.arange(1., 320., 2)
            rates = m**2
            w = 8/(m*pi)**2/m**2
        else:
            sides *= pi*np.sqrt(1+aspect**-2)
            m = np.arange(2., 321., 2)
            rates = m**2-1
            w = 64*m**2/(pi**2*rates**4)
        box = sum((w/x) @ np.exp(-np.outer(x*rates, t))
                  for x in (pi/sides)**2)
        assert min(box/ball) > 1 and min(np.diff(box/ball)) > 0


if __name__ == '__main__':
    constants()
    closed_form()
    for d in (2, 3, 6, 20):
        assert insulated_ball(d) > d+1
    for d in range(2, 81):
        volume = pi**(d/2)/gamma(1+d/2)
        assert volume**(2/d) >= 4*pi/(d+2)-1e-12
        if d >= 6:
            assert volume**(2/d) > 12/(d+1)
    planar(True)
    planar(False)
    print('PASS: rational constants, Neumann signs, volumes and 14 box curves')
