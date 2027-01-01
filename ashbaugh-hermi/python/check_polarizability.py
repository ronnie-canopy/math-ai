"""Tests for notes/polarizability.md. Floating point diagnostics, not proofs, apart from the two symbolic identities.

F(s) = sum over directions and excited states of |<m|x|1>|^2 / (lambda_m - lambda_1 + s),
so F(0) is the polarizability P. Everything is printed in units of lambda_1: sigma = s / lambda_1 and lambda_1^2 F.
1. The two identities behind the proof, by computer algebra.
2. The ball: signs of k', g', V and the derivative of the comparison function for s above minus the gap.
3. Boxes, triangles and lattice domains against the disk, over a range of s.
"""
from concurrent.futures import ProcessPoolExecutor

import numpy as np
import scipy.sparse as sp
import sympy
from scipy.integrate import quad
from scipy.optimize import brentq
from scipy.sparse.linalg import eigsh, spsolve
from scipy.special import jn_zeros, jv

if not __debug__:
    raise SystemExit("Enable assertions")


def identities():
    r, d, s = sympy.symbols("r d s")
    m, k = sympy.Function("m")(r), sympy.Function("k")(r)
    D = sympy.diff
    q, g, slope = r * m, r * k, k + r * D(k, r)
    V = 2 * m * slope + s * k - 1
    second = V - (d + 1) * D(k, r) / r
    third = D(second, r).subs(D(k, r, 2), second)

    def reduce(e):
        return e.subs(D(k, r, 3), third).subs(D(k, r, 2), second)
    left = reduce(D(V, r, 2) + (d + 1) * D(V, r) / r)
    right = (2 * q * reduce(D(V, r)) + (2 * m + s + 4 * D(q, r)) * V
             + 2 * slope * (D(m, r, 2) + (3 - d) * D(m, r) / r) + 4 * (d - 1) * k * D(m, r) / r)
    assert sympy.simplify(sympy.expand(left - right)) == 0
    F = 2 * r * g - D(g, r)**2 - (d - 1) * g**2 / r**2 - s * g**2
    claimed = g + 2 * r * slope * (1 - s * k - m * slope) + (d - 1) * r * D(k, r)**2
    assert sympy.simplify(sympy.expand(reduce(D(F, r)) / 2 - claimed)) == 0


def first_zero(order):
    if order == -0.5:
        return np.pi / 2
    x = np.linspace(max(order, 0.1), order + 3 * (order + 1)**(1 / 3) + 3, 4000)
    v = jv(order, x)
    i = np.where(v[:-1] * v[1:] < 0)[0][0]
    return brentq(lambda t: jv(order, t), x[i], x[i + 1], xtol=1e-14)


def chebyshev(n):
    x = np.cos(np.pi * np.arange(n + 1) / n)
    c = np.r_[2, np.ones(n - 1), 2] * (-1.0)**np.arange(n + 1)
    X = np.tile(x, (n + 1, 1)).T
    D = np.outer(c, 1 / c) / (X - X.T + np.eye(n + 1))
    bary = c.copy()
    bary[[0, -1]] = c[[0, -1]] / 4
    return (x + 1) / 2, 2 * (D - np.diag(D.sum(1))), bary


def ball(d, sigmas, n=80):
    """Unit ball. Checks every sign used in the proof and returns lambda_1^2 F for each sigma."""
    a = d / 2 - 1
    j = first_zero(a)
    r, D, bary = chebyshev(n)
    m = np.full(n + 1, j * j / d)
    m[1:-1] = j * jv(a + 1, j * r[1:-1]) / jv(a, j * r[1:-1]) / r[1:-1]
    wall = 1 - r
    wm = wall * m
    wm[0] = 1.0                                   # -z'/z behaves like 1/(1-r)
    x, w = np.polynomial.legendre.leggauss(80)
    x, w = (x + 1) / 2, w / 2
    M = bary / (x[:, None] - r)
    M /= M.sum(1)[:, None]
    z2 = w * (jv(a, j * x) / x**a)**2 * x**(d - 1)
    z2 /= z2.sum()
    out = []
    for sigma in sigmas:
        s = sigma * j * j
        A = ((wall * r)[:, None] * (D @ D) + (wall * (d + 1))[:, None] * D - np.diag(2 * r * wm)
             - (2 * r * r * wm)[:, None] * D - np.diag(s * wall * r))
        b = -wall * r
        A[-1], b[-1] = D[-1], 0
        k = np.linalg.solve(A, b)
        g, slope = r * k, k + r * (D @ k)
        V = 2 * m * slope + s * k - 1
        F = 2 * r * g - slope**2 - (d - 1) * k**2 - s * g**2
        scale = 1e-7 * max(1, k.max())
        inner = slice(4, -1)
        assert k.min() > 0 and (D @ k).max() < scale and slope.min() > -scale
        assert V[inner].max() < 0 and (D @ F)[inner].min() > 0
        exact, trial = z2 @ (x * (M @ g)), z2 @ (M @ F)
        assert abs(trial / exact - 1) < 1e-7
        out.append(j**4 * exact)
    return out, j * j * (z2 @ x**2)


