"""Codex. Recheck the rational arithmetic in the curved ball comparisons.

See tex/sign-domains.tex and the hand proofs for H2 and H3 in notes/ashbaugh-ratios.md.
The scalar barriers have degree at most ten. The S3 deformation uses degree-14 Bernstein matrices. The separate radial residual calculation uses up to degree 96 for the approximate solution.
Run with python-flint and assertions enabled.
"""
from math import comb, factorial
from flint import fmpq as Q, fmpq_poly as Poly

if not __debug__:
    raise RuntimeError("Run the check with assertions enabled.")


def decimal(s):
    from fractions import Fraction
    f = Fraction(s)
    return Q(f.numerator, f.denominator)


def bernstein(p, a, b):
    """Coefficients after mapping [a,b] to [0,1]."""
    f = p(Poly([a, b-a]))
    n = f.degree()
    return [sum(f[i]*comb(j, i)/comb(n, i) for i in range(j+1))
            for j in range(n+1)]


def divided(p):
    assert p[0] == 0
    return Poly(p.coeffs()[1:])


def sine_cosine(t):
    s = sum((-1)**j*t**(2*j+1)/factorial(2*j+1) for j in range(18))
    c = sum((-1)**j*t**(2*j)/factorial(2*j) for j in range(18))
    return s, c, t**36/factorial(36)


# Rows at shared endpoints. The last entry is c on the interval ending there.
HYPERBOLIC = """
0    4.49341 1.0000 1.00000 10.32112   .25172  1.38685 0
.5   4.47517 1.0820  .92067 10.15752   .25111  1.38603 2.66
1    4.42386 1.3130  .72406  9.70097   .24242  1.37547 2.84
1.5  4.34827 1.6572  .49627  9.03784   .20838  1.34088 3.21
2    4.25911 2.0746  .30409  8.27043   .12853  1.27704 3.85
2.5  4.16593 2.5339  .17074  7.48534  -.01445  1.19064 4.75
3    4.07547 3.0149  .08968  6.73983  -.23202  1.09341 6
3.5  3.99161 3.5064  .04476  6.06338  -.53006   .99564 7.7
4    3.91605 4.0027  .02148  5.46585  -.91056   .90381 10
4.5  3.84906 4.5011  .01000  4.94566 -1.37319   .82094 12.6
4.75 3.81865 4.7507  .00676  4.71248 -1.63488   .78316 14.4
5    3.79017 5.0005  .00454  4.49580 -1.91655   .74779 16
"""


def exp_bounds(t):
    assert 0 <= t <= 10
    lo = sum(t**n/factorial(n) for n in range(36))
    return lo, lo+2*t**36/factorial(36)


