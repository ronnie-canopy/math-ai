"""Counterexample to Conjecture 3 of Bernatska and Skrypnyk (arXiv:2507.19179), with periods computed from the curve.

Curve (their first example): w^3 - (8 z + 238) w = z^4 - 192 z^2 - 836 z + 680.
The conjecture says that the solution with u = (x, t, 0) + u[K] is bounded. Up to a factor without zeros, sigma is
theta(omega^{-1}(x, t, 0); tau) there. We
  1. compute the periods of (w, z, 1) dz / (-3 w^2 + 8 z + 238) along closed loops round the branch points,
  2. use the printed five-digit periods only to identify the homology class of each loop,
  3. solve for omega and tau, and locate zeros of theta at real (x, t) by Newton's method and winding numbers.
"""

from itertools import product

import numpy as np
from scipy.optimize import fsolve

Array = np.ndarray

I_POLY = np.poly1d([8, 238])
T_POLY = np.poly1d([1, 0, -192, -836, 680])
BRANCH: Array = np.sort(np.roots((4 * I_POLY**3 - 27 * T_POLY**2).coeffs).real)
BASE: complex = 0.5 + 3j

OMEGA_PRINTED: Array = 1j * np.array(
    [[-0.31602, -0.44719, 0.46239], [0.35885, -0.13376, 0.20678], [-0.04193, 0.05026, 0.0304]]
)
TAU_PRINTED: Array = np.array(
    [
        [1.99808j, -0.5 + 0.70936j, 0.5 - 0.10241j],
        [-0.5 + 0.70936j, -0.5 + 1.62454j, 0.5 - 0.46696j],
        [0.5 - 0.10241j, 0.5 - 0.46696j, 0.92063j],
    ]
)
GAUSS_X, GAUSS_W = np.polynomial.legendre.leggauss(6)
LATTICE: Array = np.array(list(product(range(-9, 10), repeat=3)), dtype=float)


def sheets(z: complex) -> Array:
    return np.roots([1, 0, -I_POLY(z), -T_POLY(z)])


def loop(c: float, radius: float = 0.12) -> list[complex]:
    """Closed path from BASE, once round the branch point c."""
    circle = [c + radius * np.exp(1j * (np.pi / 2 + 2 * np.pi * k / 24)) for k in range(1, 25)]
    return [BASE, c + 2j, c + 1j * radius, *circle, c + 2j, BASE]


def continue_along(path: list[complex], w: complex, steps: int) -> tuple[Array, complex]:
    """Integrate the three differentials along the path on the sheet that starts at w."""
    total: Array = np.zeros(3, dtype=complex)
    for k in range(len(path) - 1):
        p, q = path[k], path[k + 1]
        for s in range(steps):
            a, b = p + (q - p) * s / steps, p + (q - p) * (s + 1) / steps
            for node, weight in zip(GAUSS_X, GAUSS_W, strict=True):
                z = (a + b) / 2 + (b - a) / 2 * node
                r = sheets(z)
                w = r[np.argmin(abs(r - w))]
                total += weight * (b - a) / 2 * np.array([w, z, 1]) / (-3 * w * w + I_POLY(z))
            r = sheets(b)
            w = r[np.argmin(abs(r - w))]
    return total, w


def periods(steps: int) -> tuple[Array, Array]:
    """omega and tau from all closed products of four loops."""
    start: Array = sheets(BASE)
    moves: dict[tuple[int, int], tuple[Array, int]] = {}
    for c in range(8):
        for q in range(3):
            integral, end = continue_along(path=loop(BRANCH[c]), w=start[q], steps=steps)
            moves[(c, q)] = (integral, int(np.argmin(abs(start - end))))
    printed: Array = np.hstack([OMEGA_PRINTED, OMEGA_PRINTED @ TAU_PRINTED])
    real_form: Array = np.vstack([printed.real, printed.imag])
    classes: list[Array] = []
    values: list[Array] = []
    for word in product(range(8), repeat=4):
        for q in range(3):
            total, sheet = np.zeros(3, dtype=complex), q
            for c in word:
                total, sheet = total + moves[(c, sheet)][0], moves[(c, sheet)][1]
            if sheet == q and abs(total).max() > 1e-3:
                coeff = np.linalg.solve(real_form, np.concatenate([total.real, total.imag]))
                assert abs(coeff - coeff.round()).max() < 0.1
                classes.append(coeff.round())
                values.append(total)
    c_mat, v_mat = np.array(classes), np.array(values)
    assert np.linalg.matrix_rank(c_mat) == 6
    basis: Array = np.linalg.lstsq(c_mat, v_mat, rcond=None)[0].T
    print(f"closed loops: {len(classes)}, largest misfit to a lattice of rank 6: {abs(c_mat @ basis.T - v_mat).max():.1e}")
    return basis[:, :3], np.linalg.solve(basis[:, :3], basis[:, 3:])


omega, tau = periods(steps=60)
print(f"asymmetry of tau: {abs(tau - tau.T).max():.1e}; largest difference from the printed tau: {abs(tau - TAU_PRINTED).max():.1e}")
assert abs(tau - tau.T).max() < 1e-10
assert np.linalg.eigvalsh(tau.imag).min() > 0


def theta(x: float, t: float) -> complex:
    """Theta at omega^{-1}(x, t, 0), times a positive factor."""
    v: Array = np.linalg.solve(omega, np.array([x, t, 0], dtype=complex))
    y: Array = np.linalg.solve(tau.imag, v.imag)
    n: Array = LATTICE - np.round(y)
    quadratic: Array = np.einsum("ij,jk,ik->i", n, tau, n)
    return complex(np.exp(1j * np.pi * quadratic + 2j * np.pi * n @ v - np.pi * y @ tau.imag @ y).sum())


def real_pair(p: Array) -> list[float]:
    value = theta(x=p[0], t=p[1])
    return [value.real, value.imag]


for guess in ((3.07, -4.58), (1.53, -2.48), (6.01, 3.31)):
    zero: Array = fsolve(real_pair, guess, xtol=1e-12)
    angles: Array = np.linspace(0, 2 * np.pi, 401)
    ring: Array = np.array([theta(x=zero[0] + 0.02 * np.cos(a), t=zero[1] + 0.02 * np.sin(a)) for a in angles])
    winding: float = float(np.angle(ring[1:] / ring[:-1]).sum() / (2 * np.pi))
    print(
        f"zero at (x, t) = ({zero[0]:.5f}, {zero[1]:.5f}), |theta| = {np.hypot(*real_pair(zero)):.0e}; "
        f"on a circle of radius 0.02: winding number {winding:.4f}, smallest |theta| {abs(ring).min():.1e}"
    )
    assert abs(abs(winding) - 1) < 1e-6
