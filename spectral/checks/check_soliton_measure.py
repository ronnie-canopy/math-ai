"""Part VII.2.16-17. Quantile packing and a discontinuous exponent.

Check counts and pair costs for Lebesgue and Cantor quantiles. For uniform
spikes accumulating at 1, compare analytic log averages with quadrature
and evaluate the full exponent drop at selected centres. Work with log
radii, never form a microscopic endpoint by adding the radius to a centre.
Finite tests cannot check ergodicity or the characterization theorem.
"""

from itertools import pairwise

import numpy as np
from scipy.integrate import quad
from scipy.special import xlogy


def cantor(x):
    # Truncate the binary-to-ternary quantile after 42 digits.
    y = np.ones_like(x)
    for j in range(1, 43):
        bit = np.floor(2*x)
        x = 2*x-bit
        y += (2/3**j)*bit
    return y


def packing():
    alpha = (np.sqrt(5)-1)/2
    worst = 0.
    for d in (1, 2, 8, 55, 233, 987):
        for theta in (0., .125, .731, .9999991):
            phase = (theta+alpha*np.arange(-d, d+1)) % 1
            for e in (1+phase, cantor(phase)):
                # The quantile preimage contains the centre. Test all
                # distinct distance cutoffs, allowing ties in either order.
                order = np.argsort(abs(e-e[d]))
                assert order[0] == d
                span = np.maximum.accumulate(phase[order])-np.minimum.accumulate(phase[order])
                assert np.all(np.arange(2*d+1) <= 6*d*span+1.e-9)
                k = np.cbrt(e)*np.exp(2j*np.pi/3)
                z = k[order[1:]]
                cost = 2*np.log(abs((z-k[d].conjugate())/(z-k[d]))).sum()
                comparison = 2*np.log(15/abs(e[order[1:]]-e[d])).sum()
                assert 0 < cost <= comparison
                worst = max(worst, cost/d)
    print(f"quantiles: largest sampled log pair sum / D = {worst:.6f}")


def mean_log(distance, log_radius):
    """Mean of log|distance + radius*u| for -1 < u < 1."""
    if not distance:
        return log_radius-1
    ratio = np.exp(log_radius-np.log(abs(distance)))
    if ratio < 1.e-4:
        return np.log(abs(distance))-ratio**2/6
    return np.log(abs(distance)) + (
        xlogy(1+ratio, 1+ratio)-xlogy(1-ratio, abs(1-ratio)))/(2*ratio)-1


def spikes():
    err = 0.
    for d in (0., .025, .1, .4, 1.):
        direct = quad(lambda u, d=d: np.log(abs(d+.1*u))/2, -1., 1.,
                      points=[-10*d] if d <= .1 else [], epsabs=1.e-12)[0]
        err = max(err, abs(direct-mean_log(d, np.log(.1))))
    assert err < 1.e-11
    # Centres 1+2^-n, disjoint neighbourhoods of radius 2^(-n-3).
    # Integrate the smooth part of the root formula by Gauss quadrature.
    grid, weights = np.polynomial.legendre.leggauss(48)
    intervals = [(1+2.**(-n), 4.**(-n-1)) for n in range(1, 41)]
    masses = [(x, m, -1/m) for x, m in intervals]
    masses.append((1.5, 1-sum(m for x, m in intervals), np.log(.5)))
    spacing = 128.

    def gamma(e):
        a = np.cbrt(e)
        val = 0.
        for x, m, lr in masses:
            r = np.cbrt(x+np.exp(lr)*grid)
            smooth = 1.5*np.log(a*a+a*r+r*r)
            val += m*(mean_log(e-x, lr)-weights@smooth/2)
        return np.sqrt(3)*a/2+val/spacing

    drops = []
    for n in (3, 8, 16, 24, 32):
        x, m, lr = masses[n-1]
        assert lr < np.log(2.**(-n-4)) and m*np.log(2.**(n+4)) <= 2.**(-n)
        assert abs(m*(-lr)-1) < 1.e-14
        drops.append(spacing*(gamma(1.)-gamma(x)))
    print(f"log integral error {err:.3g}, scaled drops", np.array(drops))
    assert abs(drops[-1]-1) < 2.e-8
    assert all(abs(u-1) > abs(v-1) for u, v in pairwise(drops))


def thin_cantor():
    # Exact endpoint arithmetic for lengths 2^(-2n(n+1)).
    from fractions import Fraction

    cells = [(Fraction(1), Fraction(2))]
    for n in range(1, 12):
        size = Fraction(1, 2**(2*n*(n+1)))
        cells = [child for a, b in cells for child in ((a, a+size), (b-size, b))]
        assert all(c-a > 2*size for (_, a), (c, _) in pairwise(cells))
        assert sum(b-a for a, b in cells) == 2**n*size
    print("exact Cantor gaps through level 11")


def main():
    thin_cantor()
    packing()
    spikes()
    print("ALL PASS")


if __name__ == "__main__":
    main()
