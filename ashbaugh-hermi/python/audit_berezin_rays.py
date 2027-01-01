"""Exact checks for the high-energy multiplier and the cubic field in dimensions 2-44."""
from fractions import Fraction as Q
from math import factorial


def check_ratio(d, w, beta, M, cap):
    v = Q(4*(d+4), 81*d)+12*w*d*M/(d+2)**2*(Q(5, 9)+Q(8*(d+4), 81*(d+6)))
    # v [(1-beta/w)^(-n) - 1] < cap
    assert (1-beta/w)**(d+2) > (v/(v+cap))**2


def check_translation_bound():
    """Previous two-translation comparison in the research notes."""
    # Clear denominators. The resulting numerator has degree at most two.
    for x in map(Q, (1, 2, 3)):
        f = 1-2/(1+7*x/4)+1/(1+7*x)
        gap = 2*x/(5+x)-Q(7, 100)-f/(32*x*(1-f))
        assert gap*800*(x+5)*(49*x+4) == 74431*x*x-13319*x+630
    assert 13319**2 < 4*74431*630
    a, b = Q(107, 100), Q(31, 32)
    assert a*b == Q(3317, 3200) > Q(1018, 1000)**2
    assert (a*b-1)/(a-1) == Q(117, 224)
    print("PASS: multiplier comparison, crossover and high-energy coefficient")


def check_boundary_gain():
    """Paper II, Proposition 2.3. Exact polynomial and chord checks."""
    # The cleared numerator has degree at most four in x.
    for x in map(Q, range(5)):
        h = 1+x+2*x*x/(5+x)
        dh = 1+2*x*(10+x)/(5+x)**2
        assert ((1+3*x)*h-h*h-2*x*dh)*(5+x)**2 == 24*x**3

    # Verify the numerator of the derivative of (F'/P')^2.
    # Clearing 5 B^3 gives degree at most five. Six points suffice.
    for j in range(6):
        t = Q(j, 5)
        y = 1-t
        a, b, c = 5-2*t*t, 5+2*t-4*t*t, 43-32*t-8*t*t
        r = (1-2*t)/5
        assert c/25 == 1+4*r-2*r*r
        assert b == a+2*t*y
        num = (-4*t*c-a*(32+16*t))*b-2*a*c*(2-8*t)
        assert num == 20*(16*y**4-36*y**3-36*y**2-9*y-18)

    # At t=j/10 each ordinate is rounded down in units of 1/2000.
    heights = [2622, 2515, 2389, 2245, 2081, 1897, 1692, 1464, 1209, 913, 536]
    for j, k in enumerate(heights):
        t = Q(j, 10)
        square = (1-2*t*t/5)*(43-32*t-8*t*t)/25
        assert k*k <= 2000**2*square < (k+1)**2
    # Integrate 2(1-t) times each linear interpolant.
    lower = sum(Q((29-3*j)*left+(28-3*j)*right, 600000)
                for j, (left, right) in enumerate(zip(heights, heights[1:])))
    assert lower == Q(320059, 300000) > Q(16, 15)
    assert Q(16, 15)**2 > Q(3317, 3200)
    print("PASS: nonlinear test, derivative identity and C > 16/15")


def check_strip():
    # Proposition 2.3 with E=h^2/4 and C=16/15.
    # 32/(16+sqrt(931)) > 175/256.
    assert (Q(32*256, 175)-16)**2 > 931
    assert 1-Q(9, 16)**2 == Q(175, 256)
    # Earlier resolvent-only argument retained in the calibration note.
    z, b = Q("16.98"), Q(11, 4)
    assert z+b < 2*Q("3.141")**2
    x2 = Q(15, 16)**2 * 3*z/4
    lo, hi = Q("3.34"), Q("3.346")
    assert lo**2 < x2 < hi**2
    assert sum(Q(3**j, factorial(j)) for j in range(9)) > 20
    exp_lower = 20**2*(1+2*lo-6)
    assert (exp_lower-1)/(exp_lower+1) > Q("0.997")
    assert Q("0.997")/hi > 1-(1-b/z)**2
    # At this split b=2.76 fails the low-energy condition (pi < 3.1416).
    assert z+Q("2.76") > 2*Q("3.1416")**2
    print("PASS: Cheeger example and planar strip shift 11/(4w^2)")


def check_order_reduction():
    # Corollary 2.5 at width one. At z >= 12 pi^2, twice the argument
    # of tanh is at least (15/16)*6*pi > 6 and exp(6) > 199.
    assert Q(15, 16)*6*3 > 6 and sum(Q(6**j, factorial(j)) for j in range(7)) > 199
    assert Q(32, 15)*Q(99, 100) > Q(2, 3)*Q(22, 7)
    assert 1+Q(4, 3)*11 < 16
    # After squaring the pointwise inequality, x = u/h >= 0.
    for x in range(4):
        assert 4*(x+1)**3-27*x*x == (x-2)**2*(4*x+1)
    for n, value in enumerate([0, 0, 3, 23, 86]):
        y = n*n
        assert sum((y-j*j)*(5*j*j-y) for j in range(1, n+1)) == value
    # Six values determine each quintic. Verify signs at the lower endpoints.
    for s in range(1, 7):
        g = s*(3*s*s+1)**2
        g -= (4*s*s)**2
        assert g == s*(s-1)**2*(9*s*s+2*s+1)
        g -= (4*s*s-9)**2
        r = s-2
        assert g == 33+57*r+r*r*(60+110*r)+r**4*(58+9*r)
        g -= (4*s*s-24)**2
        r = s-3
        assert g == 183+208*r+r*r*(156+240*r)+r**4*(87+9*r)
    assert Q(12, 5)**2 < 6
    for r, pairs in [(Q(-1, 2), [(33, 57), (60, 110), (58, 9)]),
                     (Q(-3, 5), [(183, 208), (156, 240), (87, 9)])]:
        assert all(a+b*r > 0 for a, b in pairs)
    # The atomic measure, with energies in units pi^2 and mass in units pi.
    atom, mass, peak = Q(4, 3), Q(1, 3), Q(7, 3)
    assert 3*(peak-1) == 4*(peak-atom)
    assert mass**2*(peak-atom)**3 == Q(3, 16)**2*(peak-1)**4
    assert mass*(2-atom) == (2-Q(2, 3))**2/8
    print("PASS: first mean 2 pi^2/(3w^2), all three ranges and atomic obstruction")


