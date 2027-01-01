"""Codex. Finite diagnostics of notes/sign-stability.md. Natural logarithms."""
from itertools import combinations
from math import log, sqrt

import numpy as np

if not __debug__:
    raise RuntimeError("Assertions required")
rng = np.random.default_rng(117)
C = (3-2*sqrt(2))/4
B = 1-1/sqrt(2)


def entropy(x):
    q = x[x > 0]
    return -q @ np.log(q)


def walsh(x):
    a = x.copy()
    w = 1
    while w < len(x):
        y = a.reshape(-1, 2*w)
        l, r = y[:, :w].copy(), y[:, w:].copy()
        y[:, :w], y[:, w:] = l+r, l-r
        w *= 2
    return a/sqrt(len(x))


def check(x, cuts, weights):
    # Bit i indicates coordinate i in little-endian order.
    N = len(x)
    n = N.bit_length()-1
    V = N-1
    assert np.allclose(x, x[::-1]) and abs(x.sum()-1) < 1e-10
    a = walsh(np.sqrt(x))
    delta = 1-a[0]**2
    assert all(abs(a[1<<i]) < 1e-12 for i in range(n))
    ix = np.arange(N)
    prob = np.zeros(N)
    for A, w in zip(cuts, weights):
        prob += w*((ix&A != 0)&(ix&(V^A) != 0))
    p = min(prob[(1<<i)+(1<<j)] for i, j in combinations(range(n), 2))
    assert p > 0
    H = entropy(x)
    weighted = error = first = mean = 0.
    for A, w in zip(cuts, weights):
        j, k = ix&A, ix&(V^A)
        I = entropy(np.bincount(j, weights=x))+entropy(np.bincount(k, weights=x))-H
        S = (j != 0)&(k != 0)
        u = a[0]*a[S]
        v = a[j[S]]*a[k[S]]
        assert ((u-v)**2).sum() <= I+1e-11
        W = w/prob[S]
        weighted += W@((u-v)**2)
        error += W@(v*v)
        first += W@(u*u)
        mean += w*I
    assert abs(first-delta*(1-delta)) < 1e-10
    assert error <= delta**2+1e-10
    assert weighted*p <= mean+1e-10
    assert mean >= p*min(C, B*delta)-1e-10
    return mean/(p*delta) if delta > 1e-7 else np.inf


def cases():
    ratios = []
    for n in range(2, 9):
        N = 1<<n
        # Highly nonuniform cut measures with no atom below 1e-7.
        cuts = list(range(1, N//2))
        cuts += list(1<<i for i in range(n))
        for trial in range(30):
            weights = rng.random(len(cuts))**6+1e-5
            weights /= weights.sum()
            x = rng.random(N)**3
            if trial % 3 == 0:
                x[rng.random(N) < .9] = 0
                x[0] = 1
            if trial % 3 == 1:
                x = 1+.04*x
            x = x+x[::-1]
            ratios.append(check(x/x.sum(), cuts, weights))
    # An affine parity law, tested on the seven hyperplane cuts of the binary cube.
    x = np.zeros(256)
    planes = [sum(1<<j for j in range(8) if bin(j&i).count('1') % 2) for i in range(1, 8)]
    x[[0, 255]+planes+[255-i for i in planes]] = 1/16
    ratios.append(check(x, planes, np.ones(7)/7))
    # A nonseparating cut cannot detect a correlated pair confined to a block.
    x = np.zeros(8)
    x[[0, 3, 4, 7]] = 1/4
    assert abs(entropy(x)-2*log(2)) < 1e-12
    assert np.linalg.matrix_rank(x.reshape(2, 4)) == 1
    assert np.isclose(1-walsh(np.sqrt(x))[0]**2, .5)
    print(len(ratios), "cases passed; least sampled E[I]/(p*delta)", min(ratios))


if __name__ == "__main__":
    cases()
