"""Tests for notes/claude-forest-review.md, against the stability parts of tex/heat-trace-bound.tex.

1. The local constant beta (1 - 2u / sinh 2u) in the potential stability estimate, from Gaussian widths.
2. The common center estimate (G) on Gaussian inputs with separate widths and centers.
3. The sharp graph constant where the root probabilities sum to one.
4. Every edge given its own exponent, equal to its spanning tree probability, and the entropy formula for the constant.
Floating point. Not a proof.
5. The two divergence bounds and the mixing identity used to recover the full state.
"""
from itertools import combinations

import numpy as np
from scipy.optimize import minimize

if not __debug__:
    raise SystemExit("Assertions required")
RNG = np.random.default_rng(27)


def local_constant():
    out = []
    for u in (0.1, 0.5, 1, 2, 5):
        beta = u / np.tanh(u)
        target = beta * (1 - 2 * u / np.sinh(2 * u))
        for v in (1 - 1e-3, 1 + 1e-3):
            loop = np.sinh(u) / np.sinh(u / np.sqrt(v)) * v**(-beta / 2)
            affinity = np.sqrt(2 * np.sqrt(v) / (1 + v))
            ratio = (1 - loop) / (2 - 2 * affinity)
            assert abs(ratio / target - 1) < 5e-3
        out.append(f"  u {u}: beta {beta:.4f}, upper limit for the constant {min(0.5, target):.5f}")
    return "\n".join(out)


def laplacian(m, edges, w):
    L = np.zeros((m, m))
    for (i, j), c in zip(edges, w):
        L[i, i] += c
        L[j, j] += c
        L[i, j] -= c
        L[j, i] -= c
    return L


def deficit(P, theta, var, scale, center):
    """1 - ratio in dimension one, f_i^{p_i} the density of N(center_i, scale_i var_i), r = 1/2 so covariance inv(P)."""
    prec = theta / (scale * var)
    A = P - np.diag(np.diag(P)) + np.diag(np.diag(P) - X_OF(P) + prec)
    b = prec * center
    log_int = -0.5 * np.linalg.slogdet(A)[1] + 0.5 * b @ np.linalg.solve(A, b) - 0.5 * prec @ center**2
    log_int -= 0.5 * theta @ np.log(scale * var)
    log_best = -0.5 * np.linalg.slogdet(P)[1] - 0.5 * theta @ np.log(var)
    return -np.expm1(log_int - log_best)


def X_OF(P):
    return P.sum(axis=1)                              # the Laplacian has zero row sums


def distance(var, scale, center, b):
    v = scale * var
    affinity = np.sqrt(2 * np.sqrt(v * var) / (v + var)) * np.exp(-(center - b)**2 / (4 * (v + var)))
    return (2 - 2 * affinity).sum()


def common_center():
    graphs = {"edge": (2, [(0, 1)]), "path": (3, [(0, 1), (1, 2)]), "star": (4, [(0, 1), (0, 2), (0, 3)]),
              "4-cycle": (4, [(0, 1), (1, 2), (2, 3), (3, 0)])}
    out = []
    for name, (m, edges) in graphs.items():
        x = RNG.uniform(0.3, 3, m)
        P = laplacian(m, edges, RNG.uniform(0.3, 3, len(edges))) + np.diag(x)
        R = np.linalg.inv(P)
        theta, var = x * np.diag(R), np.diag(R)
        assert abs(deficit(P, theta, var, np.ones(m), np.full(m, 1.7))) < 1e-12
        worst = np.inf
        for size in (0.02, 0.2, 1, 3):
            for _ in range(1500):
                scale, center = np.exp(size * RNG.normal(size=m)), size * RNG.normal(size=m)
                if RNG.random() < 0.3:
                    scale = np.ones(m)
                gap = deficit(P, theta, var, scale, center)
                assert gap > -1e-12
                grid = np.linspace(center.min(), center.max(), 41)
                best = min(distance(var, scale, center, b) for b in grid)
                worst = min(worst, gap / best)
        assert worst > 0
        out.append(f"  {name}: smallest deficit / distance^2 = {worst:.4f}")
    return "\n".join(out)


def face_value(L, theta):
    """sup over b of theta.b - log det(L + diag(e^b)); b is fixed up to a common shift, here -18."""
    def f(c):
        b = np.r_[0, c] - 18
        return np.linalg.slogdet(L + np.diag(np.exp(b)))[1] - theta @ b
    start = np.log(theta[1:] / theta[0]) + 0.3
    return -minimize(f, start, method="Nelder-Mead", options={"xatol": 1e-9, "fatol": 1e-12}).fun


