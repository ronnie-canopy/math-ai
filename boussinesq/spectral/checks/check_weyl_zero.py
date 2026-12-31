"""Check polynomial reweighting with a singular density at the free threshold.

Integrate initial value problems for the seed and its Gram matrix. Compare
the direct transform to two successive transforms, solving afresh for the
second seed. The real part of the second Gram correction is not additive.
"""

import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import roots_legendre


def background(x):
    # Smooth compact perturbation, asymmetric in the two coefficients.
    if x <= -1:
        return 0.0, 0.0, 0.0
    y = 1 + x
    w = np.exp(-1 / y)
    return -0.7 * w, -0.7 * w / y**2, (1 + 2 * x) * w


def integrate(energy, coefficients, start):
    n = len(energy)

    def unpack(y):
        return y[: 3 * n].reshape(3, n), y[3 * n :].reshape(n, n)

    def rhs(x, y):
        (f, d, h), _ = unpack(y)
        q, dq, p = coefficients(x)
        third = -q * d - (dq / 2 + 1j * (p + energy)) * f
        return np.concatenate([d, h, third, -np.outer(f.conj(), f).ravel()])

    initial = np.r_[np.zeros(2 * n), np.ones(n), np.zeros(n * n)].astype(complex)
    sol = solve_ivp(
        rhs,
        (0.0, start),
        initial,
        method="DOP853",
        rtol=2e-12,
        atol=2e-14,
        dense_output=True,
    )
    assert sol.success
    return lambda x: unpack(sol.sol(x))


def change(data, mass):
    (f, d, h), gram = data
    weight = np.sqrt(mass)
    T = np.eye(len(f)) + gram * np.outer(weight, weight)
    a, b = np.linalg.solve(T, (np.array([f, d]) * weight).conj().T).T * weight
    A = (f @ a).real
    B = d @ a
    Ap = 2 * B.real + A**2
    Bp = h @ a + d @ b + B * A
    return np.array(
        [-3 * Ap, -6 * (Bp.real + A * Ap), -3 * Bp.imag]
    ), f - gram.T @ a.conj()


def check(base, degree):
    nodes, weights = roots_legendre(14)
    # E=s^degree, giving rho=E^(1/degree-1)/degree. Include an atom at 0.
    E = np.r_[((nodes + 1) / 2) ** degree, 0.0]
    mass = np.r_[weights / 2, 0.13]
    first = mass * E**2
    rest = mass - first
    seed = integrate(E, base, -4)

    def shifted(x):
        return base(x) + change(seed(x), first)[0]

    other = integrate(E, shifted, -4)
    errors = []
    for x in np.linspace(0, -4, 15):
        data = seed(x)
        total, _ = change(data, mass)
        part, expected = change(data, first)
        new = other(x)
        diff = change(new, rest)[0] + part - total
        errors.append([np.max(abs(diff)), np.max(abs(expected - new[0][0]))])
    error = np.max(errors, axis=0)
    print(degree, base.__name__, error)
    assert np.max(error) < 2e-8


def free(_):
    return np.zeros(3)


def main():
    for base in (free, background):
        for degree in (1, 5, 20):
            check(base, degree)
    print("ALL PASS")


if __name__ == "__main__":
    main()
