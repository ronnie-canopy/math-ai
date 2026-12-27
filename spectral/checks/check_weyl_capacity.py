"""Check negative constant background with a zero atom and Cantor quadrature.

Differentiate the finite Gram inverse analytically and verify the row ODE,
the normalized mass bound and both coefficient formulas. Test the time
sampling polynomial separately for widely separated modes.
"""

from math import comb

import numpy as np
from numpy.polynomial import Polynomial


def samples():
    # Four separated centers. Repeated nodes are handled by polynomial division.
    roots = np.array(
        [np.exp(1j * sign * np.pi / 6) * r for sign in (-1, 1) for r in (0.25, 1)]
    )
    nodes = np.exp(-roots)
    P = Polynomial.fromroots(nodes)
    # For the positive-end term at time y, the approximated function is w^(L+y).
    # Use the exact monomial remainder modulo P^2 (Hermite interpolation).
    L, y = 20, 4
    monomial = Polynomial([0.0] * (L + y) + [1.0])
    _, Q = divmod(monomial, P**2)
    assert max(abs(Q(nodes) - monomial(nodes))) < 1e-11
    assert max(abs(Q.deriv()(nodes) - monomial.deriv()(nodes))) < 1e-10
    print("sampling value error", max(abs(Q(nodes) - monomial(nodes))))


def profile(E, mass):
    # Solve the real dispersion, then the other two roots by factorization.
    r = 2 / np.sqrt(3) * np.sinh(np.arcsinh(3 * np.sqrt(3) * E / 2) / 3)
    k = -r / 2 + 1j * np.sqrt(1 + 0.75 * r * r)
    assert max(abs(k**3 + k - E)) < 1e-12
    n = len(k)

    def jet(x):
        g = np.sqrt(mass) * np.exp(1j * k * x)
        T = np.eye(n) + 1j * np.outer(g.conj(), g) / (k[None, :] - k.conj()[:, None])
        G = [g * (1j * k) ** j for j in range(4)]
        # a T = g, derivatives by the product rule
        A = []
        for j in range(4):
            b = G[j].copy()
            for i in range(j):
                d = j - i - 1
                for h in range(d + 1):
                    b += comb(j, i) * comb(d, h) * np.vdot(G[h], A[i]) * G[d - h]
            A.append(np.linalg.solve(T.T, b))
        a, da, _, d3 = A
        weight = abs(a) ** 2
        q = -1 + 6 * np.dot(k.imag, weight)
        p = 6 * np.dot(k.real * k.imag, weight)
        dq = 12 * np.dot(k.imag, (da * a.conj()).real)
        residual = 1j * (d3 + q * da + dq * a / 2) - (p + E) * a
        assert max(abs(residual)) < 1e-7
        assert np.dot(1 / k.imag, weight) <= 2 / 3 + 1e-10
        assert abs(q + 1 + 3 * (np.vdot(g, da) + np.vdot(G[1], a))) < 1e-8
        assert abs(p + 3 * (np.vdot(da, G[1]) + np.vdot(a, G[2])).imag) < 1e-8
        return q, p, max(abs(residual))

    return np.array([jet(x) for x in np.linspace(-4, 3, 29)])


def half_line():
    # Unit negative background. Closed Gram formulas include all three roots.
    E = np.array([-0.001, 0.0, 0.0002, 0.0007])
    r = 2 / np.sqrt(3) * np.sinh(np.arcsinh(3 * np.sqrt(3) * E / 2) / 3)
    k = -r / 2 + 1j * np.sqrt(1 + 0.75 * r * r)
    assert max(abs(np.exp(1j * k) - np.exp(-1))) < 0.0005
    w = np.exp(-1) + 0.01 * np.exp(2j * np.pi * np.arange(500) / 500)
    z = -np.log(w)
    for sign in (-1, 1):
        eta = (-z + sign * np.sqrt(4 - 3 * z * z)) / 2
        assert min(z.real - np.maximum(eta.real, 0)) > 0.8
    # Estimate the normalized Gram error at a finite cutoff using QR
    # on spatial quadrature samples, avoiding differences of large Grams.
    roots = np.stack([k, r, k.conj()], axis=1)
    amps = -0.5 / (3 * roots**2 + 1)
    nodes, weights = np.polynomial.legendre.leggauss(100)
    previous = 1.0
    for length in [10, 12, 20]:
        x = length * (nodes - 1) / 2
        factors = np.sqrt(length * weights[:, None] / 2)
        modes = amps * np.exp(1j * x[:, None, None] * roots)
        G = factors * modes[:, :, 0]
        H = factors * modes[:, :, 1:].sum(axis=2)
        _, R = np.linalg.qr(np.vstack([G, np.eye(len(E))]))
        print("half-line", length, np.linalg.norm(H @ np.linalg.inv(R)))
        value = np.linalg.norm(H @ np.linalg.inv(R))
        assert value < previous
        previous = value
    assert previous < 1e-4


def main():
    half_line()
    samples()
    for depth in [2, 3, 4]:
        points = np.array([0.0])
        for _ in range(depth):
            points = np.r_[(points - 2) / 3, (points + 2) / 3]
        E = np.r_[0.0, points]
        weights = np.r_[0.4, np.ones(len(points)) / len(points)]
        data = profile(E, weights)
        assert max(abs(data[:, 1])) < 1e-10
        other = profile(E, weights * (1 + 0.5 * E))
        print(depth, "max p, row residual", max(abs(other[:, 1])), max(other[:, 2]))
        assert max(abs(other[:, 1])) > 0.01
    print("ALL PASS")


if __name__ == "__main__":
    main()