def verify_hyperbolic():
    d = decimal
    pi0, pi1 = d('3.1415926'), d('3.1415927')
    assert pi0/d('4.4935') > d('.698')
    def term(y):
        return 2/(y*y*(y*y-1)**3)

    tail = 2/d('.8')**3/d('.69')**8*(Q(1, 4**8)+Q(1, 7*4**7))
    assert term(d('1.698'))+term(d('2.396'))+tail < d('.11')
    table = [list(map(d, line.split())) for line in HYPERBOLIC.strip().splitlines()]
    floors = list(map(d, '.033 .029 .19 .50 1.29 3 6.35 9.44 5.34 7.89 .37'.split()))
    assert table[0][0] == 0 and table[-1][0] == 5 and len(table) == len(floors)+1
    x = Poly([0, 1])
    e, f = d('.0001'), d('.001')
    for i, (r, z, C, S, D, h, U, c) in enumerate(table):
        if r:
            l, u = exp_bounds(2*r)
            cl, cu = r*(u+1)/(u-1), r*(l+1)/(l-1)
            sl, su = 4*r*r*u/(u-1)**2, 4*r*r*l/(l-1)**2
        else:
            cl = cu = sl = su = Q(1)
        assert C-e < cl <= cu < C+e and S-e < sl <= su < S+e
        for v, sign in [(z-d('.00001'), 1), (z+d('.00001'), -1)]:
            sn, cs, err = sine_cosine(v)
            assert pi1 < v < 3*pi0/2 and sn+err < 0
            assert (sign*((cu if sign == 1 else cl)*sn-v*cs)
                    > err*(cu+v))
        dl, du = (z-d('.00001'))**2-pi1**2, (z+d('.00001'))**2-pi0**2
        assert D-f < dl <= du < D+f
        assert (h-f < 1+(2*pi0**2/3-du-2*r*r/3)/5
                <= 1+(2*pi1**2/3-dl-2*r*r/3)/5 < h+f)
        assert U-f < (dl-2*su)/6 <= (du-2*sl)/6 < U+f
        if not i:
            continue
        a, _, Ca, Sa, Da, _, _, _ = table[i-1]
        assert a < r and c > 2
        for b, J, K in [(a, Ca+e, Sa+e), (r, C+e, S+e)]:
            assert D-f > 2/c*(d('9.87')+b*b)+(1+c/2+1/c)*K+d('.02')
            assert D-f > 2/c*(d('9.87')+((7*J-3*b)/4)**2)+d('.02')
        T = 1+x*((h-f)*(1-x)+(U-f-1)*x-d('.11')*x*(1-x))
        W = (1-x)*T
        z0 = a*a*x
        V = 1+z0/3+2*z0*z0/45+z0**3/315
        B = (divided(c*W**2-2*W+2-c)+2*max(Q(0),Ca-e-1)*W
             +8*T+8*(d('.644')+d('.082')*x)*W-Da-f)
        P = B*V+(c-2)*(divided(V-1) if a else 0)
        assert min(bernstein(T, 0, 1)) > 0
        assert min(bernstein(c*W-1+4*x, 0, 1)) > 0
        vals = (bernstein(P, 0, Q(1, 2))+bernstein(P, Q(1, 2), 1)
                if r == 5 else bernstein(P, 0, 1))
        assert P.degree() <= 10
        assert min(vals) > floors[i-1] > d('.02')
        if r == 5:
            # Negative control. The final polynomial needs the half-interval test.
            assert min(bernstein(P, 0, 1)) < 0

    # Large-radius constants. The bounds at 5 also use D(5) in the final row.
    assert table[-1][4]+f < d('4.5')
    assert 2*d('.099')*pi0**2*d('2.2') > Q(25, 6)

    def sh_lo(r):
        return (exp_bounds(r)[0]-1/exp_bounds(r)[0])/2

    def sh_hi(r):
        return (exp_bounds(r)[1]-1/exp_bounds(r)[1])/2

    def th_lo(r):
        return 1-2/(1+exp_bounds(2*r)[0])

    assert d('2.31')/sh_hi(d('2.31')) > d('.099')*d('4.5')
    assert d('.099')**2*28/d('2.31')**2 < d('.052')
    assert sh_lo(d('2.5')) > 6 and sh_lo(Q(3)) > 10 and sh_lo(Q(4)) > 27
    assert th_lo(Q(5)) > d('.999') and 1/th_lo(Q(5)) < d('1.0001') and sh_lo(Q(5)) > 74
    a = pi1/5
    assert (1-a*a/6+a**4/120)/(1-a*a/2) < 1+d('.44')*a*a
    assert d('.44')*pi1**2 < 5-d('.001')*6
    assert d('1.8')*pi1**2/d('.8')**2 < 28
    g = 10*th_lo(d('1.25'))/3
    assert g > d('2.82') and 2*g*(1-d('2.5')/sh_lo(d('2.5'))) > d('3.30')
    assert 2*pi0**2/3 > d('6.57') and pi0**2/15 > d('.65')
    assert d('2.82')+d('3.30')/4+d('6.57') > 1/d('.099')
    delta = d('2.2')*pi0**2/125
    assert delta*74 > 12 and delta*27 > 4
    assert (1+pi1**2/25+d('.001'))/2+(2+d('.224'))/144 < 1
    assert ((7*d('1.0001')-3)/4)**2 < d('1.001')
    assert delta*6*d('.975')*5/4-Q(1, 6) > 1
    assert delta*2*10/3-Q(1, 10) > 1 and delta*27/3-Q(1, 10) > 1
    print('PASS hyperbolic hand proof, 11 polynomials and large-radius bounds.')


