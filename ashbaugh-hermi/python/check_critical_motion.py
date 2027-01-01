"""Codex. Gaussian half-line limit and moving interval diagnostics."""
from math import log, pi, sqrt

import numpy as np
from check_large_shakes import positive_rate, taut
from scipy.integrate import quad
from scipy.optimize import brentq
from scipy.signal import fftconvolve
from scipy.special import roots_legendre


def crossing(c, n, end):
    nodes, weights = roots_legendre(n)
    x = (nodes+1)*end/2
    w = np.sqrt(weights*end/2)
    kernel = np.exp(-(x[:, None]+x+2*c)**2/(4*pi))/(2*pi)
    return np.linalg.eigvalsh(w[:, None]*kernel*w)[-1]


def sampled_half(nu, steps, size):
    """Free propagation between wall checks, including both extreme phases.

    At critical amplitude the half-step map followed by reflection is
    symmetric. Spatial truncation and quadrature preclude rigorous bounds.
    """
    radius = 16.
    dx = 2*radius/size
    x = (np.arange(size)+.5)*dx-radius
    dt = pi/steps
    z = np.arange(1-size, size)*dx
    kernel = dx*np.exp(-z*z/(4*dt))/sqrt(4*pi*dt)
    centers = .5*sqrt(nu)*np.cos(dt*np.arange(steps+1))
    inside = np.abs(x-centers[:, None]) < .5*sqrt(nu)
    v = np.exp(-x*x/10)*inside[0]
    v /= np.linalg.norm(v)
    for _ in range(40):
        w = v.copy()
        for mask in inside[1:]:
            w = fftconvolve(w, kernel, mode='same')*mask
        norm = np.linalg.norm(w)
        w = w[::-1]/norm
        if np.linalg.norm(w-v) < 1e-9:
            return -log(norm)/pi
        v = w
    raise AssertionError("Power iteration failed")


def main():
    rates = []
    for c in (-2., -1., 0., 1., 2.):
        small = crossing(c, 48, 24)
        large = crossing(c, 96, 32)
        assert abs(small-large) < 1e-11 and 0 < large < 1
        if c == 0:
            assert sqrt(2/27) < large < 1/sqrt(4*pi)
        rates.append(-log(large)/pi)
        print('offset, norm, limiting rate', c, large, rates[-1])
    assert min(np.diff(rates)) > 0
    # Moderate frequencies only. A coarse time mesh misses the extrema.
    fine = []
    for nu in (30, 100, 300):
        vals = [positive_rate(.5, nu, k)/nu for k in (140, 200)]
        print('frequency, two meshes, limiting rate', nu, *vals, rates[2])
        assert min(vals) > rates[2] and abs(vals[1]-vals[0]) < .004
        fine.append(vals[-1])
    assert max(np.diff(fine)) < 0
    high = [sampled_half(19200, n, 1024) for n in (16, 64, 256)]
    print("Extreme phases retained at 19200, sampled rates", high)
    assert rates[2] < high[0] < high[1] < high[2]
    for a in (.501, .6, 1., 2.):
        theta = brentq(lambda s: a*(np.sin(s)-s*np.cos(s))-.5, 0, pi/2)
        energy = quad(lambda s: (a*np.cos(max(s, theta)))**2,
                      0, pi/2, points=[theta])[0]/(2*pi)
        assert abs(energy-taut(a, .5)) < 1e-11
    print('PASS')


if __name__ == '__main__':
    main()
