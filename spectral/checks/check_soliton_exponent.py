"""III.4.15. Evaluate the real Thouless correction in two ways.

Compare the signed mass-minus-wave logarithmic integral with the proposed
one-dimensional root formula. Integrate the real wave variable directly,
splitting at the real cubic root even when the root is negative or zero.
Test one atom as a Poisson identity, then uniform and triangular laws,
including endpoint and interior singularities. These formulas concern
the limiting measure and cannot check convergence of random transfers.
"""

import numpy as np
from scipy.integrate import quad


def integrate(func, lo, hi, split):
    args = {"epsabs": 2.e-11, "epsrel": 2.e-11, "limit": 250}
    if lo < split < hi:
        return quad(func, lo, split, **args)[0]+quad(func, split, hi, **args)[0]
    return quad(func, lo, hi, **args)[0]


def compare(energy, density):
    if density is None:
        # A single fixed atom has a closed-form Poisson correction.
        nodes, weights = np.array([1.37]), np.array([1.])

        def average(func):
            return func(nodes[0])
    else:
        grid, weights = np.polynomial.legendre.leggauss(48)
        nodes = 1.5+grid/2
        weights *= density(nodes)/2

        def average(func):
            return integrate(lambda t: func(t)*density(t), 1., 2., energy)

    poles = np.cbrt(nodes)*np.exp(2j*np.pi/3)

    def wave(k):
        kernel = np.dot(weights, poles.imag/abs(k-poles)**2)/np.pi
        return kernel*np.log(abs(k**3-energy))

    atom_log = average(lambda t: np.log(abs(t-energy)))
    direct = atom_log-integrate(wave, -np.inf, np.inf, np.cbrt(energy))
    root = abs(energy)**(1/3)*np.exp(1j*np.pi*(2 if energy > 0 else 1)/3)

    def correction(t):
        pole = np.cbrt(t)*np.exp(2j*np.pi/3)
        return np.log(abs(pole-root)/abs(pole-root.conjugate()))

    predicted = average(correction)
    assert abs(direct-predicted) < 2.e-8, (energy, direct, predicted)
    if density is not None:
        gamma = np.sqrt(3)*abs(np.cbrt(energy))/2+predicted/36
        assert gamma > 0 if energy else abs(gamma) < 1.e-12
    return abs(direct-predicted)


def main():
    for label, density in (("one pole", None), ("uniform", lambda t: 1.),
                           ("triangular", lambda t: 2*(t-1))):
        errors = [compare(e, density) for e in (-8., -1.2, -.125, 0., .125, 1., 1.5, 2., 8.)]
        print(f"{label}: 9 energies, max discrepancy {max(errors):.3g}")
    print("ALL PASS")


if __name__ == "__main__":
    main()
