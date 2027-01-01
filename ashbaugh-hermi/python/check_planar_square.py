"""Planar spectral powers. Run with python-flint and SymPy, assertions enabled.

Check the earlier counting-window comparison, the Fourier multiplier for
Proposition 4.4 (Arb and exact Bernstein coefficients), the trace constants
for Theorem 4.5, and the proposed 11/5 extension with shift pi/area and square with shifts
3*pi/area (Riesz input) and 10*pi/(3*area) (bridge input).
"""
from math import factorial

from flint import arb, ctx

if not __debug__:
    raise SystemExit("Run with assertions enabled")
ctx.prec = 100


def g(x):
    return (-x*x/2).exp()


def tail(x):
    return (arb.pi()/2).sqrt() * (x/arb(2).sqrt()).erfc()


def mass(x):
    return (x*x+1)*g(x)


def moment(x):
    return (x**3+2*x)*g(x)+2*tail(x)


def row(a, b, u):
    mass_bin = mass(a) - (mass(b) if b is not None else 0)
    mean = (moment(a) - (moment(b) if b is not None else 0))/mass_bin
    small = 6*(mass(u)-1) + (moment(u)-moment(arb(0)))/a
    large = g(arb(1)) - u*g(u)
    value = mass_bin/(small + large*mean)
    print("mass, mean, upper cost, contribution", mass_bin, mean, small+large*mean, value)
    return value


first = row(arb(1), arb(2), arb(1)/4)
second = row(arb(2), arb(5), arb(2)/5)
assert first > arb('0.688') and second > arb('0.648')
assert 3*(first+second) > 4
assert arb.pi()*(arb('2.4')**2-2)/4 > arb.pi()*arb(1).exp()/3
print("sum", first+second)
assert arb('0.68835') < first < arb('0.68837')
assert arb('0.64838') < second < arb('0.64840')
assert (1-arb('1.01')/arb('1.336'))*(arb('2.4')**2-2) > arb(1).exp()/3


def certify_multiplier():
    """Each closed Arb ball covers a full subinterval, including its endpoints."""
    b, k, lam = arb(3)/5, arb(519)/1000, arb(57)/100
    for i in range(16384):
        t = arb(2*i+1, 1)/8192
        theta = 1-t/3+t*t/30
        d = arb(1)/3-t/30-k*theta
        denom = b*theta+t*d
        assert theta > 0 and denom > 0
        r = (-t/4).exp()
        # (1-exp(-t/4))/t is the integral of exp(-st), 0<=s<=1/4.
        # Bound by interval evaluation of the first 15 Taylor terms plus remainder.
        h = arb(1)
        for j in range(15, 1, -1):
            h = 1-t*h/(4*j)
        h = h/4 + arb(0, '2e-14')
        gap = b*d/denom-lam*h*(1-r-r*r-r**3)
        assert gap > arb('0.0001'), (i, gap)
    for i in range(5120):
        t = 4+arb(2*i+1, 1)/512
        d = (1-k)*t
        gap = b*d/(b+d)-lam*(1-2*(-t/4).exp()+(-t).exp())
        assert gap > arb('0.001'), (i, gap)
    assert b*(1-k)*24/(b+(1-k)*24) > lam
    print("Planar multiplier: [0,4], [4,24] and tail certified")


def certify_unconditional():
    p = 2*(-arb(1)/2).exp()
    n = p-1
    m = moment(arb(1))-moment(arb(0))
    loss = 2*n/arb('0.519')+m/arb('0.8')
    print('P,N,M, P-loss:', p, n, m, p-loss)
    assert p-loss > arb('0.256')
    assert 3*p/2 - 12*m > arb('.5')
    assert (p-loss)*47/24 > arb('.5')
    assert arb('.49')*(arb('2.4')**2-2) > 2*arb(1).exp()/3


certify_multiplier()
certify_unconditional()


def rational_cross_check():
    """Second proof of the scalar estimates. Only exact rational operations."""
    from math import comb

    import sympy as sp

    t = sp.Symbol('t')
    b, k, lam = map(sp.Rational, ['.6', '.519', '.57'])

    def exp_sum(x, degree):
        return sum(x**i/factorial(i) for i in range(degree+1))

    def check_positive(expr, grid, degree, threshold):
        poly = sp.Poly(sp.cancel(expr), t, domain=sp.QQ)
        assert poly.degree() == degree
        for left, right in zip(grid, grid[1:]):
            q = sp.Poly(poly.as_expr().subs(t, left+(right-left)*t), t)
            weights = [sum(q.nth(i)*comb(j, i)/comb(degree, i)
                           for i in range(j+1)) for j in range(degree+1)]
            assert min(weights) > sp.Rational(threshold)

    theta = 1-t/3+t*t/30
    d = sp.Rational(1, 3)-t/30-k*theta
    den = b*theta+t*d
    check_positive(den, [0, 2, 4], 3, '.298')
    upper = 1-2*exp_sum(-t/4, 7)+exp_sum(-t, 14)
    check_positive(b*d-lam*den*upper/t, [0, sp.Rational(3, 4), 1, 2, 3, 4],
                   16, '.00015')
    d = (1-k)*t
    upper = exp_sum(t/4, 20)+2*(t/4)**21/factorial(21)
    check_positive(sp.Rational(39, 20)*lam*(b+d)-(lam*b-(b-lam)*d)*upper,
                   [4, 12, 16, 20, 24], 22, '2')
    assert exp_sum(sp.Integer(3), 8) > 20
    assert b*(1-k)*24/(b+(1-k)*24) > lam
    x = -sp.Rational(1, 2)
    high = exp_sum(x, 6)
    low = exp_sum(x, 5)
    m_upper = 3*high-2*sum(x**i/(factorial(i)*(2*i+1)) for i in range(6))
    assert m_upper < sp.Rational('.10836')
    assert 3*low-12*m_upper > sp.Rational(1, 2)
    assert (1-2/k)*2*high+2/k-m_upper*sp.Rational(5, 4) > sp.Rational('.256')
    assert sp.Rational('.256')*47/24 > sp.Rational(1, 2)
    print("Exact Bernstein coefficients and final rational bounds pass")


