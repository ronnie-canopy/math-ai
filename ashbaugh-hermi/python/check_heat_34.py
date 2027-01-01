"""Heat comparison H4 > H3. Only Arb inequalities certify the result."""
from check_heat_23 import spectrum
from flint import arb, arb_series, ctx
from scipy.optimize import brentq
from scipy.special import jv


def four_ball(stop):
    # Order l+1, multiplicity (l+1)^2. Isolate each root by Sturm spacing.
    roots = []
    for order in range(1, stop+2):
        ya = arb(1).bessel_j(order)
        assert ya > 0
        for i in range(2, stop+1):
            yb = arb(i).bessel_j(order)
            assert abs(yb) > 0
            if ya * yb < 0:
                z = brentq(lambda x: jv(order, x), i-1, i)
                lo, hi = arb(z)-arb("1e-9"), arb(z)+arb("1e-9")
                assert lo > i-1 and hi < i
                assert lo.bessel_j(order)*hi.bessel_j(order) < 0
                roots.append((order**2, -arb(3)/4*lo.union(hi)**2))
            ya = yb
    print(4, len(roots), flush=True)
    return roots


def run():
    ctx.prec = 480
    a, b = spectrum(3, 140), four_ball(160)
    ctx.prec = 140
    ctx.cap = 25
    c3 = arb.pi().sqrt()*3/4*(arb(16)/3)**arb("1.5")
    h, radius = arb(".5"), arb("1.3")
    q = h/radius
    assert 1/radius.cos()**arb("1.5") + 1/radius.cos()**2 < 22
    assert 22*q**25/(1-q) < arb("2e-9")
    assert 8*(-arb(140)**2/1250).exp() < arb("2e-6")
    end = arb(1)/1250
    for center in [".00130", ".00352", ".00955", ".0259", ".0703", ".1908"]:
        base = arb(center)
        assert base*(-h).exp() < end
        end = base*h.exp()
        t = base*arb_series([0, 1]).exp()
        gap = 18*t*t*sum(m*(t*v).exp() for m, v in b) - c3*t*t.sqrt()*sum(m*(t*v).exp() for m, v in a)
        assert gap.prec >= 25
        margin = gap[0]-sum(abs(gap[j])*h**j for j in range(1, 25))
        print(center, margin, flush=True)
        assert margin > arb("0.0001")
    assert end > arb(".31")
    print("PASS")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    run()
