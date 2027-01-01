"""Cheapest direction of motion in a square or cube, for a path near a*cos(2 pi s).

Prepared for Lotfi Hermi. Floating point evidence, no certified error bound.
The cost of a box splits over its axes, so the cost of direction e in a cube of
side D is the sum of C_D(a e_k). Uses the positive kernels of check_cosine_map.
"""
from concurrent.futures import ThreadPoolExecutor
from math import pi

import numpy as np
from check_cosine_map import STEPS, log_mass
from check_finite_motion import matrices
from check_scaled_motion import scaled
from scipy.linalg import eigh
from scipy.optimize import brentq


def costs(D, amplitudes, n):
    base = log_mass(D, 0., n)
    return np.array([base-log_mass(D, a, n) for a in amplitudes])


def quartic(D, n=110, h=.2):
    """Coefficient of a^4 in C, from four amplitudes."""
    a = h*np.arange(1, 5)
    return np.linalg.solve(a[:, None]**(2*np.arange(1, 5)), costs(D, a, n))[1]


def harmonic_quartic(D, k, n=130, h=.2):
    """The a^4 coefficient for a polygon through 32 points of cos(2 pi k s)."""
    jumps = np.diff(np.cos(2*pi*k*np.arange(STEPS+1)/STEPS))
    a = h/k*np.arange(1, 5)
    base = log_mass(D, 0., n)
    c = [base-log_mass(D, x, n, jumps) for x in a]
    return np.linalg.solve(a[:, None]**(2*np.arange(1, 5)), c)[1]


def level_check():
    """Quadratic and quartic coefficients of the ground level of -u''+vx."""
    exact = (pi**2-15)/(48*pi**4), (pi**4-210*pi**2+1980)/(2304*pi**10)
    gamma, x = matrices(60)
    v = np.array([4., 6., 8., 10.])
    low = [eigh(np.diag(gamma)+s*x, eigvals_only=True, subset_by_index=[0, 0])[0] for s in v]
    fit = np.linalg.solve(v[:, None]**(2*np.arange(1, 5)), low)
    np.testing.assert_allclose(fit[:2], exact, rtol=2e-3)
    print('Ground level coefficients', exact, 'fit', fit[:2])


def narrow_check():
    """The a^4 coefficient over D^10 for bounded acceleration, against its limit."""
    q = -2*pi**2*np.cos(2*pi*(np.arange(32)+.5)/32)
    data = matrices(40)
    limit = (pi**4-210*pi**2+1980)/(2304*pi**10)*np.mean(q**4)
    for D in (.4, .2, .1):
        lam = np.array([.2, .3, .4, .5])
        values = [scaled(data, D, x, q)[0] for x in lam]
        fit = -np.linalg.solve(lam[:, None]**(2*np.arange(1, 5)), values)[1]
        print('Side', D, ' coefficient/D^10 over its limit', fit/limit)
    np.testing.assert_allclose(fit, limit, rtol=.01)


def best_angle(point):
    """Best angle in degrees in a square, and its saving over the axis."""
    D, a = point
    angles = np.linspace(0, 45, 16)
    c = costs(D, a*np.cos(np.radians(angles)), 90)+costs(D, a*np.sin(np.radians(angles)), 90)
    i = int(np.argmin(c))
    return angles[i], c[0]-c[i], c[-1]-c[0]


def main():
    level_check()
    narrow_check()
    with ThreadPoolExecutor(4) as pool:
        lengths = (.7, 1, 2, 3, 3.3, 3.6, 4, 6, 10)
        print('a^4 coefficient', dict(zip(lengths, np.round(list(pool.map(quartic, lengths)), 7))))
        root = [brentq(lambda D: quartic(D, n, h), 3, 4, xtol=1e-7)
                for n, h in ((90, .2), (120, .15))]
        print('Sign change at side', root)
        np.testing.assert_allclose(*root, rtol=1e-3)
        lengths = (1.2, 1.6, 2, 2.4, 2.8, 3.3, 4, 6, 9)
        for k in (1, 2, 3):
            values = np.array(list(pool.map(lambda D: harmonic_quartic(D, k), lengths)))
            again = np.array(list(pool.map(lambda D: harmonic_quartic(D, k, 170, .14), lengths)))
            flips = np.flatnonzero(np.diff(np.sign(values)))
            clear = abs(values) > .01*abs(values).max()
            if len(flips) != 1 or values[0] < 0 or np.any((values*again < 0) & clear):
                raise ArithmeticError('Unexpected sign pattern')
            root = [brentq(lambda D: harmonic_quartic(D, k, n, h), 1.8, 3.6, xtol=1e-6)
                    for n, h in ((130, .2), (170, .14))]
            print('Harmonic', k, ' positive then negative, sign change at side', root)
        grid = [(D, a) for D in (1., 2., 3., 4., 6., 8.) for a in (.5, 1, 2, 3, 4, 6)]
        found = list(pool.map(best_angle, grid))
    print('Square: best angle in degrees, and cost(diagonal)-cost(axis)')
    for (D, a), (angle, _, diff) in zip(grid, found):
        print(f'  side {D:3.0f}  a {a:4.1f}  angle {angle:4.0f}  difference {diff: .3e}')


if __name__ == '__main__':
    main()
