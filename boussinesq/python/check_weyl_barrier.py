"""Verify moving contacts for notes/weyl-barrier.md using interval arithmetic.

Reuse the potential jets but solve the two contact equations with an interval
of right-hand sides and abscissas. All signs must hold for the entire family.
"""

from check_weyl_optimal import contact
from flint import arb, ctx


def family():
    x = -arb(1) / 2 + arb(0, 1) / 10000
    e = arb(207) / 100000
    zero = arb(0)
    f, g = contact(x, [zero, zero, e])[:2]
    a, b = contact(x, [arb(1), zero, zero])[:2]
    h, k = contact(x, [zero, arb(1), zero])[:2]
    d = arb(4) / 25
    v = arb(3).sqrt() / 2
    a -= v * (1 + d * x)
    h -= v * (1 + d * x)
    b -= v * d
    k -= v * d
    det = a * k - h * b
    assert abs(det) > 0
    m = [(h * g - k * f) / det, (b * f - a * g) / det, e]
    assert m[0] > abs(m[1]) + e
    print("Weights", m)
    T = contact(x, m)[3]
    normal = (
        (m[0] + m[1] * x + e * (2 * x * x - 1)) / (d * (1 - x * x).sqrt())
        - arb(1) / 2
        - T
    )
    print("Normal derivative", normal)
    assert normal < arb(9999) / 10000
    # Two copies of I_0, with the smallest real-root amplitude on each.
    width = 2 * d / 10000
    right = 1 + d * (-arb(1) / 2 + arb(1) / 10000)
    lower = (2 * width).sqrt() / (3 * right**2)
    assert lower > arb(3) / 1000
    print("Lower bound for the liminf", lower)
    n = 4096
    for i in range(n):
        t = arb(2 * i + 1 - n, 1) / n
        _, slope, curvature, _ = contact(t, m)
        if i < n // 8:
            assert slope < 0
        elif i >= n * 3 // 8:
            assert slope > 0
        else:
            assert curvature > 0


def main():
    with ctx.workprec(96):
        family()
    print("ALL PASS")


if __name__ == "__main__":
    main()