def verify_plane():
    """Hand proof from radius six. All endpoint comparisons use fractions."""
    d = decimal
    R = Q(6)
    a, b, last = d('2.3'), d('3.05'), d('5.75')

    def sh(r):
        e = exp_bounds(r)[0]
        return (e-1/e)/2

    def ch(r, upper=False):
        e = exp_bounds(r)[int(upper)]
        return (e+1/e)/2

    # Shifted eigenvalue bounds and the integrated gap estimate.
    assert d('9.87')*Q(9, 8)**2+9/sh(d('.627')*R)**2 < d('3.55')**2
    assert 72/(exp_bounds(R)[0]**2-1) < d('.001')
    assert d('.001')+4*d('3.55')**2/3 < 17
    t = Poly([0, 1])
    g = 3-21*t+68*t**2-289*t**3
    assert min(bernstein(g, Q(0), 1/R)) > 0
    assert (1-t+17*t**2)-(1-2*t+17*t**2)**2 == t*g

    # Initial interval and the comparison with the constant one.
    L = Q(1, 4)+d('9.86')/(R+d('1.415'))**2
    assert d('.429') < L < d('.43') and Q(1, 4)+d('9.87')/36 < d('.525')
    u = sh(a/2)**2
    assert exp_bounds(d('.55')*u)[0] > 1+u
    M = L*(1+d('.45')*L)
    assert 2*M/(d('9.87')/(R-Q(2, 3))**2-(L-Q(1, 4))) > d('6.10') > 1+ch(a, True)
    deriv = 2*d('9.86')/(R+d('1.415'))**3
    assert R*deriv < d('.291') and L-R*deriv > d('.138')
    critical = (3*d('6.015')+d('1.415'))/2
    assert Q(1, 4)+d('9.86')*(d('6.015')-critical)/(critical+d('1.415'))**3 > d('.21')
    for r, bound, floor in ((a, '.21', '.20'), (b, '.138', '.10')):
        for ell in (Q(1, 4), d('.43')):
            assert (1+d('.9')*ell)*d(bound)-d('.45')*ell**2 > d(floor) > 1/(2*(ch(r)-1))

    # Log concavity and the four endpoint products.
    j = t/3+2*t**3/45+t**5/210
    assert 4725*(j.derivative()**2-j*j.derivative().derivative()) == 525-47*t**4+4*t**6+15*t**8/28
    assert 47*16-4*64 < 525 and 4*525*15 > 31**2*28
    def J(x):
        v = (L-Q(1, 4))*x**2
        return x*(Q(1, 3)+2*v/45+v**2/210)

    for r, floor in ((a, '1.10'), (b, '1.02')):
        P = 2*M*(1-2/(1+exp_bounds(r)[0]))-1/sh(r)
        assert P*J(R-r) > d(floor)
    assert (19*sh(b)/R**3-1/sh(b))*J(R-b) > d('1.01')
    assert (19*sh(last)/R**3-1/sh(last))/12 > d('1.14')
    assert 19*sh(last)**2 > 10*R**6
    assert d('9.87')/36+1/(4*sh(last)**2) < d('.275')
    assert d('2.2')*d('.525')/19 < d('.061')
    assert (10*R**3-1)*(1-d('.275')/32-ch(last, True)/sh(last)/8)/3 > d('.061')*R**3
    print('PASS hyperbolic plane from radius 6, exact phase and endpoint bounds.')


