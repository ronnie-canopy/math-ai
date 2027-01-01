"""II.4.5. Exact threshold for 0<q1<=1, p=M cos(2 pi x).

Prove a rational bracket by enclosing pi and both continued fractions.
Cross-check the predicted channel count with the ODE at and away from
zero. The discriminant is badly conditioned at the triple point, so keep
the floating-point comparison away from coalescence.
"""

from fractions import Fraction as F

import numpy as np
from lax3 import TWO_PI as d
from lax3 import floquet
from scipy.optimize import brentq, minimize_scalar


def pi_bounds():
    # Machin formula and alternating remainders.
    def arctan(n, count):
        return sum(F((-1)**j, (2*j+1)*n**(2*j+1)) for j in range(count))

    return (16*arctan(5, 18)-4*arctan(239, 19),
            16*arctan(5, 19)-4*arctan(239, 18))


def certify():
    lo, hi = pi_bounds()
    assert 3 < lo < hi < F(22, 7)
    # Uniform bounds for the two tails at |lambda| <= 6, |k| <= pi.
    assert (3*lo)**3-3*lo-6-64 > 740
    assert lo**3-lo-6-2 > 19
    assert (2*lo+F(5, 2))**3-(2*lo+F(5, 2))-6-2 > 512
    assert F(5, 2)**3-F(5, 2)-6-2 > 0
    assert 2*F(5, 2)+F(58, 100) < 2*lo
    # Nonconstant squared mass <= 1/(3*(2pi-1/sqrt(3))^2).
    assert F(58, 100)**2 > F(1, 3)
    mass = 1/(3*(2*lo-F(58, 100))**2)
    assert 64**2*mass/(2*(1-mass)) < 5**2

    def endpoint(M, upper):
        u = M**2/4
        r = b = F(int(upper))
        for j in range(6, 0, -1):
            x, y = (2*j*lo, 2*j*hi) if upper else (2*j*hi, 2*j*lo)
            denom = x**3-x-u*r
            assert denom > 0
            r = 1/denom
            b = r**2*(3*y**2-1+u*b)
        return 2*u*b-1

    left, right = F("31.5304717257"), F("31.5304717258")
    a, b = endpoint(left, True), endpoint(right, False)
    assert a < 0 < b
    assert 2048*(3*(2*lo)**2-1) > (2*hi)**6
    print(f"certified opposite signs: upper={float(a):.3g}, lower={float(b):.3g}")


def tail(k, e, u, depth, alpha):
    r = 0.
    for j in range(depth, 0, -1):
        x = d*j+k
        r = 1/(x**3-alpha*x-e-u*r)
    return r


def edge(M, depth, alpha=1.):
    u = M**2/4

    def minimum(e):
        def value(s):
            return s**3-alpha*s+e+u*(tail(-s, e, u, depth, alpha)-tail(s, -e, u, depth, alpha))
        return minimize_scalar(value, bounds=(0., 1.), method="bounded",
                               options={"xatol": 1e-12}).fun

    return brentq(minimum, 0., 1., xtol=1e-14)


def channels(M, e, alpha=1.):
    pot = (lambda x: alpha, lambda x: 0., lambda x: M*np.cos(d*x), lambda x: -M*d*d*np.cos(d*x))
    rho, _ = floquet(e, 0., pot)
    assert min(abs(rho[i]-rho[j]) for i in range(3) for j in range(i)) > .001
    return sum(abs(abs(rho)-1) < 1e-7)


def transition(alpha):
    def slope(M):
        u = M**2/4
        r = b = 0.
        for j in range(10, 0, -1):
            x = d*j
            r = 1/(x**3-alpha*x-u*r)
            b = r**2*(3*x**2-alpha+u*b)
        return 2*u*b-alpha

    return brentq(slope, 0., 64.)


def limits():
    for alpha in (.1, .5, 1.):
        threshold = transition(alpha)
        assert channels(.99*threshold, 0., alpha) == 3
        assert channels(1.01*threshold, 0., alpha) == 1
        a, b = [edge(threshold*(1-t), 10, alpha) for t in (.001, .0001)]
        assert abs(a/b/10**1.5-1) < .003
        print(f"alpha={alpha}, threshold={threshold:.12g}, edge ratio={a/b:.7f}")
    for alpha in (.001, .00001):
        assert abs(transition(alpha)/(d**2*np.sqrt(2*alpha/3))-1) < .1*alpha


def main():
    certify()
    limits()
    assert abs(edge(0., 8) - 2/(3*np.sqrt(3))) < 1e-13
    for M in (0., 10., 25., 31., 31.52):
        a = edge(M, 10)
        assert abs(edge(M, 6)-a) < 1e-12
        for scale in (-1.25, -.75, 0., .75, 1.25):
            assert channels(M, scale*a) == (3 if abs(scale) < 1 else 1)
        print(f"M={M:g}, half-width={a:.10g}")
    for M in (31.54, 35., 64., 86.):
        for e in (-.1, 0., .01, 1., 8.):
            assert channels(M, e) == 1
    print("ALL PASS")


if __name__ == "__main__":
    main()
