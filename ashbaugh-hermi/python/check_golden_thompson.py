"""Floating-point tests of the one-parameter trace inequality in notes/golden-thompson.md, dimension one.

    Tr exp(-t(-d^2/dx^2 + W)) <= C_b(t) (integral of exp(-t W / b))^b,   b >= 1,
    C_b(t) = (u^2 / (pi b t))^(b/2) / (2 sinh u),   u coth u = b.

Also exact enumeration of the rooted spanning forests of a cycle, whose mean number of trees is b.
"""
from fractions import Fraction
from itertools import combinations, product
from math import comb, factorial

import numpy as np
from scipy.integrate import quad
from scipy.linalg import eigh_tridiagonal
from scipy.optimize import brentq, minimize_scalar
from scipy.special import logsumexp


def log_c(b, t):
    if b < 1 + 1e-9:
        return -0.5 * np.log(4 * np.pi * t)
    u = brentq(lambda v: v / np.tanh(v) - b, 1e-7, b + 1)
    return b / 2 * np.log(u * u / (np.pi * b * t)) - np.log(2 * np.sinh(u))


def log_trace(w, half, t, n):
    """Second-order finite differences with zero ends."""
    x, dx = np.linspace(-half, half, n + 2)[1:-1], 2 * half / (n + 1)
    e = eigh_tridiagonal(2 / dx**2 + w(x), -np.ones(n - 1) / dx**2, eigvals_only=True, select="i",
                         select_range=(0, 150))
    return logsumexp(-t * e)


def forests(m):
    """Number of rooted spanning forests of the m-cycle with k trees, by listing edge subsets."""
    out = [0] * (m + 1)
    for keep in product((0, 1), repeat=m):
        if all(keep):
            continue
        start = keep.index(0) + 1
        sizes, size = [], 1
        for i in range(m):
            if keep[(start + i) % m]:
                size += 1
            else:
                sizes.append(size)
                size = 1
        assert sum(sizes) == m
        out[len(sizes)] += int(np.prod(sizes))
    return out


GRAPHS = {
    "complete, 4": (4, list(combinations(range(4), 2))),
    "cycle, 5": (5, [(i, (i + 1) % 5) for i in range(5)]),
    "prism, 6": (6, [(0, 1), (1, 2), (2, 0), (3, 4), (4, 5), (5, 3), (0, 3), (1, 4), (2, 5)]),
}


def graph_ratio(m, edges, r, x, c, a, s):
    """Left over right side of the transitive graph inequality for f = sum c exp(-a (y - s)^2)."""
    lap = np.zeros((m, m))
    for i, j in edges:
        lap[[i, j], [i, j]] += 1
        lap[i, j] -= 1
        lap[j, i] -= 1
    shifted = lap + x * np.eye(m)
    trees = x * np.trace(np.linalg.inv(shifted))
    total = 0
    for k in map(list, product(range(len(c)), repeat=m)):
        form, v = lap / (4 * r) + np.diag(a[k]), a[k] * s[k]
        total += (np.prod(c[k]) * np.pi**(m / 2) / np.sqrt(np.linalg.det(form))
                  * np.exp(v @ np.linalg.solve(form, v) - np.sum(a[k] * s[k]**2)))
    norm = quad(lambda y: np.sum(c * np.exp(-a * (y - s)**2))**(m / trees), -40, 40, limit=400)[0]
    front = np.sqrt((4 * np.pi * r)**m / np.linalg.det(shifted)) * (x * m / (4 * np.pi * r * trees))**(trees / 2)
    return total / (front * norm**trees)


def log_integral(w, half, a):
    x = np.linspace(-half, half, 200001)
    return logsumexp(-a * w(x)) + np.log(x[1] - x[0])


CASES = {
    "oscillator": (lambda x: 4 * x * x, 9, (0.1, 0.5)),
    "|x|": (lambda x: 6 * abs(x), 14, (0.1, 0.5)),
    "quartic": (lambda x: x**4, 6, (0.1, 0.5)),
    "double well": (lambda x: 3 * (x * x - 3)**2, 6, (0.05, 0.3)),
    "tilted, rough": (lambda x: x * x + 5 * np.sin(6 * x) + x, 10, (0.1, 0.6)),
}