def verify():
    d = decimal
    pi0, pi1 = d('3.1415926'), d('3.1415927')
    for t, sign in [(d('4.4934'), 1), (d('4.4935'), -1)]:
        s, c, err = sine_cosine(t)
        assert sign*(s-t*c) > (1+t)*err
    assert d('10.320') < d('4.4934')**2-pi1**2
    assert d('4.4935')**2-pi0**2 < d('10.322')
    assert d('.64493') < pi0**2/6-1 < pi1**2/6-1 < d('.645')
    assert d('.08232') < pi0**4/90-1 < pi1**4/90-1 < d('.083')
    assert Q(3, 4)-d('.64493')-d('.08232') < d('.023')
    assert pi1**2 < d('9.87') and 2/pi1 > d('.636')
    assert 5/(3*pi0**2) < d('.17')
    assert pi1/4 < d('.786') and pi0 > 2*d('.60')*d('2.6')
    size = d('.786')**2
    assert 2*size**2/15/(1-d('.17')*size)**2 < d('.065')
    assert Q(1, 3)+size/45/(1-size/pi0**2) < d('.35')
    assert Q(1, 3)+size/15/(1-d('.17')*size) < d('.38')
    assert size*d('.38') < d('.24')
    assert d('10.322')+2*size/3+d('.065') < d('10.8')
    assert 1-4/pi1**2 < Q(1, 3)+d('.107')*pi0**2/4
    x = Poly([0, 1])
    upper = d('.645')+d('.083')*x+d('.023')*x*x
    lower = d('.644')+d('.082')*x
    for sphere in (True, False):
        if sphere:
            h = 1+d('.21')*x+d('.10')*x*x+d('.05')*x**3
            error, j, gap, m = d('.065'), Q(2), d('10.8'), size
        else:
            h = 1+d('.24')*x+d('.099')*x*x+d('.04')*x**3
            error, j, gap, m = d('.015'), d('2.69'), d('10.337'), Q(0)
            b = d('.56')
            assert 2*b**4/15/(1-d('.17')*b*b)**2 < error
            assert Q(1, 3)-b*b/15 > d('.30')
        H = (1-x)*h
        Y = (divided(2-H-H*H)+4*h+4*H*upper-2*H.derivative()
             -d('10.32')+error*x)
        for a, b in [('.43', '.6'), ('.6', '.8'), ('.8', '1')]:
            assert max(bernstein(Y, d(a), d(b))) < -d('.0003')
        assert max(bernstein(Y.derivative(), 0, d('.43'))) < -d('.033')
        assert min(bernstein(H.derivative(), 0, d('.43'))) >= -1
        assert 4*(d('.001')+d('.001')*d('.43')+d('.023')*d('.43')**2) < d('.023')
        assert -5*H[1]+4+4*d('.644')-d('10.322')-error > 0
        Z = divided(j*H**2-2*H+2-j)+8*h+8*H*lower-gap-d('.70')*m*H
        assert min(bernstein(Z, 0, 1)) > d('.003')
    # Hyperbolic exterior
    j, b = d('2.69'), d('.56')
    theta, D = 2/j, d('10.32')-2*b*b/3
    assert D > 2+2*j and 7*b/3 < 3
    assert D > theta*(d('9.87')+Q(49, 16))
    for r in (Q(0), b):
        assert d('10.32')-2*r*r/3 > (theta*(d('9.87')+(1+r*r/3)**2)
            +(1+j/2-1/j)*(1-d('.30')*r*r))
    # Hemisphere, high angular degrees
    theta = d('.79')
    assert 30*d('.183')**2 > 1 and theta*d('9.87') < d('7.8')
    # At R=pi/4 and y=0 the limiting high-degree bound is below -.25.
    assert (theta-1)*pi0**2/8 < -Q(1, 4)
    loss = d('.21')-6*x*x
    test = (d('.31')-d('7.8')*x*x-d('.24')*loss)*(1-d('.9')*x)**2-loss
    assert min(bernstein(test, 0, d('.183'))) > d('.0004')
    for y, floor in [(d('.9'), 0), (d('1.5'), d('.26'))]:
        alpha = 2+d('.8')*y*y
        assert theta-2/alpha+min(Q(0), 2*(1+alpha)-d('7.8'))/30 > floor
    assert theta-d('.2')-d('7.8')/30 > d('.26')
    k2 = d('.31')/theta
    assert d('.9')**2*k2 < 1
    assert d('.31')*d('.9')/(1-d('.9')**2*k2/2) < Q(1, 3)
    assert d('.45')**2 < d('.26')*theta
    assert 1/(1/d('.45')+d('.6')/theta) > Q(1, 3)
    # Hemisphere, low angular degrees and equatorial trace
    assert d('10.32') > 8*d('1.24')
    assert d('10.32')-theta*d('9.87') > 2*d('1.24')
    t = x-1
    for a, b, end, coeff in [
        ('0', '.60', '2.6', ['1.07', '-1.20', '.08']),
        ('.60', '.786', '2', ['.80', '-1.92', '.42'])]:
        for r in (d(a), d(b)):
            V = 1-r*r/3+sum(d(k)*t**(i+1) for i,k in enumerate(coeff))
            P = ((d('10.32')+2*r*r/3-theta*(d('9.87')+V*V-V.derivative()))*x*x
                 -(4-2*theta)*(1+r*r*x*x/3+d('.107')*x**4*r**4))
            for l, u in [(1, d('1.5')), (d('1.5'), d(end))]:
                assert min(bernstein(P, l, u)) > d('.038')
            value = V(d(end))
            if a == '0':
                assert value < 0
            else:
                assert 0 < value <= d('.18') < r/pi1
    assert d('10.32') > theta*(d('9.87')+d('.18')**2)+(4-2*theta)*pi1**2/16
    assert d('10.32')/size > 2+10/theta
    assert (d('10.32')-theta*d('9.87'))/size+theta > 2+2/theta
    print('PASS hemisphere and small hyperbolic radii, exact polynomial bounds.')