def disk_series():
    """The disk at s = 0 from the transition sum over zeros of J_1."""
    j = jn_zeros(0, 1)[0]
    total = 0
    for y in jn_zeros(1, 60):
        inner = quad(lambda r, y: r * r * jv(0, j * r) * jv(1, y * r), 0, 1, args=(y,), limit=200)[0]
        total += 4 * inner**2 / (jv(1, j) * jv(2, y))**2 / (y * y - j * j)
    return j**4 * total


def lattice(shape, n, sigmas):
    """Five-point Laplacian on the cells of a planar shape: lambda_1^2 F, lambda_1 <|x|^2> and gap / lambda_1."""
    x = (np.arange(n) + 0.5) / n
    X, Y = np.meshgrid(x, x, indexing="ij")
    keep = shape(X, Y)
    index = -np.ones((n, n), int)
    size = keep.sum()
    index[keep] = np.arange(size)
    rows, cols = [], []
    for a, b in ((index[1:], index[:-1]), (index[:, 1:], index[:, :-1])):
        ok = (a >= 0) & (b >= 0)
        rows += [a[ok], b[ok]]
        cols += [b[ok], a[ok]]
    rows, cols = np.concatenate(rows), np.concatenate(cols)
    one = sp.identity(size, format="csc")
    H = sp.csc_matrix((-np.ones(len(rows)) * n * n, (rows, cols)), (size, size)) + 4 * n * n * one
    value, vector = eigsh(H, 2, sigma=0)
    order = np.argsort(value)
    lam, psi, gap = value[order[0]], vector[:, order[0]], value[order[1]] / value[order[0]] - 1
    v = np.stack([(c - psi @ (c * psi)) * psi for c in (X[keep], Y[keep])], 1)
    peak = int(np.argmax(abs(psi)))
    F = []
    for sigma in sigmas:
        if sigma <= -gap:
            F.append(np.inf)
            continue
        A = H + (sigma - 1) * lam * one
        # v is orthogonal to psi, so pinning a site only fixes a multiple of psi
        if sigma == 0:
            A = A + sp.csc_matrix(([n * n], ([peak], [peak])), (size, size))
        F.append(lam**2 * (v * spsolve(A, v)).sum())
    return F, lam * (v * v).sum(), gap


SHAPES = {
    "square": lambda x, y: x < 2,
    "rectangle 2:1": lambda x, y: y < 0.5,
    "right triangle": lambda x, y: x + y < 1,
    "equilateral": lambda x, y: (y < np.sqrt(3) * x) & (y < np.sqrt(3) * (1 - x)),
    "disk (lattice)": lambda x, y: (x - 0.5)**2 + (y - 0.5)**2 < 0.25,
    "L shape": lambda x, y: (x < 0.5) | (y < 0.5),
    "annulus": lambda x, y: abs(np.hypot(x - 0.5, y - 0.5) - 0.3) < 0.2,
    "half disk": lambda x, y: (x - 0.5)**2 + y**2 < 0.25,
    "plus sign": lambda x, y: (abs(x - 0.5) < 0.17) | (abs(y - 0.5) < 0.17),
    "disk with spikes": lambda x, y: ((x - 0.5)**2 + (y - 0.5)**2 < 0.09) | (abs(x - 0.5) < 0.03)
          | (abs(y - 0.5) < 0.03),
}
GAP = (first_zero(1) / first_zero(0))**2 - 1
SIGMAS = (-0.9 * GAP, -0.5 * GAP, 0, 1, 10, 100)


def shape_case(name):
    return name, lattice(SHAPES[name], 80, SIGMAS), lattice(SHAPES[name], 160, SIGMAS)


if __name__ == "__main__":
    identities()
    print("identities for V and for the comparison function: exact")
    print("d, lambda_1^2 P, lambda_1 <|x|^2>, bound on lambda_2/lambda_1 from P alone, sharp ratio")
    for d in (1, 2, 3, 4, 6, 10, 30):
        j = first_zero(d / 2 - 1)
        gap = (first_zero(d / 2) / j)**2 - 1
        assert gap < 4 / d
        F, moment = ball(d, [-0.999 * gap, -0.9 * gap, -0.5 * gap, 0, 0.1, 1, 10, 100, 1000])
        print(f"  {d:2d}  {F[3]:.6f}  {moment:.6f}  {1 + np.sqrt(d / F[3]):.5f}  {1 + gap:.5f}")
    disk, disk_moment = ball(2, SIGMAS)
    series = disk_series()
    print("disk at s = 0 from the transition sum", round(series, 6))
    assert abs(series / disk[2] - 1) < 1e-5
    print("sigma            ", *(f"{s:9.3f}" for s in SIGMAS), "   moment  gap")
    print("disk             ", *(f"{v:9.5f}" for v in disk), f"{disk_moment:9.4f}  {GAP:.4f}")
    with ProcessPoolExecutor(5) as pool:
        for name, coarse, fine in pool.map(shape_case, SHAPES):
            print(f"{name:17}", *(f"{v:9.5f}" for v in fine[0]), f"{fine[1]:9.4f}  {fine[2]:.4f}")
            for a, b, c in zip(coarse[0], fine[0], disk):
                assert np.isinf(b) or min(b, 2 * b - a) > c * (1 - 0.006)
            assert fine[1] > disk_moment * (1 - 0.004)
    print("PASS")
