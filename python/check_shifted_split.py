"""Arb proof of the limiting overlap of Cases 1 and 2 for the shifted count."""
from flint import arb, ctx

ctx.prec = 160


def excursion(t):
    s = (2*t) ** (arb(1)/3)
    zeros = [-arb.airy_ai_zero(j) for j in range(1, 81)]
    partial = (8*arb.pi()*t).sqrt() * sum((-s*x).exp() for x in zeros)
    # The half-exponent tail is bounded by the full transform at t/8 <= 1.
    tail = arb(8).sqrt() * (-s*zeros[-1]/2).exp()
    return partial.union(partial + tail)


def coefficient(t):
    return (1 - (-t/6).exp()) / (t/8).sqrt().erf()


if __name__ == "__main__":
    lo, hi = arb("1.17591247240"), arb("1.17591247241")
    target = 2*arb(-2).exp()
    assert excursion(lo) > target > excursion(hi)
    assert coefficient(lo) > arb("0.43164735514")
    assert coefficient(hi) < arb("0.43164735515")
    print("Certified crossing in (1.17591247240, 1.17591247241)")
    print("Critical coefficient in (0.43164735514, 0.43164735515)")
