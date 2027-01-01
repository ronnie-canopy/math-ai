"""Fast oscillation of r_0 acts as g_0 of the sign that gives no eigenvalues (notes/one-coefficient-control.md, Theorem
3).

H = i d^n + i (g d + d g) + r, n = 2k+1. In quasi-derivatives y' = (N - g G_0 + i (r - E) Y) y.

A. Exact: P_0 = iY, P_{j+1} = [N, P_j]. The double brackets [P_j,[P_j,N]] vanish for j < k, the triple bracket
   for j = k vanishes, except for a multiple of Y if k = 1, and [P_k,[P_k,N]] = -(-1)^k n G_0.
B. Numerical, n = 3, 5, 7, two energies: for r = a M^{k+1} cos(M x + phase) the characteristic polynomial of the
   transfer matrix over whole periods converges to that of the constant g = (-1)^k (n/4) a^2, not to that of -g.
C. n = 3: w = 2 Re(conj(u) u') is monotone on isotropic jets for N + h H_0 + c G_0 if h^2 <= 6c, but no transfer
   with r_0 alone is close to its flow for h < 0: there |u|^2 increases if w >= 0.
"""
from itertools import pairwise

import numpy as np
import sympy as sp
from scipy.linalg import expm


def shift(n):
    return sp.Matrix(n, n, lambda i, j: int(j == i + 1))


def br(a, b):
    return a * b - b * a


def exact(k):
    n = 2 * k + 1
    N = shift(n)
    P = sp.zeros(n)
    P[2 * k, 0] = sp.I
    G = sp.zeros(n)
    G[2 * k, 1] = G[2 * k - 1, 0] = 1
    for _ in range(k):
        assert br(P, br(P, N)) == sp.zeros(n)
        P = br(N, P)
    d = br(P, br(P, N))
    assert d == -(-1)**k * n * G
    t = br(P, d)
    assert t == t[2 * k, 0] * sp.Matrix(n, n, lambda i, j: int((i, j) == (2 * k, 0)))
    assert (t != sp.zeros(n)) == (k == 1)


def monotone():
    h, c = sp.symbols("h c", real=True)
    N, H0 = shift(3), sp.diag(1, 0, -1)
    G = sp.Matrix([[0, 0, 0], [1, 0, 0], [0, 1, 0]])
    J = sp.Matrix([[0, 0, 1], [0, -1, 0], [1, 0, 0]])
    W = sp.Matrix([[0, 1, 0], [1, 0, 0], [0, 0, 0]])
    U = sp.diag(1, 0, 0)
    X = N + h * H0 + c * G
    assert X.T * J + J * X == sp.zeros(3)
    M = X.T * W + W * X - J
    assert M == sp.Matrix([[2 * c, h, 0], [h, 3, 0], [0, 0, 0]])  # nonnegative iff h^2 <= 6c
    assert X.T * U + U * X == W + 2 * h * U
    Y = sp.zeros(3)
    Y[2, 0] = sp.I
    assert Y.H * W + W * Y == sp.zeros(3) and Y.H * U + U * Y == sp.zeros(3)  # r_0 and E change neither rate


def gen(n, E, r, g):
    """Companion form of i u^(n) + 2 i g u' + r u = E u for constant g, in quasi-derivatives."""
    k = n // 2
    A = np.diag(np.ones(n - 1), 1).astype(complex)
    A[2 * k, 1] -= g
    A[2 * k - 1, 0] -= g
    A[2 * k, 0] += 1j * (r - E)
    return A


def transfer(n, E, a, M, steps=400):
    """One period of r = a M^{k+1} cos(M x + phase), fourth-order Magnus, then a power: length 1, M = 2 pi j."""
    k = n // 2
    j = round(M / (2 * np.pi))
    h = 1 / (j * steps)
    # the phase makes the (k+1)-fold primitive with mean zero vanish at the ends
    phase = np.pi / 2 * ((k + 1) % 2 + 1)
    T = np.eye(n, dtype=complex)
    c = np.sqrt(3) / 6
    for i in range(steps):
        r1, r2 = (a * M**(k + 1) * np.cos(M * h * (i + 0.5 + s) + phase) for s in (-c, c))
        A1, A2 = gen(n, E, r1, 0), gen(n, E, r2, 0)
        T = expm(h / 2 * (A1 + A2) + np.sqrt(3) / 12 * h * h * (A2 @ A1 - A1 @ A2)) @ T
    return np.linalg.matrix_power(T, j)


if __name__ == "__main__":
    for k in range(1, 10):
        exact(k)
    print("A. brackets exact for n = 3, 5, ..., 19")
    for n, a in ((3, 1.3), (5, 1.7), (7, 2.0)):
        k = n // 2
        g = (-1)**k * n / 4 * a * a
        for E in (1.0, -7.0):
            good, bad = (np.poly(expm(gen(n, E, 0, s * g))) for s in (1, -1))
            err = [np.abs(np.poly(transfer(n, E, a, 2 * np.pi * j)) - good).max() for j in (4, 8, 16, 32)]
            print(f"B. n = {n}, E = {E}: errors {[f'{e:.1e}' for e in err]}, opposite sign {np.abs(bad - good).max():.1e}")
            assert all(3.5 < x / y < 4.5 for x, y in pairwise(err)) and err[-1] < 0.05 * np.abs(bad - good).max()
    monotone()
    print("C. two monotone quantities for n = 3 exact")
    print("PASS")
