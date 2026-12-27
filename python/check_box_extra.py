"""Interval checks for k=d+2 and k=d+3. Run alongside check_box_transition.py."""

from check_box_transition import parameter
from flint import arb

A = arb("12.81")
C2 = arb(8) / 3
C3 = arb(64) / 15
D2 = arb(5) / 8
D3 = arb(1)


def verify():
    if not __debug__:
        raise RuntimeError("Enable assertions")
    h2 = C2.log() - D2
    h3 = C3.log() - D3
    assert arb(4).log() - 1 > h2
    assert h2 < h3
    for c, h, s in [
        (arb(5), arb(4) / 5, 1),
        (C2**3, 3 * D2, 3),
        (arb(16), arb(2), 4),
        (3 * (arb(5) / 4) ** 8, arb(2), 9),
    ]:
        assert c.log() - h - (A - h) ** 2 / (2 * (213 - s)) > h3
    loss = (A - 1) ** 2 * 41 / (2 * 210 * 251)
    assert h3 - h2 > loss
    for c, h in [
        (arb(22) / 3, arb(1)),
        (C2**2, 2 * D2),
        (arb(175) / 27, arb(4) / 3),
        (4 * C2, 1 + D2),
    ]:
        assert c.log() - h > h3 + loss
    for n, C, D, switch in [(2, C2, D2, 273), (3, C3, D3, 292)]:
        assert A + h3 < (1 + arb("12.5") * (402**2 - 1) / 3).log()
        for d in range(213, 400):
            k = d + n
            a = parameter(d, k)
            gap = (
                C.log() + d * (1 + (a - D) / d).log() - (1 + a * (k * k - 1) / 3).log()
            )
            assert gap > 0 if d < switch else gap < 0, (d, n)
            if d in (switch - 1, switch):
                print(n, d, gap)
    print("PASS")


if __name__ == "__main__":
    verify()
