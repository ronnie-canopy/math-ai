"""Try to violate the mixed-state inequality (M) of the heat draft in one dimension. Floating point.

States are mixtures of orthonormal modes in the span of the first 10 Hermite functions. The mode
probabilities are held fixed during each search, since otherwise it drifts to the pure Gaussian state,
where equality is classical. The ratio (K exp(2 H_x)) / (2 pi e (a + 1/2)^2) should never fall below one. Also checks
E y^M = T(1, y) / n^(n - 2) by listing every labelled tree on n <= 7 vertices.
"""
from concurrent.futures import ProcessPoolExecutor
from itertools import product
from math import comb

import numpy as np
from scipy.optimize import brentq, minimize

N = 10
X = np.linspace(-14, 14, 2801)
DX = X[1] - X[0]
PHI = [np.pi**-0.25 * np.exp(-X * X / 2)]
PHI.append(np.sqrt(2) * X * PHI[0])
for n in range(1, N - 1):
    PHI.append(np.sqrt(2 / (n + 1)) * X * PHI[n] - np.sqrt(n / (n + 1)) * PHI[n - 1])
PHI = np.array(PHI)
D = np.zeros((N + 1, N))                               # derivative of Hermite functions, exact
for n in range(N):
    if n:
        D[n - 1, n] = np.sqrt(n / 2)
    D[n + 1, n] = -np.sqrt((n + 1) / 2)
KIN = D.T @ D


def h(a):
    return (1 + a) * np.log1p(a) - a * np.log(a)


WEIGHTS = {
    "pure": [1.0],
    "equal 2": [0.5, 0.5],
    "0.9, 0.1": [0.9, 0.1],
    "equal 4": [0.25] * 4,
    "geometric, ratio 0.3": [0.7 * 0.3**n for n in range(6)],
    "geometric, ratio 0.45": [0.55 * 0.45**n for n in range(8)],
}


def ratio(modes, p):
    r = len(p)
    c, _ = np.linalg.qr(modes.reshape(N, r))
    rho = p @ (c.T @ PHI)**2
    hx = -np.sum(rho * np.log(rho + 1e-300)) * DX
    k = p @ np.einsum("ij,ik,kj->j", c, KIN, c)
    s = -np.sum(p * np.log(p))
    a = 0.0 if s < 1e-12 else brentq(lambda t: h(t) - s, 1e-14, 50)
    return k * np.exp(2 * hx) / (2 * np.pi * np.e * (a + 0.5)**2)


def search(item):
    name, seed = item
    p = np.array(WEIGHTS[name]) / sum(WEIGHTS[name])
    start = np.random.default_rng(seed).normal(size=N * len(p))
    result = minimize(ratio, start, args=(p,), method="L-BFGS-B", options={"maxiter": 300})
    return name, result.fun


def tree_polynomial(n):
    """Coefficients of the sum of y^M over labelled trees with root 0, breadth-first, increasing labels."""
    out = np.zeros(comb(n, 2) + 1, dtype=int)
    for code in product(range(n), repeat=n - 2):
        degree = [1 + code.count(i) for i in range(n)]
        near = [[] for _ in range(n)]
        for v in code:
            leaf = degree.index(1)
            near[leaf].append(v)
            near[v].append(leaf)
            degree[leaf] -= 1
            degree[v] -= 1
        i, j = [q for q in range(n) if degree[q] == 1]
        near[i].append(j)
        near[j].append(i)
        queue, seen, total = [0], {0}, 0
        while queue:
            total += len(queue) - 1
            v = queue.pop(0)
            new = sorted(set(near[v]) - seen)
            seen.update(new)
            queue += new
        out[total] += 1
    return out


def connected(n):
    """Connected labelled graphs by number of edges, through the usual recursion on the root component."""
    c = {1: np.array([1])}
    for m in range(2, n + 1):
        total = np.array([comb(comb(m, 2), e) for e in range(comb(m, 2) + 1)], dtype=object)
        for k in range(1, m):
            rest = np.array([comb(comb(m - k, 2), e) for e in range(comb(m - k, 2) + 1)], dtype=object)
            part = comb(m - 1, k - 1) * np.convolve(c[k], rest)
            total[:len(part)] -= part
        c[m] = total
    return c[n]


if __name__ == "__main__":
    with ProcessPoolExecutor(6) as pool:
        best = {}
        for name, value in pool.map(search, [(n, k) for n in WEIGHTS for k in range(12)]):
            assert value > 1 - 1e-6, (name, value)
            best[name] = min(best.get(name, 9), value)
    for name, value in best.items():
        print(f"smallest ratio, weights {name}: {value:.6f}")
    a = 0.8                                            # thermal state, equality expected
    p = (a / (1 + a))**np.arange(60) / (1 + a)
    var = np.sum(p * (np.arange(60) + 0.5))
    print("thermal state ratio", var * 2 * np.pi * np.e * var / (2 * np.pi * np.e * (a + 0.5)**2))
    for n in range(3, 8):
        trees, graphs = tree_polynomial(n), connected(n)
        shifted = np.zeros(len(trees), dtype=object)   # expand in y - 1
        for m, count in enumerate(trees):
            for k in range(m + 1):
                shifted[k] += int(count) * comb(m, k)
        excess = [int(graphs[n - 1 + k]) for k in range(len(graphs) - n + 1)]
        assert list(shifted[:len(excess)]) == excess and not any(shifted[len(excess):]), n
    print("tree identity checked through n = 7")
    print("PASS")
