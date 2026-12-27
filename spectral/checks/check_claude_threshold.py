"""Audit #133 and #135 on Claude's profiles. Reuse the physical coefficients,
but use one fixed Green denominator, the full jump, and independent jet fits.
Check the finite Gram cutoff separately from continuum positivity.
"""

import check_threshold_density as density
import check_weyl_invisible as invisible
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq


def kernel(e, points, cut):
    z = abs(e) ** (1 / 3) * np.exp(-1j * np.sign(e) * np.pi / 6)
    X = cut / z.real

    def propagate(x, y, jet, grid):
        sol = solve_ivp(
            density.rhs(e),
            (x, y),
            jet,
            t_eval=grid,
            method="DOP853",
            rtol=5e-14,
            atol=2e-16,
        )
        assert sol.success
        return sol.y

    P = propagate(-X, points[-1], [1, z, z * z], points)
    t = -z.conjugate()
    Q = propagate(X, points[0], [1, t, t * t], points[::-1])[:, ::-1]
    middle = len(points) // 2
    B = density.B(P[:, middle], Q[:, middle], points[middle])
    G = 1j * np.outer(P[0], Q[0].conj()) / B
    for j, x in enumerate(points[:-1]):
        G[j + 1 :, j] += propagate(x, points[-1], [0j, 0j, -1j], points[j + 1 :])[0]
    return (G - G.conj().T) / (2j * np.pi)


def density_checks():
    _, C = density.constants()
    center = brentq(lambda x: density.T(x) - C, -2, 2)
    points = np.array([-1.5, -0.6, 0.0, center, 0.6, 1.0, 1.5])
    f = np.array([density.w(x) ** 2 * (density.T(x) - C) for x in points])
    target = np.outer(f, f) / (2 * np.pi)
    for e in [0.01, 0.001, -0.001]:
        result = kernel(e, points, 28)
        err = np.max(abs(result - target))
        drift = np.max(abs(result - kernel(e, points, 34)))
        print(e, "kernel", err, "cut drift", drift)
        assert err < 0.01 * abs(e) and drift < 1e-7
        assert result[0, -1].real < 0
    h = 0.02
    x = np.arange(-2, 2 + h / 2, h)
    D = density.green_diag(0.001, x).imag / np.pi
    exact = np.array(
        [(density.w(t) ** 2 * (density.T(t) - C)) ** 2 / (2 * np.pi) for t in x]
    )
    mask = (abs(x - center) > 0.3) & (abs(x) < 1.8)

    def rec(y):
        d = np.gradient(y, h)
        return (3 * d**2 / (4 * y**2) - np.gradient(d, h) / y - 1 / (2 * np.pi * y))[
            mask
        ]

    delta = max(abs(rec(D) - rec(exact)))
    print("pointwise stencil discrepancy", delta)
    assert delta < 0.002
    # Fit in a scaled variable, centering independently of the predicted zero.
    origin = 0.12
    offsets = np.linspace(-0.10, 0.10, 31)
    values = kernel(0.001, origin + offsets, 28).diagonal().real
    fit = np.polynomial.Polynomial.fit(offsets, values, 10)
    root = brentq(fit.deriv(), -0.03, 0.03)
    d3, d4 = [fit.deriv(i)(root) for i in (3, 4)]
    q = np.pi**2 * d3**2 / 12 - np.pi * d4 / 4
    print(
        "fit center error", origin + root - center, "q at zero", q, density.q1(center)
    )
    assert abs(origin + root - center) < 2e-6
    assert abs(fit.deriv(2)(root) - 1 / np.pi) < 1e-6
    assert abs(q - density.q1(center)) < 0.001


def invisible_checks():
    smallest = np.linalg.eigvalsh(invisible.gram(invisible.X))[0]
    print("finite Gram minimum", smallest)
    assert smallest > 0.85
    for z in [invisible.Z, -0.7 + 1.8j]:
        g, l, r = invisible.green_jets(z, True)
        shifted, ll, rr = invisible.green_jets(z, False)
        change = 1j * invisible.RHO * np.log((z + 1) / (z - 1))
        diff = shifted - g
        diff[3] += 3 * g[0] * (l + r) * change
        err = max(abs(diff).max(), abs(ll - l), abs(rr - r))
        print(z, "exact integral error", err)
        assert err < 1e-8


def main():
    density_checks()
    invisible_checks()
    print("ALL PASS")


if __name__ == "__main__":
    main()
