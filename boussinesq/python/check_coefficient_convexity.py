"""Test of a conjecture on the coefficients C_j of Theorem XII.7.2 (notes/zero-slope-gap.md, #239). Evidence,
not a proof.

F(t) = B(e^{-t}) for t > 0, 1 - F(-t) for t < 0, F(0) = 1/2, B the polynomial of XII.7.2. For points x, y and z_1, ...,
z_k let S be the sum over the cyclic orders of the k+2 points of the products of F over the differences of neighbours.
(A) S(x, y; z) is positive definite in (x, y) for fixed z: smallest eigenvalue on a grid, k = 1, 2, 3, random z,
orders 3, 5, 7.
(B) consequence: C_j(a) >= C_j(mean of a) for j = 1..6, on a circle with four weights a (periodized, twisted kernel).
k = 0 is proved in notes/zero-slope-expansion.md.
"""
from itertools import pairwise, permutations
from math import comb

import numpy as np


def edge(r):
    co = [0.0]+[(-1)**(p+1)*comb(2*r, r+p)/comb(2*r, r) for p in range(1, r+1)]

    def f(t):
        b = np.polynomial.polynomial.polyval(np.exp(-np.abs(t)), co)
        return np.where(t > 0, b, np.where(t < 0, 1-b, 0.5))
    return f


def cyclic(f, x, z):
    inner = f(z[:, None]-z[None, :])
    into, out = f(x[:, None]-z[None, :]), f(z[:, None]-x[None, :])
    direct = f(x[:, None]-x[None, :])

    def path(s):
        if not s:
            return direct
        w = np.prod([inner[u, v] for u, v in pairwise(s)])
        return w*np.outer(into[:, s[0]], out[s[-1]])
    return sum(path(s[:m])*path(s[m:]).T for s in permutations(range(len(z))) for m in range(len(z)+1))


def main():
    rng = np.random.default_rng(3)
    ok = True
    x = np.linspace(-5, 5, 31)
    n, length, beta = 160, 24.0, 0.45
    y = np.arange(n)*length/n
    weights = [np.exp(1.5*np.sin(6*np.pi*y/length)), np.exp(rng.normal(size=n)), 1e-3+5*np.exp(-4*(y-12)**2),
               1.0+(y > 12)*3.0]
    for r in (1, 2, 3):
        f = edge(r)
        low = []
        for k in (1, 2, 3):
            e = [np.linalg.eigvalsh(cyclic(f, x, z)) for z in rng.uniform(-3, 3, (25, k))]
            low.append(min(v[0]/v[-1] for v in e))
        t = y[:, None]-y[None, :]
        ker = sum(np.exp(beta*(t+w*length))*f(t+w*length) for w in range(-2, 3))*length/n
        ratio = [np.trace(np.linalg.matrix_power(a[:, None]*ker, j+1))
                 / np.trace(np.linalg.matrix_power(a.mean()*ker, j+1))
                 for a in weights for j in range(1, 7)]
        good = min(low) > 0 and min(ratio) > 1
        ok &= good
        print(f'order {2*r+1}: smallest/largest eigenvalue for 1, 2, 3 fixed points', ' '.join(f'{v:.1e}' for v in low),
              f'; smallest C_j(a)/C_j(mean) {min(ratio):.4f}', 'ok' if good else 'FAIL')
    print('ALL PASS' if ok else 'FAIL')
    raise SystemExit(0 if ok else 1)


if __name__ == '__main__':
    main()
