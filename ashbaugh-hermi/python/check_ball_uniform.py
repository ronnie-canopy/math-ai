"""Check scalar bounds in Sections 5 and 10 and formulas in Sections 7 to 9.

The comparison and the reduction to the endpoint d=3, h=.16 are analytic.
This calculation does not sample paths or assert a probability inequality.
"""
from flint import arb, ctx


def check():
    ctx.prec = 96
    d, h = arb(3), arb(".16")
    e = d + 1
    assert 24 * arb(1)/1000 < h**2
    mean = (arb.pi()/8).sqrt()
    assert mean < arb(".627") and 3*mean/4 < arb(".471")
    cost = (1 + arb(".627")/(2*d-2))/16 + (9/(4*d)+arb(1)/8)*arb(-8).exp()
    assert cost < arb(".073")
    p = 2*(-d**2/(8*h**2)).exp()+2*d*(-e**2/(10*d*h**2)).exp()
    assert p < arb("1e-8") and 2*d*e*p/h**2 < arb("1e-5")
    c = arb(".95").sqrt()
    assert 1/(1+c) < arb(".51")
    assert d/(2*e)*(arb(1)/6-p.sqrt()) > arb(".0624")
    # The linear-fractional upper bound increases on the whole interval.
    a, b, u, v = map(arb, (".073", ".0624", ".25", ".51"))
    assert u > v*h and a*v > b*u
    contact = (a-b*h)/(u-v*h)
    assert contact < arb(".375")
    gap = (arb(".5")-arb(".0001")-arb(".471")*h-arb(".255")*h**2
           -arb(".375")/c-h**2/(3*c**2)-arb(".00001"))
    assert gap > arb(".02") and 12*gap > arb(1)/5
    print("PASS Gaussian cost", cost, "tail", p)
    print("PASS contact", contact, "gap in units of 12t/(d(d+1))", gap)


def check_larger_dimensions():
    """Check the two extended contact estimates and the angular shift."""
    d, h = arb(12), arb(".245")
    e = d+1
    assert arb(24)/400 < h**2
    cost = (1+arb(".627")/(d-2))/8+(9/(2*d)+arb(".25"))*arb(-8).exp()
    assert cost < arb(".134")
    p = 2*(-d**2/(8*h**2)).exp()+2*d*(-e**2/(10*d*h**2)).exp()
    assert p < arb("1e-8") and 2*d*e*p/h**2 < arb("1e-5")
    assert d/(2*e)*(arb(1)/6-p.sqrt()) > arb(".076")
    a, b, u, v = map(arb, (".134", ".076", ".5", ".51"))
    assert u > v*h and a*v > b*u and (a-b*h)/(u-v*h) < arb(".308")
    gap = (arb(".5")-arb(".0001")-arb(".471")*h-arb(".255")*h**2
           -arb(".308")/arb(".95").sqrt()-h**2/arb("2.85")-arb(".00001"))
    assert gap > arb(".03")
    print("PASS extended contact estimate, gap", gap)

    weighted_deletion()
    check_angular_shift()


def weighted_deletion():
    """Section 5. Integrate the tangent bound and check both Taylor polynomials."""
    from math import comb, factorial

    c = arb(".99").sqrt()
    cutoff = arb("2.35")
    for D, end, v0, first, second, target, denom in (
        (32, ".45", ".32", ".363", ".136", ".035", 120),
        (64, ".70", ".30", ".327", ".109", ".018", 50),
    ):
        d = arb(D)
        h, v, u1, u2 = map(arb, (end, v0, first, second))
        assert arb(24)/denom < h*h

        def bridge_tail(x):
            return (-d*(4*x-1-(4*x).log())/2).exp()

        q, alpha = bridge_tail(v), d*(2-1/(2*v))
        assert alpha > 0 and v+q/alpha < u1
        assert v*v+2*q*(v+1/alpha)/alpha < u2
        p = 2*(-d*d/(8*h*h)).exp()+bridge_tail(arb(1))
        assert p < arb("7e-12") and 2*d*(d+1)*p/arb(".06") < arb("1e-5")
        assert p.sqrt()+(cutoff**2+arb(".5"))*(-2*cutoff**2).exp() < arb(".0001")
        assert h*h/d < arb(".01") and 1/(1+c) < arb(".503")
        assert (d+1)*(2+1/(d+1)**2)/(4*c*c*d) < arb(".522")
        assert cutoff*h+arb(".503")*h*h < 2*d/(d+2)
        moments = [arb(1), (arb.pi()/8).sqrt()]
        for j in range(2, 8):
            moments.append(j*moments[j-2]/4)
        poly = [-u1/c*moments[j]/factorial(j)*(1/d-1)**j for j in range(7)]
        for j in range(6):
            poly[j] += comb(D, j)*moments[j+2]*(-1/d)**j
        poly[0] -= arb(".00011")
        poly[2] -= arb(".522")*u2
        assert all(abs(a) > 0 for a in poly)
        slope = poly[1]+sum(j*poly[j]*h**(j-1) for j in range(2, 7) if poly[j] > 0)
        gap = sum(a*h**j for j, a in enumerate(poly))
        assert slope < arb("-.08") and gap > arb(target) > arb(1)/60
        print("PASS weighted deletion", D, "slope bound", slope, "gap", gap)


