"""Arb proofs of the limiting overlap of Cases 1 and 2 and of the explicit shift for d >= 10^8."""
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


# Lower bounds for the zeros of Ai(-x).
AIRY = [arb(x) for x in ("2.338", "4.087", "5.520", "6.786", "7.944", "9.022", "10.040", "11.008")]


def ball_trace(beta, d):
    """The bound U_d(beta) of Proposition 7.1 in the low-eigenvalue paper, with J = 7."""
    pi, half, third = arb.pi(), (d-1)/2, arb(1)/3
    c = (beta.log()/3).exp()*(1 - 1/(d-2)**2)
    sigma, last = c/4, AIRY[-1]
    theta, tail = 1/(2*(pi*sigma).sqrt()), c*last/2

    def g(s):
        ratio = (s*(d/2).log() + (half-s).lgamma() - half.lgamma()).exp()
        return ratio*(1 + (2*beta*(d-1-2*s)/(pi*(d-2-2*s))).sqrt()/d)

    factor = 2*(pi*beta).sqrt()*(-beta/6 + 3*beta/(2*d) + beta/(4*d*d)
                                 + beta/(12*(1-beta/(6*d)))).exp()
    head = sum(((-c*x).exp()*g(2*c*x/3) for x in AIRY[:-1]), arb(0))
    return factor*(head + (-3*c*last/4).exp()*(
        g(tail) + theta*g(tail+third) + g(tail+2*third)/sigma + theta*g(tail+1)/sigma))


def explicit_shift(coefficient, shift, split, rho, cap_loss, threshold, retained=None):
    """Check the overlap, the retained gain and the three trace ranges."""
    d = arb(10)**8
    p, kappa, delta = d/2, arb.pi()*arb(1).exp(), arb(1)/500
    G = arb("1.0000002")
    assert (((arb.pi()*d).log()+1/(3*d))/d).exp() < G
    for j, lower in enumerate(AIRY, 1):
        assert -arb.airy_ai_zero(j) > lower
    if retained is not None:
        width = arb("0.0018")
        price = 65/(threshold*width**2) + 64000/(threshold*width)
        assert arb("0.566") - price > retained
        assert retained*arb("0.999") > coefficient*(rho-1)
        assert arb.pi()**2/(2*threshold*arb("0.0142")**2) < arb("0.00025")
    q2 = rho*split/G
    if rho < 2:
        assert (q2/(2*arb.pi())).sqrt()*(1 - q2/24) > cap_loss
    else:
        assert 1-(-d/2*(1+q2/(4*d)).log()).exp() > cap_loss
    assert coefficient*cap_loss > shift*split/kappa
    psi = 2*arb(-2).exp()*(1 - (p+3)/(p+3+(1+delta*(p+2))**2))
    rate = shift/(kappa - 2*shift)/(1-delta)
    assert psi > arb("0.2693") and rate < arb("0.0134")
    for left, right, cap in (((1-delta)*split, arb("1.25"), arb("0.2640")),
                             (arb("1.25"), arb(3), arb("0.212")),
                             (arb(3), arb(30), arb("0.08"))):
        assert ball_trace(2*left/G, d) < cap
        assert cap*(arb("0.0134")*right).exp() < arb("0.2693")
    assert (30*(arb("0.0134") - arb(1)/6)).exp() < arb("0.2693")
    assert (30*(rate - arb(1)/6)).exp() < psi


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions required")
    lo, hi = arb("1.17591247240"), arb("1.17591247241")
    target = 2*arb(-2).exp()
    assert excursion(lo) > target > excursion(hi)
    assert coefficient(lo) > arb("0.43164735514")
    assert coefficient(hi) < arb("0.43164735515")
    print("Certified crossing in (1.17591247240, 1.17591247241)")
    print("Critical coefficient in (0.43164735514, 0.43164735515)")
    d, split = arb(10)**8, arb("0.95")
    explicit_shift(arb("0.01"), arb(1)/30, split, arb(1), arb("0.373"), d)
    explicit_shift(arb("0.013"), arb(1)/23, split, arb(1), arb("0.373"), d)
    explicit_shift(arb("0.01347"), arb(1)/18, split, arb("1.7"), arb("0.472"), d,
                   arb("0.0098"))
    explicit_shift(arb("0.01347"), arb(1)/9, split, arb(22), arb("0.926"), 2*d,
                   arb("0.287"))
    print("Certified numerical margins for d/30, d/23, d/18 and d/9 at the stated thresholds")