def tree_face():
    for m, edges in ((2, [(0, 1)]), (3, [(0, 1), (1, 2)]), (4, [(0, 1), (1, 2), (2, 3), (3, 0), (0, 2)])):
        L = laplacian(m, edges, RNG.uniform(0.5, 2, len(edges)))
        trees = np.linalg.det(L[1:, 1:])
        theta = RNG.dirichlet(np.ones(m) * 2)
        assert abs(face_value(L, theta) - (theta @ np.log(theta) - np.log(trees))) < 1e-5
    return "sharp constant at total root probability one equals the spanning tree formula"


def edge_exponents():
    """Trees of the graph with its extra root vertex, vertex 0. Constant for unit-mass inputs, dimension one."""
    for n, edges in ((3, [(0, 1), (0, 2), (1, 2)]), (4, list(combinations(range(4), 2))),
                     (5, [(0, i) for i in range(1, 5)] + [(1, 2), (2, 3), (3, 4), (4, 1)])):
        w = RNG.uniform(0.3, 3, len(edges))
        B = np.zeros((len(edges), n))
        for k, (i, j) in enumerate(edges):
            B[k, i], B[k, j] = 1, -1
        B = B[:, 1:]
        weights = np.array([np.prod(w[list(T)]) * round(np.linalg.det(B[list(T)])**2)
                            for T in combinations(range(len(edges)), n - 1)])
        prob = weights / weights.sum()
        p = np.array([sum(q for q, T in zip(prob, combinations(range(len(edges)), n - 1)) if k in T)
                      for k in range(len(edges))])
        M = B.T @ (w[:, None] * B)
        assert np.allclose(p, w * np.einsum("ij,jk,ik->i", B, np.linalg.inv(M), B))
        entropy = -sum(q * np.log(q) for q in prob if q > 0)

        def gauss(a, p=p, B=B):
            return p @ np.log(a / p) - np.linalg.slogdet(B.T @ (a[:, None] * B))[1]
        best = -(p @ np.log(p)) - entropy
        assert abs(gauss(w) - best) < 1e-10
        assert all(gauss(w * np.exp(s * RNG.normal(size=len(w)))) <= best + 1e-10 for s in (0.01, 0.3, 2)
                   for _ in range(300))
    return "edge exponents are tree probabilities, log constant is (d/2)(sum of -p log p minus tree entropy)"


def mixing():
    """States on the first 12 oscillator modes, dimension one, positions on a grid."""
    x = np.linspace(-11, 11, 4001)
    h = [np.exp(-x**2 / 2) / np.pi**0.25, np.sqrt(2) * x * np.exp(-x**2 / 2) / np.pi**0.25]
    for n in range(1, 11):
        h.append(np.sqrt(2 / (n + 1)) * x * h[n] - np.sqrt(n / (n + 1)) * h[n - 1])
    h, dx = np.array(h), x[1] - x[0]
    low = np.diag(np.sqrt(np.arange(1, 12)), 1)
    kinetic = -(low - low.T) @ (low - low.T) / 2      # truncation affects only the last modes, kept empty below

    def xlogx(v):
        return np.where(v > 1e-15, v * np.log(np.maximum(v, 1e-300)), 0)
    u, t = 0.8, 0.9
    beta = u / np.tanh(u)
    log_c = beta / 2 * np.log(u**2 / (np.pi * beta * t)) - np.log(2 * np.sinh(u))

    def data(A):
        S = -xlogx(np.linalg.eigvalsh(A)).sum()
        rho = np.maximum(np.einsum("ix,ij,jx->x", h, A, h), 0)
        H = -xlogx(rho).sum() * dx
        return S, rho, H, t * np.trace(kinetic @ A) + beta * H + log_c - S

    for _ in range(300):
        pair = []
        for _ in range(2):
            G = RNG.normal(size=(12, RNG.integers(1, 12))) * np.exp(-RNG.uniform(0, 1) * np.arange(12))[:, None]
            G[10:] = 0
            pair.append(G @ G.T / np.sum(G**2))
        A, B = pair
        (SA, p, HA, EA), (SB, q, HB, EB), (SM, _, HM, EM) = data(A), data(B), data((A + B) / 2)
        JQ, JX = SM - (SA + SB) / 2, HM - (HA + HB) / 2
        assert min(EA, EB, EM) > 0
        assert abs(JQ + EM - (EA + EB) / 2 - beta * JX) < 1e-9
        assert JQ >= np.abs(np.linalg.eigvalsh(A - B)).sum()**2 / 16 - 1e-12
        assert JX <= ((np.sqrt(p) - np.sqrt(q))**2).sum() * dx + 1e-9
    return "mixing identity and both divergence bounds hold for 300 random pairs of states"


if __name__ == "__main__":
    print("local constant agrees with beta (1 - 2u / sinh 2u)")
    print(local_constant())
    print("common center estimate, Gaussian inputs")
    print(common_center())
    print(tree_face())
    print(edge_exponents())
    print(mixing())
    print("PASS")