def check_angular_shift():
    """Section 10. Minimize the convex function of the angular mean at each endpoint."""
    assert arb("1.5")*(5*arb(2).sqrt()/4)**(arb(2)/3) > arb("2.19")
    for row in (
        ("32", "3", "4", "2.88", ".56", "1.91", ".84", ".08"),
        ("64", "2.4", "5.2", "2.77", ".61", "1.95", ".92", ".135"),
        ("256", "2", "8.6", "2.70", ".653", "1.98", ".98", ".192"),
    ):
        d, start, a, b, c, k, m, r = map(arb, row)
        z = 1/d
        assert arb("2.19")*(2*(d/2-1)**2-arb(".5"))**(arb(2)/3)-arb(".25") > a*d
        assert 8/(3*(1-2*z))+8*z/(9*(1-2*z)**2) < b
        assert 4/(3*(1-2*z))+2*z/(9*(1-2*z)**2) < 2-c+(1-2*c)*z-c*z*z
        assert (d+arb(".5"))*(1+z).log() < arb("1.0001") < arb(8).log()/2
        assert (2+z)/(1+z)**2 > k and 1/(1+z)-4*z > m
        assert (c-r*b)*a > arb(4)/3-r
        for p in (start, arb(4)):
            linear, quad = 1+r+p*(m-2*r), p*k-(1+r)/2
            assert linear > 0 and quad > 0
            x = 2*r/(linear+(linear**2+8*quad*r).sqrt())
            gap = ((2*p).log()/2-arb("1.0001")+r*((1-3*z)/x).log()
                   -r*p+linear*x+quad*x*x)
            assert gap > arb({"32": ".024", "64": ".0019", "256": ".0005"}[row[0]])
            print("PASS angular shift", row[0], float(p), gap)


def check_dyck():
    """Two rows of Nguyen The (3.1), with exact rational arithmetic."""
    from fractions import Fraction

    a, b = [Fraction(-1, 2), Fraction(1, 4)], []
    for r in range(50):
        a.append((3*r+2)*a[r+1]/2 + sum(a[i]*a[r+2-i] for i in range(1, r+2)))
        b.append((r+1)*a[r+1]+2*sum(a[i]*b[r-i] for i in range(1, r+1))+(3*r*b[r-1]/2 if r else 0))
        assert 5*b[r] == 2*(r+2)*a[r+2]
    print("PASS 50 mixed moments from Nguyen The (3.1)")


def angular_log(d, t):
    """Enclose log K by a direct sum using a decreasing successive term ratio."""
    s = 12*t/d**2
    nu = arb(d-2)/2
    prefactor = (4*arb.pi()*s)**(arb(d-1)/2)*(1+arb(d)/2).gamma()/(d*arb.pi()**(arb(d)/2))
    term = (-s*(nu**2-arb(1)/4)).exp()
    total = term
    for ell in range(500000):
        ratio = ((nu+1)/nu*(ell+d-2)/(ell+1))*(-s*(2*nu+1)).exp()
        term *= ratio
        if ratio < 1 and term < total*arb("1e-27")*(1-ratio):
            return (prefactor*total).log()+arb(0, "1e-27")
        total += term
        nu += 1
    raise ArithmeticError("Insufficient angular cutoff")


