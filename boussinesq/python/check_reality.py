"""Section 10, real solutions: the two genus-3 curves of Bernatska and Skrypnyk, arXiv:2507.19179, Section 7.

Curve: w^3 - (h5 z + h8) w = z^4 + h6 z^2 + h9 z + h12. The period data below are the ones printed there.
  1. number of real ovals, counted on the curve and from the Riemann matrix (rank of 2 Re tau mod 2 = g + 1 - r);
  2. the a-periods, recomputed from the curve;
  3. zeros of sigma on u[K] + R^3 (Conjecture 3 there says the solution with this shift is bounded).
Up to a factor without zeros, sigma(s + u[K]) is theta(omega^{-1} s; tau).
"""

from itertools import product

import numpy as np
from scipy.integrate import quad
from scipy.optimize import fsolve, least_squares

Array = np.ndarray

CURVES: dict[str, dict] = {
    "first curve (8 real branch points)": {
        "h": (8, 238, -192, -836, 680),
        "omega_im": [[-0.31602, -0.44719, 0.46239], [0.35885, -0.13376, 0.20678], [-0.04193, 0.05026, 0.0304]],
        "tau_re": [[0, -0.5, 0.5], [-0.5, -0.5, 0.5], [0.5, 0.5, 0]],
        "tau_im": [[1.99808, 0.70936, -0.10241], [0.70936, 1.62454, -0.46696], [-0.10241, -0.46696, 0.92063]],
        "cuts": [(1, 2), (3, 4), (5, 6)],
    },
    "second curve (2 real branch points)": {
        "h": (8, 238, -75, -175, 680),
        "omega_im": [[0.29976, 0.58723, -0.42855], [-0.37807, 0.09173, -0.28325], [0.05712, -0.07289, -0.04384]],
        "tau_re": [[-0.5, 0.5, -0.5], [0.5, 0, -0.5], [-0.5, -0.5, -0.5]],
        "tau_im": [[1.13252, 0.63674, -0.09878], [0.63674, 1.33343, -0.46327], [-0.09878, -0.46327, 1.63202]],
        "cuts": [],
    },
}
LATTICE: Array = np.array(list(product(range(-9, 10), repeat=3)), dtype=float)


def theta(v: Array, tau: Array) -> complex:
    """Theta function times exp(-pi y Y y), Im v = Y y, so that its modulus is periodic."""
    y: Array = np.linalg.solve(tau.imag, v.imag)
    n: Array = LATTICE - np.round(y)
    quadratic: Array = np.einsum("ij,jk,ik->i", n, tau, n)
    return complex(np.exp(1j * np.pi * quadratic + 2j * np.pi * n @ v - np.pi * y @ tau.imag @ y).sum())


def rank_mod_2(matrix: Array) -> int:
    m: Array = matrix.copy() % 2
    rank: int = 0
    for col in range(m.shape[1]):
        pivots = [i for i in range(rank, m.shape[0]) if m[i, col]]
        if pivots:
            m[[rank, pivots[0]]] = m[[pivots[0], rank]]
            for i in range(m.shape[0]):
                if i != rank and m[i, col]:
                    m[i] = (m[i] + m[rank]) % 2
            rank += 1
    return rank


def curve(h: tuple) -> tuple[np.poly1d, np.poly1d, Array]:
    """Coefficients I, T of w^3 - I w - T and the real branch points."""
    i_poly, t_poly = np.poly1d([h[0], h[1]]), np.poly1d([1, 0, h[2], h[3], h[4]])
    roots: Array = np.roots((4 * i_poly**3 - 27 * t_poly**2).coeffs)
    return i_poly, t_poly, np.sort(roots[abs(roots.imag) < 1e-7].real)


def count_ovals(h: tuple) -> int:
    """Glue the real sheets over the intervals between real branch points (and at infinity)."""
    i_poly, t_poly, branch = curve(h)
    parent: dict[tuple[int, int], tuple[int, int]] = {}

    def find(a: tuple[int, int]) -> tuple[int, int]:
        while parent[a] != a:
            a = parent[a]
        return a

    def sheets(z: float) -> Array:
        r: Array = np.roots([1, 0, -i_poly(z), -t_poly(z)])
        return np.sort(r[abs(r.imag) < 1e-9 * (1 + abs(r))].real)

    ends: Array = np.concatenate([[-1e3], branch, [1e3]])
    for k in range(len(ends) - 1):
        for j in range(len(sheets((ends[k] + ends[k + 1]) / 2))):
            parent[(k, j)] = (k, j)
    for k, e in enumerate(branch):
        step: float = 1e-7 * (1 + abs(e))
        left, right = sheets(e - step), sheets(e + step)
        three, k3, k1 = (left, k, k + 1) if len(left) == 3 else (right, k + 1, k)
        j = 0 if three[1] - three[0] < three[2] - three[1] else 1
        parent[find((k3, j))] = find((k3, j + 1))
        parent[find((k3, 2 if j == 0 else 0))] = find((k1, 0))
    parent[find((0, 0))] = find((len(branch), 0))
    return len({find(a) for a in parent})


