"""Independent checks for the hand arguments and the fine interval bracket.
Run with python-flint and SymPy. No input from the other certificates.
"""
from math import factorial

import sympy as S
from flint import arb as A
from flint import ctx

if not __debug__:
    raise SystemExit("Assertions must be enabled")
ctx.prec = 160
Q = S.Rational


def multiplier():
    t = S.Symbol('t')
    b, k, l = map(Q, ('.6', '.519', '.57'))
    th = 1-t/3+t**2/30
    d = Q(1, 3)-t/30-k*th
    D = (b*th+t*d).expand()
    assert D.coeff(t, 2)+4*D.coeff(t, 3) > Q('.09')
    assert Q('.386')**2 < 4*b*Q('.09') and D.coeff(t, 1) > -Q('.386')
    terms = [(b*t*d-l*D, Q(3, 4)), (2*l*D, Q(1, 2)), (-l*D, Q(-1, 4))]

    def coefficient(p, a, n):
        return S.expand(sum(S.binomial(n, j)*a**(n-j)*p.diff(t, j)
                            for j in range(4)))

    deriv = [coefficient(p, a, 7) for p, a in terms]
    print('Seventh derivative', [[int(S.ceiling(10**6*p.coeff(t, i))) for i in range(4)] for p in deriv])
    assert all(p.coeff(t, i) < 0 for p in deriv[:2] for i in range(4))
    assert deriv[0].subs(t, 0) < -Q('.016')
    assert deriv[2].coeff(t, 1) < 0 and deriv[2].coeff(t, 3) < 0
    assert deriv[2].coeff(t, 0)+16*deriv[2].coeff(t, 2) < Q('.014')
    H = sum(sum(coefficient(p, a, n).subs(t, 0) for p, a in terms)*t**n/factorial(n)
            for n in range(6))
    print('Taylor polynomial', H)
    for n, lo in enumerate(['0', '.0596', '-.13104', '.07147', '.00027', '.00104']):
        assert H.coeff(t, n) >= Q(lo)
    assert H.subs(t, 4)-Q('.00022')*4**6 < Q('2.96')
    # t=4. Evaluate the three exponentials with one-sided rational bounds.

    def expbound(x, up):
        x = Q(x)
        if x < 0:
            return 1/expbound(-x, not up)
        return sum(x**i/factorial(i) for i in range(21))+up*2*x**21/factorial(21)
    assert sum(p.subs(t, 4)*expbound(4*a, 1 if p.subs(t, 4) < 0 else 0) for p, a in terms) > Q('2.96')
    P = Q('.0596')-Q('.13104')*t+Q('.07147')*t**2
    assert P.subs(t, Q('1.2')) > 0 and P.diff(t).subs(t, Q('1.2')) > 0
    r = Q('.9')
    G = Q('.00027')*t**3+Q('.00077')*t**4
    assert S.discriminant(P-Q(".00025")+G.subs(t, r)+G.diff(t).subs(t, r)*(t-r), t) < 0
    U = l*b-(b-l)*(1-k)*t
    V = b+(1-k)*t
    deriv = U*V+4*(U.diff(t)*V-U*V.diff(t))
    assert all(sign*deriv.subs(t, y) > 0 for y, sign in [(4, 1), (18, 1), (19, -1)])
    assert expbound(3, 0) > 20 and expbound(Q(19, 4), 1) < 116
    assert U.subs(t, 18)*116/V.subs(t, 18) < Q('1.95')*l
    print('Planar multiplier PASS')


def disk():
    u, x = Q('5.784'), Q('4.15')
    assert sum((-u/4)**i/factorial(i)**2 for i in range(7)) < 0
    s = Q('20.5')
    lower = 4*sum((-u**2/s)**i/factorial(i) for i in range(13+1))
    assert lower > Q('.7822')
    assert Q('4.01264')**2 > Q('3.14160')*s/4
    upper = Q('4.01264')-x*sum((-x**2/s)**i/(factorial(i)*(2*i+1)) for i in range(8))
    assert upper < Q('.7821')
    print('Disk first mode PASS')


def moment(m, n, lower, t, coarse=False):
    m, t = A(m), A(t)
    a = 1/(2*m)
    h = A(1).exp()/(6*A.pi())
    if coarse:
        assert A('.14420') < h < A('.14422')
        h = A('.14422' if lower else '.14420')
    c = [A(1)]
    for i in range(1, n):
        c.append(c[-1]*(2*i-3)/(2*i))
    if lower:
        c.append(-sum(c))
    total, slope = A(0), A(0)
    for i, ci in enumerate(c):
        b = (2*i-1)*a
        g = (1-b).gamma()
        if coarse:
            high = (i == 0) != lower
            row = (['.99145', '1.00903', '1.02875', '1.05078', '1.07525']
                   if lower else ['.99177', '1.00868', '1.02728'])
            estimate = A(row[i])
            gamma = A('.577' if (high == (i == 0)) else '.578')
            bound = (gamma*b+(1 if high else A('.75'))*b*b).exp()
            assert g < bound < estimate if high else g > bound > estimate
            g = estimate
        v = ci*h**i*g*t**b*t.exp()
        total += v
        slope += v*(1+b/t)
    return total, slope


