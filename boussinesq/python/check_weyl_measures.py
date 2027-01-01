"""Continuous changes of the second Weyl ratio and sharp diagonal order.

Compare an integral transformation on both sides with independent ODE
propagation from the prescribed endpoint jets. Negative coupling is used
on a finite interval only in the quadrature. Check inversion also on a
variable asymmetric pair. The right half requires conjugate reflection.
"""

import numpy as np
import sympy as sp
from check_threshold_pair import jets, q
from scipy.integrate import solve_ivp
from scipy.special import roots_legendre


def green(m, n, q0, q1):
    l, r = m
    a, b = n
    g = 1j / (a + b + l * r + q0)
    return g * np.array(
        [1, l - r, a + b - 2 * l * r, -q0 * (l - r) - q1 + 3 * (l * b - r * a)]
    )


def recover(values, q0, q1):
    g = values[0]
    _, s, h, k = values / g
    product = (1j / g - q0 - h) / 3
    total = np.sqrt(s * s + 4 * product)
    l, r = (total + s) / 2, (total - s) / 2
    a, b = np.linalg.solve([[1, 1], [-r, l]], [h + 2 * product, (k + q0 * s + q1) / 3])
    return np.array([[l, r], [a, b]])


def asymmetric():
    for radius in [12, 24, 48]:
        z = 1j * radius**3
        m, n = np.array([jets(np.array([z]), side) for side in (1, -1)])[:, :, 0].T
        v = green(m, n, q(0), q.deriv()(0))
        qhat = (3 * radius**2 - 1j / v[0]).real
        dhat = (3 * radius**2 * v[1] / v[0]).real
        print(radius, qhat - q(0), dhat - q.deriv()(0))
        assert np.max(abs(recover(v, q(0), q.deriv()(0)) - [m, n])) < 1e-8

    assert abs(qhat - q(0)) < 0.003 and abs(dhat - q.deriv()(0)) < 0.01


def transform(count, z):
    e, wt = roots_legendre(count)
    strength = 0.04
    k = 2 * np.cos((np.arccos(e[:, None] / 2) + 2 * np.pi * np.arange(3)) / 3)
    amp = np.sqrt(strength * wt[:, None]) / (3 - 3 * k * k)
    nodes, weights = roots_legendre(36)
    root = max(np.roots([1, 0, 3, 1j * z]), key=lambda t: t.real)
    change = 1j * np.sum(strength * wt / (z - e))
    assert strength * 2 * np.pi * np.max(np.sum(1 / abs(3 * k * k - 3), axis=1)) < 0.5
    exact = 1j * strength * np.log((z + 1) / (z - 1))
    assert abs(change - exact) < 1e-9
    m = np.array([root, root])
    base = green(m, m * m, 3, 0)
    modified = green(m, m * m + [change, -change], 3, 0)
    assert np.max(abs(modified[:3] - base[:3])) < 1e-12
    assert abs(modified[3] - base[3]) > 0.001

    def evaluate(s, sign):
        # In each oriented coordinate s<=0. Integrate the Gram matrix
        # over space by a separate Gaussian rule.
        y = s * (1 + nodes) / 2
        rows = (amp * np.exp(1j * y[:, None, None] * k)).sum(axis=2)
        gram = np.eye(count) - sign * s / 2 * (rows.conj().T * weights) @ rows
        f, d, h = np.array(
            [(amp * (1j * k) ** j * np.exp(1j * s * k)).sum(axis=1) for j in range(3)]
        )
        a, b = np.linalg.solve(gram, np.stack([f, d]).conj().T).T * sign
        t = (f @ a).real
        u = d @ a
        v = h @ a + d @ b + u * t
        tp = 2 * u.real + t * t
        Q = 3 - 3 * tp
        Qp = -6 * (v.real + t * tp)
        P = -3 * v.imag
        solution = np.exp(root * s) * (
            1
            + 1j
            * (
                a.conj()
                @ (((root**2 + 3) * f.conj() - root * d.conj() + h.conj()) / (z - e))
            )
        )
        return Q, Qp, P, solution

    results = []
    for sign in [1, -1]:

        def equation(s, y, sign=sign):
            Q, Qp, P, _ = evaluate(s, sign)
            return [y[1], y[2], -Q * y[1] - (Qp / 2 + 1j * (P + z)) * y[0]]

        mesh = np.linspace(0, -5, 21)
        sol = solve_ivp(
            equation,
            (0, -5),
            [1, root, root**2 + sign * change],
            t_eval=mesh,
            method="DOP853",
            rtol=1e-11,
            atol=1e-13,
        )
        assert sol.success
        expected = np.array([evaluate(s, sign) for s in mesh])
        error = np.max(abs(sol.y[0] - expected[:, -1]))
        print(count, sign, error)
        assert error < 1e-8
        results.append(expected)
    return np.array(results)


def finite_samples():
    E = sp.Symbol("E", real=True)
    points = [sp.I, 1 + 2 * sp.I, -2 + sp.I]
    perturbation = sp.legendre(2 * len(points), E) * sp.prod(
        (E - z) * (E - sp.conjugate(z)) for z in points
    )
    for z in points:
        quotient = sp.cancel(perturbation / (z - E))
        assert sp.integrate(quotient, (E, -1, 1)) == 0
    assert sp.integrate(perturbation, (E, -1, 1)) > 0


def main():
    finite_samples()
    asymmetric()
    first = transform(14, 0.4 + 1.3j)
    second = transform(24, 0.4 + 1.3j)
    print("drift", np.max(abs(first - second)))
    assert np.max(abs(first - second)) < 1e-8
    print("ALL PASS")


if __name__ == "__main__":
    main()
