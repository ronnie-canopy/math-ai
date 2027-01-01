"""Tests for notes/reflected-diffusion.md. Floating point diagnostics, not proofs, apart from the closed forms at s = 0.

c(t) = sum over directions and excited states of |<m|x|1>|^2 exp(-t gap_m), F(s) = its Laplace transform.
N: insulating walls at fixed volume, unit volume. D: absorbing walls at fixed lambda_1, unit lambda_1.
1. Insulated ball: every sign in the proof of Theorem 1, and F(0) = (d+5)/((d+2)^2 (d+4)) d per unit ball.
2. Planar shapes against the disk: F for several s, and whether c_shape / c_disk increases with t.
3. Conformal images of the disk close to the disk, where Theorem 2 gives no information.
"""
from concurrent.futures import ProcessPoolExecutor

import numpy as np
import sympy
from scipy.linalg import eigh
from scipy.special import eval_jacobi

if not __debug__:
    raise SystemExit("Enable assertions")


def closed_form():
    r, d = sympy.symbols("r d", positive=True)
    k = (3 - r**2) / (2 * (d + 2))
    g = r * k
    assert sympy.simplify(sympy.diff(k, r, 2) + (d + 1) * sympy.diff(k, r) / r + 1) == 0
    assert sympy.simplify(sympy.diff(g, r).subs(r, 1)) == 0

    def moment(power):
        return d / (d + power)
    mean = (3 * moment(2) - moment(4)) / (2 * (d + 2))
    assert sympy.simplify(mean - d * (d + 5) / ((d + 2)**2 * (d + 4))) == 0


def insulated_ball(d, n=60):
    """Chebyshev collocation for k'' + (d+1)k'/r - s k = -1, k'(1) + k(1) = 0."""
    x = np.cos(np.pi * np.arange(n + 1) / n)
    c = np.r_[2, np.ones(n - 1), 2] * (-1.0)**np.arange(n + 1)
    X = np.tile(x, (n + 1, 1)).T
    D = np.outer(c, 1 / c) / (X - X.T + np.eye(n + 1))
    D, r = 2 * (D - np.diag(D.sum(1))), (x + 1) / 2
    base = np.diag(r) @ D @ D + (d + 1) * D

    def solve(s):
        A, b = base - s * np.diag(r), -r
        A[0], b[0] = D[0], 0
        A[0, 0] += 1
        return A, np.linalg.solve(A, b)

    low, high = 0.0, 4.0 * d + 8                  # the first pole of k is minus the first Neumann eigenvalue
    for _ in range(60):
        mid = (low + high) / 2
        low, high = (mid, high) if solve(-mid)[1].min() > 0 else (low, mid)
    for s in np.r_[-low * np.array([0.999, 0.9, 0.5]), 0, 1, 10, 100, 1000]:
        k = solve(s)[1]
        g, p = r * k, k + r * (D @ k)
        Phi = 2 * r * g - p**2 - (d - 1) * k**2 - s * g**2
        tol = 1e-7 * max(1, k.max())
        assert k.min() > 0 and (D @ k).max() < tol and p.min() > -tol and (1 - s * k).min() > 0
        assert (D @ Phi)[1:-1].min() > 0
    return low


def disk_modes(coefficients, wall, N=26, J=14):
    """Galerkin on the disk pulled back by f(z) = z + sum a z^k. Returns gaps and squared position elements."""
    x, w = np.polynomial.legendre.leggauss(56)
    r, w, M = (x + 1) / 2, w / 2, 192
    th = 2 * np.pi * np.arange(M) / M
    z = np.outer(r, np.exp(1j * th))
    f, df = z.copy(), np.ones_like(z)
    for k, a in coefficients:
        f, df = f + a * z**k, df + a * k * z**(k - 1)
    weight = (np.outer(w * r, np.full(M, 2 * np.pi / M)) * abs(df)**2).ravel()
    y, sectors = 2 * r * r - 1, []
    for angular in (np.cos, np.sin):
        start = int(angular is np.sin)
        rows, blocks = [], []
        for n in range(start, N + 1):
            G, dG = [], []
            for j in range(J):
                q = eval_jacobi(j, 0, n, y)
                dq = 2 * r * (j + n + 1) * eval_jacobi(j - 1, 1, n + 1, y) if j else 0 * r
                h, dh = (1 - r * r, -2 * r) if wall == "D" else (1 + 0 * r, 0 * r)
                g = r**n * q * h
                dg = (n * r**(n - 1) if n else 0 * r) * q * h + r**n * (dq * h + q * dh)
                size = np.sqrt(np.pi * (w * r * g * g).sum())
                G.append(g / size)
                dG.append(dg / size)
                rows.append(np.outer(g / size, angular(n * th)).ravel())
            G, dG = np.array(G), np.array(dG)
            blocks.append((np.pi if n else 2 * np.pi) * ((dG * w * r) @ dG.T + n * n * (G * w / r) @ G.T))
        rows, K = np.array(rows), np.zeros((len(rows),) * 2)
        for i, b in enumerate(blocks):
            K[i * J:i * J + J, i * J:i * J + J] = b
        level, U = eigh(K, (rows * weight) @ rows.T)
        sectors.append((level, U.T @ rows))
    (even, E), (odd, O) = sectors
    psi, gaps = E[0], np.r_[even[1:], odd] - even[0]
    squares = np.r_[(E[1:] @ (weight * f.real.ravel() * psi))**2, (O @ (weight * f.imag.ravel() * psi))**2]
    unit = even[0] if wall == "D" else 1 / weight.sum()
    return gaps / unit, squares * unit