def compare(lo, hi, n, u, v, w, margin, slope, coarse=False):
    f, d = moment(lo, n, True, u, coarse)
    g, e = moment(lo, n, True, v, coarse)
    h, _ = moment(hi, 3 if coarse else n, False, w, coarse)
    print(lo, hi, 'lower surplus', f-1, g-1, 'slopes', d, e, 'upper surplus', h-1)
    assert -A(slope) < d < 0 < e
    assert f+d*(A(v)-A(u)) > 1+A(margin)
    assert g > 1+A(margin) and h < 1-A(margin)


multiplier()
disk()
compare('33', '34', 4, '.017', '.018', '.017', '.0005', '.026', True)
compare('33.385', '33.386', 8, '.01721', '.01722', '.017213', '1e-7', '.0002')
compare('33.38592911638', '33.38592911639', 18, '.0172128437', '.0172128438',
        '.0172128438', '2e-15', '4e-9')


def chords(terms):
    # Claude's three-value argument, using 17 corrections and the omitted mass.
    ts = ['.017212839', '.017212844', '.017212849']
    for t, lo, hi in zip(ts, ['3.19', '2.54', '3.33'], ['3.22', '2.57', '3.36']):
        left = moment('33.38592911638', terms, True, t)[0]
        right = moment('33.38592911638', terms, False, t)[0]+A('1e-24')
        assert 1+A(lo)*A('1e-15') < left < right < 1+A(hi)*A('1e-15')
    assert moment('33.38592911639', terms, False, ts[1])[0]+A('1e-24') < 1-A('1.55e-14')
    assert A('0.145')**33*6*A(2).exp() < A('1e-24')
    assert A(-1000).exp()/(1-A(-1000).exp()) < A('1e-400')
    print('Three-point fine bracket PASS with', terms-1, 'corrections')


def original_tables():
    # Printed bounds in the companion at 0aa3ec1e75df9337.
    for m, n, scale, data in [
        ('33', 5, 10**4, [('.0165', '7.19', '7.31'), ('.0175', '6.95', '7.07'), ('.0185', '7.27', '7.39')]),
        ('33.385', 7, 10**6, [('.01711', '1.84', '2.01'), ('.01721', '1.53', '1.70'), ('.01731', '1.80', '1.97')])]:
        for t, lo, hi in data:
            assert (moment(m, n, True, t)[0]-1)*scale > A(lo)
            assert (moment(m, n, False, t)[0]+A('1e-24')-1)*scale < A(hi)
    assert moment('34', 4, False, '.017')[0]+A('1e-24') < A('.9990')
    assert moment('33.386', 7, False, '.017213')[0]+A('1e-24') < 1-A('1e-7')
    print('Three-value comparisons PASS')


# n includes the leading term here. The paper counts only corrections.
chords(18)
chords(19)
original_tables()


def higher_tables():
    m, r = A(11)/5, A(6)/11
    assert (A(1)/3)**m < A('.1') and (A(4)/3)**m < A('1.9')
    assert 3*(-r).exp() > A('1.73')
    assert A('5.7')*(1-r*A('1.9')**m).exp() < A('1.66')

    def low(x, n):
        if x == 0:
            return A(0)
        return (m-1)**2*sum((-r)**j*x**(1+m*(j+1))/factorial(j) *
                            (1/(1+m*(j+1))-x**m/(1+m*(j+2)))
                            for j in range(n+1))

    def mass(x):
        return (1+(m-1)*x**m)*(-r*x**m).exp()

    def moment1(x):
        return (m-1)*x**(m-1)*(-r*x**m).exp()

    def cost(s, b):
        return mass(b)*((4+12*s*mass(b)/moment1(b)).sqrt()-2)/3

    one = A(1)
    for s in (3, 100):
        assert cost(s, one)-s*low(one, 6) > A('2.26')
    for s, t, u, b, slack, minimum in [
        (100, 800, '.30', '2.47', '.0041', '2.45'), (800, 1600, '.20', '2.73', '.0015', '2.48'),
        (1600, 5600, '.14', '2.91', '.0013', '2.18'), (5600, 5600, '0', '3.22', '.0006', '2.09')]:
        u, b = A(u), A(b)
        W = mass(one)-mass(b)
        q = (moment1(one)-moment1(b))/W
        assert W-2*(mass(one)-mass(u))/A('.519')-(low(one, 6)-low(u, 5))*q/A('.4') > A(slack)
        for v in (s, t):
            assert cost(v, b)-v*low(u, 6) > A(minimum)
    print('11/5 alternating bounds PASS')


higher_tables()
print('PASS')
