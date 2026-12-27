"""Arb comparisons for the two candidate aspect ratios. Requires python-flint."""

from flint import arb, ctx

ctx.prec = 180
if not __debug__:
    raise RuntimeError("Enable assertions")


def parameter(d, k):
    # bracket the complement b for the one-long-side candidate
    p = arb(d) / 2
    target = d * (4 / (arb.pi() * d)).log() + 2 * (1 + p).lgamma()
    l, h = arb(0), arb(1)
    for _ in range(110):
        b = (l + h) / 2
        f = (d - 1) * b.log() + (1 - (1 - b) / (k * k)).log()
        if f < target:
            l = b
        else:
            assert f > target
            h = b
    return 3 / l.union(h)


def difference(a, k):
    r = k - 1
    return r * (1 + a / r).log() - (1 + a * r * (r + 2) / 3).log()


switch = [
    219,
    228,
    237,
    247,
    257,
    268,
    280,
    293,
    307,
    322,
    339,
    357,
    376,
    398,
    421,
    447,
    477,
    509,
    546,
    587,
    634,
    689,
    752,
    826,
    914,
    1020,
    1150,
    1314,
    1525,
    1807,
    2199,
    2781,
    3724,
    5492,
    9864,
    34637,
]
if __name__ == "__main__":
    assert len(switch) == 36
    for k in range(3, 214):
        assert difference(parameter(213, k), k) > 0, k
    for k, d in enumerate(switch, 214):
        assert d >= k - 1
        assert (
            difference(parameter(d - 1, k), k) < 0 < difference(parameter(d, k), k)
        ), k
        print(k, d)
    A = arb("12.81")
    assert 3 * arb.pi() * arb(1).exp() / 2 < A
    assert difference(A, 250) < 0
    assert parameter(213, 213) > arb("12.5")
    assert arb("12.5").exp() > 1 + arb("12.5") * (253**2 - 1) / 3
    for n, b in [(211, arb(1)), (212, arb(5) / 8)]:
        factor = arb(4) if n == 211 else arb(8) / 3
        assert factor.log() > b + (A - b) ** 2 / (2 * n)
    print("PASS")