# Radii up to 6 in the hyperbolic plane. Columns: right endpoint, R^2 lambda_1 and
# R^2 delta there (the levels are certified in check_hyperbolic_index.py), and on
# the interval ending there c, x0, slope b (0 if the forward estimate is used), h.
PLANE_ROWS = """
0   5.783  8.899
.6  5.9027  8.781 2   .22 1.00 .93 .33  0
1.1 6.1815  8.523 2   .23 1.06 .90 .36 -.01
1.6 6.6157  8.159 2.1 .23 1.16 .86 .45 -.13
2.2 7.3295  7.645 2.3 .21 1.40 .79 .55 -.22
2.8 8.2403  7.107 2.6 .19 1.70 .72 .60 -.27
3.4 9.3372  6.585 3.2 .18 2.02 .68 .56 -.25
4   10.6131 6.102 3.9 .16 2.38 .65 .56 -.30
4.6 12.0634 5.664 4.8 .15 0    .62 .49 -.27
5.3 13.9727 5.210 6   .15 0    .59 .37 -.16
6   16.1144 4.814 7.4 .15 0    .55 .20  0
"""


def verify_level_table():
    """Rational endpoint tests for both angular orders via a single radial equation."""
    d, z = decimal, Poly([0, 1])
    rows = [list(map(d, line.split()[:3])) for line in PLANE_ROWS.strip().splitlines()[1:]]
    degrees = [10, 10, 12, 15, 19, 26, 34, 46, 68, 96]
    assert len(rows) == len(degrees) == 10
    for (R, first, gap), N in zip(rows, degrees):
        T, Tplus = exp_bounds(R/2)
        lo = Q(int(((T-1)/(T+1))**2 * 10**15), 10**15)
        hi = lo+Q(1, 10**15)
        assert 0 < lo < hi < 1 and hi > ((Tplus-1)/(Tplus+1))**2
        for n, radius in enumerate((d('.00015'), d('.00075'))):
            for sign in (1, -1):
                level = first+n*gap-sign*radius
                lam = level/R**2
                assert lam > Q(1, 4) and level < R**2/4+(d('14.68') if n == 0 else 39)
                c = [Q(1)]
                for j in range(N):
                    value = (-j*(j-1)+j+4*lam)*c[j]
                    if j >= 1:
                        value += (-(j-1)*(j-2)-3*(j-1)+4*lam)*c[j-1]
                    if j >= 2:
                        value += (j-2)**2*c[j-2]
                    c.append(-value/(j+1)**2)
                P = Poly(c)
                L = (z*(1-z)**2*(1+z)*P.derivative().derivative()
                     +(1+z-3*z*z+z**3)*P.derivative()+4*lam*(1+z)*P)
                assert L.degree() <= N+2 and all(L[j] == 0 for j in range(N))
                B = Tplus/(8*N)*sum(abs(L[j])*hi**j for j in range(N, N+3))
                A = P if n == 0 else -P.derivative()
                error = (hi-lo)*sum(abs(v) for v in A.derivative().coeffs())
                error += 2*B if n == 0 else 2*B/(lo*(1-hi))
                assert sign*A(lo) > error
    print('PASS plane table, 40 rational endpoint tests with radial energy bounds.')


