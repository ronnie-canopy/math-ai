"""Finite jet checks for the near-analytic variant of VII.5.10.

Check the relative null-line chart algebraically, then use truncated
Taylor recurrences for the double exponential and the window denominator.
The radii and thresholds below are examples, not validated uniform constants.
"""

from math import exp, log, sqrt

import numpy as np
import sympy as sp


def chart():
    a, b, c, d, v, w = sp.symbols("a b c d v w", real=True)
    z, t = a+sp.I*b, c+sp.I*d
    x = (a*a+b*b)/2+sp.I*v
    y = (c*c+d*d)/2+sp.I*w
    pair = x+sp.conjugate(y)-sp.conjugate(t)*z
    rel = v-w-sp.im(sp.conjugate(t)*z)
    assert sp.expand(pair-(z-t)*sp.conjugate(z-t)/2-sp.I*rel) == 0


def exponential(series):
    # From (exp f)' = f' exp f. Coefficients include powers of the radius.
    out = np.zeros_like(series)
    out[0] = exp(series[0])
    der = np.arange(len(series))*series
    for k in range(1, len(series)):
        out[k] = der[1:k+1]@out[k-1::-1]/k
    return out


def main():
    chart()
    for n in (16, 72, 256, 1292):
        R = 0.001/log(3+n)**2
        largest = 0.
        for a in [2., 3., 4., 8., 16., 40., 80., 0.5*log(n)]:
            x = 1/log(a)
            arg = (-R/x)**np.arange(n+1)/x
            h = exponential(-exponential(arg))
            assert abs(h[0]-exp(-a)) < 1e-14
            assert abs(h[1]-R*a*exp(-a)/x**2) < 1e-15
            change = np.linalg.norm(h[1:], ord=1)
            assert change < 0.01*(h[0]+1/sqrt(n))
            for delta in (-1/n, 1/n):
                square = np.convolve(h, h)[:n+1]/2
                relative = np.linalg.norm(square[1:], ord=1)/abs(square[0]+1j*delta)
                largest = max(largest, relative)
        print("jet order", n, "largest relative denominator variation", largest)
        assert largest < 0.02
    print("ALL PASS")


if __name__ == "__main__":
    main()
