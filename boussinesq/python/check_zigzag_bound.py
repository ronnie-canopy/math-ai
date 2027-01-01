"""#271. Interlacing, comparison cubic, and orientation at infinity."""
from fractions import Fraction as Q
from math import prod
from random import Random

import numpy as np
import sympy as sp


def expansion():
    t, r, c, e, h = sp.symbols('t r c e h')
    f = 1/t+r**2*t+c*t**2/3
    assert sp.series(f**3-3*r**2*f-t**-3, t, 0, 1).removeO().expand() == c
    # theta = -(1+e*t^2+...) d kappa. Lower semicircle runs from -R to R.
    assert (-(1+e*t*t)*f).expand().coeff(t, 1) == -r**2-e
    assert (-(1+e*t*t+h*t**3)*f**2).expand().coeff(t, 1) == -2*c/3-h


def comparison(bands):
    centers = [(a+b)/2 for a, b in bands]
    zeros, poles = centers[::2], centers[1::2]

    def ratio(x):
        return prod(x-t for t in zeros)/prod(x-t for t in poles)

    for p in poles:
        residue = prod(p-t for t in zeros)/prod(p-t for t in poles if t != p)
        assert residue < 0
    values = [(ratio(a), ratio(b)) for a, b in bands]
    d = min(abs(z) for pair in values for z in pair)
    assert d >= min(b-a for a, b in bands)/2
    for i, (a, b) in enumerate(values):
        assert (-1)**i*a <= -d and (-1)**i*b >= d
    # Away from the cut the upper-input lower root matches one of two
    # lower-input lower roots. Track these by the sign of their real part.
    for i in range(len(bands)+1):
        x = (bands[i-1][1]+bands[i][0])/2 if 0 < i < len(bands) else (
            bands[0][0]-1 if i == 0 else bands[-1][1]+1)
        v = float(2*ratio(x)/d)
        assert abs(v) > 2
        roots = np.roots([1, 0, -3, -v])
        root = roots[np.argmin(roots.imag)]
        assert root.imag < 0 and (-1)**i*root.real > 0
        for sign in [-1, 1]:
            roots = np.roots([1, 0, -3, -v-sign*1j*1e-7])
            lower = roots[roots.imag < 0]
            assert len(lower) == (1 if sign == 1 else 2)
            assert min(abs(lower-root)) < 1e-4
            if sign == -1:
                assert lower[0].real*lower[1].real < 0
    return len(bands)+1


def main():
    expansion()
    rng = Random(270)
    total = 0
    for n in range(1, 14, 2):
        for _ in range(30):
            ends = sorted(Q(x) for x in rng.sample(range(-500, 501), 2*n))
            total += comparison(list(zip(ends[::2], ends[1::2], strict=True)))
    print('ALL PASS Laurent coefficient, 210 rational configurations and', total, 'gap gluings')


if __name__ == '__main__':
    main()