def box_modes(ratio, wall):
    sides = np.array([ratio, 1 / ratio])**0.5
    unit = np.pi**2 * (1 / sides**2).sum() if wall == "D" else 1.0
    gaps, squares = [], []
    for side in sides:
        if wall == "D":
            n = np.arange(2, 1500, 2)
            gap, element = (n * n - 1) * (np.pi / side)**2, 8 * n * side / (np.pi * (n * n - 1))**2
        else:
            n = np.arange(1, 1500, 2)
            gap, element = (n * np.pi / side)**2, 8**0.5 * side / (np.pi * n)**2
        gaps.append(gap / unit)
        squares.append(element**2 * unit)
    return np.concatenate(gaps), np.concatenate(squares)


SHAPES = {
    "equilateral": lambda x, y: (y < 3**0.5 * x) & (y < 3**0.5 * (1 - x)),
    "L shape": lambda x, y: (x < 0.5) | (y < 0.5),
    "half disk": lambda x, y: (x - 0.5)**2 + y**2 < 0.25,
    "annulus": lambda x, y: abs(np.hypot(x - 0.5, y - 0.5) - 0.3) < 0.2,
    "plus sign": lambda x, y: (abs(x - 0.5) < 0.17) | (abs(y - 0.5) < 0.17),
    "dumbbell": lambda x, y: ((abs(x - 0.5) > 0.3) & (abs(y - 0.5) < 0.2)) | (abs(y - 0.5) < 0.04),
}


def lattice_modes(name, wall, n=50):
    x = (np.arange(n) + 0.5) / n
    X, Y = np.meshgrid(x, x, indexing="ij")
    keep = SHAPES[name](X, Y)
    index = -np.ones((n + 2, n + 2), int)
    index[1:-1, 1:-1][keep] = np.arange(keep.sum())
    H = np.zeros((keep.sum(),) * 2)
    for step in ((0, 1), (1, 0), (0, -1), (-1, 0)):
        other = np.roll(index, step, (0, 1))[1:-1, 1:-1][keep]
        own, link = np.arange(len(H)), other >= 0
        H[own[link], other[link]] -= n * n
        H[own, own] += n * n * (link if wall == "N" else 1)
    level, U = np.linalg.eigh(H)
    psi = U[:, 0]
    squares = sum((U[:, 1:].T @ (c[keep] * psi))**2 for c in (X, Y))
    unit = level[0] if wall == "D" else n * n / len(H)
    return (level[1:] - level[0]) / unit, squares * unit


def study(job):
    kind, value, wall = job
    disk = disk_modes([], wall)
    if kind == "box":
        gaps, squares = box_modes(value, wall)
    elif kind == "lattice":
        gaps, squares = lattice_modes(value, wall)
    else:
        gaps, squares = disk_modes(value, wall)
    G = disk[0].min()
    t = np.geomspace(3e-3, 12, 60) / G

    def cov(modes):
        return np.exp(-np.outer(t, modes[0])) @ modes[1]

    def F(modes, s):
        return (modes[1] / (modes[0] + s)).sum() if s > -modes[0].min() else np.inf
    ratio = cov((gaps, squares)) / cov(disk)
    family = [F((gaps, squares), s) / F(disk, s) for s in (-0.9 * G, 0, 10 * G)]
    spread, threshold = squares.sum() / disk[1].sum(), 2 / (G * disk[1].sum())
    shake = min((squares * gaps / (gaps**2 + v * v)).sum() / (disk[1] * disk[0] / (disk[0]**2 + v * v)).sum()
                for v in G * np.geomspace(0.3, 30, 30))
    return job, family, spread, threshold, ratio, shake


if __name__ == "__main__":
    closed_form()
    print("first Neumann eigenvalue of the unit ball:", *(f"d={d} {insulated_ball(d):.5f}" for d in (1, 2, 3, 6, 20)))
    jobs = [(kind, v, wall) for wall in "ND" for kind, vs in (
        ("box", (1, 1.1, 2, 5)), ("lattice", SHAPES),
        ("near disk", [((k, e),) for e in (0.01, 0.05) for k in (3, 4, 5, 6, 8)]
         + [((3, 0.05), (4, -0.04)), ((3, 0.12), (4, 0.05), (6, -0.03))])) for v in vs]
    print("shape; F ratio at s = -0.9G, 0, 10G; spread ratio; settled by Theorem 2; c ratio early, late; least rate gain")
    with ProcessPoolExecutor(5) as pool:
        for (kind, value, wall), family, spread, threshold, ratio, shake in pool.map(study, jobs):
            rise = np.diff(np.log(ratio)).min()
            print(f"{wall} {kind:9} {value!s:36}", *(f"{v:8.4f}" for v in family), f"{spread:8.5f}",
                  "yes" if spread >= threshold
                  else "no ", f"{ratio[0]:8.5f} {ratio[-1]:9.3g}  {rise:9.2e}  shake {shake:.4f}")
            assert min(family) > 1 and rise > 0
    print("least spread ratio needed in Theorem 2:",
          {w: round(2 / (disk_modes([], w)[0].min() * disk_modes([], w)[1].sum()), 4) for w in "ND"})
    print("PASS")
