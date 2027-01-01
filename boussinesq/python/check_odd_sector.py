"""VII.7.4 extension. Ordered projection gaps and normalized determinants.

Test both edges and both sides of the axis for i(d^n + d^(n-2)).
Use scaled exponents and cancel the leading exponential before summing.
The slowly decaying root is selected by continuation, never by applying
a numerical sign tolerance to its almost zero real part.
"""
from itertools import permutations, product

import numpy as np


def check(n):
    m = (n+1)//2
    sigma = (-1)**m
    a = np.exp(1j*np.pi*(2*np.arange(n)+m % 2)/n)
    for sign, edge in product((-1, 1), (True, False)):
        angle = sign*(np.pi/(2*n)-1e-10 if edge else .025)
        r = 3000*np.exp(1j*angle)
        proj = np.sort((r*a).real)
        assert min(np.diff(proj)) >= 2*np.sin(np.pi/n)*abs(r.imag)-1e-10
        assert proj[m-1] < 0 < proj[m]
        if edge:
            assert abs(proj[m-1]) < 1e-6 and proj[m] > 100
        roots = a[np.argsort((r*a).real)[:m]]
        w = roots.copy()
        for _ in range(4):
            w -= (w**n+w**(n-2)/r**2-sigma)/(n*w**(n-1)+(n-2)*w**(n-3)/r**2)
        assert max(abs(w**n+w**(n-2)/r**2-sigma)) < 1e-12
        assert max((r*w).real) < 0
        perms = np.array(list(permutations(range(m))))
        parity = (-1)**sum((perms[:, i] > perms[:, j]).astype(int)
                          for j in range(m) for i in range(j))
        for cuts in product((0, 1), repeat=m-1):
            x = np.r_[0, np.cumsum(cuts)]
            groups = [np.flatnonzero(x == j) for j in range(x[-1]+1)]
            ell = np.concatenate([np.arange(len(g)) for g in groups])
            vand = np.prod([np.linalg.det(np.vander(roots[g], increasing=True)) for g in groups])
            det = sum(parity*np.prod(w[perms]**ell, axis=1)*np.exp(r*((w[perms]-roots)@x)))
            assert abs(det/vand-1) < .01


def main():
    for n in (3, 5, 7, 9, 11):
        check(n)
    print("ALL PASS")


if __name__ == "__main__":
    main()
