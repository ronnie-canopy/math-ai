"""Confluent observations in odd order. Test every ordered multiplicity
pattern up to order 11, with equally spaced distinct sites. Compare a
permutation expansion with the two extremal Vandermonde products.
Numerical windings of the leading sum are checks, not interval bounds.
"""
from itertools import pairwise, permutations, product

import numpy as np


def check(n):
    m = (n+1)//2
    roots = np.exp(1j*np.pi*(2*np.arange(n)+m % 2)/n)
    a = np.array(sorted(roots[roots.real < 0], key=lambda z: (round(z.real, 8), z.imag)))
    assert len(a) == m
    perms = np.array(list(permutations(range(m))))
    inversions = sum((perms[:, i] > perms[:, j]).astype(int) for j in range(m) for i in range(j))
    for cuts in product((0, 1), repeat=m-1):
        x = np.r_[0, np.cumsum(cuts)]
        groups = [np.flatnonzero(x == j) for j in range(x[-1]+1)]
        orders = np.concatenate([np.arange(len(g)) for g in groups])
        optimal = abs(a[perms].real@x-a.real@x) < 1e-9
        freq = a[perms[optimal]].imag@x
        weights = (-1)**inversions[optimal]*np.prod(a[perms[optimal]]**orders, axis=1)
        width = sum(a[j+1].imag*cuts[j] for j in range(m % 2, m-1, 2))
        assert abs(freq.max()-width)+abs(freq.min()+width) < 1e-9
        for sign in (-1, 1):
            b = a if sign == 1 else a.conj()
            parity = 1 if sign == 1 else (-1)**(m//2)
            vand = parity*np.prod([np.linalg.det(np.vander(b[g], increasing=True)) for g in groups])
            got = weights[abs(freq-sign*width) < 1e-9].sum()
            assert abs(vand-got) < 1e-9 and abs(got) > 1e-6
        if width == 0:
            continue
        # Combine equal frequencies before evaluating on a large box.
        distinct = np.unique(freq.round(10))
        coeff = np.array([weights[abs(freq-u) < 1e-9].sum() for u in distinct])
        corners = [1-12j, 201-12j, 201+12j, 1+12j, 1-12j]
        contour = np.concatenate([np.linspace(u, v, 4097) for u, v in pairwise(corners)])
        values = np.sum(coeff*np.exp(1j*contour[:, None]*distinct), axis=1)
        angles = np.angle(values[1:]/values[:-1])
        assert max(abs(angles)) < 1.5
        assert abs(angles.sum()/(2*np.pi)-200*width/np.pi) < 3
    print(n, 2**(m-1), "patterns")


def main():
    for n in (3, 5, 7, 9, 11):
        check(n)
    print("ALL PASS")


if __name__ == "__main__":
    main()
