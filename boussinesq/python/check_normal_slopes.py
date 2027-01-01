"""VII.4.7–8: normal derivatives and multiplicity.

The measure in the jump is Delta s (not Delta s / (2*pi)). Test a uniform
line density plus off-axis sources accumulating at the axis, the free odd
symbols, and fifth-order periodic coefficients via monodromy versus flux.
Differences of ordered exponents at a repeated zero require sorting anew
on each side. In the periodic tests the noncentral multipliers stay separated
from the unit circle, so the fast partial sum has zero jump.
"""

import numpy as np
from check_odd_order import symmetric_operator, trig


def potential():
    # s(z) = (2*pi)^-1 int_{-1}^1 log|z-x|dx plus normalized point masses.
    # Fix E=0. At z=ih the line part has increment given by direct integration.
    # Point masses lie on both sides at ratios x/abs(y) bounded away from 0.
    eta = (-0.5)**np.arange(1, 61)
    x = 0.7*abs(eta)
    mass = eta**2
    off = -np.sum(mass*eta/(x*x+eta*eta))/(2*np.pi)

    def slope(h):
        line = np.log1p(h*h)/abs(h) + 2*np.arctan(1/abs(h))
        atoms = 0.5*np.log1p(h*(h-2*eta)/(x*x+eta*eta))/abs(h)
        return (line + mass@atoms)/(2*np.pi)

    for h in (1.e-4, 1.e-6, 1.e-8):
        err = max(abs(slope(sign*h)-(0.5+sign*off)) for sign in (1, -1))
        assert err < 2*h, err
        print(f"h={h:.0e}: two normal slopes {slope(h):.9f}, {slope(-h):.9f}, error {err:.2e}")
    assert abs(slope(h)+slope(-h)-1) < 4*h


def free():
    # H=i d^n. The root through the imaginary axis has derivative
    # 1/(n*r^(n-1)) with sign determined by n modulo four.
    for n in (3, 5, 7, 9):
        k = n//2
        for energy in (-2., 1.):
            def rates(h, n=n, energy=energy):
                roots = np.exp((np.log(complex(h, -energy))+2j*np.pi*np.arange(n))/n)
                return np.sort(roots.real)[::-1]

            h = 1.e-5
            d = (rates(h)-rates(0.))/h
            want = (-1)**k/(n*abs(energy)**((n-1)/n))
            assert abs(d[k]-want) < 2.e-9
            assert abs(sum(d[:k])-sum(d[k+1:])) < 2.e-5
            assert np.max(abs(rates(h)+rates(-h)[::-1])) < 1.e-13
    print("Free symbols, orders 3, 5, 7, 9, both energy signs: PASS")


def periodic():
    # Small smooth periodic perturbation of -k^5+5k^3-4k.
    op = symmetric_operator(5, {3: trig(5., []), 1: trig(4., [])},
                            {0: trig(0., [(0.4, 1, "cos"), (0.15, 2, "sin")])})
    grid = np.linspace(0., 1., 129)
    for energy, r in ((0.3, 0), (2.5, 1), (10., 2)):
        vals, jets, _ = op.floquet(energy, 0.)
        base = np.log(abs(vals))
        active = abs(base) < 1.e-8
        assert active.sum() == 5-2*r
        vectors = jets[:, active]
        orbit = op.transfer(energy, 0., 1., vectors, t_eval=grid)[0]
        weight = np.mean(abs(orbit[:, :-1])**2, axis=1)
        flux = np.diag(vectors.conj().T @ op.bmatrix(0.) @ vectors).real
        predicted = np.sort(weight/flux)[::-1]
        h = 2.e-5
        up, down = (np.log(abs(op.floquet(energy+sign*1j*h, 0.)[0])) for sign in (1, -1))
        assert np.max(abs(up+down[::-1])) < 1.e-9
        slopes = (up-base)/h
        central = slopes[r:5-r]
        assert sum(up > 0) == 3
        assert np.all(central[:3-r] > 0) and np.all(central[3-r:] < 0)
        error = np.max(abs(central-predicted))
        jump = sum((up[:r]+down[:r]-2*base[:r])/h)
        balance = abs(2*sum(slopes[:3])-sum(abs(central))-jump)
        print(f"E={energy}: central slopes {central}, flux error {error:.2e}, jump {jump:.2e}")
        assert abs(2*sum(slopes[:3])-sum(abs(predicted))) < 1.e-4
        assert error < 2.e-6 and abs(jump) < 5.e-5 and balance < 2.e-5


def main():
    potential()
    free()
    periodic()
    print("ALL PASS")


if __name__ == "__main__":
    main()
