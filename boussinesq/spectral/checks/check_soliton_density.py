"""VIII.2.2. Compare finite soliton weights with the Cauchy Gram solve in V.3.3.

Test the one-soliton closed form, the diagonal resolvent by real quadrature
and the cubic eigen-equation by finite differences. Subtract the filled
reference configuration before exponentiation. A raw determinant or raw
occupation difference is unstable far from the centre. Truncations check
normalization, shifts and analyticity formulas, not the infinite-volume proof.
"""

from itertools import product

import numpy as np
from lax3 import g0, zeta_plus
from scipy.integrate import quad
from scipy.special import softmax

ALPHA = (np.sqrt(5)-1)/2


def model(ids, phase, spacing):
    ids = np.asarray(ids)
    k = np.cbrt(1+(phase+ids*ALPHA) % 1)*np.exp(2j*np.pi/3)
    pair = np.abs((k[:, None]-k)/(k[:, None]-k.conj()))**2
    np.fill_diagonal(pair, 1)
    log_r = np.triu(-np.log(pair), 1)
    log_c = np.log(2*k.imag) + 2*k.imag*spacing*ids + log_r.sum(axis=1)
    states = np.array(list(product((0., 1.), repeat=len(ids))))
    inversions = np.sum((states @ log_r)*(1-states), axis=1)
    delta = states-(ids > 0)
    slopes = delta @ (-2*k.imag)
    offsets = inversions + delta @ (2*k.imag*spacing*ids)

    def masses(x):
        prob = softmax(offsets+x*slopes)
        return (prob*(prob @ slopes-slopes)) @ delta

    return k, np.exp(log_c), masses


def gram(k, c, x):
    e = np.exp(1j*k*x)
    matrix = np.diag(1/c) + 1j*np.outer(e, e.conj())/(k[:, None]-k.conj())
    h = np.linalg.solve(matrix, e)
    de = 1j*k*e
    dh = np.linalg.solve(matrix, de+e*np.vdot(e, h))
    q = -3*(np.vdot(de, h)+np.vdot(e, dh)).real
    p = -3*(np.vdot(k*de, h)+np.vdot(k*e, dh)).real
    return h/np.sqrt(c), q, p, h*e.conj()


def spectral(k, residues, weights, z):
    root = -1j*zeta_plus(z)

    def psi(a):
        return 1-1j*np.sum(residues/(a-k.conj()))

    green = g0(z)*psi(root)*psi(root.conjugate()).conjugate()

    def integrand(t):
        r = 1-np.sum(2*k.imag*weights/abs(t-k)**2)
        assert abs(r-abs(psi(t))**2) < 2.e-9
        return r/(t**3-z)/(2*np.pi)

    wave = quad(integrand, -np.inf, np.inf, complex_func=True,
                epsabs=1.e-11, epsrel=1.e-11)[0]
    return abs(green-wave-np.sum(weights/(k**3-z)))


def main():
    k, _, mass = model([0], .23, 36.)
    for x in (-1., 0., .4):
        assert abs(mass(x)[0]-k.imag[0]/(2*np.cosh(k.imag[0]*x)**2)) < 1.e-14
    k, c, mass = model([-1, 0, 1], .23, 4.)
    err = 0.
    for x in (-3.1, -.6, .35, 3.7):
        h, q, p, res = gram(k, c, x)
        w = mass(x)
        err = max(err, max(abs(abs(h)**2-w)), abs(q-6*k.imag@w),
                  abs(p-6*(k.real*k.imag)@w), spectral(k, res, w, .7+.8j))
    print(f"Gram, coefficients, Green max error {err:.3g}")
    assert err < 2.e-8

    x, step = -.3, .004
    vals = np.array([gram(k, c, x+j*step)[0] for j in range(-3, 4)])
    first = np.array([0, 1, -8, 0, 8, -1, 0])/(12*step)
    third = np.array([1, -8, 13, 0, -13, 8, -1])/(8*step**3)
    qvals = np.array([6*k.imag@mass(x+j*step) for j in range(-3, 4)])
    p = 6*(k.real*k.imag)@mass(x)
    residual = 1j*(third@vals+qvals[3]*(first@vals)+.5*(first@qvals)*vals[3])-(p+k**3)*vals[3]
    print(f"cubic residual {max(abs(residual)):.3g}")
    assert max(abs(residual)) < 3.e-6

    for phase in (.23, .57, .96):
        ids = np.arange(-4, 5)
        _, _, mass = model(ids, phase, 36.)
        _, _, shifted = model(ids-1, phase+ALPHA, 36.)
        assert max(abs(mass(35.6)-shifted(-.4))) < 1.e-12
        total = quad(lambda t, mass=mass: mass(t)[4], -18, 18, epsabs=1.e-11)[0]
        assert abs(total-1) < 1.e-11
    # Average directly over a centred cell and phase. Midpoint integration
    # in phase is exact for the central energy and second order for the wave.
    atom = wave_loss = 0.
    for phase in (np.arange(48)+.5)/48:
        k, _, mass = model(np.arange(-2, 3), phase, 36.)
        energy = (k**3).real
        kernel = 2*k.imag/abs(1-k)**2
        atom += quad(lambda x, m=mass, e=energy: m(x)@e, -18, 18)[0]/(36*48)
        wave_loss += quad(lambda x, m=mass, p=kernel: m(x)@p, -18, 18)[0]/(36*48)
    target = quad(lambda e: np.sqrt(3)*e**(1/3)/(1+e**(1/3)+e**(2/3)), 1, 2)[0]/36
    print(f"averaged atom first moment {atom:.9f}, wave correction {wave_loss:.9f} vs {target:.9f}")
    assert abs(atom-1.5/36) < 1.e-10 and abs(wave_loss-target) < 2.e-7
    # A closer spacing stresses cancellation and the sign of the pair shift.
    _, _, small = model(np.arange(-3, 4), .31, 6.)
    _, _, large = model(np.arange(-5, 6), .31, 6.)
    diff = max(abs(small(x)[3]-large(x)[5]) for x in (-1., 0., 1.))
    print(f"central mass, truncation 7 vs 11: {diff:.3g}")
    assert diff < 1.e-8
    print('ALL PASS')


if __name__ == '__main__':
    main()
