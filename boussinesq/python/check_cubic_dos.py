"""Cubic density from flux. Compare the sum of reciprocal speeds with
the derivative of each unit Floquet phase and the phase-averaged diagonal
Green function. Use free, constant and smooth nonconstant cells. Follow
multipliers by proximity, since three moduli can all be one.
"""

import numpy as np
from check_thouless_real import periodic_pot
from lax3 import b_matrix, constant, g0, green_monodromy, monodromy, rhs
from scipy.integrate import solve_ivp


def compare(pot, e, number):
    multipliers, states = np.linalg.eig(monodromy(e, 0, pot))
    center = abs(abs(multipliers)-1) < 1e-8
    assert center.sum() == number
    h = 1e-4
    shifts = [np.linalg.eigvals(monodromy(e+t, 0, pot)) for t in (-h, h)]
    nodes, weights = np.polynomial.legendre.leggauss(20)
    speed_sum = 0.
    for a, jet in zip(multipliers[center], states[:, center].T, strict=True):
        left, right = (v[np.argmin(abs(v-a))] for v in shifts)
        slope = np.angle(right/left)/(2*h)
        samples = solve_ivp(rhs, (0., 1.), jet, args=(-1j*e, pot), t_eval=(nodes+1)/2,
                            rtol=1e-12, atol=1e-14, method="DOP853")
        mass = weights @ abs(samples.y[0])**2 / 2
        flux = (jet.conj() @ b_matrix(pot[0](0.)) @ jet).real
        assert abs(slope + mass/flux) < 1e-7
        speed_sum += mass/abs(flux)
    green = [sum(w*green_monodromy(e+1j*t, x, pot).imag for w, x in zip(weights, (nodes+1)/2, strict=True))
             for t in (1e-4, 2e-4)]
    error = abs(speed_sum - (2*green[0]-green[1]))
    print(f"E={e}, {number} channels, sum 1/v = {speed_sum:.9g}, error {error:.3g}")
    assert error < 1e-7


def main() -> None:
    for e in (1., -8.):
        assert abs(2*g0(e).imag - abs(e)**(-2/3)/3) < 1e-13
        compare(constant(), e, 1)
    for pot in (constant(12.), periodic_pot(0.3, 12.)):
        for e, n in ((2., 3), (9., 3), (25., 1)):
            compare(pot, e, n)
    print("ALL PASS")


if __name__ == "__main__":
    main()
