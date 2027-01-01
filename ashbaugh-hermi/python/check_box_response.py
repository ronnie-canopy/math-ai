"""Floating point check of the product identity on finite spectral truncations.
For Lotfi Hermi. Requires NumPy. Tensor product cutoffs preserve the identity
but a finite truncation need not satisfy the infinite vertex sum rule.
"""
from math import pi

import numpy as np


def interval(length, n):
    k = np.arange(1, n+1, dtype=float)
    i, j = k[:, None], k[None, :]
    position = np.eye(n)*length/2
    odd = (i+j) % 2 == 1
    position[odd] = (-8*length/pi**2)*(i*j)[odd]/((i*i-j*j)[odd]**2)
    return (k*pi/length)**2, position


def response(spectrum, t, nu):
    energy, x = spectrum
    p = np.exp(-t*(energy-energy.min()))
    p /= p.sum()
    gap = energy[None, :]-energy[:, None]
    return np.sum((p[:, None]-p[None, :])*gap*x**2*gap**2/(gap**2+nu**2))/2


def check(lengths, direction, n):
    modes = [interval(length, n) for length in lengths]
    e = np.asarray(direction)/np.linalg.norm(direction)
    energy, x = np.zeros(1), np.zeros((1, 1))
    for u, (level, pos) in zip(e, modes):
        x = np.kron(x, np.eye(n))+u*np.kron(np.eye(len(energy)), pos)
        energy = (energy[:, None]+level[None, :]).ravel()
    errors = []
    for t in (.002, .05, .4, 2.):
        for harmonic in (1, 3, 11):
            nu = 2*pi*harmonic/t
            direct = response((energy, x), t, nu)
            factored = sum(u*u*response(mode, t, nu) for u, mode in zip(e, modes))
            np.testing.assert_allclose(direct, factored, rtol=2e-12, atol=2e-15)
            errors.append(abs(direct-factored))
    return errors


def check_length_derivative():
    """Check the cold regime derivative against a centered length difference.

    Use the saved fraction for small x to avoid cancellation. This switch
    uses the infinite mass identity, so finite differences use the same branch.
    """
    from fractions import Fraction as Q
    from math import factorial
    if not __debug__:
        raise RuntimeError("Enable assertions")
    assert sum(Q(6**k, factorial(k)) for k in range(20)) > 400
    q = Q(1, 400)
    assert 64*2*q/(1-8*q) < Q(33, 100) < (1-q)**2/3
    assert 4*q*(5+3/(1-q)) < 2
    assert Q(8, 3)*(1+Q(2, 3)) < 5
    a = np.arange(1, 13, dtype=float)[:, None]
    b = a + np.arange(1, 4096, 2)
    d = b**2-a**2
    c = 64*a**2*b**2/(pi**2*d**3)
    count = 0
    for alpha in (2., 2.001, 2.4, 3., 5., 10., 50.):
        for x in np.r_[np.geomspace(.001, 1e5, 48), 3., 3.001]:
            def value(h):
                z = alpha*np.exp(-2*h)
                y = x*np.exp(2*h)
                ra = np.exp(-z*(a**2-1))
                rb = np.exp(-z*(b**2-1))
                mass = ra.sum()
                mu = ((a**2-1)*ra).sum()/mass
                p = c*(ra-rb)/mass
                dp = 2*z*c*((a**2-1-mu)*ra-(b**2-1-mu)*rb)/mass
                f = d**2/(d**2+y**2)
                loss = y**2/(d**2+y**2)
                test = -loss if x <= 3 else f
                return (p*test).sum(), (dp*test-4*p*f*loss).sum()
            h = 1e-5
            deriv = value(0)[1]
            assert deriv < 0
            diff = (value(h)[0]-value(-h)[0])/(2*h)
            np.testing.assert_allclose(deriv, diff, rtol=2e-8, atol=0)
            count += 1
    print(f'{count} cold-regime derivative checks passed')


def search_warm():
    """Explore the unproved regime with two edge cutoffs. No error certification."""
    largest = -np.inf
    for alpha in np.geomspace(.001, 1.999, 32):
        values = []
        for cutoff in (1024, 2048):
            a = np.arange(1, 2+int(np.sqrt(48/alpha)), dtype=float)[:, None]
            b = a+np.arange(1, cutoff, 2)
            d = b*b-a*a
            c = 64*a*a*b*b/(pi**2*d**3)
            ra = np.exp(-alpha*(a*a-1))
            rb = np.exp(-alpha*(b*b-1))
            mass = ra.sum()
            mu = ((a*a-1)*ra).sum()/mass
            p = c*(ra-rb)/mass
            dp = 2*alpha*c*((a*a-1-mu)*ra-(b*b-1-mu)*rb)/mass
            derivs = []
            for x in np.geomspace(.03, 1e4, 36):
                f = d**2/(d**2+x**2)
                loss = x**2/(d**2+x**2)
                derivs.append((dp*(-loss if x <= 3 else f)-4*p*loss*f).sum())
            values.append(np.array(derivs))
        largest = max(largest, values[-1].max())
        if np.any(values[-1] >= 0) or np.any(abs(values[0]-values[1]) > .01*abs(values[-1])):
            raise ArithmeticError(f'Review sign or cutoff sensitivity at alpha={alpha}')
    print(f'1152 exploratory warm checks, largest derivative {largest:.6g}')


if __name__ == '__main__':
    errors = []
    for lengths, n in [((1, 1), 18), ((1, 1.7), 18), ((1, 1, 1), 7), ((1, 1.2, 2), 7)]:
        for direction in [(1,)+(0,)*(len(lengths)-1), (2, -3, 4)[:len(lengths)]]:
            errors.extend(check(lengths, direction, n))
    print(f'{len(errors)} product checks passed, max absolute error {max(errors):.3g}')
    check_length_derivative()
    search_warm()
