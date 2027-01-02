"""Check scalar bounds in Sections 5 and 10 to 13 and formulas in Sections 7 to 9.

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


def check_fixed_time():
    """Reproduce the six rational Bernstein bounds of Section 11."""
    from math import comb

    import sympy as sp

    z, q, v, i = sp.symbols("z q v i")
    rat = sp.Rational
    c0 = 1-2*q-(1-4*q)*z/5
    p = 6*z/((1+z)*c0)
    s, r = p*q, (1/q-4)/2
    u = z/(2+z)
    half_log = u+u**3/3+u**5/(5*(1-u**2))
    # Infinitesimal gamma moments from the transform at shape epsilon.
    x = sp.Symbol("x")
    cumulant = -sp.log(sp.sqrt(x)/sp.sinh(sp.sqrt(x))).series(x, 0, 4).removeO()
    moments = [(-1)**(j+1)*sp.factorial(j)*cumulant.coeff(x, j) for j in (1, 2, 3)]
    assert moments == [rat(1, 6), rat(1, 90), rat(2, 945)]
    # At bounded time the first correction uses only mean and variance.
    t, y = sp.symbols("t y")
    f0 = sp.exp(-6*t*y)
    linear = (3*t*q**2+r*(-12*t*q*y-(12*t*q*y)**2/2)).expand().coeff(q, 1)
    correction = linear*f0-2*moments[0]*f0.diff(y)+moments[1]*f0.diff(y, 2)/2
    assert sp.expand((correction/f0).subs(y, rat(1, 6))) == 6*t-4*t**2/5
    jump = sum(sp.ff(r, j)*(-s*(1+z))**j*mu/sp.factorial(j)
               for j, mu in enumerate(moments, 1))
    diff = 2*r*q*z-half_log-s*q/2+jump-i*p*q/3
    base = sp.Poly(sp.cancel(diff*(1+z)*c0**3*(2+z)**3), z, q, i)
    assert base.degree(q) == 4
    # Section 12. Clear denominators in (R0 + pq/2 - p^2/216)/z.
    numerator = (1+z)*base.as_expr().subs(i, -rat(3, 2))-z**2*c0*(2+z)**3/6
    averaged = sp.Poly(sp.expand(numerator)/z, z, q)
    assert averaged.degree_list() == (8, 4)
    scaled = [(j, k, b/96**k/comb(8, j)/comb(4, k)) for (j, k), b in averaged.terms()]
    bounds = {(h, l_idx): sum(b*comb(h, j)*comb(l_idx, k) for j, k, b in scaled)
              for h in range(9) for l_idx in range(5)}
    assert {pair for pair, val in bounds.items() if val == 0} == {(0, 0), (0, 1)}
    assert min(val for val in bounds.values() if val) == rat(5, 6912)
    print("PASS Section 12 all 45 coefficients, least positive 5/6912")
    rows = [
        (0, ".73", ".30", "47/3", ".011"),
        (0, "0", ".75", "28.8", ".19"),
        (0, "0", "1", "72", "1.26"),
        (1, ".70", ".45", "611/24", ".028"),
        (1, "0", ".75", "43.2", ".22"),
        (1, "0", "1", "72", ".83"),
    ]
    previous = 0
    for target, slope, end, scale, bound in rows:
        c, upper, den, lower = map(rat, (slope, end, scale, bound))
        if c:
            assert 47*(1-c)/rat(48) >= (1+upper)/5
            assert den == (16+10*target)*rat(47, 48)
        else:
            assert den == 96*previous
        previous = upper
        expr = sum(a*z**(j+k-2)*v**k*(1+c*z)**(4-k)*target**l
                   for (j, k, l), a in base.terms())
        poly = sp.Poly(expr, z, v)
        assert poly.degree_list() == (10, 4)
        coeff = [(j, k, b*upper**j/den**k/comb(10, j)/comb(4, k))
                 for (j, k), b in poly.terms()]
        minimum = min(sum(b*comb(h, j)*comb(l_idx, k) for j, k, b in coeff)
                      for h in range(11) for l_idx in range(5))
        assert minimum > lower
        if c:
            # The constant term would fail for time 7 or 12, respectively.
            assert poly.eval({z: 0, v: rat(1, 2*(7+5*target))}) < 0
        print("PASS Section 11", target, upper, "minimum", float(minimum))
    q0 = arb(1)/96
    assert (arb(25)/16).log() > arb(".4")
    large = (arb(15)/2).log()/2-1-arb(".2")+arb(15)/4*((1-4*q0)/10-q0)
    assert large > arb(".08") > 4*q0/5


def check_averaged():
    """Arb bounds in Section 12. No sampled paths enter the certificate."""
    ctx.prec = 128
    q = arb(1)/96
    assert 1-6*q+5*q**2 > arb(".935")
    assert arb("1.87")-12*q > arb("1.74")
    assert arb(3).log() > 1
    # Radial change of variable and the extra squared-excursion term.
    assert (1-q)*(arb("1.1").sqrt()-1) > arb("1.1").log()/2
    assert (-q/(1-q)).exp() > arb(".83")
    assert 4*(1+q)/(1-arb("10.4")*q) < 5
    assert 1-arb("15.4")*q > arb(".83")
    assert 1/(1-arb("10.4")/(96-arb("15.4"))) < arb("1.15")
    low, high = arb(".83"), arb("1.15")
    assert (low**2+low+1)/(low+2) > arb(".88")
    assert ((1-q)*arb(".88")/arb("1.1")-arb(".5"))*(low**2+2*low) > arb(".5")
    assert (high**2+2*high)*(arb("10.4")/(96-arb("15.4")))**2 < arb(".1")
    # Excursion maximum from Section 5 and Cauchy-Schwarz losses.
    v = arb("2.6")**2/3
    tail = (-3*(4*v-1-(4*v).log())/2).exp()
    assert tail < arb(".00017")
    assert (tail*5/12).sqrt() < arb(".009") and (tail*19/60).sqrt() < arb(".0075")
    assert (arb.pi()/8).sqrt() < arb(".627")
    assert 2*arb("2.19")/(3*arb(2).root(3)) > arb("1.15")
    assert arb("6.35")*(1-tail) > arb("6.25")
    start = arb(0)
    for end, c, floor in [
        ("2.5", "1.45", "6.35"), ("3", "1.5", "6.48"), ("4", "1.7", "6.57"),
        ("5", "1.9", "6.54"), ("7", "2.4", "6.46"), ("9", "3.2", "7.26"),
        ("11", "4.6", "8"), ("13", "7.5", "8.64"), ("14", "10.5", "9.92"),
        ("16", "35.7", "8.80"),
    ]:
        end, c = arb(end), arb(c)
        u = 1-(4+arb("2.6")*end)*q
        assert c*u*(u**2-end**2*q/12) > 1
        depth = 1/c-4/((4*c).exp()-1)
        if start == 0:
            value = (6+arb("1.74")*depth-(arb("1.5")*c-arb("1.74"))*end*arb(".627")
                     -12*arb(".0075")-arb("1.74")*end*arb(".009"))
        else:
            H = c*end
            mean = arb("1.15")/H.root(3)-1/H
            a = mean-arb(".009")
            assert a > 0
            square = 6*mean**2/5-arb(".0075") if end <= 4 else a**2
            value = 12*square+arb("1.74")*(depth+start*a)+start**2/36
        assert value > arb(floor)
        print("PASS Section 12", float(end), "box lower bound", float(value))
        start = end


def check_all_gaps():
    """Endpoint margins and the radial derivative in Section 13."""
    import sympy as sp

    ctx.prec = 128
    pi = arb.pi()
    loss = 2*(-arb(5)/3).exp()*pi**2/arb(480).sqrt()
    assert 6*(arb(1)/3-loss)-arb(".052") > arb(".9")
    assert (arb(".35")/arb(".32")).log() > arb(1)/200
    assert 3*pi**2-18-60/(arb("1.5").exp()+2) > 2
    centered = (pi/8).sqrt()/6+((arb(".5")-pi/8)/180).sqrt()
    assert centered < arb(".13")
    error = arb(".13")*6*arb(6).sqrt()+arb(".876")*(arb(8)/3)**arb("1.5")
    assert error/arb(90).sqrt()+arb(".9")/90 < arb(".614") < arb(2)/3-arb(1)/30
    assert arb(".0214")*arb(".66").exp() < arb(".042")
    for margin, endpoint in [(".0019", ".042"), (".013", ".15")]:
        assert arb(margin)-arb(".00023")-arb(".00019") > arb(endpoint)/30
    assert (arb(".163")/arb(".156")).log() > arb(".15")/30
    assert arb("17.25")-arb("13.16")-3*arb("16.84")/13 > arb(1)/30
    x, mu = sp.symbols("x mu", positive=True)
    integral = sp.integrate(x*(1-mu*x**2/2)**2, (x, 0, sp.sqrt(2/mu)))
    assert sp.simplify(integral-1/(3*mu)) == 0
    print("PASS Section 13 low-dimensional margins and radial integral")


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
    check_fixed_time()
    check_averaged()
    check_all_gaps()
    check_angular()
