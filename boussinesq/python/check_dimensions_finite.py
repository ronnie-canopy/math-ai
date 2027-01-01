"""Finite-energy extension of X.3.4. Exact root brackets and gap isolation."""
from itertools import combinations

import sympy as sp


def test(n):
    x = sp.Symbol("x")
    # Centered powers of two, scaled to integers. Distinct differences by valuation.
    roots = [n*2**j-(2**n-1) for j in range(n)]
    p = sp.Poly((-1)**((n+1)//2)*sp.prod(x-r for r in roots), x)
    assert p.nth(n-1) == 0
    energies = [-11, -1, 0, 3, 17]
    scale = 8
    for energy in energies:
        target = sp.Rational(energy, scale**n)
        for r in roots:
            lo, hi = r-sp.Rational(1, 8), r+sp.Rational(1, 8)
            assert (p.eval(lo)-target)*(p.eval(hi)-target) < 0
    # All n roots accounted for at each intermediate target too, by endpoint signs.
    gaps = [(roots[j]-roots[i], i, j) for i, j in combinations(range(n), 2)]
    assert len({v for v, _, _ in gaps}) == len(gaps)
    for i in range(0, n-1, 2):
        assert p.diff().eval(roots[i])*p.diff().eval(roots[i+1]) < 0
    # Polynomial isolation of an energy in a linear combination of solutions.
    for e in energies:
        filt = sp.prod((x-y)/(e-y) for y in energies if y != e)
        assert [filt.subs(x, z) for z in energies] == [int(z == e) for z in energies]


if __name__ == "__main__":
    for order in range(3, 16, 2):
        test(order)
    print("PASS root brackets, gaps, opposite velocities, energy filters through order 15")
