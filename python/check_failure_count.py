"""Exact endpoint arithmetic for notes/interval-failure-count.md (Codex).

Python standard library only. The proof in the note covers the intervening
real powers. The first row also uses Theorem 5.2 of the companion.
"""
from fractions import Fraction as Q


def upper(m, j):
    """Upper bound for I_j(m) using the chord from 9/10 to 1."""
    a = Q(9, 10)
    s = Q(145, 1000 * j * j)
    return j * (a * (a*a + s)**m + (1+s)**(m+1) / ((1+a)*(m+1)))


def lower_ratio(m, k):
    """A ratio above 1 implies the failure test at k with c = 3/2."""
    return Q(k, 2*m) * (1 + Q(144, 1000*k*k) - Q(3, 2*m))**m


def main():
    rows = [(1, 33, 135), (2, 200, 330), (3, 460, 630), (4, 850, 1030),
            (5, 1360, 1530), (6, 2010, 2150), (7, 2790, 2880), (8, 3710, 3720)]
    for k, lo, hi in rows:
        bound = max(upper(lo, k+1), upper(hi, k+1))
        if bound >= 1:
            raise ArithmeticError(f"upper bound failed for {k}")
        label = "Theorem 5.2"
        if k > 1:
            ratio = lower_ratio(lo, k)
            if lo < 64 or 2*k*k > lo or ratio <= 1:
                raise ArithmeticError(f"lower bound failed for {k}")
            label = f"ratio > {int(ratio*1000)/1000:.3f}"
        print(f"{k}   {lo:4d} to {hi:4d}   I < {(int(bound*1000)+1)/1000:.3f}   {label}")
    print("PASS (first row only above the critical power)")


if __name__ == "__main__":
    main()