def verify_plane_small():
    """The ten intervals for radii up to 6 in the hyperbolic plane."""
    d = decimal
    x, tol = Poly([0, 1]), d('.001')
    rows = [[d(v) for v in line.split()] for line in PLANE_ROWS.strip().splitlines()]
    low, up = d('.4457')+d('.0451')*x, d('.446')+d('.0452')*x+d('.0091')*x*x
    forward = {d('4.6'): ('1.03', '.7081'), d('5.3'): ('1.48', '.9083'), d(6): ('2.08', '1.125')}
    least = [Q(9)]*5
    for old, new in zip(rows, rows[1:]):
        R0, l0, D0 = old[:3]
        R1, l1, D1, c, x0, b = new[:6]
        y0, y1, mu = R0*R0, R1*R1, c-1
        kappa, J = y1/3+d('5.7832')-l1+tol, max(Q(0), R0-1)
        P, s = 45+15*y0*x+2*y0*y0*x*x, y0*(15+2*y0*x)            # y sigma(yx) >= s/P

        def least_on(poly, a, e, weight):
            # weight is a positive increasing or decreasing factor already multiplied in
            values = []
            for i in range(4):
                l, u = a+(e-a)*i/4, a+(e-a)*(i+1)/4
                m = min(bernstein(poly, l, u))
                assert m > 0
                values.append(m/max(weight(l), weight(u)))
            return min(values)
        if b:
            H = 1-b*x
            assert b*x0 < 1 and 8+8*d('.4457')+2*J-2*kappa > 0
            Y = (4*b-b*b*x-y1/3-D0-tol)*(1-x)+(4+(4*low-kappa)*(1-x))*H
            X = ((mu*(b*b*x-2*b)-D0-tol)*(1-x)+(8+(8*low+2*J-2*kappa)*(1-x))*H)*P+mu*s*(1-x)
            least[0] = min(least[0], least_on(Y, Q(0), x0, lambda v: 1-v))
            least[1] = min(least[1], least_on(X, Q(0), x0, lambda v: P(v)))
        else:
            U, log = map(d, forward[R1])
            t = d('.3873')*R1/2
            assert d('.3873')**2 > x0
            assert ((exp_bounds(t)[1]-1/exp_bounds(t)[1])/2)**2 < U and exp_bounds(log)[0] > 1+U
            assert l0+tol < y0 and l1+tol < y1
            assert (l0-tol)/(D0+tol)*(1+(l1-tol)/y1*(1-log/U)) > 1+U
        h = new[6]+new[7]*x+new[8]*x*x
        H = (1-x)*h
        assert min(bernstein(h, 0, 1)) > 0
        # (1-H^2)/x is multiplied by x below, since H(0) < 1 for the outer function
        Y = -((1-H*H)*P+x*((4*h+4*up*H-2*H.derivative()-D1+tol)*P-s))
        X = -mu*(1-H*H)*P+x*((8*h+(8*low+2*J-2*kappa)*H-D0-tol)*P+mu*s)
        least[2] = min(least[2], least_on(Y, x0, Q(1), lambda v: v*P(v)))
        least[3] = min(least[3], least_on(X, x0, Q(1), lambda v: v*P(v)))
        S = 45/P(Q(1))
        least[4] = min(least[4], D1-tol-2*(l1+tol)/c-(1+c/2)*S, D1-tol-(1+2*c)*S)
        assert c >= 2 and least[4] > d('.1')
    for margin, floor in zip(least, ['.07', '.06', '.02', '.04', '.1']):
        assert margin > d(floor)
    print('PASS hyperbolic plane up to radius 6, ten intervals, least margins',
          [round(float(v.p)/float(v.q), 4) for v in least])


