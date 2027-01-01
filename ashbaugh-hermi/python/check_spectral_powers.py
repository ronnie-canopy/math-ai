"""Numerical checks for spectral-powers.tex. Uses SciPy. Normalize a=C=1."""
from itertools import product
from math import exp, isclose

from scipy.integrate import quad
from scipy.optimize import brentq


def check(d, m, delta):
    p = d / 2
    t = (m - 1) / m

    def f(x):
        return exp(-t * x**m)

    def slope(x):
        return -t * m * x**(m - 1) * f(x)

    def mean(x):
        return delta + p / (p + 1) * (x - delta)

    def residual(x):
        q = mean(x)
        return f(q) + slope(q) * (x - q) - f(x)

    end = 1 + (1 - delta) / p
    b = brentq(residual, 1, end, xtol=1e-14)
    q = mean(b)

    def tangent(x):
        return f(q) + slope(q) * (x - q)
    assert q < 1 < b and abs(residual(b)) < 1e-12 and slope(q) < slope(b)
    assert min(tangent(x) - f(x) for x in
               (delta + (b - delta) * i / 500 for i in range(501))) > -1e-12
    # Substitute x=delta+(b-delta)*u^2 to remove the endpoint singularity.

    def initial(g):
        return (b-delta)**p * quad(
            lambda u: d*u**(d-1)*g(delta+(b-delta)*u*u), 0, 1,
            epsabs=1e-13, epsrel=1e-13)[0]

    tail = quad(lambda x: p*(x-delta)**(p-1)*f(x), b, float("inf"))[0]
    pooled = (b-delta)**p * f(q)
    assert isclose(pooled, initial(tangent), rel_tol=1e-12)
    gain = pooled - initial(f)
    assert gain > 0
    # Independent integral by parts against the cumulative phase mass.
    phase = quad(lambda x: -(x-delta)**p*slope(x), delta, float("inf"))[0]
    assert isclose(phase + gain, pooled + tail, rel_tol=2e-9)
    k = p**(1/m)
    assert gain / phase <= ((1+1/p)/k)**p * exp(t*(k+1)**m)
    return b, gain / phase


if __name__ == "__main__":
    cases = list(product([1, 2, 3, 6, 10], [1.5, 2, 3, 4], [0, .25, .75]))
    for case in cases:
        check(*case)
    print(len(cases), "cutoff and integral checks passed")
    print("d=m=2, delta=0.25, (b, relative gain)", check(2, 2, .25))
