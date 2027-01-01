"""Check the cubic plateau example and the long interval sign convention.

For q=0 and q=1 compare finite difference ground state energies to
Dirichlet values. Check flux and group velocity on every real branch
of two odd symbols, including the opposite orientation in order five.
These tests do not decide spectral multiplicity for the joined operator.
"""
import numpy as np
from scipy.linalg import eigh_tridiagonal


def main():
    for length in (10, 100, 1000):
        count = 512
        h = length/(count+1)
        for q in (0., 1.):
            lowest = eigh_tridiagonal(np.full(count, 6/h**2-q), np.full(count-1, -3/h**2),
                                      select="i", select_range=(0, 0), eigvals_only=True)[0]
            assert 0 < (lowest+q)*length**2 <= 3*np.pi**2+1e-6
            assert abs((lowest+q)*length**2-3*np.pi**2) < .0001
    for n in (3, 5):
        sigma = (-1)**((n+1)//2)
        for q in (0, 1):
            # H = i d^n + sigma i q d. B includes the lower first-order term.
            for t in (-2., -.1, .1, 2.):
                flux = sum((-1)**j*(-1j*t)**j*(1j*t)**(n-1-j) for j in range(n))+sigma*q
                oriented_speed = n*t**(n-1)-q
                assert abs(oriented_speed+sigma*flux) < 1e-12
    print("ALL PASS")


if __name__ == "__main__":
    main()