def check_lifting():
    # Order 3/2 in a strip lifts the interval mean at order two.
    b = Q(89, 125)
    y = 5-4*b
    assert 1 < y < 4 and (y-1)**4 == Q(8, 15)**2*(y-b)**5
    assert 4*b/3 < 1
    # Each side is a polynomial of degree at most five in each variable.
    for n in range(2, 8):
        for j in range(6):
            r = Q(j, 6)
            t = n+r
            gap = 8*t**5/15-t**3-sum((t*t-k*k)**2 for k in range(1, n+1))
            assert gap == (Q(n**3*(n-2), 2)+Q(n, 30)
                           + n*r/3*(n*(6*n-7)+(3*n-8)*r)
                           + (4*n*n-3)*r**3/3+5*n*r**4/3+8*r**5/15)
    print("PASS: sharp strip comparison at order 3/2")


def check_rectangle():
    # Square the one-mode comparison with x = (t^2-1) pi^2/3.
    # Five values determine both quartics.
    for x in range(5):
        assert 27*(x+1)**4-256*x**3 == (x-3)**2*(27*x*x+14*x+3)
    # Tail comparison at t=2 and lower bound for the derivative on [2,infty).
    pi, b = Q(22, 7), Q(7, 10)
    assert 0 < 1-3/Q(3)**2 < 1-3/pi**2 < b < 1
    assert 13 > 3*pi*(2*b-b*b/4)
    assert 8 > 6*pi*b*b/8
    # Finite counterexample if the shift is increased by 1/500.
    # At z=pi^2+9 keep the first n longitudinal modes, using pi < hi
    # on the spectral side and pi > lo on the proposed upper bound.
    lo, hi = Q("3.14159"), Q("3.14160")
    length = 4096
    n = int(3*length/hi)
    lower = 9*n-hi**2*n*(n+1)*(2*n+1)/(6*length**2)
    assert lower/length > (12-Q(1, 500))**2/(8*lo)
    print("PASS: rectangle first mean, tail and finite obstruction")


def check_occupations():
    """Minimize the actual sum in 1/L separately for each occupation pattern."""
    def partitions(total, cap):
        if not total:
            yield ()
            return
        for n in range(1, min(total, cap)+1):
            for rest in partitions(total-n, n):
                yield (n,)+rest

    # Larger occupancies on smaller transverse indices minimize transverse
    # energy, so integer partitions suffice. No interval inequality is used.
    count = 0
    for k in range(1, 33):
        c = Q(6*k*k, (k+1)*(2*k+1))
        assert c*c < 3*Q("3.14159")**2
        for row in partitions(k, k):
            excess = sum((j*j-1)*n for j, n in enumerate(row, 1))
            squares = sum(m*m for n in row for m in range(1, n+1))
            gap = Q("3.14159")**2*excess/k-Q(k**3, squares)+c
            assert gap >= 0 and (gap == 0) == (row == (k,))
            count += 1
    print("PASS: fixed-index rectangle shifts through k=32,", count, "partitions")


def run():
    check_translation_bound()
    check_boundary_gain()
    check_strip()
    check_order_reduction()
    check_lifting()
    check_rectangle()
    check_occupations()
    pi = Q('3.14159')
    for d, k in enumerate([319, 385, 451, 515, 579, 642, 705, 768, 830], 2):
        radius2 = Q(k, 1000)
        p = Q(d, 2)
        j = d//2
        if d % 2:
            bound = Q(factorial(2*j+2), 4**(j+1)*factorial(j+1))**2/pi**(d-1)
        else:
            bound = factorial(j)**2/pi**d
        assert radius2**d > bound
        s4 = (5*p+6)/(256*p**4*(p+1)**2*(p+2)*(p+3))
        assert (p+1)**4 > s4*(radius2*d*(p*Q('7.9')+Q('1.45')))**4
        check_ratio(d, Q('7.9'), Q('1.45'), radius2/d, Q('0.998'))
    for d, w, cap, lim in [(14, 10, 76860, 940), (23, 14, 70580, 962),
                         (32, 18, 67650, 974), (44, Q('23.5'), 65510, 976)]:
        M = Q(cap, 10**6)
        # M_d^d = pi*d exp(1/(3d))/(2*pi*e)^d
        x = Q(1, 3*d)
        assert (M*2*pi*Q('2.71828182'))**d > Q('3.14160')*d*(1+x+x*x/(2*(1-x)))
        check_ratio(d, w, Q('1.424'), M, Q(lim, 1000))
    for d, w, L in [(18, 6, Q('5.7')), (44, Q('5.5'), Q('5.37'))]:
        assert (d+2)*L > d*w+2*Q('1.424')
    print('PASS: nine small dimensions, two lower and four upper exterior endpoints')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Assertions required')
    run()