def a_period_im(h: tuple, lo: float, hi: float) -> Array:
    """Imaginary part of the period of (w, z, 1) dz / (-3 w^2 + I) around the cut [lo, hi]."""
    i_poly, t_poly, _ = curve(h)

    def integrand(angle: float, k: int) -> float:
        z: float = (lo + hi) / 2 + (hi - lo) / 2 * np.sin(angle)
        r: Array = np.roots([1, 0, -i_poly(z), -t_poly(z)])
        w: complex = r[np.argmax(r.imag)]
        return float(2 * ((w, z, 1)[k] / (-3 * w * w + i_poly(z))).imag * (hi - lo) / 2 * np.cos(angle))

    return np.array([quad(integrand, -np.pi / 2, np.pi / 2, args=(k,), limit=400)[0] for k in range(3)])


def zeros_in_plane(omega: Array, tau: Array) -> list[Array]:
    """Zeros of theta(omega^{-1}(x, t, 0)) for |x|, |t| <= 6.5, with nonzero Jacobian."""

    def f(p: Array) -> list[float]:
        value = theta(v=np.linalg.solve(omega, np.array([p[0], p[1], 0], dtype=complex)), tau=tau)
        return [value.real, value.imag]

    grid: Array = np.linspace(-6.5, 6.5, 66)
    starts = sorted(product(grid, grid), key=lambda p: np.hypot(*f(np.array(p))))[:80]
    found: list[Array] = []
    for start in starts:
        root, info, ok, _ = fsolve(f, start, full_output=True, xtol=1e-13)
        if ok == 1 and np.hypot(*info["fvec"]) < 1e-10 and all(np.hypot(*(root - q)) > 1e-5 for q in found):
            h = 1e-5 * np.eye(2)
            jac = np.array([(np.array(f(root + d)) - np.array(f(root - d))) / 2e-5 for d in h]).T
            if abs(np.linalg.det(jac)) > 1e-3 and max(abs(root)) < 6.5:
                found.append(root)
    return found


def smallest_theta(tau: Array, starts: int = 200) -> float:
    """Smallest |theta| reached on the whole torus u[K] + R^3 by least squares from random starts."""
    rng = np.random.default_rng(0)

    def f(c: Array) -> list[float]:
        value = theta(v=1j * tau.imag @ c, tau=tau)
        return [value.real, value.imag]

    return min(float(np.hypot(*least_squares(f, rng.uniform(-1, 1, 3), xtol=1e-14, ftol=1e-14).fun))
               for _ in range(starts))


for name, data in CURVES.items():
    tau_matrix: Array = np.array(data["tau_re"]) + 1j * np.array(data["tau_im"])
    omega_matrix: Array = 1j * np.array(data["omega_im"])
    ovals: int = count_ovals(h=data["h"])
    from_tau: int = 4 - rank_mod_2(np.round(2 * tau_matrix.real).astype(int))
    print("==", name)
    print("number of ovals r, on the curve and from tau:", ovals, from_tau, "| bounded real solutions need r = 4")
    assert ovals == from_tau
    points: Array = curve(h=data["h"])[2]
    for col, (i, j) in enumerate(data["cuts"]):
        own = a_period_im(h=data["h"], lo=points[i], hi=points[j])
        printed = np.array(data["omega_im"])[:, col]
        error = min(abs(own - printed).max(), abs(own + printed).max())
        print(f"a-period {col + 1}: largest difference from the printed values {error:.1e}")
        assert error < 1e-5
    print("smallest |theta| on u[K] + R^3:", f"{smallest_theta(tau=tau_matrix):.1e}")
    print("zeros at real (x, t), |x|, |t| < 6.5:",
          [np.round(p, 4).tolist() for p in zeros_in_plane(omega_matrix, tau_matrix)])
