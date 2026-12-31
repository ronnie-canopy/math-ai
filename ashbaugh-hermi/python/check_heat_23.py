"""Arb certificate for H_3 > H_2 on the intermediate interval."""

from flint import arb, arb_series, ctx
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
    disc = spectrum(2, 20)
    space = spectrum(3, 24)
    assert (len(disc), len(space)) == (49, 67)
    ctx.prec = 130
    ctx.cap = 17
    const = arb.pi().sqrt() * 3 / 4 * (arb(48) / 9) ** arb("1.5")
    h, radius = arb(".66"), arb("1.3")
    left, right = arb(".0214"), arb(".078")
    assert left * (-h).exp() < arb(1) / 90
    assert left * h.exp() > right * (-h).exp()
    assert right * h.exp() > arb(3) / 20
    q = h / radius
    assert 1 / radius.cos() + 1 / radius.cos() ** arb("1.5") < 11
    assert 11 * q ** 17 / (1 - q) < arb(".00023")
    assert 4 * arb(-10).exp() < arb(".00019")
    for center, bound in [(left, ".0019"), (right, ".013")]:
        t = center * arb_series([0, 1]).exp()
        a = 12 * t * sum(m * (t * v).exp() for m, v in disc)
        b = const * t * t.sqrt() * sum(m * (t * v).exp() for m, v in space)
        gap = b - a
        assert gap.prec >= 17
        margin = gap[0] - sum(abs(gap[j]) * h ** j for j in range(1, 17))
        print("Taylor lower bound", center, margin)
        assert margin > arb(bound)
    print("Both intervals PASS")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    run()
