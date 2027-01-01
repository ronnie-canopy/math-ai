"""Test real-axis slope recovery from g and g_x and Schwarz reconstruction.

Use exact constant exterior roots and propagate two independently oriented
jets across an asymmetric bump. Retain the signed imaginary part of g_x/g.
Truncate in the cube root of energy and compare two truncations.
"""

import itertools

import numpy as np
from numpy.polynomial import Polynomial
from scipy.integrate import solve_ivp
from scipy.special import roots_legendre

x = Polynomial([0.0, 1.0])
bump = (1 - x * x) ** 4
logw = 0.22 * (1 + 0.6 * x) * bump
q = -3 - 4 * (logw.deriv(2) + logw.deriv() ** 2)
p = (1 + 2 * x) * bump


def jets(z, side):
    # After reflection and conjugation both halves run from -1 to 0.
    root = np.array(
        [max(np.roots([1, 0, -3, 1j * t]), key=lambda v: v.real) for t in z]
    )

    def rhs(t, y):
        s = side * t
        u, v, w = y.reshape(3, -1)
        return np.array(
            [v, w, -q(s) * v - (0.5 * side * q.deriv()(s) + 1j * (p(s) + z)) * u]
        ).ravel()

    sol = solve_ivp(
        rhs,
        (-1.0, 0.0),
        np.array([root**0, root, root**2]).ravel(),
        method="DOP853",
        rtol=3e-12,
        atol=2e-14,
    )
    assert sol.success
    u, v, w = sol.y[:, -1].reshape(3, -1)
    return v / u, w / u


def extract(g, gx):
    s = gx / g
    gap = np.sqrt(2 * (1j / g).real - s.imag**2)
    return np.array([(gap + s.real) / 2, (gap - s.real) / 2])


def main():
    # Free case, including the upper and lower real rays.
    free = (-1j * np.array([-8.0, 1.0, 27.0])) ** (1 / 3)
    np.testing.assert_allclose(
        extract(1j / (3 * free**2), 0 * free), np.stack([free.real] * 2)
    )
    assert q(0) > 0
    t, weights = roots_legendre(26)
    radii = [0, 0.5, 1, 2, 4, 8, 16, 32, 64]
    u, du = np.concatenate(
        [
            np.array([a + (1 + t) * (b - a) / 2, weights * (b - a) / 2])
            for a, b in itertools.pairwise(radii)
        ],
        axis=1,
    )
    energies = np.r_[u**3, -(u**3)]
    weights = np.tile(3 * u**2 * du, 2)
    z = 0.7 + 1.3j
    data = np.array([jets(np.r_[energies, z], side) for side in [1, -1]])
    left, right = data[:, 0, :-1]
    g = 1j / (data[:, 1, :-1].sum(axis=0) + left * right + q(0))
    recovered = extract(g, g * (left - right))
    err = np.max(abs(recovered - data[:, 0, :-1].real))
    print("slope error", err)
    assert err < 1e-8
    # First recover an analytic slope using only its extracted real part.
    # Recover n+m^2/2 directly from the same real data.
    root = (-1j * energies) ** (1 / 3)
    proxy = (2 * (root.real**2 - recovered**2)).reshape(2, 2, -1).mean(axis=(0, 1))

    def limit(i, j):
        return (u[i] * proxy[i] - u[j] * proxy[j]) / (u[i] - u[j])

    qhat = (u[-1] ** 2 * limit(-1, -27) - u[-27] ** 2 * limit(-27, -53)) / (
        u[-1] ** 2 - u[-27] ** 2
    )
    print("q", qhat, q(0))
    boundary = np.array(
        [recovered - root.real, recovered**2 - 1.5 * (root**2).real + qhat / 2]
    )
    base = np.array([(-1j * z) ** (1 / 3), 1.5 * (-1j * z) ** (2 / 3) - qhat])
    for cut in (32, 64):
        factors = weights * (abs(energies) < cut**3) / (np.pi * 1j * (energies - z))
        prediction = base[:, None] + boundary @ factors
        prediction[1] -= prediction[0] ** 2 / 2
        error = abs(prediction - data[:, :, -1].T)
        print(cut, error)
        if cut == 32:
            first = prediction
    extrapolated = abs(2 * prediction - first - data[:, :, -1].T)
    print("extrapolated", extrapolated)
    assert abs(qhat - q(0)) < 8e-4
    assert np.max(error[0]) < 1e-4 and np.max(error[1]) < 0.02
    assert np.max(extrapolated) < 0.0015
    print("ALL PASS")


if __name__ == "__main__":
    main()
