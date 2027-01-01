"""Endpoint arithmetic for the cube and independent Bessel brackets for two annuli."""
from fractions import Fraction as F
from math import factorial


def exp_lo(x):
    return sum(x**i / factorial(i) for i in range(31))


def exp_hi(x):
    assert 0 <= x <= 7
    return exp_lo(x) + 2*x**31/factorial(31)


def cube():
    d = 213
    pi_lo, pi_hi = F("3.14159"), F("3.14160")
    assert exp_hi(F(".4515")) < pi_lo/2
    assert exp_hi(F("6.505")) < d*pi_lo < d*pi_hi < exp_lo(F("6.51"))
    assert exp_hi(F("5.3659")) < d+1 < exp_lo(F("5.37"))
    assert 2*exp_lo(F("6.505")/d)/(pi_hi*exp_hi(F(1))) > F(".24145")
    J = F("1.42")
    assert F("1.4515")-F("6.51")/d-F(1, 3*d*d)-F(1, d*(d+2)) > J
    assert J < F(2*(d-1), d)
    L = F("5.37")
    assert F(2*d, d+1)-2*L**2/d-8*L**3/(3*d*d) > F("1.6")
    assert 3*L*F("6.51")/d < F(1, 2)
    assert J/F("5.3659")+2*L/d+4*L**2/(3*d*d) < 1
    L = F("5.3659")
    lower = F(".24145")*(J+2*L+2*L**2/d+4*L**3/(3*d*d))
    assert lower > F("3.0004")
    print("Cube endpoint certified above 3.0004, lower bound", float(lower))


def annulus(a, x0, x1, ceiling):
    from flint import arb, fmpq
    r = arb(fmpq(a.numerator, a.denominator))

    def det(x, m):
        k = x.sqrt()
        return (k*r).bessel_j(m)*k.bessel_y(m) - (k*r).bessel_y(m)*k.bessel_j(m)
    for m, center in enumerate((x0, x1)):
        x = arb(center)
        eps = arb("1e-12")
        assert det(x-eps, m)*det(x+eps, m) < 0
    # J0 positive up to 2 by its alternating series, J0'=-J1<0 up
    # to sqrt(5.78) by the first two terms of the J1 series.
    assert arb("5.78").sqrt().bessel_j(0) > 0
    assert 2*arb("5.78")/(1-r*r) > 11
    lo, hi = arb(x0)-eps, arb(x1)+eps
    assert 0 < lo and arb(x0)+eps < 11 and arb(x1)-eps > 11
    assert 0 < hi-12/(1-r*r)
    upper = (hi-12/(1-r*r))/lo
    assert upper < arb(ceiling)
    print("Radius", a, "coefficient strictly below", ceiling)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    cube()
    from flint import ctx
    ctx.prec = 192
    annulus(F(1, 15), "9.925024793972", "15.068433514463", "0.303764")
    annulus(F(3311, 50000), "9.910867975114", "15.063400606939", "0.303762273")
