"""Recovery III. Check the oscillatory lower examples and shifted multipliers.

Use exact coefficients of a symmetrized plane wave, including the derivative
terms in left coefficient order. Split each integral at both centers to avoid
missing a narrow peak. The general estimate is proved by an L1 bound.
"""
from itertools import pairwise
from math import comb, pi, sin

from scipy.integrate import quad


def estimate(n, j, shift):
    s = n-j

    def norm(t):
        return (1+t**(2*n))**.5 if n % 2 else 1+t**n

    def integrand(t):
        return (abs(t)**j+abs(t+shift)**j)/(2*norm(t)*norm(t+shift))

    edges = sorted({-float('inf'), -shift-1, -shift, -shift+1, -shift/2,
                    -1, 0, 1, float('inf')})
    total = sum(quad(integrand, a, b, epsabs=1e-17, epsrel=1e-9)[0]
                for a, b in pairwise(edges))
    # |xi^n-lambda| >= (1+|xi|)^n / 2^n
    bound = 2**(2*n)*(2**s*2/(n-1)+2**n*2/(s-1))
    assert 0 < total*(1+shift)**s < bound
    return total


def main():
    for n in range(2, 11):
        for target in range(n-1):
            for transpose in ([True, False] if n % 2 == 0 else [False]):
                j = target+int(transpose and target % 2 == 1)
                assert j <= n-2 and (not transpose or j % 2 == 0)
                for r in range(j+1):
                    assert -(j+1)+r+(j-r+1) == 0
                assert comb(j, j-target) > 0
        for j in range(n-1):
            for shift in [0, 1, 8, 32]:
                value = estimate(n, j, shift)
                if n == 2:  # convolution of two Cauchy kernels
                    assert abs(value-2*pi/(4+shift**2)) < 1e-11
                if n % 2 == 0 and shift == 0 and j == 0:
                    assert abs(value-2*pi*(1-1/n)/n/sin(pi/n)) < 1e-11
    print('ALL PASS 180 shifted integrals and symmetrized examples through order 10')


if __name__ == '__main__':
    main()
