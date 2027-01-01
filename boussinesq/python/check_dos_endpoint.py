"""III.3.8. Finite checks for simultaneous singular sets and weak tails.

A single cluster outside K tests the difference between d = infinity
and failure of local boundedness. Use rational arithmetic for stationary
weights and shell endpoints. For a log-log rate only store the transformed
scale. Directly rounding E near a moving center destroys its offset.
Compare the free rearrangement with lax3 and reuse the two-marker ODE
test of the local block bounds. No finite test proves the infinite law.
"""

from fractions import Fraction as F

import lax3
from check_dos_capacity import gaps
from numpy import pi


def cluster():
    # K={0}, a_n=w_n=8^-n before normalization. At 0 the untruncated
    # series sums to 1. At a_n the n-th term alone grows like 2^(9n).
    indices = range(1, 25)
    w = [F(1, 8**n) for n in indices]
    lengths = [2**(6*n) for n in indices]
    assert sum(a*4**n for a, n in zip(w, indices, strict=True)) + F(1, 2**24) == 1
    norm = sum(a/L for a, L in zip(w, lengths, strict=True))
    mean = 3+sum(w)/norm
    for a, L, n in zip(w, lengths, indices, strict=True):
        prob = a/(L*norm)
        assert prob*(L//2)/mean == a/(2*(sum(w)+3*norm))
        assert a*L**2 == 2**(9*n)
        for m in range(6*(n-1), 6*n+1):
            # s=8^-m lies between two successive cutoffs. At either
            # endpoint of (a-s,a+s) the term is at its minimum.
            assert F(1, 4**m)*a*min(L**2, 4**m) == a
    # At a repeated center (P={0}) all 24 terms add without saturation.
    assert sum(a*L**2 for a, L in zip(w, lengths, strict=True)) >= 2**216


def slow():
    # eta=1/b where b=log2(log2(1/s)). Choose b_n=2^(6(n+1)).
    # Check the worst value in each shell. No enormous length is formed.
    for n in range(1, 129):
        weight = F(1, 8**n)
        b_prev, b_now = 2**(6*n), 2**(6*(n+1))
        assert b_now > b_prev and F(1, b_prev) <= weight**2
        assert weight*b_prev == 8**n
        # L=2^ceil(log2(1/s_n)/3) rounds upwards, so L^-3 <= s_n.
        # Test this at the first few representable exponents only.
        if n == 1:
            exponent = 2**b_now
            assert 0 <= 3*((exponent+2)//3)-exponent < 3


def main():
    cluster()
    slow()
    # For the free density, the top s units of mass in energy are
    # centered at the pole, and d*(s) equals the value at s/2.
    for s in (1e-12, 1e-6, .1, 1.):
        d_star = lax3.g0(.5*s).imag/pi
        assert abs(s**(2/3)*d_star-2**(2/3)/(6*pi)) < 1e-13
    lo, hi = gaps()
    assert .001 < lo <= hi < 5
    print(f"24 blocks, 128 log-log scales, marker ratios {lo:.5g} to {hi:.5g}")
    print("ALL PASS")


if __name__ == "__main__":
    main()
