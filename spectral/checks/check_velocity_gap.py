"""Stress the sign-changing extension in notes/velocity-gap.md.

Compute outer Bloch lines independently at real energies. Test slope gap
separation, comparison of pairings and the scaled spatial integral used for
the sector bound. Individual slopes can have the wrong sign. Do not
propagate a decaying eigenvector across many periods: Z itself is periodic.
Finite samples give no universal constants.
"""

import lax3
import numpy as np
from scipy.integrate import solve_ivp, trapezoid

d = lax3.TWO_PI
c = 1/1024


def sample(amp, m, strength, energy, n):
    # w = exp(amp cos(d x)/d), a = w'/w. Its periodicity makes the bottom m.
    pot = (lambda x: 3*(amp*d*np.cos(d*x) - amp**2*np.sin(d*x)**2) - m,
           lambda x: -3*d*(amp*d*np.sin(d*x) + amp**2*np.sin(2*d*x)),
           lambda x: strength*np.cos(d*x+.4), lambda x: 0.)
    base = .25
    rho, jets = lax3.floquet(energy, base, pot)
    assert abs(rho[0]) > 1.001 and abs(rho[2]) < .999
    j = jets[:, [0, 2]] / jets[0, [0, 2]]
    b = lax3.lagrange_form(*j.T, pot[0](base))
    ell = abs(b)**(-.5)
    slope = j[1].real
    gap = slope[0]-slope[1]
    assert slope[0] >= -1.5*amp-1e-9 and slope[1] <= -1.5*amp+1e-9
    assert gap > 0 and abs(2*b.real-abs(j[1, 0]-j[1, 1])**2) < 1e-8
    x = np.linspace(0, c*ell, n)
    assert x[-1] < 1
    sol = solve_ivp(lax3.rhs, (base, base+x[-1]), j.ravel(), args=(-1j*energy, pot),
                    method="DOP853", rtol=2e-12, atol=1e-14, t_eval=base+x)
    assert sol.success
    u, v, _ = sol.y.reshape(3, 2, -1)
    Z = u[0]*u[1].conj()/b
    diff = np.subtract(*(v/u))
    assert np.min(abs(Z)) >= ell**2/4
    assert np.max(abs(2*Z.real - abs(diff*Z)**2))/ell**2 < 1e-8
    # In these short windows the stop is always at the right endpoint.
    assert np.max(abs(Z)) < 4*ell**2
    assert trapezoid(abs(diff), x) >= c**2/276
    integral = trapezoid(Z.real, x)/ell**3
    assert integral >= c**3/(32*276**2)
    return slope[0], gap, abs(b), integral


def main():
    energies = np.array([-2., -.05, -.001, 0., .002, .04, 1.])
    for args in ((.1, 0., 0.), (.4, 0., .7), (1., .25, 2.)):
        coarse, fine = [np.array([sample(*args, e, n) for e in energies]) for n in (65, 129)]
        left, gap, pair, integral = fine.T
        assert min(left) < 0
        assert np.max(abs(coarse[:, 3]/integral-1)) < 1e-6
        delta = abs(energies[:, None]-energies)
        separation = (delta / np.maximum.outer(gap, gap)**3).max()
        comparison = (pair[:, None]/(pair + delta**(2/3))).max()
        assert separation < 10 and comparison < 10 and integral.min() > c/100
        print(f"{args}: min Re rL={left.min():.5g}, separation={separation:.4g}, "
              f"comparison={comparison:.4g}, min sector integral={integral.min():.5g}")

    # Free case away from the pole: |b|=3|E|^(2/3), Re Z / |Z|=1/2.
    for e in (-1., .001):
        z = -1j*lax3.g0(e+0j)
        assert abs(z.real/abs(z)-.5) < 1e-12
        assert abs(3*abs(z)*abs(e)**(2/3)-1) < 1e-12
    print("ALL PASS")


if __name__ == "__main__":
    main()