def check_angular():
    """Finite tests for the normalizations and asymptotics in Section 7."""
    ctx.prec = 160
    for d in (8, 16, 32):
        t = arb(1)/d**3
        slope = (-1+arb(6)/d-5/arb(d)**2)
        observed = angular_log(d, t)/t
        assert abs(observed-slope) < 2*t
        assert abs(observed-(-1+arb(6)/d)) > 2*t  # drop the constant shift correction
    for t in (arb(".05"), arb(1), arb(5)):
        predicted = 6*t-4*t*t/5
        previous = None
        for d in (64, 128, 256):
            observed = d*(angular_log(d, t)+t)
            err = abs(observed-predicted)
            if previous is not None:
                assert err < previous*arb(".65")
            previous = err
        print("Bounded time", float(t), "first coefficient", float(observed), "limit", float(predicted))
    for u in map(arb, (".5", "1", "2", "4")):
        x = u*u.tanh()/6
        y2 = u/u.tanh()
        rate = (y2-1)/2+(y2.log()/2-u.cosh().log())
        target = rate+(y2-1)/2
        assert target > 0 and x < arb(2)/3
        # Even at d=1024 the leading rate alone can miss by 19 percent.
        # Test the predicted first correction to the adjacent log difference.
        du = 6/(u.tanh()+u/u.cosh()**2)
        dy2 = du*(1/u.tanh()-u/u.sinh()**2)
        b = y2-6*x
        dg = -dy2/y2+3*u.tanh()*du+(dy2-6)/(2*b*(1+b))
        correction = (y2-1-x*dy2)/4-x*dg
        previous = None
        for d in (1024, 2048, 4096):
            t = d*x
            actual = angular_log(d+1, t)-angular_log(d, t)
            err = abs(actual-target)
            assert actual > 0 and abs(actual-target-correction/d) < err/20
            if previous is not None:
                assert err < previous*arb(".55")
            previous = err
        print("Growing time", float(t), "log difference", float(actual), "limit", float(target))
    print("PASS angular samples and negative control")


def check_gap_order():
    """Section 9.1. Check the log conversion, differences and long-time reversal."""
    from math import comb, factorial

    import sympy as sp

    d, a = sp.symbols("d a", positive=True)
    # Use the curvature expression before collecting powers of 1/d.
    third = a*(10*(d-1)-7*(d-1)**2)/(8*d**2)
    log_third = third+4*a*(1-1/d)-a**3/3
    coeff = d*(d+1)*(log_third.subs(d, d+1)-log_third)/a
    ell = 1/d+1/(d+1)
    assert sp.cancel(coeff-1-sp.Rational(17, 8)*ell) == 0
    for k in range(9):
        delta = sum((-1)**i*comb(k, i)*ell.subs(d, d+i) for i in range(k+1))
        rhs = sum(factorial(k)/sp.rf(d+j, k+1) for j in (0, 1))
        assert sp.cancel(delta-rhs) == 0
    z = arb("1.44")
    assert -1+z/2+z**3/144 < 0
    assert sum((-z)**i/factorial(i)**2 for i in range(6)) > arb(".002")
    assert 24*4*z-14*arb.pi()**2 > 0
    print("PASS heat coefficient, differences through order 8 and reversal")


def check_excursion():
    """Exact elimination for the tilted identity and first correction."""
    import sympy as sp

    a, a2, q, z, h = sp.symbols("a a2 q z h", positive=True)
    first = 3*(1+h*a)/2
    second = (9*(2+2*h*a+h**2*a2)-2*first)/4
    assert sp.expand(8*second/15-2*h*a-2-6*h**2*a2/5) == 0
    t = h**2/24
    m1, m2 = z+h*a, z**2+2*z*h*a+h**2*q
    integrand = m1-3*m2/2+m1**2-2*t*m1+6*t-4*t**2/5
    coeff = sp.integrate(integrand*sp.exp(-z), (z, 0, sp.oo))
    assert sp.expand(coeff.xreplace({a**2: 5*q/6})+t*(16*q+2*h*a-4+4*t/5)) == 0
    print("PASS exact tilted moment and integrated correction algebra")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    check()
    check_larger_dimensions()
    check_dyck()
    check_excursion()
    check_gap_order()
    check_angular()