if __name__ == "__main__":
    print("case, t, log trace, best bound over b, best b, Golden-Thompson")
    for name, (w, half, times) in CASES.items():
        for t in times:
            coarse, fine = log_trace(w, half, t, 3000), log_trace(w, half, t, 6000)
            exact = fine + (fine - coarse) / 3
            assert abs(fine - coarse) < 2e-3

            def bound(b, w=w, half=half, t=t):
                return log_c(b, t) + b * log_integral(w, half, t / b)
            for b in np.concatenate([[1], np.geomspace(1.001, 60, 60)]):
                assert exact <= bound(b) + 1e-6, (name, t, b)
            best = minimize_scalar(lambda z, bound=bound: bound(1 + np.exp(z)), bounds=(-7, 4), method="bounded")
            print(f"{name:14} {t:4} {exact:10.6f} {best.fun:10.6f} {1 + np.exp(best.x):8.4f} {bound(1):10.6f}")
    # interval of length one: best b gives log H(s), the bound of Theorem 1
    for s in (0.02, 0.1, 0.5):
        y = np.pi * np.e * s
        u = brentq(lambda v, y=y: v * np.tanh(v) - y, 1e-9, y + 2)
        target = u / np.tanh(u) / 2 - np.log(2 * np.sinh(u))
        best = minimize_scalar(lambda z, s=s: log_c(1 + np.exp(z), s), bounds=(-8, 6), method="bounded",
                               options={"xatol": 1e-10})
        assert abs(best.fun - target) < 1e-8 and abs(1 + np.exp(best.x) - u / np.tanh(u)) < 1e-3
        k = np.arange(1, 200)
        assert logsumexp(-s * (np.pi * k)**2) < target
    # finite chain: 1 / (2 sinh(n arcsinh(u / n))) against the Gaussian determinant
    for n, u in ((3, 0.7), (8, 2.0), (20, 1.1)):
        theta = 2 * np.pi * np.arange(n) / n
        det = np.prod(2 - 2 * np.cos(theta) + 4 * u * u / n**2)
        assert abs(det**-0.5 * 2 * np.sinh(n * np.arcsinh(u / n)) - 1) < 1e-10
    # forests on a cycle: closed form, determinant and mean number of trees
    for m in range(3, 13):
        count = forests(m)
        assert count[0] == 0 and all(count[k] == Fraction(2 * m, m + k) * comb(m + k, 2 * k) for k in range(1, m + 1))
        for u in (0.2, 1.0, 3.0):
            v = u / m
            x = 4 * np.sinh(v)**2
            terms = np.array([count[k] * x**k for k in range(m + 1)])
            assert abs(terms.sum() / (4 * np.sinh(u)**2) - 1) < 1e-10
            mean = terms @ np.arange(m + 1) / terms.sum()
            assert abs(mean / (m * np.tanh(v) / np.tanh(u)) - 1) < 1e-10
    u = 1.3
    law = np.array([2 * (2 * u)**(2 * k) / factorial(2 * k) for k in range(1, 40)]) / (4 * np.sinh(u)**2)
    assert abs(law.sum() - 1) < 1e-12 and abs(law @ np.arange(1, 40) - u / np.tanh(u)) < 1e-12
    print("forests on cycles through m = 12, mean number of trees equals the exponent")
    rng = np.random.default_rng(1)
    for name, (m, edges) in GRAPHS.items():
        for r, x in ((0.3, 0.5), (1, 2.0)):
            equal = graph_ratio(m, edges, r, x, np.ones(1), np.array([x / (4 * r)]), np.zeros(1))
            worst = max(graph_ratio(m, edges, r, x, rng.uniform(0.2, 1, 2), rng.uniform(0.1, 2, 2),
                                    rng.uniform(-1, 1, 2))
                        for _ in range(25))
            assert abs(equal - 1) < 1e-8 and worst <= 1 + 1e-8
            print(f"graph {name}: equality case {equal:.10f}, largest random ratio {worst:.4f}")
    print("PASS")
