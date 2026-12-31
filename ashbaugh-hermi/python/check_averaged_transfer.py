"""Arb cross-check of the fixed and growing powers in Section 4 of spectral-powers.tex."""
from flint import arb, ctx

if not __debug__:
    raise SystemExit("Run with assertions enabled")
ctx.prec = 160


def negative_mass(a, c):
    term, total = arb(1), arb(0)
    for j in range(40):
        total += term / ((a + j + 1) * (a + j + 2))
        if j == 38:
            upper = total
        term *= -c / (j + 1)
    return total.union(upper)


def moments(s, m):
    # Return m times the negative and positive masses of v^s w_m(v).
    a, c = (s - 1) / m, arb(m - 1) / m
    negative = negative_mass(a, c)
    return negative, negative + s / (m - 1) * (1 + a).gamma() / c ** (1 + a)


def bounds(d, m):
    p = arb(d) / 2
    negative, positive = moments(p, m)
    mu = moments(p + 1, m)[0] / negative
    q = moments(p - 1, m)[1] / positive
    ratio = positive / negative
    # Chord upper bound for the old factor, Jensen lower bound for the new.
    old_upper = ratio * (7 - q) / 42
    new_lower = ratio / (6 + mu * q)
    return old_upper, new_lower


if __name__ == "__main__":
    for r, target in [(arb(1), arb(21)/2), (arb(5)/6, arb(37)/5)]:
        limit = 1 + r * (1+r).gamma() / negative_mass(r, arb(1))
        assert limit > target
        print(f"p/m={r.str(9)}, limiting ratio {limit.str(12)}")
    # Threshold of the transfer test at fixed m/d, not a spectral obstruction.
    for slope, sign in [("0.61883086", 1), ("0.61883087", -1)]:
        r = 1 / (2 * arb(slope))
        assert sign * (r*(1+r).gamma() - 6*negative_mass(r, arb(1))) > 0
    for d, m, denom in [(7, 5, 1200), (20, 13, 150), (28, 18, 7500), (41, 26, 310)]:
        old, new = bounds(d, m)
        assert old < 1 and new * (denom - 1) > denom
        print(f"d={d}, m={m}, old upper {old.str(10)}, new lower {new.str(10)}, B/{denom}")
    # Larger powers in dimensions 3 to 6. The shift per dimension exceeds 5, 3, 3, 3
    # by the proof of Corollary 4.3 in the companion.
    beta = arb.pi() * arb(1).exp() / 6
    for d, full, positive, low in [(3, (11, 5), (5, 2), 5), (4, (12, 5), (3, 1), 3),
                                   (5, (14, 5), (15, 4), 3), (6, (33, 10), (17, 4), 3)]:
        at_full = bounds(d, arb(full[0]) / full[1])[1]
        at_positive = bounds(d, arb(positive[0]) / positive[1])[1]
        assert low * (1 - 1 / at_full) > beta and 1199 * at_positive > 1200
        print(f"d={d}, m={full[0]}/{full[1]}, full shift, lower bound {at_full.str(8)}, "
              f"m={positive[0]}/{positive[1]}, beta/1200, lower bound {at_positive.str(8)}")
    square = bounds(7, 2)[1]
    shift = (1 - 1 / square) * arb.pi() * arb(1).exp() / 6
    assert shift > arb("1.3734")
    print("d>=7, m=2, lower bound on the shift coefficient", shift.str(10))
