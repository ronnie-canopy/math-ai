"""IV, VIII, X and XI. Finite controls for notes/review-345, not proofs of limits."""
from fractions import Fraction as Q
from math import gcd, log, pi

import numpy as np
from numpy.polynomial.legendre import leggauss


def time_delay():
    # Dilation by 8 kills the fractional powers without changing the jump term.
    for count in range(1, 6):
        for order in range(1, 5):
            degrees = [j for j in range(-3*order+1, 3*count) if j % 3]
            weights = [Q(1)]
            for power in degrees:
                root = Q(2)**power
                weights = [(b-root*a)/(1-root)
                           for a, b in zip(weights+[0], [0]+weights, strict=True)]
            assert sum(weights) == 1
            assert sum(map(abs, weights)) < 100
            for j in degrees:
                assert sum(w*Q(2)**(j*l) for l, w in enumerate(weights)) == 0
            roots = list(range(1, count+1))
            for j in range(count+1):
                constant = sum(x**j for x in roots) if j else count-Q(2, 3)
                values = [constant+sum((m+4)*Q(2)**(m*l) for m in degrees if m < 3*j)
                          for l in range(len(weights))]
                assert sum(a*b for a, b in zip(weights, values, strict=True)) == constant


def incoming():
    import sympy as sp

    k, y = sp.symbols("k y", real=True, positive=True)
    z = (sp.sqrt(3)-sp.I)*k/2
    roots = [z, sp.I*k, -sp.conjugate(z)]
    basis = sp.Matrix([[r**j for r in roots] for j in range(3)])
    X = sp.Matrix([[0, 0, 0], [1, 0, 0], [0, 1, 0]])
    image = basis.inv()*X*basis[:, 0]
    for j, r in enumerate(roots):
        assert sp.simplify(image[j]-(z+r)/(3*r**2)) == 0
        assert sp.simplify(image[j]) != 0
    flux = sp.Matrix([[0, 0, 1], [0, -1, 0], [1, 0, 0]])
    for line in (sp.Matrix([1, sp.I*y, y**2/2]), sp.Matrix([0, 0, 1])):
        assert sp.diag(1, -1, 1)*line.conjugate() == line
        assert (line.H*flux*line)[0] == 0
    zero = sp.Matrix([1, 1, sp.Rational(1, 2)])
    assert (zero.T*flux*sp.diag(1, -1, 1)*zero)[0] == 2


def concentration():
    u, w = leggauss(60)
    for length in (1, 2, 4):
        x = u*length/2
        for h in (.5, .1, .01, .001):
            mat = np.exp(1j*np.outer(x, h*u))*np.sqrt(np.outer(w, w)*length*h/(4*pi))
            values = np.linalg.svd(mat, compute_uv=False)**2
            if h == .001:
                assert abs(values[1]/(h**3*length**3/(36*pi))-1) < 1e-5
            for m in (1, 2):
                bound = np.exp(2*length)*(length*h**3)**(2*m)/((2*m-1)*2*m)
                assert sum(values[3*m:]) <= bound+1e-29


def returns():
    # W=x^(-1/2) on (0,1) has quadratic distribution tail.
    # Truncated Fourier transform on the torus, tested at arbitrary shifts.
    size = 8192
    x = (np.arange(size)+.5)/size
    w = x**(-.5)
    signal = np.fft.fft(w*np.exp(29j*x*x))/size
    for t in (2, 4, 8, 16, 32):
        low = np.mean(w**2*(w <= t))
        high = np.mean(w*(w > t))
        assert abs(low-2*log(t)) < .002
        assert high <= 2/t
        for shift in (-55, 0, 100):
            mass = sum(abs(signal[(np.arange(t)+shift) % size])**2)
            assert mass <= 2*low+2*t*high**2


def visits():
    # Exact intersections of interval trains and their gcd bound.
    for n in range(2, 27):
        for m in range(1, n):
            a, b = Q(1, 5*m), Q(1, 7*n)
            overlap = Q(0)
            for i in range(m):
                for j in range(n):
                    x = abs(Q(i, m)-Q(j, n))
                    overlap += max(0, min(2*b, a+b-min(x, 1-x)))
            assert abs(overlap-4*a*b*m*n) <= 4*gcd(m, n)*b
    # Numerator gcd differs from gcd with the denominator.
    assert gcd(6, 9) == 3 and gcd(6, 9, 11) == 1


if __name__ == "__main__":
    incoming()
    time_delay()
    concentration()
    returns()
    visits()
    print("PASS IV, VIII, X and XI controls")