def verify_two_sphere():
    """Free trace estimates for the two-sphere and the odd indices on the three-sphere."""
    d = decimal
    x = Poly([0, 1])

    def bessel(t2, order, terms=30):
        # J_0(t) or 2J_1(t)/t as a series in t^2, with an alternating remainder
        q, term, total = t2/4, Q(1), Q(0)
        for n in range(terms):
            total += term
            term *= -q/((n+1)*(n+1+order))
        return total, abs(term)

    a0, a1, b0, b1 = map(d, ['5.78318', '5.78319', '14.68197', '14.68198'])
    for t2, order, sign in [(a0, 0, 1), (a1, 0, -1), (b0, 1, 1), (b1, 1, -1)]:
        value, err = bessel(t2, order)
        assert sign*value > err
    assert d('8.89878') <= b0-a1 and b1-a0 <= d('8.8988')
    assert a1/4 < d('1.446')
    assert d('.002')/(1-d('1.446')*d('.3'))**2 < d('.007')
    assert d('.002')*7/3 < d('.007')
    y = d('.469')
    assert a1/(12+Q(1, 3)) < y
    # 1/sin^2: coefficients of r^2, r^4, r^6, successive ratios below .16
    tail = y**2/15+2*y**3/189+y**4/675/(1-d('.16')*y)
    assert tail < d('.016')
    assert y**2/15+2*2*y**3/189+3*y**4/675/(1-d('.16')*y)**2 < d('.018')
    assert y/3+y**2/45+2*y**3/945/(1-y/9) < d('.162')
    assert d('.4457') < a0/4-1 < a1/4-1 < d('.446')
    assert d('.0451') < a0**2/32-1 < a1**2/32-1 < d('.0452')
    assert Q(1, 2)-(a0/4-1)-(a0**2/32-1) < d('.0091')
    low, up = d('.445')+d('.045')*x, d('.446')+d('.054')*x
    assert up(1) == Q(1, 2) and d('.4457') > d('.445') and d('.0451') > d('.045')
    assert d('8.8988')+d('.016') < d('8.915')
    assert 2*d('.162')+4*d('.007') < d('.36') and 2*y/3 < d('.313')
    for left, right, h in [(Q(0), d('.3'), 1+d('.2')*x),
                           (d('.3'), Q(1), 1+d('.15')*x+d('.15')*x*x)]:
        H = (1-x)*h
        Y0 = divided(1-H*H)+4*h-2*H.derivative()
        if not left:
            Y = Y0+4*low*H-d('8.915')-d('.014')*H
            assert min(bernstein(Y, left, right)) > d('.013')
            assert Y(1) < 0  # negative control, not a forward barrier all the way
        else:
            Y = Y0+4*up*H-d('8.898')+d('.016')*x
            assert max(bernstein(Y, left, right)) < -d('.005')
            assert Y(0) > 0
        X = divided(H*H-1)+8*h+8*H*low-d('.36')*H-d('8.899')-d('.313')-d('.032')
        assert min(bernstein(X, left, right)) > d('.14')
        assert max(X.degree(), Y.degree()) <= 5
    # exterior
    assert d('8.89') > 5*d('1.18') and 1+y/3+tail < d('1.18')
    assert d('3.1155') < b0-2*a1
    pi0, pi1 = d('3.1415926'), d('3.1415927')
    assert (Q(2, 3)-4/pi1**2)*4/pi0**2 < d('.107') and 4/pi0**2 < d('.4054')
    assert d('2.12')**2*y < pi0**2/4 and 1+1/d('.9') < d('2.12')
    assert (d('.4054')-Q(1, 3))*y < d('.034') and d('.4054')*y < d('.191')
    assert d('.214')*y*y < d('.048')
    for b in (Q(1), d('2.12')):
        assert d('2.2155')-2/b**2-d('.048')*b*b-d('.034')-d('.291')*(b-1) > d('.13')
    assert 1+(1-y/3)/d('.9') > d('1.93') and pi1**2/4/d('1.93')**2 < d('.67')
    # Even equatorial trace on S3. Only degrees two and four need new estimates.
    assert pi0**2-4*(pi1/4)**2-6 > 0
    gap = d('10.320')-d('.79')*d('9.87')
    assert gap > d('2.5') > 2*d('.79')
    assert gap-d('1.26')*d('1.24') > 0
    print('PASS antipodal comparisons, two-sphere barriers and three-sphere trace.')


