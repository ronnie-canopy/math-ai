"""Arb certificate for H_3 > H_2 on the intermediate interval."""

from flint import arb, ctx
from scipy.optimize import brentq
from scipy.special import jv


def spectrum(d, stop):
    roots = []
    for l in range(stop + 1):
        order = l + (d - 2) / 2
        mult = (2 if l else 1) if d == 2 else 2 * l + 1
        # No zeros below 1. A mesh of width one isolates every zero.
        a = arb(1)
        ya = a.bessel_j(order)
        assert ya > 0
        for i in range(2, stop + 1):
            b = arb(i)
            yb = b.bessel_j(order)
            assert abs(yb) > 0
            if ya * yb < 0:

                def fun(x, order=order):
                    return jv(order, x)

                v = brentq(fun, i - 1, i)
                lo = arb(v) - arb("1e-8")
                hi = arb(v) + arb("1e-8")
                assert lo > i - 1 and hi < i
                assert lo.bessel_j(order) * hi.bessel_j(order) < 0
                roots.append((mult, (-arb(12) / d**2) * lo.union(hi) ** 2))
            ya = yb
    print(d, len(roots), flush=True)
    return roots


def run():
    ctx.prec = 320
    disc = spectrum(2, 110)
    assert all(v < -arb("16.5") for _, v in disc)
    space = spectrum(3, 135)
    ctx.prec = 90
    const = arb.pi().sqrt() * arb(3) / 4 * (arb(48) / 9) ** arb("1.5")

    def gap(t):
        a = 12 * t * sum(m * (v * t).exp() for m, v in disc)
        b = const * t * t.sqrt() * sum(m * (v * t).exp() for m, v in space)
        return b - a - 2 * (-arb(3) * 110**2 * t / 2).exp()

    t = arb(1) / 1000
    end = arb(3) / 20
    steps = 0
    while t < end:
        g = gap(t)
        assert g > arb(".00032"), (steps, t, g)
        t *= arb(126) / 125
        steps += 1
    assert gap(end) > arb(".00032")
    print(steps, "steps PASS")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    run()
