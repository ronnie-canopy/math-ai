"""Finite arithmetic checks of the quantitative Part VI proposal.

Use exact rational rotations with a much larger final denominator.
Verify mesh and weighted cut estimates, without approximating true gap widths.
"""

from fractions import Fraction
from itertools import pairwise
from math import sqrt
from random import Random


def convergents(terms):
    a, b = 0, 1
    c, d = 1, 0
    for term in terms:
        a, b = b, term*b+a
        c, d = d, term*d+c
        yield Fraction(b, d)


def main():
    rng = Random(120)
    count = 0
    for terms in ([0]+[1]*21, [0, 2, 11, 1, 2, 16, 1, 3, 4], [0, 3, 1, 7, 2, 5, 3, 8]):
        series = list(convergents(terms))
        alpha = series[-1]
        for conv, nxt in pairwise(series[1:]):
            q = conv.denominator
            if q > 2000:
                break
            for n in {q, min(nxt.denominator-1, 3*q)}:
                points = sorted((k*alpha) % 1 for k in range(n+1))+[Fraction(1)]
                masses = [b-a for a, b in pairwise(points)]
                assert min(masses) > 0 and sum(masses) == 1 and max(masses)*q <= 3
                widths = [rng.randint(1, 500) for _ in masses]
                weighted = sum(m/w for m, w in zip(masses, widths, strict=True))
                assert weighted*sum(widths) >= 1/max(masses)
                # Equality in the first Cauchy step at widths proportional to sqrt(mass).
                optimal = [sqrt(m) for m in masses]
                value = sum(float(m)/w for m, w in zip(masses, optimal, strict=True))
                assert abs(value/sum(optimal)-1) < 1e-12
                count += 1
    print(count, "finite rotation and weighted spread checks")
    print("ALL PASS")


if __name__ == "__main__":
    main()
