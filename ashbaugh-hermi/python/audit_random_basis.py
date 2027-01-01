"""Claude. Checks for notes/random-basis.md. Floating point diagnostics, not a proof."""
from fractions import Fraction as F
from itertools import combinations
from math import comb

import numpy as np
from scipy.optimize import linprog

rng = np.random.default_rng(7)


def matroid(n, r, dependent):
    """All r-sets are bases except those containing a listed dependent set."""
    B = [b for b in combinations(range(n), r) if not any(set(D) <= set(b) for D in dependent)]
    return n, r, np.array([[i in b for i in range(n)] for b in B], float)


def vectors(X):
    r, n = X.shape
    B = [b for b in combinations(range(n), r) if abs(np.linalg.det(X[:, b])) > 1e-9]
    return n, r, np.array([[i in b for i in range(n)] for b in B], float)


vamos = matroid(8, 4, [(0, 1, 2, 3), (0, 1, 4, 5), (2, 3, 4, 5), (2, 3, 6, 7), (4, 5, 6, 7)])
fano = matroid(7, 3, [(0, 1, 2), (0, 3, 4), (0, 5, 6), (1, 3, 5), (1, 4, 6), (2, 3, 6), (2, 4, 5)])
K4 = vectors(np.array([[1, 1, 1, 0, 0, 0], [-1, 0, 0, 1, 1, 0], [0, -1, 0, -1, 0, 1]], float))
E8 = matroid(8, 4, [(0, 1, 2, 3), (4, 5, 6, 7), (0, 1, 4, 5), (2, 3, 6, 7), (0, 1, 6, 7), (2, 3, 4, 5), (0, 2, 4, 6),
                    (1, 3, 5, 7), (0, 2, 5, 7), (1, 3, 4, 6), (0, 3, 4, 7), (1, 2, 5, 6), (0, 3, 5, 6), (1, 2, 4, 7)])


def study(name, M, fields=300):
    n, r, B = M
    sets = np.array([[A >> i & 1 for i in range(n)] for A in range(1, 2**n)], float)
    N = B @ sets.T
    rank = N.max(0)
    worst, cov = 0, -1
    for t in range(fields):
        w = np.exp(B @ (rng.normal(size=n) * rng.choice([0, .5, 2, 5])))
        w /= w.sum()
        mean = w @ N
        var = w @ N**2 - mean**2
        ok = rank - mean > 1e-5
        worst = max(worst, (var[ok] / (rank - mean)[ok]).max())
        p = w @ B
        C = B.T @ (B * w[:, None]) - np.outer(p, p)
        np.fill_diagonal(C, -1)
        cov = max(cov, C.max())
    # Lambda and M by linear programming
    f = np.r_[0, sets.sum(1) - rank]
    V = 2**n - 1
    pairs = list(combinations(range(n), 2))
    inside = np.array([sets[:, i] * sets[:, j] for i, j in pairs]).T
    cut = np.array([(sets[:-1, i] != sets[:-1, j]) for i, j in pairs], float).T
    L = -linprog(np.r_[np.zeros(n), -np.ones(len(pairs))], A_ub=-np.c_[sets, inside], b_ub=-f[1:],
                 A_eq=np.ones((1, n + len(pairs))), b_eq=[f[V]]).fun
    M_ = -linprog(-np.ones(len(pairs)), A_ub=cut, b_ub=f[V] - f[1:V] - f[1:V][::-1]).fun
    print("%-6s bases %3d  largest variance/shortfall %.4f  largest covariance %.4f  Lambda %.4f  M %.4f  ratio %.4f"
          % (name, len(B), worst, cov, L, M_, L / M_))
    return worst, cov, L / M_


for name, M in (("K4", K4), ("Vamos", vamos)):
    v, c, q = study(name, M)
    assert v <= 1 + 1e-9 and c <= 1e-9 and q >= 3 / 8
U13 = matroid(3, 1, [])
for name, M in (("Fano", fano), ("U(1,3)", U13)):        # rank at most three, Section 2
    v, c, q = study(name, M)
    assert v <= 1 + 1e-9 and c <= 1e-9 and q >= 3 / 8
