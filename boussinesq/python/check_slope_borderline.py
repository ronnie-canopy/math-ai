"""Sparse endpoint proof, notes/slope-borderline.md. Finite algebra only."""
from fractions import Fraction as Q
from itertools import product
from math import isqrt

import numpy as np


def endpoints():
    # With one unit of growth per cell, extrema include the two exchanges.
    for k in range(1, 10):
        for sign in (1, -1):
            heights = (list(range(k))+[k, k] if sign == 1 else
                       [0]+list(range(0, -k, -1))+[-k])
            for s in (1, -1):
                peak = max(0, s*sign*k)
                assert sum(Q(2)**(2*(s*x-peak)) for x in heights) <= 2+Q(4, 3)
    for steps in product((-1, 1), repeat=9):
        z = [0]
        for step in steps:
            z.append(z[-1]+step)
        for i in range(9):
            for j in range(i+1, 9):
                drops = [z[a]-z[b] for a in (i, i+1) for b in (j, j+1)]
                assert max(drops) == max(z[i:i+2])-min(z[j:j+2])


def scales():
    # R = b^4, alpha = 1 or 1/2. Visit sums omit the common drift factor.
    for b in (2, 3, 7):
        R = b**4
        for t in (2, 4):
            rho = Q(1, b**t)
            for d in range(1, 12):
                h = Q(1, R**d*b**2)
                scale = rho**d/b**(t//2)
                tail = rho**(d+1)/(1-rho)
                hs = 1/(1-Q(1, R**2))+sum((R**2*rho)**i for i in range(1, d+1))
                assert (tail+h*h*hs)/scale <= 4*Q(1, b**(t//2))
                prob = (1-rho)*rho**d/(1-rho**(d+1))
                assert prob*(1-prob)**(3*d*d) >= rho**d/3 or d < 6


def sparse():
    # Verify the rank split and the disjoint support identity in finite sections.
    rng = np.random.default_rng(241)
    for n in (24, 53, 88):
        a = rng.normal(size=n)
        mark = rng.random(n) < .24
        ker = np.tril(np.outer(a, a))
        rare = rng.normal(size=(n, n))*np.outer(mark, mark)
        clean = ker*np.outer(~mark, ~mark)

        def sv(x):
            return np.linalg.svd(x, compute_uv=False)
        np.testing.assert_allclose(sv(clean+rare), np.sort(np.r_[sv(clean), sv(rare)])[::-1][:n],
                                   atol=1e-12)
        size = isqrt(n)
        group = np.arange(n)//size
        far = ker*(group[:, None] > group[None, :])
        assert np.linalg.matrix_rank(far) <= group[-1]
        loss = (ker-clean)*(group[:, None] == group[None, :])
        assert np.sum(loss**2) <= 2*size*max(a**2)*sum(a[mark]**2)


if __name__ == "__main__":
    endpoints()
    scales()
    sparse()
    print("PASS block extrema, geometric scales, thinning and sparse compression")
