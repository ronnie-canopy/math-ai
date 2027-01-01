"""IX.5.6. One real coefficient, including the transfer at zero.

Verify the principal rotation and the simple root labels symbolically,
enumerate the dominant spectral ties for the two drift signs exactly,
and compute the joint variation span modulo a prime. Also test every
intersection dimension along a Weyl word, with the linked reflections
in dimension seven. These finite tests cannot certify the semigroup or
the smooth selection and limiting arguments.
"""
from itertools import pairwise
from math import comb, factorial

import numpy as np
import sympy as sp
from flint import nmod_mat


def structure(k):
    n = 2*k+1
    shift = sp.eye(n)[1:, :].col_join(sp.zeros(1, n))
    f = sp.zeros(n)
    rot = sp.zeros(n)
    for j in range(n):
        # Quarter turn on x^(n-1-j)y^j/j!
        rot[n-1-j, j] = (-1)**j*sp.Rational(factorial(n-1-j), factorial(j))
        if j:
            f[j, j-1] = j*(n-j)
    assert rot**2 == sp.eye(n) and rot*shift*rot == -f
    h = (shift*f-f*shift)/2
    assert list(h.diagonal()) == list(range(k, -k-1, -1))
    x = sp.zeros(n)
    x[n-2, 0] = x[n-1, 1] = 1
    for _ in range(n-2):
        x = shift*x-x*shift
    assert x.is_diagonal()
    mu = [x[j, j]-x[j+1, j+1] for j in range(k)]
    assert mu == [(-1)**j*(comb(n-2, j+1)-(comb(n-2, j-1) if j else 0)) for j in range(k)]
    assert all(v != 0 for v in mu)
    assert all(a*b < 0 for a, b in pairwise(mu))
    # The constant roots have angles (2j+eps)*pi/(2k);
    # their ordering by real part is exact via distance from zero.
    ties = set()
    for eps in [0, 1]:
        angles = sorted(min(2*j+eps, 4*k-2*j-eps) for j in range(2*k))
        pos = [a for a in angles if a < k]
        ties.update(j for j in range(1, len(pos)) if pos[j-1] == pos[j])
        if angles.count(k) == 2:
            assert len(pos) == k-1
            ties.add(k)
    assert ties == set(range(1, k+1))
    # Longest word via repeated Coxeter element, in G2 use the two
    # reflecting permutations (adjacent swaps and one middle reversal).
    classes = [[0, 2], [1]] if k == 3 else [[j] for j in range(k)]
    basis = list(range(n))
    counts = {k}
    for _ in range(k):
        for block in classes:
            old = set(basis[:k])
            for j in block:
                if j == k-1:
                    basis[k-1], basis[k+1] = basis[k+1], basis[k-1]
                else:
                    for a in (j, n-2-j):
                        basis[a], basis[a+1] = basis[a+1], basis[a]
            assert len(old-set(basis[:k])) <= 1
            counts.add(len(set(basis[:k]) & set(range(k))))
    assert counts == set(range(k+1))


def joint(k):
    # Span the orbit of the variation under the two adjoint generators.
    n, prime = 2*k+1, 65537
    x = np.eye(n, k=2-n, dtype=np.int64)
    y = np.eye(n, k=1-n, dtype=np.int64)*256
    a = np.stack([np.eye(n, k=1, dtype=np.int64)-lam*y for lam in (0, 1, 2, 7)])
    b = np.stack([x]*4)
    rows = []
    queue = [b]
    piv = {}
    for u in queue:
        v = u.flatten().copy()
        for col, z in piv.items():
            if v[col]:
                v = (v-v[col]*z) % prime
        nz = np.flatnonzero(v)
        if not len(nz):
            continue
        i = nz[0]
        piv[i] = (v*pow(int(v[i]), -1, prime)) % prime
        rows.append(u.flatten().tolist())
        for c in (a, b):
            queue.append((u@c-c@u) % prime)
    rank = nmod_mat(rows, prime).rank()
    target = (14 if k == 3 else n*k)+3*(n*n-1)
    assert rank == target
    print(n, rank)


if __name__ == "__main__":
    for size in range(1, 13):
        structure(size)
    for size in range(1, 6):
        joint(size)
    print("ALL PASS")