assert abs(study("AG32", E8)[2] - 1) < 1e-7              # identically self-dual, Section 3

# Section 2: the Lorentzian inequality gives what is needed exactly for ranks at most five


def enough(r):
    return all(F((k + 1) * (r - k + 1), k * (r - k)) >= F(m - k + 1, m - k) for m in range(2, r) for k in range(1, m))


assert [enough(r) for r in range(1, 9)] == [True] * 5 + [False] * 3

# Rank six: at most three of 40 sites, the other 40 sites generic, weight w on the second group
b = [comb(40, 3 - j) * comb(40, 3 + j) for j in range(4)]
assert 2 * b[0] * b[2] > b[1] ** 2
c = [b[j] * F(1, 1000) ** j for j in range(4)]
s = sum(c)
mean = sum(j * c[j] for j in range(4)) / s
var = sum(j * j * c[j] for j in range(4)) / s - mean ** 2
assert var > mean
print("rank six, variance/shortfall - 1 =", float(var / mean - 1))

# Section 1: |B cap S| for the Vamos matroid has a real-rooted generating polynomial (sampled)
n, r, B = vamos
for t in range(400):
    S = rng.random(n) < .5
    w = np.exp(B @ rng.normal(size=n))
    N = (B @ S).astype(int)
    a = np.trim_zeros(np.bincount(N, w, r + 1))
    z = np.roots(a) if len(a) > 1 else np.zeros(1)
    assert abs(z.imag).max() < 1e-5 * (1 + abs(z).max())

# Section 3: ranks of random self-dual binary codes, and entropies of random pure states of qubits


def self_dual_value(h, n):
    V = 2**n - 1
    pairs = list(combinations(range(n), 2))
    X = np.arange(1, V + 1)
    sets = np.array([[A >> i & 1 for i in range(n)] for A in X], float)
    ins = np.array([sets[:, i] * sets[:, j] for i, j in pairs]).T
    cut = np.array([sets[:-1, i] != sets[:-1, j] for i, j in pairs], float).T
    I = np.array([h[A] + h[V ^ A] - h[V] for A in range(1, V)])
    M = -linprog(-np.ones(len(pairs)), A_ub=cut, b_ub=I).fun
    # largest pair game: b(S) - y(inside S) <= h(S), equality at V
    L = -linprog(np.r_[np.zeros(n), -np.ones(len(pairs))], A_ub=np.c_[sets, -ins][:-1], b_ub=h[1:V],
                 A_eq=np.r_[np.ones(n), -np.ones(len(pairs))][None],
                 b_eq=[h[V]], bounds=[(None, None)] * n + [(0, None)] * len(pairs)).fun
    return L, M


def code_rank(rows, n):
    h = np.zeros(2**n)
    for A in range(1, 2**n):
        basis = []
        for v in (row & A for row in rows):
            for u in basis:
                v = min(v, v ^ u)
            if v:
                basis.append(v)
        h[A] = len(basis)
    return h


done = 0
while done < 6:                                          # self-dual codes of length 8
    rows = []
    span = {0}
    while len(rows) < 4:
        v = int(rng.integers(1, 256))
        if v not in span and bin(v).count("1") % 2 == 0 and all(bin(v & u).count("1") % 2 == 0 for u in rows):
            rows.append(v)
            span |= {x ^ v for x in span}
    L, M = self_dual_value(code_rank(rows, 8), 8)
    assert abs(L - M) < 1e-7
    done += 1
for n in (3, 4, 5):
    psi = rng.normal(size=(2,) * n) + 1j * rng.normal(size=(2,) * n)
    psi /= np.linalg.norm(psi)
    h = np.zeros(2**n)
    for A in range(1, 2**n - 1):
        a = [i for i in range(n) if A >> i & 1]
        o = [i for i in range(n) if not A >> i & 1]
        q = np.linalg.svd(psi.transpose(a + o).reshape(2**len(a), -1), compute_uv=False)**2
        q = q[q > 1e-15]
        h[A] = -(q * np.log(q)).sum()
    L, M = self_dual_value(h, n)
    assert abs(L - M) < 1e-6
    print("pure state,", n, "qubits: Lambda = M = %.5f" % M)
print("ALL PASS")
