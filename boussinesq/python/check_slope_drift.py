"""Biased monomial blocks, notes/zero-slope-drift.md. Exact checks of the
transfer signs, killed-walk success probability, separated-record count,
and the truncated geometric potential for the upper bound.
"""
from fractions import Fraction as F
from itertools import pairwise, product

import sympy as sp


def transfer():
    t = sp.Symbol("t", positive=True)
    A = sp.diag(t, 1/t)
    B = sp.Matrix([[0, 1], [-1, 0]])
    for k in range(1, 6):
        assert B*B*A**k == -A**k
        assert B*A**k*B == -A**(-k)


def records():
    p = F(3, 5)
    q = 1-p
    b = q/p
    for d in range(1, 6):
        # Ruin from 0, lower endpoint -d and upper endpoint 1.
        f = {i: (b**i-b)/(b**(-d)-b) for i in range(-d, 2)}
        assert f[-d] == 1 and f[1] == 0
        assert all(f[i] == p*f[i+1]+q*f[i-1] for i in range(-d+1, 1))
        u = f[0]
        assert (1-b)*b**d <= u <= b**d
        for bits in product((0, 1), repeat=10):
            chosen = [i for i, v in enumerate(bits) if v and i >= d and not any(bits[i-d:i])]
            assert all(j-i > d for i, j in pairwise(chosen))
        # Exact expected occupation on the full line solves Green recursion.

        def occupation(i, b=b):
            return b**max(-i, 0)/(p-q)
        for i in range(-5, 6):
            assert occupation(i) == int(i == 0)+p*occupation(i-1)+q*occupation(i+1)


def truncation():
    # dyadic multiplier with alpha below, at and above one.
    for b in (F(3, 4), F(1, 2), F(1, 3), F(1, 4), F(1, 8)):
        for d in range(1, 30):
            h = F(1, 2**d)
            value = h*h*F(4, 3)+sum(b**j*(h*2**j)**2 for j in range(1, d))+b**d/(1-b)
            assert b**d <= value <= 10*(h+b**d)


def main():
    transfer()
    records()
    truncation()
    print("ALL PASS")


if __name__ == "__main__":
    main()