rational_cross_check()


def bridge_square():
    """Cold and intermediate scales for the square, using the disk peak bound."""
    pi = arb.pi()
    delta, L, end = arb(10)/3, arb(578)/100, arb(79)/10
    a, t = arb(22)/5, arb(1)/5

    def peak(u):
        return 1/(4*u)-(pi/u).sqrt()/4+arb(1)/6+3*(pi*u).sqrt()/64+u/40

    K = (2*L*t-3*L**2/(2*a**2)).exp()
    assert L/a**2 > t and K < 1
    assert (delta**2+delta*end+end**2)/3 < L**2
    cold = 4*(1+K*(peak(t)-(-L*t).exp()))
    assert cold < arb('4.47') < end-delta
    print("Square cold upper and lower", cold, end-delta)
    for lo, hi, b, bounds in [(a, arb(6), arb(5)/4, (3184, 3684)),
                               (arb(6), arb(28), arb(11)/10, (3596, 3506))]:
        correction = arb(0)
        if hi == 6:
            correction = delta**3/(6*hi**2)-delta**5/(40*hi**4)
            assert correction > arb('.16')
        for s, bound in zip((lo, hi), bounds):
            gap = s*(pi/2).sqrt()-4*(b*b/2).exp()*peak(b/s)
            print("Square tangent", s, gap, correction)
            assert gap > arb(bound)/1000
            assert gap+correction > delta


def higher_planar_power(square=False):
    """Use dimensionless energies V*x/pi. All finite decimals are rational."""
    m = arb(2) if square else arb(11)/5
    r = 1 - 1/m
    k, c = arb(519)/1000, arb(2)/5

    def f(x):
        return (-r*x**m).exp()

    def mass(x):
        return (1+(m-1)*x**m)*f(x)

    def reciprocal_moment(x):
        return (m-1)*x**(m-1)*f(x)

    def low_cost(x):
        # Integral of v^2 |f''| from 0 to x. Enclose integral of f via Taylor.
        if x == 0:
            return arb(0)
        assert 0 < x <= 1
        u = -r*x**m
        j = sum(u**i/(factorial(i)*(1+m*i)) for i in range(17))
        j += arb(0, 1)/factorial(17)
        return x*((2+(m-1)*x**m)*f(x)-2*j)

    def tail_cost(s, w):
        h = mass(w)
        y = reciprocal_moment(w)
        return h*((4+12*s*h/y).sqrt()-2)/3

    one = arb(1)
    if square:
        B = arb(94)/25
        for s in (B, arb(24)):
            gap = mass(one)*B*(2-r*B/s)-s*low_cost(one)
            print('Square Riesz range', s, gap)
            assert gap > arb('6.16')
        bridge_square()
        assert tail_cost(28, one)-28*low_cost(one) > arb('6.67')
        assert tail_cost(150, one)-150*low_cost(one) > arb('7.21')
        ends = [24, 150]
        rows = [(150, 250, 25, 245), (250, None, 0, 266)]
    else:
        cutoff = arb(57)/10
        assert (m-1)*(cutoff/3)**m > 1
        cold = cutoff*(1-r*(cutoff/3)**m).exp()
        rectangles = sum(f((1+arb(i)/10)/3)/10 for i in range(1, 48))
        assert cold < arb('1.66') and rectangles > arb('2.36')
        print('11/5 cold bounds', cold, rectangles)
        ends = [3, 100]
        rows = [(100, 800, 30, 247), (800, 1600, 20, 273),
                (1600, 5600, 14, 291), (5600, None, 0, 322)]
    for s in ends:
        gap = tail_cost(s, one)-s*low_cost(one)
        print('Direct', m, s, gap)
        assert gap > arb('6.32' if square else '2.26')
    for lo, hi, u, w in rows:
        u, w = arb(u)/100, arb(w)/100
        p = mass(one)-mass(w)
        mean = (reciprocal_moment(one)-reciprocal_moment(w))/p
        slack = p-2*(mass(one)-mass(u))/k-(low_cost(one)-low_cost(u))*mean/c
        assert slack > arb('.0006')
        for s in ([lo, hi] if hi else [lo]):
            gap = tail_cost(s, w)-s*low_cost(u)
            print('Split', m, lo, s, slack, gap)
            assert gap > arb('7.31' if square else '2.09')
        if hi is None:
            assert u == 0


higher_planar_power()
higher_planar_power(square=True)
