"""Test the cyclic cube volume against enumerated trees and a kernel quadrature."""
from fractions import Fraction
from math import comb, factorial

import numpy as np
from check_mixed_claude import tree_polynomial

if not __debug__:
    raise SystemExit("Enable assertions")


def volume(n, q):
    total = 0
    for mask in range((1 << n)-1):
        cuts = [i for i in range(n) if not (mask >> i & 1)]
        weight = Fraction(1)
        for i, j in zip(cuts, cuts[1:]+[cuts[0]+n]):
            k = j-i
            weight *= (-1)**(k-1)*q**comb(k, 2)/factorial(k)
        total += weight
    return total


trees = {n: tree_polynomial(n) for n in range(2, 8)}
for q in (Fraction(1, 4), Fraction(1, 2), Fraction(4, 5)):
    a = [Fraction(1)]
    grid = (np.arange(320)+.5)/320
    kernel = (grid[None, :] >= float(q)*grid[:, None])/320
    power = kernel
    for n, coefs in trees.items():
        a.append(sum(int(c)*q**i for i, c in enumerate(coefs))/factorial(n-1))
        v = volume(n, q)
        assert v == a[-1]*(1-q)**(n-1)
        power = power@kernel
        assert abs(power.trace()-float(v)) < n/320
    assert all(x*z > y*y for x, y, z in zip(a, a[1:], a[2:]))
print("PASS 18 exact volume identities, 18 kernel quadratures and 15 moment comparisons")