def verify_spherical_deformation():
    """S3, all indices. A matrix Bernstein test with rational coefficients."""
    d = decimal
    pi0, pi1 = d('3.1415926'), d('3.1415927')
    h = d('.79')
    assert (pi1/4)**2 < d('.618')
    assert h*pi1**2 < d('7.8') and 2/h < d('2.54')
    assert 1+16/h < d('21.26') and 1+4/h < d('6.07')
    assert pi1**2*(1+d('.618')/100) < d('10.32')
    # The leakage bound and the pointwise comparison with the coordinate map.
    assert 2*pi1+pi1/4 < d('.66')*(d('10.32')+2*(pi1/4)**2/3)
    assert 1/exp_bounds(Q(1, 2))[1] > d('.6')
    assert d('.6')*(Q(1, 2)-d('.618')/4) > d('.618')/10
    assert d('.2') > d('.66')**2/d('2.4')+d('.6')*d('.618')/25
    assert d('.70711')**2 > Q(1, 2)
    assert d('.4')*d('.70711')/(pi0/(2*d('.70711'))-1) < d('.235')
    assert pi1/10 < d('.315')

    rows = [('0', '.5', '.235', '.985 -2.191 1.089 .316', '.454 -1.722 -.549 .812'),
            ('.5', '.618', '.315', '1.012 -2.755 2.112 -.441', '.349 -2.303 .756 .360')]

    def coefficients(poly, left, right, degree):
        f = poly(Poly([left, right-left]))
        assert f.degree() <= degree
        return [sum(f[i]*comb(j, i)/comb(degree, i) for i in range(j+1))
                for j in range(degree+1)]

    x = Poly([0, 1])
    worst = Q(1)
    for low, high, cap, odd, even in rows:
        M = d(cap)
        for y in (d(low), d(high)):
            V = [Poly([1-y/3, *map(d, row.split())]) for row in (odd, even)]
            assert V[1](1) <= 0
            for tail in (None, 0, 1):
                if tail is None:
                    b, p, dp, weights = 1+x, M*x, M, V
                    pieces = [(Q(0), Q(1, 2), 14), (Q(1, 2), Q(1), 14)]
                else:
                    b, p, dp = Poly([2]), M, M*tail
                    weights = [Poly([v(1)]) for v in V]
                    pieces = [(Q(0), Q(1), 0)]
                # All matrix entries are multiplied by b^2.
                S = 1+b**2*y/3+d('.107')*y*y*b**4
                D = d('10.32')+2*y/3
                A = (D-d('21.26')*p*p)*b*b-d('7.08')*S
                fields = [A]
                for v, k in zip(weights, ('2.42', '2')):
                    B = (D-d('7.8')-d('6.07')*p*p+h*(v.derivative()-v*v))*b*b-d(k)*S
                    fields.extend([B, 2*b*b*(dp-2*p*v)])
                fields.append(2*p*(weights[0]-weights[1])*b*b)
                for piece in pieces:
                    for a, bo, co, be, ce, cross in zip(*(coefficients(f, *piece) for f in fields)):
                        assert a > 0
                        ro, re = bo-co**2/a, be-ce**2/a
                        worst = min(worst, a, ro, re, ro*re-cross**2)
    assert worst > d('.00005')
    print('PASS S3 deformation, 120 Bernstein matrices and 8 constant matrices.')


if __name__ == '__main__':
    verify()
    verify_hyperbolic()
    verify_plane()
    verify_level_table()
    verify_plane_small()
    verify_two_sphere()
    verify_spherical_deformation()
