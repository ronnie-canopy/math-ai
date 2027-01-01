"""VII. Odd-order prescription by scalar potential variations.

Exact modular rank tests use two adjacent constant pieces (before
smoothing) with jets based at their interface. One piece alone cannot
give all diagonal directions. Check the general flux, dilation, and
indicial algebra separately. Floating checks of wedge propagation are
normalized before taking determinants to avoid overflow.
"""
import numpy as np
import sympy as sp
from flint import nmod_mat
from scipy.linalg import expm


def generator(n, c, g):
    a = sp.zeros(n)
    for j in range(n-1):
        a[j, j+1] = 1
    a[n-1, 0] = sp.I*c
    a[n-2, 0] = a[n-1, 1] = -g
    return a


def identities(n):
    k = n//2
    c, g = sp.symbols("c g", real=True)
    a = generator(n, c, g)
    flux = sp.zeros(n)
    for j in range(n):
        flux[j, n-1-j] = (-1)**j
    assert (flux*a+a.conjugate().T*flux).is_zero_matrix
    # For a power x^s, g=gamma x^(-2k). Check flux and indicial equations.
    s, gamma = sp.symbols("s gamma", real=True)
    coeff = sum((-1)**j*sp.ff(s, j)*sp.ff(s, n-1-j) for j in range(n))/2
    ind = sp.ff(s, n)+2*gamma*(s-k)
    assert sp.expand((2*s-2*k)*(coeff+gamma)-ind) == 0
    z = s-k
    assert sp.expand(ind-z*(sp.prod(z**2-j**2 for j in range(1, k+1))+2*gamma)) == 0
    # The contravariant coefficient of the decaying power uses the last jet.
    # For the companion-row map this coefficient is 1 / ind'(s).
    a0 = -sp.Rational(51, 100)
    fixed = -coeff.subs(s, a0)
    poly = ind.subs(gamma, fixed)
    assert sp.gcd(poly, poly.diff(s)) == 1
    assert poly.subs(s, a0) == 0 and poly.diff(s).subs(s, a0) != 0
    roots = np.roots([float(v) for v in sp.Poly(poly, s).all_coeffs()])
    assert sum(r.real < -.5 for r in roots) == 1
    assert min(abs(r.real+.5) for r in roots) > .009


def ranks(n):
    # Reduction modulo p with i^2=-1. A nonzero maximal minor certifies
    # full complex rank over Q(i), hence real rank in the flux algebra.
    p = 65537
    ii = 256
    assert ii**2 % p == p-1
    energies = [-1, 0, 1, 4]
    target = len(energies)*(n*n-1)
    off = len(energies)*n*(n-1)
    y = np.zeros((n, n), dtype=np.int64)
    y[-1, 0] = ii
    all_rows = []
    for value in [11, 23]:
        a = np.stack([np.eye(n, k=1, dtype=np.int64)+(value-e)*y for e in energies])
        b = np.stack([y for _ in energies])
        rows = []
        for _ in range(off+1):
            rows.append(b.flatten().tolist())
            b = (b@a-a@b) % p
        assert nmod_mat(rows, p).rank() == off+1
        all_rows.extend(rows)
    rank = nmod_mat(all_rows, p).rank()
    assert rank == target, (n, rank, target)
    print(f"n={n}: rank {rank} at four energies")


def wedge(n, energy):
    k = n//2
    roots = sorted(np.roots([1]+[0]*(n-1)+[1j*energy]), key=lambda z: -z.real)
    assert abs(roots[k].real) < 1e-12
    v = np.array([[t**j for t in roots] for j in range(n)])
    # The growing k-plane dominates only on the exterior power.

    def transfer(c, g, width):
        a = np.array(generator(n, c-energy, g), dtype=complex)
        return np.linalg.solve(v, expm(width*a)@v)
    left = transfer(.3, -.2, .7)
    right = transfer(-.5, .1, .8)
    want = np.linalg.det(left[:k, :k])*np.linalg.det(right[:k, :k])
    # Cauchy-Binet after removing the sum of the k growing exponents.
    from itertools import combinations

    def normalized(gap):
        out = 0j
        for idx in combinations(range(n), k):
            rate = sum(roots[j] for j in idx)-sum(roots[:k])
            out += np.linalg.det(right[:k, idx])*np.linalg.det(left[idx, :k])*np.exp(gap*rate)
        return out
    assert abs(normalized(0)-np.linalg.det((right@left)[:k, :k])) < 1e-11
    assert abs(normalized(110)-want) < 1e-11


def main():
    for n in [3, 5, 7, 9]:
        identities(n)
        ranks(n)
        for sign in [-1, 1]:
            wedge(n, sign)
    print("ALL PASS: plateau rank, flux, Euler tails and separated wedge factors")


if __name__ == "__main__":
    main()
