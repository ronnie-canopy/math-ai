"""Codex. Recheck the rational arithmetic in the curved ball comparisons.

See tex/every-index.tex, tex/hemisphere-comparison.tex,
tex/sign-domains.tex and the hand proofs for H2 and H3 in notes/ashbaugh-ratios.md.
The S3 deformation uses an exterior cubic and a separate interior quintic.
The separate radial residual calculation uses up to degree 96 for the approximate solution.
Run with python-flint and assertions enabled.
"""
from math import comb, factorial

from flint import fmpq as Q
from flint import fmpq_poly as Poly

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
        B = (divided(c*W**2-2*W+2-c)+2*max(Q(0), Ca-e-1)*W
             + 8*T+8*(d('.644')+d('.082')*x)*W-Da-f)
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
             - d('10.32')+error*x)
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
            + (1+j/2-1/j)*(1-d('.30')*r*r))
    # One interior estimate from angular degree four on.
    theta = d('.73')
    assert theta*pi1**2 < d('7.21')
    assert d('2.6')*(20-6) == 2*d('.91')*20
    assert 2*(20-6) < 2*d('1.4')*20  # old inference fails
    assert theta*10 > 6   # degree three
    hh = 1+d('.21')*x**2+d('.10')*x**4+d('.05')*x**6
    diff = (1+x)*hh-d('2.6')*x
    b = d('.85')
    assert all(diff(b)+(z-b)*diff.derivative()(b) > d('.049') for z in (0, 1))
    for y in (0, d('.9')**2):
        assert d('.24')*(d('.27')-d('.455')*y)+d('.016') > (d('1.21')-d('1.82')*y)/20
    assert d('1.21') < d('1.82')*d('.9')**2
    k_edge = 2/(2+d('.91')*d('.91')**2)-theta
    assert k_edge < 0 < d('.24')*k_edge+d('.016')
    # Maximize y(.27-.73y)^j to bound h^2 kappa^j for positive kappa.

    def hk(j):
        return d('.27')**(j+1)*j**j/(d('.455')*d('.73')*(j+1)**(j+1))
    assert hk(1)/6 < d('.10')**2
    assert d('2.35')**2*hk(3)/6*Q(4, 27) < d('.016')**2
    assert (2-d('.10'))/(1-d('.10'))**2 < d('2.35')
    assert 6*d('1.24') > d('7.21')
    # x = h^2, V(h) = h P(x).
    alpha = 2+d('.91')*x
    kappa = 2-theta*alpha  # multiplied by alpha
    P = d('.54')-d('.16')*x+d('.02')*x*x
    slope = P+2*x*P.derivative()
    base = theta*alpha*(slope-x*P*P)
    a, b = d('.91')**2, d('1.3')**2
    assert min(bernstein(base-d('1.24')*kappa-d('.016')*alpha, 0, a)) > d('.086')
    assert min(bernstein(base-kappa, a, b)) > d('.110')
    assert min(bernstein(slope, 0, b)) > 0
    end = d('1.3')*P(b)
    assert 0 < end < d('.425')
    assert theta-2/(2+d('.91')*d('1.3')**2)-theta*end**2 > d('.03')
    assert theta-d('7.21')/20 > d('.369') > theta*end**2
    # The older discount .30 cannot work at the pole of the estimate.
    assert (theta-1)*pi0**2/8 < -d('.30')
    # Free trace, including the allowance for the real perturbation of F.
    alpha, M = d('2.74'), d('.315')
    assert theta*alpha > 2 and theta*6-6 > -d('2.54')
    assert (1+16/theta)*M**2 < d('2.28') and (1+4/theta)*M**2 < d('.65')
    assert 4*M**2 < d('.4') and pi1/10 < M
    assert (Q(2, 3)-4/pi1**2)*4/pi0**2 < d('.107')
    b = 1+x
    for y, a, v in [(Q(0), d('2.83'), d('.15')), (d('.618'), d('1.40'), d('.29'))]:
        P = 1+b*b*y/3+d('.107')*y*y*b**4
        D = d('10.32')+2*y/3
        A = (D-d('2.28')*x*x)*b*b-d('7.48')*P
        assert A(0) > a and A(1) > 4*a
        V = (1-x)*(1-y/3+d('1.7')*x-d('1.2')*x*x)
        assert V(1) == 0 and V.derivative()(1) < 0
        T = b*b*(D-d('7.21')-d('.65')*x*x+theta*(V.derivative()-V*V)-v)-d('2.54')*P
        assert T.degree() == 8 and min(bernstein(T, 0, 1)) > d('.037')
        assert a*v > d('.4')
    print('PASS free hemisphere, scalar cubic, small hyperbolic radii by exact arithmetic.')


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
                     + (1+z-3*z*z+z**3)*P.derivative()+4*lam*(1+z)*P)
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
    """Free trace estimates for the two-sphere."""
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
    # The same J1 bracket controls the H4 first crossing and the small ball barriers.
    assert d('14.681') < b0 and d('.8352') < b0/8-1 < b1/8-1 < d('.8353')
    assert d('.1227') < b0**2/192-1 < b1**2/192-1 < d('.1228')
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
    print('PASS antipodal comparison and two-sphere barriers.')


def verify_spherical_deformation():
    """S3, all indices. The exterior bounds are checked in verify()."""
    d = decimal
    pi1 = d('3.1415927')
    assert (pi1/4)**2 < d('.618')
    assert pi1**2*(1+d('.618')/100) < d('10.32')
    assert 2*pi1+pi1/4 < d('.66')*(d('10.32')+2*(pi1/4)**2/3)
    # Polar comparison at the centre and the edge.
    assert exp_bounds(d('.45'))[1] < d('1.57')
    assert d('.4')**2 > d('.1')
    assert d('1.57')-d('.6')*d('1.57')**2 > d('.09')
    assert 1-d('.618')/6-d('.6') > d('.29')
    assert d('.57')*d('.6') > d('.618')/6
    assert d('.2') > d('.66')**2/d('2.4')+d('.6')*d('.618')/25
    print('PASS S3 deformation, repaired polar bound and projected angle.')


def verify_four_layer():
    """H4 and H5, n > c. Common angular chord."""
    d = decimal
    eta, k = d('.63'), d('.92')
    u = Poly([0, 1])

    def p(v):
        return 1-k/(eta+k*v*v/3)

    end = Q(3, 2)
    assert d('.303') < p(end) < d('.31')
    assert d('.75')/d('20.2') > d('.192')**2
    assert 2*d('.192')-end*d('.192')**2 > d('.328')
    assert d('.06')-d('.15')**2/4 > d('.054')
    assert k/eta-d('.94') < d('.521') and d('.94')*k/(3*eta) > d('.457')
    # Maximum of v^2 u^2 (.521-.457 v^2-1.15 u^2)^2 on the positive part.
    assert d('.521')**4/(64*d('.457')*d('1.15')) < d('.047')**2
    assert p(d('.74')) < -d('.15') and p(d('.97')) < 0
    assert d('.328')*d('.74') > d('.24') and d('.328')*d('.97') > d('.318')
    for lo, hi, factor in [('-0.15', '0', '.24'), ('0', '.31', '.318')]:
        for w in (d(lo), d(hi)):
            P = d('.06')-(w+d('.15'))*u*u+d(factor)*u*(w-d('.06')+d('1.15')*u*u)
            for j in range(2):
                assert min(bernstein(P, Q(j, 2), Q(j+1, 2))) > d('.002')
    # x = v^2.  The single weight is v times a quadratic in x.
    x = u
    B = d('.53')-d('.123')*x+d('.0136')*x*x
    test = (B+2*x*B.derivative()-x*B*B+d('.94'))*(eta+k*x/3)-k
    assert min(bernstein(test, 0, end**2)) > d('.0014')
    assert p(end)-d('.06')-end**2*B(end**2)**2 > d('.009')
    assert B(0)+1-1/eta < 0  # this interior proof fails with the old theta
    print('PASS H4 and H5 higher degrees by concavity, two cubic tests and a sextic.')


def verify_four_tail():
    """Hand proof for H4 from radius five. Decimals are rational."""
    d = decimal
    pi0, pi1 = d('3.1415926'), d('3.1415927')

    def sh(t):
        low, high = exp_bounds(t)
        return (low-1/low)/2, (high-1/high)/2

    def tan(t):
        a, b, err = sine_cosine(t)
        return (a-err)/(b+err), (a+err)/(b-err)

    # Phase bounds at R=5, R=6 and infinity.
    assert 1-2/exp_bounds(Q(10))[0] > d('.9999')
    B = d('4.225')
    assert B/d('7.5') < tan(d('.516'))[0]
    assert pi1+2*B/15+d('.516') < B
    assert d('.516')*15/13 < d('.596') and d('.596')*(2*B-d('.596')) < d('4.69')
    assert (pi1/(5-Q(2, 3)))**2 < d('.53')
    assert tan(d('.53'))[1] < (pi0+d('.53'))*d('.999')/6
    assert (5*pi0**2+3*(pi0+d('.53'))**2)/8 > d('11.2237') > d('3.35')**2
    assert tan(d('.39'))[1] < d('3.74')/(6*d('1.501'))
    assert tan(d('.462'))[1] < d('3.74')/(5*d('1.501'))
    assert 5*d('.462')*d('7.09') > d('16.36')
    assert tan(Q(1, 3))[1] < pi0/(6*d('1.501')) and 4*pi0 > 12
    assert d('4.69')/25 < d('.188')
    assert 3*(d('2.6')*d('2.78')+d('.188')) < 25
    assert 3*Q(25, 13) > 3*d('.188')+d('1.3')*d('2.78')+9*2*d('.188')**2/(d('2.6')*d('2.25'))

    # Boundary strip and log-concave lower bound for the sine integral.
    assert d('.438') < 2*pi0**2/45 and d('.617') < 2*pi0**4/315
    z = d('.375')
    assert Q(1, 9) > 10*d('.617')*z**4/3
    L = z*(Q(1, 3)+d('.438')*z**2+d('.617')*z**4)
    for R, D in [(5, d('16.36')), (6, Q(12))]:
        end = sh(R-d('.65'))[0]
        assert D*end/R**3 > 5 and 5*d('.65')/3-Q(3, 2)/end > 1
        start = sh(R*Q(5, 8))[0]
        assert D*start*L/R**2-Q(3, 2)/start > 1
    assert d('16.36')*sh(Q(25, 8))[0]*L/25 > d('1.134')
    assert 1+Q(3, 2)/sh(Q(25, 8))[0] < d('1.133')
    # Using only 12 from R=5 would not prove the endpoint bound.
    assert 12*sh(Q(25, 8))[1]*L/25 < 1

    # Centre and first crossing.
    r = d('2.2')
    low, high = sh(r)
    assert high/r < 1+d('.212')*r**2
    assert Q(1, 60)+r**2/1260 > d('.01')*(1+d('.212')*r**2)
    assert d('7.34')+d('.4')*r**2+d('.01')*r**4 > d('4.693')*(1+d('.212')*r**2)
    assert Q(3, 2)/low < d('.337')
    assert r*((exp_bounds(r)[0]+1/exp_bounds(r)[1])/2+2) > d('3.24')*high
    assert 4*d('.24')*d('7.34') > d('2.65')**2
    assert Q(3, 8)+1/(4*pi1) > d('.45') and d('2.65')*d('.45') > d('.837')
    assert 2/exp_bounds(Q(5, 2))[1] > d('.164') and 10/exp_bounds(Q(5))[1] > d('.067')
    assert pi0**2/3-pi1**4/15/64 > d('3.18') and pi1**2/3 < d('3.29')
    assert pi0**2 > d('9.86') and pi1**4/3 < d('32.5')
    t = Poly([0, 1])
    z = t-Q(1, 2)
    u = 5*z
    F = 1-d('9.86')*z*z+d('32.5')*z**4
    H = 4*t*t*(1+(1-t*t)*(d('.835')+d('.122')*t*t))
    for a, b, floor in [('.25', '.44', '.003'), ('.44', '.50', '.0003'), ('.50', '.625', '.00027')]:
        I = Q(1, 4)-z+(d('3.18') if a == '.50' else d('3.29'))*z**3
        if a == '.25':
            P = (H+d('.24')*(1-t*t))*I-t*(1-t*t)*(F+d('.337'))
        else:
            J = 10*I-Q(3, 2)*(F if a == '.50' else 1)
            assert min(bernstein(J, d(a), d(b))) > d('.03')
            P = (H+(5*t-3+d('.067')*t*(1-2*u))*(1-t*t))*I
            P += t*(1-t*t)*(J*d('.164')*(1-u+u*u/2-u**3/6)-F)
        assert P.degree() <= 10 and min(bernstein(P, d(a), d(b))) > d(floor)
    print('PASS H4 from radius five, first crossing and three scalar polynomials.')


def verify_five_small():
    """H5 from zero to one. All inputs and Bernstein coefficients are exact rationals."""
    d = decimal
    x = Poly([0, 1])
    j0, j1 = d('4.4934094'), d('4.4934095')
    l0, l1 = d('5.7634591'), d('5.7634593')
    for t, order, sign in [(j0, 0, 1), (j1, 0, -1), (l0, 1, 1), (l1, 1, -1)]:
        s, c, err = sine_cosine(t)
        v = (3-t*t)*s-3*t*c if order else s-t*c
        assert sign*v > (3+t*t+3*t)*err
    assert d('20.19') < j0*j0 < j1*j1 < d('20.191')
    assert d('13.026') < l0*l0-j1*j1 < l1*l1-j0*j0 < d('13.027')
    assert j0*j0/10-1 > d('1.019') and j1*j1/10-1 < d('1.0191')
    assert j0**4/350-1 > d('.1647') and j1**4/350-1 < d('.1648')
    assert Q(5, 4)-d('1.019')-d('.1647') == d('.0663')
    assert (j0+d('3.14'))**2-j0*j0-d('.4') > 36
    for i, lo, hi, coeff, lower, upper in [
            (2, j0, j1, Q(5, 6), '.041', '.05'), (6, l0, l1, Q(7, 2), '.143', '.176')]:
        assert i*d('.055')*(Q(1, 3)+coeff/hi**2)-Q(i, 15)**2/144 > d(lower)
        assert Q(i, 15)*(Q(1, 3)+coeff/lo**2) < d(upper)
    assert Q(2, 189)-Q(1, 675) > d('.009') and Q(1, 15)-Q(2, 189) > d('.055')
    assert Q(1, 3)-Q(1, 15)+d('.009') > d('.275')
    assert (exp_bounds(Q(1))[1]-1/exp_bounds(Q(1))[1])**2/4 < 1+Q(1, 3)+d('.048')
    assert d('.92')*d('9.027')/3 < d('2.769')
    assert d('20.19')*3/20-4 > -1
    # A, exterior at both endpoints, then the two hypotheses for the angular chord.
    y = x
    a = d('20.191')-d('.55')*y
    B = 1+y/3+d('.048')*y*y
    k0 = d('.92')
    A = d('4.51')+d('1.2')*y
    c = A*d('.63')
    xi = (5+3*y)/4
    for P in [(d('13.026')-Q(29, 20)*y)*(1+y/3)-4-2*A,
              k0*A**2+2-(k0*A-3)**2/4-(a+xi**2-d('1.6'))*B,
              k0*A*(A+2)-(a+(xi+d('.8'))**2+d('.8'))*B,
              d('1.15')*c*(c+3)+2-a*B, c*(c+3)-4*(1+y*B)]:
        assert min(bernstein(P, 0, 1)) > d('.005')
    # Endpoint polynomials for the Riccati square in degree one.
    for y, coeffs in [(0, ['2.888', '1.059', '-.700', '.977']),
                      (1, ['3.276', '-.418', '3.877', '-4.227', '2.426'])]:
        M = Poly(list(map(d, coeffs)))
        T = 7*M+2*x*M.derivative()-x*M*M-d('20.191')-d('1.45')*y
        T += (d('4.14')+d('1.1')*y)*d('.4')*(1+x)*x*(1-x*y/3)
        assert M(1) < 3+Q(5+3*y, 4)
        for j in range(2):
            assert min(bernstein(T, Q(j, 2), Q(j+1, 2))) > d('.011')
    # Exact coefficient conversion in y followed by x.  The degree in y is at
    # most eight by inspection (c upper bound times the squared barrier).

    def convert_y(fn):
        weights = []
        for j in range(9):
            L = Poly([1])
            for i in range(9):
                if i != j:
                    L = L*(x-i)/(j-i)
            weights.append(bernstein(L, 0, 1))
        data = [fn(Q(j)) for j in range(9)]
        return [[sum(weights[j][k]*data[j][i] for j in range(9)) for k in range(9)]
                for i in (0, 1)]

    for right in (False, True):
        def polynomials(y):
            z = x*y
            h = (d('.992')+d('.206')*x+(d('.299')-d('.027')*y*y)*x*x
                 if right else 1+d('.26')*x+d('.075')*x*x)
            H = (1-x)*h
            g = 1-H if right else divided(1-H)
            scale = x if right else Poly([1])
            e = d('1.019')+d('.1647')*x
            D = d('13.027')+d('.136')*y*y
            S = Q(1, 3)-z/15+d('.009')*z*z
            c = d('.315')*((D-4*y/3)*(1+y/3+d('.048')*y*y)-4)
            B = 8*h+(8*e+2*y*(Q(1, 3)-z/45))*H
            X = g*(4-2*H)+scale*(B-D+(d('.266')-d('.043')*z)*x*y*y)
            X -= c*(g*(1+H)-scale*y*S)
            if right:
                U = d('1.0191')+d('.1648')*x+d('.0663')*x*x
                Y = -g*(4+H)-x*(4*h+(4*U+d('.02')*y*y)*H-2*H.derivative()
                                   - d('13.026')+(d('.267')*x-d('.036')*x*x*y-d('.092'))*y*y)
            else:
                Y = g*(4+H)+4*h+4*e*H-2*H.derivative()-D+d('.22')*x*y*y
            k = d('.4')*(1+x)
            rho = 1+k*x
            gain = (3*g*(1-H)+scale*(-k+8*h+8*e*H-d('13.027')))*rho
            gain -= scale*(4*k*H**2+2*(k+d('.4')*x)*H)
            slope = h(x*x)*(1+x)-d('2.769')*x
            return Y, X, gain, slope

        Y, X = convert_y(polynomials)
        _, _, G, S = polynomials(Q(1))
        l, r = (Q(3, 8), Q(1)) if right else (Q(0), Q(3, 8))
        assert min(min(bernstein(p, l, r)) for p in X) > d('.004')
        assert min(bernstein(G, l, r)) > d('.15')
        a, b = (d('.61'), Q(1)) if right else (Q(0), d('.62'))
        n = 2 if right else 1
        for j in range(n):
            aa, bb = l+(r-l)*j/n, l+(r-l)*(j+1)/n
            assert min(min(bernstein(p, aa, bb)) for p in Y) > d('.0002')
            assert min(bernstein(S, a+(b-a)*j/n, a+(b-a)*(j+1)/n)) > d('.004')
    print('PASS H5 through radius one, exact levels, exterior, degree one and both radial barriers.')


def verify_five_tail():
    """The H5 phase, improved central subsolution and two integrated estimates."""
    d = decimal
    pi0, pi1 = d('3.1415926'), d('3.1415927')

    def sh(x):
        lo = exp_bounds(x)[0]
        return (lo-1/lo)/2

    # arctan(b/(2 coth R)), adjacent phase gap, exterior and final strip
    s, c, err = sine_cosine(d('.155'))
    assert 1+1/sh(Q(10))**2 < d('1.001')**2
    assert (s+err)/(c-err) < pi0/(20*d('1.001')) and 2*pi0*d('1.55') > d('9.7')
    assert d('2.7')*(4+(pi1/9)**2)/d('9.7') < d('1.16')
    assert Q(7, 27)*d('9.7')*(sh(d('9.85'))/1000)**2 > 4*d('1.16')+Q(40, 1000)
    assert 2*100/sh(d('9.85'))**2 < pi0**2 and (pi1/9)**2*d('.15') < Q(1, 2)
    # T >= beta*tau + .04*tau^3
    assert d('1.6')**2-d('1.5')*d('1.6')-d('3.5')*d('.04') > 0
    assert d('.8')*pi0**2 > d('7.89')
    lo, hi = exp_bounds(d('3.5'))
    assert pi1**2*(1+(hi+1/lo)/2)/(9*d('8.5')**2) < d('.2789')
    assert (lo-1)/(lo+1) > d('.94') and d('.08')*d('.94')**2 > d('.07')
    # f^2(.421) and I(.421) using sin(pi*(1-2t)).
    t = d('.421')
    s, c, err = sine_cosine(t*pi1)
    assert (s+err)**2 < d('.94')
    s, c, err = sine_cosine((1-2*t)*pi0)
    assert (1-t)/2+(s-err)/(4*pi1) > d('.327')
    assert d('.94')*d('3.489')*d('.327') > d('.94')+2/sh(d('3.5'))
    for x, I in [(d('4.21'), d('.327')), (Q(5), Q(1, 4))]:
        assert d('9.7')*sh(x)*I/100 > 1+2/sh(x)
    for x, h in [(Q(5), Q(5)), (d('9.85'), d('.15'))]:
        assert (d('.0097')*sh(x)-4/sh(x))*h/3 > 1
    print('PASS H5 from radius ten, cubic subsolution and two integrated estimates.')


def verify_transverse_obstruction(al, ah, bl, bh):
    """Proposition 6.6 of tex/every-index.tex. Degrees one and thirty in dimension seventeen."""
    d = decimal
    x = Poly([0, 1])
    eps = Q(1, 10**6)

    def barrier(R, S, a, b, sign, step, count, degree, force):
        # Target f''+(S/R)f = sign*force. Only the residual signs matter.
        for j in range(count):
            t = x+j*step
            r, s = R(t), S(t)
            assert r[0] > 0
            f = Poly([a, b])
            for i in range(degree-1):
                z = (sign*force*r-s*f-r*f.derivative().derivative())[i]
                z /= r[0]*(i+1)*(i+2)
                f += x**(i+2)*Q(round(z*10**18), 10**18)
            residual = sign*(r*f.derivative().derivative()+s*f)
            assert min(bernstein(residual, 0, step)) >= 0
            if sign < 0:  # lower interior solution or exterior square
                assert min(bernstein(f, 0, step)) >= 0
            a, b = f(step), f.derivative()(step)
            yield a

    # On t<=1.4, R^4 |1-t^2|/10 < eps. On the chord interval w is concave.
    assert Q(1, 20)**4/10 < eps and d('1.4')**2 < 2
    assert bl-90/d('.775')**2-90*eps > 0
    assert 30*(30+15)-16 == 1334 and 1334+2*29 == 1392
    L, G = x**5+d('.215')**5, 2*x**5
    U = L**2+G**2
    V = (L*G.derivative()-G*L.derivative())**2
    T = (1+x)**2
    sigma = bh-al-16+56*eps
    assert 0 < bl-ah-16-72*eps < sigma < 24*(1-Q(1, 1200))
    for i in range(8):
        lo, hi = Q(i, 9600), Q(i+1, 9600)
        p = d('1.09850')+d('4.12')*lo
        q = d('2.46378')+d('5.27')*hi

        # Q1 lower and Q2 upper. The shifts include the error in U_R.
        for sign, a, m, l, k, b, h in [(1, al-112*eps, 72, 16, 1334, p, lo-eps),
                                 (-1, bh+72*eps, 90, 18, 1392, q, hi+eps)]:
            R = T*U**2
            S = (a*T-m)*U**2+((l*U+k*G**2)*h*T-k*G**2)*U-T*V
            f = list(barrier(R, S, 1, b, sign, Q(1, 50), 20, 14, d('.00005')))
            if sign == 1:
                assert f[-1] < 0
            else:
                assert min(f) > 0

        # Interior, in x=1-t. Higher frequency and smaller initial slope
        # give the lower solution. The ground modes start at zero.
        lmin, lmax = 1+lo-eps, 1/(1-hi)
        assert lmin*(1-lo) <= 1-eps and lmin > 0

        def pair(m, l, a, b):
            R = (1-x)**2

            def side(sign):
                h = hi if sign == 1 else lo
                c = lmin if sign == 1 else lmax
                S = ((b if sign == 1 else a)+l*h+sign*m*eps)*R-m
                z = list(barrier(R, S, int(l > 0), c*Q(l, 2) if l else 1,
                                 -sign, Q(1, 40), 9, 10, d('.00001')))
                assert min(z) > 0
                return z
            return side(1), side(-1)

        a, A = pair(56, 0, al, ah)
        b, B = pair(72, 0, bl, bh)
        v, V0 = pair(72, 16, al, ah)
        w, W = pair(90, 18, bl, bh)
        loss = Q(0)
        prev = last = Q(1)
        for u in range(9):
            low = b[u]*v[u]/(A[u]*W[u])
            high = B[u]*V0[u]/(a[u]*w[u])
            assert low <= high
            loss += 40*last*w[u]*max(0, prev-high)**2
            last, prev = w[u], low
        assert loss > d('.038')
        gap = lmin-d('.038')+q-p-3*(1-hi)*(8*lmin+p)/sigma
        assert gap < -d('.0003')
        assert gap+d('.038') > 0  # dropping the interior loss would fail
    print('PASS rank-three obstruction at d=17, degrees 1 and 30, eight curvature cells.')


def verify_flat_obstruction():
    """Corollary on small balls. The independent flat inequalities are rational."""
    d = decimal
    pi_upper = Q(22, 7)

    # Scale the radius to one and subtract the boundary value.
    R = Q(1, 20)
    eps = Q(1, 10**6)
    gamma, j, l = 1-eps, d('.999'), d('1.001')
    low, high = exp_bounds(R)
    sh_upper = (high-1/high)/2
    sh_lower = (low-1/low)/2
    assert (R/sh_upper)**2 > j and R*(high+1/low)/(2*sh_lower) < l
    # In (sinh u/u)^3 - cosh u the fourth coefficient is 1/15.
    # Majorize the sixth and later terms by twice the initial one at u=.1.
    assert (3**7-3)*Q(1, 4*factorial(7))-Q(1, 24) == Q(1, 15)
    assert Q(1, 15)+2*Q(3**9, 4*factorial(9)*100) < Q(1, 10)
    assert R**4/10 < eps and R*d('1.232') < d('.1') and d('1.232')**2-1 < 1

    def partial(order, u, degree):
        term = total = Q(1)
        for i in range(1, degree+1):
            term *= -u/(4*i*(order+i))
            total += term
        assert u < 4*(degree+1)*(order+degree+1)
        return total

    # j*l equals the derivative ratio at t=1, hence j*l >= gamma.
    def cosine_test(rho, gap, freq):
        L = (2*rho+2)*(pi_upper**2-4)/8
        H = (gap-2*j)+(2*rho+2)*pi_upper/freq
        discount = 1-H/(3*freq**2)
        assert discount > 0
        return gap*(l+(L/freq**2+pi_upper*(gap-2*j)/(4*freq))/discount) < 3*gamma*rho

    rows = [(17, '135.884', '163.61', '11.727', None),
            (18, '149.45', '178.34', '11.891', None),
            (19, '163.60', '193.70', '12.101', '8.57'),
            (20, '178.33', '209.55', '12.221', '8.86'),
            (21, '193.65', '226.01', '12.361', '9.14'),
            (22, '209.54', '243.05', '12.511', '9.42')]
    for dim, lo, hi, cap, freq in rows:
        rho, nu = Q(dim-1, 2), Q(dim-2, 2)
        # The second zero exceeds the square root of the Barta bound plus pi.
        for n, u in [(dim, d(lo)), (dim+2, d(hi))]:
            m = Q(n+3, 2)
            assert m*m < 2*n+Q(n*n, 4) and (m+3)**2 > u
        assert partial(nu, d(lo), 21) > Q(1, 10**10)
        assert partial(nu+1, d(hi), 22) < -Q(1, 10**10)
        loss = eps*rho*(rho-1)
        assert d(hi)-d(lo)-2*rho+loss < d(cap)
        if freq:
            assert d(lo)-rho*(rho+1)-loss >= d(freq)**2
            assert cosine_test(rho, d(cap), d(freq))
    assert partial(Q(15, 2), Q(136), 16) < -Q(2, 10**7)
    # c < 4/3 follows already at m=56.
    c = Q(4, 3)
    assert d('3.82')**3 < 56 and (d('3.82')+c)**3 > 136
    c = d('1.33334')
    assert c**3*gamma > Q(4, 3)**3
    assert gamma-Q(1, 2)*eps > d('.999')**2
    assert d('4.32') > 3*c
    # At rho = 11 the upper model has k > 9.8 and M < 13.5.
    rho, X, Y = Q(11), d('4.7914'), d('5.0917')
    assert X**3 < rho*(rho-1) and Y**3 > rho*(rho+1)
    assert 3*c*(Y-X)*(Y+X+c) < d('13.5')
    assert (X+c)**3-rho*(rho+1) > d('9.8')**2
    assert 3*4**2 > 3*c*4+3*c*c
    assert Q(2, 3)*(1+Q(3, 4)+Q(9, 16))/3 > Q(1, 2)
    assert gamma*rho*(rho-1) > 56
    assert (2+2/rho)*(pi_upper**2-4)/8 < 2
    f0 = d('.999')*d('9.8')
    assert (d('.999')*2)**2*rho > d('6.62')**2
    assert (d('13.5')-2*j+24*pi_upper/d('6.62')) < 3*d('.18')*d('6.62')**2
    L = 24*(pi_upper**2-4)/8
    assert d('13.5')*(l+(L/f0**2+pi_upper*(d('13.5')-2*j)/(4*f0))/d('.82')) < 3*gamma*rho
    # Dimension eighteen. Separated zeros of two auxiliary equations.
    x, end = Poly([0, 1]), d('.192')
    S = (1+x)**2
    assert d('149.45')-64*eps > d('149.44')
    assert d('178.34')+19*(1-j)+d('99.75')*eps < d('178.37')
    assert 3*j*d('9.5')/d('11.891') > l+d('1.39')

    def residual(f, b, m):
        return S*f.derivative().derivative()+(b*S-m)*f
    for k, b, m, p0 in [(10, d('149.44'), d('80.75'), Q(1)),
                     (8, d('178.37'), d('99.75'), d('2.39'))]:
        f = Poly([1, p0])
        for a in range(k-1):
            f -= x**(a+2)*residual(f, b, m)[a]/((a+1)*(a+2))
        T = residual(f, b, m)
        if k == 10:
            assert f(end) < -d('.002') and min(bernstein(T, 0, end)) >= 0
        else:
            assert min(bernstein(f, 0, end)) > d('.0006') and max(bernstein(T, 0, end)) <= 0
    # Bessel brackets used by the transverse test in Proposition 6.6 of every-index.tex.
    al, ah = d('135.8863995'), d('135.8863996')
    bl, bh = d('163.6040968'), d('163.6040969')
    for order, lo, hi in [(Q(15, 2), al, ah), (Q(17, 2), bl, bh)]:
        assert partial(order, lo, 31) > 0 and partial(order, hi, 32) < 0
        assert (order+Q(5, 2)+3)**2 > hi
    verify_transverse_obstruction(al, ah, bl, bh)
    # Dimension seventeen. The comparison holds up to the first zero only.
    x, end = Poly([0, 1]), d('.23')
    U = Poly([1, 2, -d('31.94'), -d('45.29'), d('164.1'), 397])
    assert d('135.884')-72-(56+72)*eps > d('63.88')
    assert d('11.727')-2*j < d('9.73')
    V = d('63.88')+144*x-216*x**2
    residual = U.derivative().derivative()+V*U
    assert residual.degree() == 7 and min(residual.coeffs()[:7]) >= 0
    assert residual[6] == d('21722.4') and residual[7] == -85752
    assert residual[6]+end*residual[7] > 0 and U(end) < 0
    # The lower and upper polynomial bounds on 1-(1+x)^(-2).
    low = 2*x-3*x*x
    high = low+4*x**3
    assert ((1+x)**2*(1-low)-1) == 4*x**3+3*x**4
    assert (1-(1+x)**2*(1-high)) == 5*x**4+4*x**5
    integrand = (d('9.73')+18*high)*U**2
    upper = sum(a*end**(i+1)/(i+1) for i, a in enumerate(integrand.coeffs()))
    assert upper < d('1.55') < 30*j/d('11.727')-l
    # Negative control. The same cosine estimate fails at d=17.
    assert not cosine_test(Q(8), d('11.727'), Q(8))
    print('PASS flat and hyperbolic obstruction up to R=1/20, quintic at 17, free exterior from 18, moment bound from 23.')


def verify_explicit_range():
    """Theorem 4.2 of tex/every-index.tex. Scalar checks after phase and Riccati comparison."""
    d = decimal
    pi0, pi1 = d('3.14159'), d('3.14160')

    def sh(x):
        return sum(x**j/factorial(j) for j in range(1, 26, 2))

    # The derivative comparison in the all-radius arctangent bound (9.5).
    x = Poly([0, 1])
    assert (1+3*x)**2*(1+9*x**2)**2-(1+2*x+3*x**2)**3 == Poly(
        [0, 0, 6, 64, 180, 432, 702])
    # Last order in each chain, finite shifts, table of lower bounds.

    def ell(v):
        return (Q(0) if v == 1 else Q(2, 3) if v == Q(3, 2)
                else ell(v-1)+1/(v-1))

    def delay(v):
        j = int(v)

        def step(i):
            return tanh_min*(Q(1, i)-u/(3*i**3))
        return sum((step(i) for i in range(1, j)), Q(0)) + (
            0 if v == j else (Q(1, 2)-Q(1, 8*j))*step(j))

    radii = '5 6.5 6.4 6.6 6.6 6.9 7.1 7.5 7.7 8.1'.split()
    floors = '4.9 6 5 4.1 3.7 3.29 3.30 3.21 3.31 3.35'.split()
    p = Q(9, 2)
    assert pi1/p < d('.7')
    assert 1-1/(2*sh(p)**2) > d('.999')
    for n, (radius, floor) in enumerate(zip(radii, floors), 5):
        p, u, tanh_min = ((d('3.5'), d('.81'), d('.998')) if n == 5 else
                          (d('4.5'), d('.49'), d('.999')))
        assert (pi1/p)**2 < u and 1-1/(2*sh(p)**2) > tanh_min
        rho, R = Q(n-1, 2), d(radius)
        assert R-ell(rho+1) >= p
        assert R-ell(Q((n+2)//2)) >= p
        assert rho*ell(rho)/sh(p)**2 < d('.01')
        G, v = Q(0), rho-1
        while v >= 1:
            G += v/(v*v+u)
            v -= 1
        assert max(G, delay(rho), delay(rho+1)) <= R-p
        A, B = pi0/(R-delay(rho)), pi0/(R-delay(rho+1))
        gain = d('.92') if n == 5 else d('.96')
        assert tanh_min-u/(3*rho**2)-d('.005') > gain
        assert gain*(A+B)*B*sh(R)/(rho**2*(R-G)) > d(floor)
        assert d(floor) >= (d('4.9') if n == 5 else d('3.65') if n < 8 else d('3.2'))

    # Large dimensions. Enclose exponentials with exp_bounds, including
    # comparisons with logarithms at the two base orders.
    six, rho0, u = Q(6), Q(7), d('.4')
    coeff, shift = d('.29'), d('.13')
    assert exp_bounds(six)[1] < coeff*rho0*(six-shift)**3
    assert exp_bounds(Q(2))[0] > rho0  # 8 - log(7) > 6
    assert exp_bounds((six+shift+8)/2)[0]**2 > rho0**3*(coeff*six**3)**2
    P = six-d('.71')
    assert (pi1/P)**2 < u
    for rho in [rho0, d('7.5')]:
        M = max(ell(rho+1), ell(Q(8 if rho == rho0 else 9)))
        assert exp_bounds(M-d('.71'))[1] < rho
        G, v = Q(0), rho-1
        while v >= 1:
            G += v/(v*v+u)
            v -= 1
        assert exp_bounds(G+d('.25'))[0] > rho
    # Each increment is at least 1/j - .4/j^3, above the cubic
    # upper bound for log(1+1/j) when j >= 7.
    assert u+Q(1, 3) < rho0/2
    H = sum(Q(1, i)-u/(3*i**3) for i in range(1, 7))
    assert exp_bounds(H-d('.345'))[0] > rho0
    assert d('.345')-1/(4*rho0**2)-d('.001') > d('.33')
    inv = 1/exp_bounds(P)[0]**2
    assert 2*(six+1)*inv < d('.001') and 4/(1-inv)**2 < d('4.01')
    err = d('4.01')*(six+1)/exp_bounds(six-d('1.42'))[0]/(coeff*(six-shift)**3)
    assert err < d('.005')
    assert d('.999')-u/(3*rho0**2)-err/2 > d('.99')
    assert (2*d('.33')-d('.25'))/3 > shift
    assert d('.99')*d('.999')*pi0**2*coeff > d('2.8')
    assert 2*pi1**2/p**3 < d('.22') and (2+1/(2*p))/p < d('.47')
    assert d('.999')-d('.49')/(3*d('2.5')**2)-d('.005') > d('.96')

    # Exterior, forcing polynomial and chord endpoints.
    u = d('2.7')
    assert (pi1/4)**2 < d('.618')
    assert pi1**2*(Q(1, 4)+Q(2, 7))/14 < d('.38')
    assert (2+Q(1, 7))*Q(2, 7) < d('.62')
    assert 1+4*d('.618')-4*u+u**2 < 0 and 5*d('.62') < 4
    assert (1-1/exp_bounds(d('8.4'))[0]) > d('.999')
    for rho, K, ratio, factor in [(Q(2), d('4.9'), d('.448'), Q(2)),
                                  (d('2.5'), d('3.65'), d('.448'), d('1.6')),
                                  (d('3.5'), d('3.2'), d('.56'), d('1.2')),
                                  (Q(7), d('2.8'), d('.56'), d('1.03'))]:
        a2, gap, xmin = ((d('.618'), d('.38'), d('1.28')) if rho == 2 else
                       (d('.49'), d('.22'), d('1.21')))
        mass, target = ((d('1.155'), d('8.86')) if rho == 2 else
                        (d('1.01'), d('7.59')) if rho >= 7 else (d('1.08'), d('8.18')))
        h = min(d('.8'), 2/rho)
        assert K**2 > 5*mass+2*gap/rho**2
        assert K**2/5 > d('1.25')*mass+(2*gap+d('3.2')*(gap/rho)**2)/rho**2
        assert u*rho/gap > 14 and K*rho/u > exp_bounds(xmin+d('.002'))[1]
        assert (u-2*gap/u)*xmin > 3
        assert d('.999') > ratio*exp_bounds(h)[1]
        assert 2*gap < d('.04')*(ratio*K*rho)**2
        assert h*rho*ratio*K*d('.96') > 3
        # Last strip and quadratic discriminant.
        assert a2*h < Q(1, 2) and d('2.5')*d('.96')**2/3 > d('.76')
        assert 1+a2/rho**2 <= mass
        assert d('7.5')*mass+2*gap/rho**2 < target
        assert (factor-1)*(factor*d('.76')*rho**2-d('3.7')) > 1
        assert d('.998')*K**2 > factor*target
    assert exp_bounds(d('1.6'))[1] < 1+d('1.6')+d('3.7')*d('.8')**2
    print('PASS arctangent polynomial and logarithmic comparison range, all d >= 5 and ten table rows.')


def verify_gap_moments():
    """Section 12 of tex/sign-domains.tex. Calibrate the eight radial multipliers in the ball only."""
    from flint import arb, ctx

    def bracket(dim, digits):
        nu = Q(dim-2, 2)
        a = decimal(digits)
        b = a+Q(1, 10**30)
        assert len(digits.split('.')[1]) == 30
        # Independent special-function check of both endpoints.
        with ctx.workprec(220):
            assert arb(a).sqrt().bessel_j(arb(nu)) > 0
            assert arb(b).sqrt().bessel_j(arb(nu)) < 0
        # Second zero is more than pi above the first. Use the Barta
        # lower bound from Corollary 6.3 of every-index.tex and pi>3.
        r = Q(dim+3, 2)
        assert r*r < 2*dim+Q(dim*dim, 4) and b < (r+3)**2
        for x, degree in [(a, 51), (b, 52)]:
            term = total = Q(1)
            for i in range(1, degree+1):
                term *= -x/(4*i*(nu+i))
                total += term
            assert x < 4*(degree+1)*(nu+degree+1)
            assert total > 0 if x == a else total < 0
        return a, b

    def positive(matrix):
        # Symmetric elimination with exact rational pivots.
        for k in range(8):
            pivot = matrix[k][k]
            if pivot <= 0:
                return False
            for i in range(k+1, 8):
                for j in range(k+1, 8):
                    matrix[i][j] -= matrix[i][k]*matrix[k][j]/pivot
        return True

    for dim, sa, sb, left, right in [
        (16, '122.907600203616240760671129749561', '149.452880863426465598743343754974', 16, 18),
        (17, '135.886399537363045535459014057848', '163.604096803320429508482830415545', 20, 22)]:
        a, A = bracket(dim, sa)
        b, B = bracket(dim+2, sb)
        nu = Q(dim-2, 2)
        moments = [(Q(1), Q(1))]
        for i in range(1, 15):
            z = 2*i*(nu**2-i**2)
            vals = [(1+z*m/k)/(2*i+1) for m in moments[-1] for k in (a, A)]
            moments.append((min(vals), max(vals)))

        def entry(i, j, error):
            p = i+j
            u, v = 2*i+1, 2*j+1
            g, h = 2*i*(2*i+dim), 2*j*(2*j+dim)
            t = g*h+(4*p*u*v-u*h-v*g)*(2*p+dim-2)
            vals = [((4*u*v*x-(y-x+error*x)*(u*v+dim-1))*m+t*l)/x
                    for x in (a, A) for y in (b, B) for m in moments[p]
                    for l in (moments[p-1] if p else [0])]
            return min(vals), max(vals)
        for n, sign in [(left, -1), (right, 1)]:
            # Enclose in quadratic form order by adding/subtracting
            # the diagonal of absolute row sums of the entry radii.
            mat = []
            for i in range(8):
                row = [entry(i, j, Q(n, 10**13)) for j in range(8)]
                mid = [(l+h)/2 for l, h in row]
                mid[i] += sign*sum((h-l)/2 for l, h in row)
                mat.append(mid)
            assert positive(mat) == (sign < 0)
        print('PASS ball d=%d, eight radial tests, excess in [%d,%d] x 10^-13.' % (dim, left, right))


def verify_angular_tent():
    """Cross-check the hand estimates for the explicit multiplier in Section 12 of tex/sign-domains.tex."""
    a = decimal('.215')**5
    h = decimal('.05')**5/a
    assert h < decimal('.0007')
    assert 40/(1+2*h+5*h*h)-50*h*(2+10*h) > 39
    assert 39-2*Q(330, 83)*10/20-Q(2668, 400) > 27
    assert 27*decimal('.035')**3/a > Q(5, 2)
    moment = [Q(1)]
    for i in range(1, 60):
        moment.append(moment[-1]*Q(2*i, 2*i+15))
    assert 4*decimal('.00030')**2 < moment[30]/moment[1] < Q(4, 10**7)
    assert moment[59]/moment[30] < Q(1, 50)
    angular = (moment[30]/moment[1]+decimal('.0014')**2*moment[59]/moment[30])/2
    assert angular < Q(22, 10**8)
    gain = Q(83, 100)**2*Q(99, 100)*Q(5, 2)*Q(3, 10000)*Q(75, 10000)
    cost = Q(137, 4)*Q(106, 100)**2*(Q(2, 3*10**7)+Q(22, 200*10**8))
    assert gain-cost > Q(1, 10**6)
    print('PASS d=17 angular tent. Scaled margin exceeds 10^-6.')


def verify_cubic_pencils():
    """Theorem 2.1 of tex/hemisphere-comparison.tex. Recover the restrictions on H directly from symmetry."""
    from itertools import combinations_with_replacement, product

    from flint import fmpz_mat

    axes = range(3)
    triples = list(combinations_with_replacement(axes, 3))
    # Pack symmetric matrices by 11,12,13,22,23,33.
    cases = [((1, 0, 0, 1, 0, 1), (0, 0, 0, 1, 0, 2)),
             ((1, 0, 0, 1, 0, 1), (0, 0, 0, 0, 0, 1)),
             ((0, 1, 0, 0, 0, 1), (0, 0, 0, 1, 0, 1)),
             ((0, 1, 0, 0, 0, 1), (0, 0, 0, 1, 0, 0)),
             ((0, 0, 1, 1, 0, 0), (0, 0, 0, 0, 1, 0)),
             ((0, 1, 0, 0, 0, 0), (0, 0, 1, 0, 0, 0))]
    pairs = list(combinations_with_replacement(axes, 2))
    for case, pencil in enumerate(cases, 1):
        def component(i, s, j, k):
            row = [0]*20
            for offset, matrix in enumerate(pencil):
                for sign in (-1, 1):
                    a, b = (i+sign) % 3, (i-sign) % 3
                    col = 10*offset+triples.index(tuple(sorted((b, j, k))))
                    row[col] += sign*matrix[pairs.index(tuple(sorted((a, s))))]
            return row

        equations = []
        for i, s, j, k in product(axes, repeat=4):
            if s < j:
                equations.append([x-y for x, y in zip(component(i, s, j, k), component(i, j, s, k))])
        matrix = fmpz_mat(equations)
        assert matrix.rank() == (12 if case == 6 else 14)
        basis, dim = matrix.nullspace()
        assert dim == 20-matrix.rank()
        values = fmpz_mat([component(i, *t) for i in axes for t in triples])*basis
        for col in range(dim):
            x, y, z = [[values[10*i+j, col] for j in range(10)] for i in axes]
            if case == 1:
                assert x == [0]*6+[x[6], x[7], -2*x[6], -2*x[7]]
                assert y == [y[0], 0, y[2], 0, 0, y[0], 0, 0, 0, y[2]]
                assert z == [-2*z[3], -2*z[6], 0, z[3], 0, 0, z[6], 0, 0, 0]
            elif case == 2:
                assert x[:8] == [0]*8
                assert y == [0]*5+[-x[8], 0, 0, 0, y[9]]
            elif case == 3:
                a, b, c = y[6], y[9], z[3]
                assert x[:6] == [0, 0, 0, -a, b, a]
                assert y == [0]*6+[a, -b, -a, b]
                assert z == [4*c, -2*c, 0, c, 0, 0, z[6], 0, 0, 0]
            elif case == 4:
                assert y == [0]*6+[y[6], -z[3], 0, 0]
                assert z == [0, 0, 0, z[3], 0, 0, z[6], 0, 0, 0]
            elif case == 5:
                a, b, c, d = y[3], y[6], x[7], y[9]
                assert x == [0, -a, 0, -b, 0, -2*c, x[6], c, x[8], x[9]] and 2*x[8] == -d
                assert y == [0, 0, 0, a, 0, 0, b, 0, -2*c, d]
                assert z == [0]*6+[-a, 0, 0, 4*c]
            else:
                assert x[1:] == [0]*9
                assert y[2:6] == [0]*4 and z[3:6] == [0]*3
                assert z[1] == 0 and 2*y[1] == 2*z[2] == -x[0]
    print('PASS all six cubic pencils by exact nullspace calculation.')


def verify_normal_data():
    """Theorem 2.1 of tex/hemisphere-comparison.tex. Angular gaps, change of normal and the binary cubic."""
    from flint import fmpq_mpoly_ctx

    # At a zero of order index a normalize b_(a+1) to one.
    c, s, r1, r2 = fmpq_mpoly_ctx.get(('c', 's', 'r1', 'r2')).gens()
    den = 1-c*c
    b2 = s*c                       # den times b_(a+2)
    b3 = (s+2)*c*b2-r1*den         # den^2 times b_(a+3)
    b4 = (s+4)*c*b3-r2*den*b2
    assert b3 == s*(s+2)*c*c-r1*den
    assert b4 == c*(s*(s+2)*(s+4)*c*c-((s+4)*r1+s*r2)*den)

    # b is the second normal derivative of G, A is the squared normal length.
    A, p, b, U, J, lap = fmpq_mpoly_ctx.get(('A', 'p', 'b', 'U', 'J', 'lap')).gens()
    # Clear A^2 in K, using partial_v H = 2U.
    dh = A*A*J-2*A*p*U-2*p*(A*U-p*b)
    K = 4*p*p*(A*lap+b/2)+4*p*(A*U-p*b)+dh
    assert K == A*A*J+4*A*p*p*lap
    assert K+8*p*(A*U-p*b) == A*(A*J+8*p*U)+p*p*(4*A*lap-8*b)

    y, a, b, c, d = fmpq_mpoly_ctx.get(('y', 'a', 'b', 'c', 'd')).gens()
    R = a+b*y+c*y**2+d*y**3
    Rp = R.derivative(0)
    S = R-1-y*y
    H = (2*R-y*Rp)**2+Rp**2-4*R
    assert H == (2*S-y*S.derivative(0))**2+S.derivative(0)**2+4*S
    diff = H-S**2

    def coeff(i):
        return sum(v*a**j*b**k*c**l*d**m for (n, j, k, l, m), v in diff.to_dict().items() if n == i)

    assert coeff(5) == 2*d*(1-c)
    assert coeff(4) == 9*d*d-4*b*d-(c-1)**2
    assert coeff(2) == 6*b*d+(c-1)*(4*c+2-2*a)
    print('PASS angular gaps, unnormalized normal identity and binary cubic coefficients.')


def verify_null_hyperplanes():
    """Regression for ae71773d8f0e5e45 and the current higher-dimensional pole lists."""
    from math import prod

    from flint import fmpq_mpoly_ctx

    # Chain rule on the transverse plane. Multiplying the displacement by p
    # removes the denominator in the integrated fourth-order correction.
    dx, dy, fx, fy, p, g = fmpq_mpoly_ctx.get(('dx', 'dy', 'fx', 'fy', 'p', 'g')).gens()
    linear = dx*fx+dy*fy
    displacement = -linear
    correction = sum(Q(comb(3, j), j+1)*linear**(3-j)*displacement**(j+1)
                     for j in range(4))

    def lap(F):
        return sum(F.derivative(i).derivative(i) for i in range(2))

    M = fx**2+fy**2
    assert lap(lap(correction))-24*p*g*(M+p*g) == -6*(M+2*p*g)**2

    expected = ((1, 3, 5, 7, 9, 11, 13, 14), (1, 3, 6, 8, 10, 11, 13, 14))
    for e, bound in enumerate((18, 22, 27, 33, 40, 48, 57, 68), 1):
        for case, simple in enumerate((True, False)):
            orders = set()
            for i, j in pole_pairs(e, case)+([(2, 5)] if case and e >= 7 else []):
                integral = sum(Q((-1)**(3-l)*comb(3, l),
                                 i+1+(3+l if simple else 2*l)) for l in range(4))
                u = Q(i+4) if simple else Q(i+1, 2)
                scale = 6 if simple else 3
                assert integral*prod(u+t for t in range(4)) == -scale
                assert integral*prod(u-j+t for t in range(4))+scale != 0
                assert 4+u-j > 0 and 4+u-j not in orders
                orders.add(4+u-j)
            assert len(orders) == expected[case][e-1]
        k = e+8
        n = k-3
        for simple in (True, False):
            orders, lifts = set(), set()
            for i, j in [(i, 1) for i in range(n)]+([(0, 2), (0, 3)] if simple else [(1, 2), (2, 3)]):
                u = Q(i+2) if simple else Q(i+1, 2)
                integral = Q(1, i+3)-Q(1, i+2) if simple else Q(1, i+3)-Q(1, i+1)
                # H Q0/p has coefficient 1 or 1/2, and D multiplies x^-m by m(m+1).
                assert (1 if simple else Q(1, 2))+integral*(u-j)*(u-j+1) != 0
                order = u-j+2
                assert order > 0 and order not in orders
                orders.add(order)
            for i in range(n-2):
                for j in range(n-2-i):
                    m = Q(i+3-j) if simple else Q(i+1, 2)-j
                    while m > -2:
                        if m*(m+1) != 0:
                            lifts.add(m)
                        m -= 1 if simple else Q(1, 2)
            assert (len(orders), len(lifts)) == (n+2, n)
        assert 3*(k-3)-2+comb(e+2, 2)-min(row[e-1] for row in expected) == bound
        if k >= 13:
            assert comb(k-3, 2)-comb(k-8, 2)+6+comb(k-12, 2) == (41, 47, 54, 62)[k-13]
            assert comb(k-5, 2) <= bound
    print('PASS boundary square, pole counts and archived first-order and quintic bounds.')


def pole_pairs(e, case):
    extra = ([(0, j) for j in range(2, 8)], [(0, 2), (1, 2), (0, 3), (1, 3), (1, 4)])
    return [(i, j) for i, j in [(i, 1) for i in range(e)]+extra[case] if i+j <= e]


def verify_successive_primitives():
    """Archived c7f8b0e537b4b74d. Include terms regular at both roots."""
    from math import prod

    from flint import fmpq_mpoly_ctx

    def size(n):
        return comb(n+2, 2) if n >= 0 else 0

    s, x, y = fmpq_mpoly_ctx.get(('s', 'x', 'y')).gens()
    g = s*s+x*y

    def direct(r, n, a, tests):
        # Differentiate at fixed s, then impose the root equation. Models have
        # roots (y^2/x,0) and (+/-sqrt(y^3/x)). Key exponents by twice the order.
        f = x*s**2-(s*y**2 if a == 1 else y**3)
        p = f.derivative(0)
        M = f.derivative(1)**2+f.derivative(2)**2
        # Terms from all earlier Taylor coefficients evaluated at the shifted root.
        shift = sum(comb(r, l)*(2*g)**l*p**(l-1)*M**(r-l) for l in range(1, r+1))
        base = f**(2*r-1)
        for i, j in tests:
            R = s**i*x**j*y**(n-i-j)
            pol = sum(c*s**(b+1)*x**h*y**t/(b+1) for (b, h, t), c in (base*R).to_dict().items())
            for _ in range(r):
                pol = sum(pol.derivative(d).derivative(d) for d in (1, 2))
            at_root = pol+factorial(2*r-1)*shift*R
            terms = {}
            for (b, h, t), c in at_root.to_dict().items():
                order = 2*b//a-2*h
                # At nonpositive orders compare the two roots.
                if order <= 0:
                    c *= int(b > 0) if a == 1 else 1-(-1)**b
                terms[order] = terms.get(order, 0)+c
            top = max(o for o, c in terms.items() if c)
            u = Q(2*r+i) if a == 1 else Q(i+1, 2)
            expected = (u-j+2*r)*2
            coeff = Q(factorial(2*r-1), a)*(1-prod((u-j+h)/(u+h) for h in range(2*r)))
            if a == 2 and expected <= 0:
                assert i == 0 and int(expected) % 2 == 1
                coeff *= 2
            assert top == expected and terms[top] == coeff != 0, (r, n, a, i, j)

    cubic = (17, 20, 25, 31, 38, 45, 52, 60, 69, 79, 90, 100, 110, 122, 135, 148)
    higher = (9, 11, 14, 18, 23, 29, 36, 44, 53, 63, 74, 86, 99, 113, 128, 144)
    count = 0
    for k in range(9, 25):
        costs = []
        for r in range(1, (k+2)//5+1):
            n = k+2-5*r
            bound = max(0, 2*n-1)-int(n in (6*r-1, 6*r))
            for a in (1, 2):
                tests = [(i, 1) for i in range(n)]+[(0, j) for j in range(2, n+1)]
                if a == 1 and (0, 6*r-1) in tests:
                    tests.remove((0, 6*r-1))
                    if n >= 6*r+1:
                        tests.append((1, 6*r))
                if a == 2 and (0, 2*r) in tests:
                    tests.remove((0, 2*r))
                    tests.append((1, 2))
                assert len(tests) >= bound
                orders = set()
                for i, j in tests:
                    assert i+j <= n
                    u = Q(2*r+i) if a == 1 else Q(i+1, 2)
                    order = 2*r+u-j
                    assert order not in orders
                    orders.add(order)
                    integral = sum(Q((-1)**(2*r-1-l)*comb(2*r-1, l),
                                     i+1+(2*r-1+l if a == 1 else 2*l)) for l in range(2*r))
                    assert integral*prod(u+t for t in range(2*r)) == -Q(factorial(2*r-1), a)
                direct(r, n, a, tests)
                count += len(tests)
            costs.append(size(n)-bound-size(n-5))
        assert sum(costs) == cubic[k-9]
        if k == 15:
            assert costs == [32, 17, 3]
        # Count by the s degree first instead of by the vanishing order j.

        def divisor(m):
            n = k-m
            return size(n)-sum(max(n-i-1, 0) for i in range(m-1))
        assert max(divisor(5), divisor(7), size(k-9)) == higher[k-9]
        slit = sum(k-1-2*i for i in range(k//2))
        assert slit == k*k//4
        assert max(slit, cubic[k-9], higher[k-9]) == (slit if k <= 21 else (122, 135, 148)[k-22])
    assert comb(23, 3)+122 == 1893
    print(f'PASS successive primitives, {count} direct root tests and three-sphere cutoffs through degree 24.')


def verify_uniform_hemisphere():
    """Archived c7f8b0e537b4b74d. Direct counts and certificate for k <= 3d+3."""
    from math import prod

    from flint import fmpz_mpoly_ctx

    def size(d, j):
        return comb(j+d-1, j) if j >= 0 else 0

    def slit(d, k):
        return sum(size(d-1, j) for j in range(k-2, -1, -2))

    # Compute the three differences independently, including their generating series.
    polys = ({0: 1, 1: -1, 2: -1, 4: 1, 5: 1, 6: -1, 8: 1, 9: -1, 10: -1, 14: -1, 16: 1},
             {0: 1, 1: -1, 2: -1, 4: 1, 5: 1, 6: -1, 8: 1, 10: -2, 11: -1, 14: 1},
             {0: 1, 3: -1, 4: -1})
    a, b = fmpz_mpoly_ctx.get(('a', 'b')).gens()
    for h, total in zip(polys, (153, 120, 15)):
        D = max(h)
        polynomial = sum(c*prod(3*a+162-3*j for j in range(i))
                         * prod(4*a+b+209-3*j for j in range(i, D)) for i, c in h.items())
        coeffs = polynomial.to_dict()
        assert len(coeffs) == total == comb(D+2, 2) and min(coeffs.values()) == 1
        for n, d in [(54, 18), (55, 18), (79, 26), (114, 62)]:
            value = sum(c*size(d-1, n-i) for i, c in h.items())
            scale = 3**D*prod(n+d-2-j for j in range(D))
            assert polynomial(n-54, 3*d+1-n)*size(d-1, n) == scale*value

    rows = 0
    for d in range(4, 26):
        for k in range(2, 3*d+4):
            e = k-8
            base = slit(d, k)-size(d, k-3)+size(d, k-6)-size(d, e)
            gaps = [base+sum(size(d-2, e-i-j) for i, j in pole_pairs(e, case)) for case in (0, 1)]
            gaps.append(slit(d, k)-size(d, k-5))
            assert min(gaps) >= 0
            for h, gap in zip(polys, gaps):
                assert sum(c*slit(d, k-i) for i, c in h.items()) == gap
            rows += 1
    assert comb(15, 4)+203+1 == 1569 and comb(16, 3)+57 == 617
    print(f'PASS uniform range, {rows} rows and 153,120,15 positive polynomial coefficients.')

    # Count weights from the product of the coordinate series, one variable at
    # a time. This avoids the triple summation order of the manuscript.
    assert [m for m in range(2, 12) if (m-1) % (2**((m-2)//2)) == 0] == [2, 3, 5, 9]
    for m, percent in ((2, 100), (3, 72), (5, 84), (9, 94)):
        d, l = 3*m-2, m-1
        weights = [2]+[-1, 0, 1]*l
        limit = 3*d
        counts = [{0: 1}]+[{} for _ in range(limit)]
        for weight in weights:
            for i in range(1, limit+1):
                for w, value in counts[i-1].items():
                    counts[i][w+weight] = counts[i].get(w+weight, 0)+value
        for n in range(6, limit+1):
            assert sum(counts[n].values()) == size(d, n)
            upper = sum((1+(w < 0))*value for w, value in counts[n].items() if w <= 0)
            assert 100*upper <= percent*slit(d, n+3)
            if m == 2:
                assert upper == sum(size(3, n-3*i) for i in range(n//3+1))
                if n == 10:
                    assert upper == 120
    print('PASS exceptional rotation weights in dimensions 4,7,13,25.')


def verify_projected_counts():
    """Theorem 2.1 of tex/hemisphere-comparison.tex. Projected gradient and higher-divisor bounds,
    including the infinite tail."""
    from math import prod

    from flint import fmpz_mpoly_ctx, fmpz_poly

    def S(d, n):
        return comb(n+d-1, n) if n >= 0 else 0

    def slit(d, k):
        return sum(S(d-1, n) for n in range(k-2, -1, -2))

    def cubic(d, k, D):
        return S(d, k-3)-sum(S(d, k-5*r)-S(d, k-5*r-3)-S(d-1, k-(D+1)*r)
                             for r in range(1, k//5+1))

    def higher(d, k, m):
        return S(d, k-m)-sum(S(d-1, k+m-1-(2*m-1)*r-min(2*r, m)-i)
                            for r in range(1, (k+m-1)//(2*m-1)+1) for i in range(m-1))

    samples = {15: (52, 36), 21: (105, 89), 22: (115, 99), 24: (138, 122), 32: (249, 240),
               38: (354, 354), 39: (374, 374), 44: (477, 484), 45: (500, 509)}
    for k in range(5, 46):
        pair = cubic(3, k, 8), max(higher(3, k, m) for m in range(5, k+1, 2))
        if k in samples:
            assert pair == samples[k], (k, pair)
        assert slit(3, k) == k*k//4
        assert (max(pair) <= slit(3, k)) == (k <= 44)
    assert comb(46, 3)+507 == 15687 and comb(46, 3)+509 == 15689
    print("PASS three-sphere through degree 44 and degree 45 gap.")

    # Verify both numerators by clearing denominators before any truncation.
    x = fmpz_poly([0, 1])
    h1 = (1-x-x*x)*(1-x**5)*(1-x**7)+(1+x)*(x**3*(1-x**3)*(1-x**7)-x**5*(1-x)*(1-x**5))
    h2 = 1-(1+x)*(x**3-x**5+x**9)
    assert h1 == fmpz_poly([1, -1, -1, 1, 1, -2, 0, 0, 1, 1, 0, -1])
    assert h2 == fmpz_poly([1, 0, 0, -1, -1, 1, 1, 0, 0, -1, -1])
    a, b = fmpz_mpoly_ctx.get(('a', 'b')).gens()
    for h, steps, total in ((h1, (2, 5, 7), 78), (h2, (2,), 66)):
        D = h.degree()
        poly = sum(int(h[i])*prod(8*a+16384-8*j for j in range(i))
                   * prod(9*a+b+18425-8*j for j in range(i, D)) for i in range(D+1))
        coeffs = poly.to_dict()
        assert len(coeffs) == total == comb(D+2, 2) and min(coeffs.values()) == 1
        for n, d in [(2048, 258), (2055, 258), (3000, 400)]:
            raw = sum(int(h[i])*S(d-1, n-i) for i in range(D+1))
            assert poly(n-2048, 8*d-9-n)*S(d-1, n) == raw*8**D*prod(n+d-2-j for j in range(D))
        arr = [int(h[j]) for j in range(2048)]
        rows = 0
        for d in range(2, 258):
            for j in range(1, 2048):
                arr[j] += arr[j-1]
            if d < 4:
                continue
            if d == 257:
                assert min(arr) == 1
                break
            vals = arr[:8*d-8]
            for step in steps:
                for j in range(step, len(vals)):
                    vals[j] += vals[j-step]
            assert min(vals) >= 0
            rows += len(vals)
            # Cross-check both edges by direct dimension sums.
            for k in (5, 8*d-8, 8*d-7):
                compare = cubic(d, k, 6) if total == 78 else S(d, k-5)-S(d, k-7)+S(d, k-11)
                assert vals[k-2] == slit(d, k)-compare
        print(f'PASS projected counts, {rows} finite coefficients and {total} positive tail coefficients.')

    # Count transverse monomials by adding a variable at a time, tracking weight.
    for l, percent in ((2, 81), (4, 98), (8, 97)):
        d = 3*l+1
        limit = 8*d-10
        counts = [{0: 1}]+[{} for _ in range(limit)]
        for weight in [-1, 0, 1]*l:
            for j in range(1, limit+1):
                for w, v in counts[j-1].items():
                    counts[j][w+weight] = counts[j].get(w+weight, 0)+v

        def A(j, h):
            if j < h:
                return 0
            return counts[j][-h]+2*sum(counts[j][w] for w in range(-j, -h))

        for n in range(2, limit+1):
            assert sum(counts[n].values()) == S(3*l, n)
            bound = sum(A(n-i, 2*i) for i in range(n+1))
            if l == 8:
                gain = [A(n-i, 2*i+2)-A(n-i-2, 2*i) for i in range(n+1)]
                assert min(gain) >= 0
                if n == limit:
                    assert bound > slit(d, n+3)  # The extra condition is necessary for this estimate.
                bound -= sum(gain)
            assert 100*bound <= percent*slit(d, n+3), (d, n, bound)
    print('PASS rotation counts including the extra pole condition in dimension 25.')


def verify_four_sphere_rank():
    """Archived 908b89c3ca06f52c. Check the exceptional cubic and the degree-six minor."""
    from itertools import combinations_with_replacement
    from math import prod

    from flint import fmpz_mpoly_ctx, nmod_mat

    x, y, a, b, z = fmpz_mpoly_ctx.get(('x', 'y', 'a', 'b', 'z')).gens()
    q = x*x+y*y+3*(a*a+b*b)+z*z
    # Twice the normalized cubic. The last two transverse coordinates
    # have squared scale three, including in the normal derivative.
    G = 2*z**3+3*z*(x*x+y*y)-18*z*(a*a+b*b)+9*(a*(x*x-y*y)+2*b*x*y)
    assert sum(w*G.derivative(i)**2 for i, w in enumerate((3, 3, 1, 1, 3))) == 108*q*q

    def restrict(poly):
        return sum(v*x**i*y**j*a**(k+m)*b**l
                   for (i, j, k, l, m), v in poly.to_dict().items())

    g = y*y-3*b*b
    f = -8*a**3-18*a*b*b+6*a*x*x+9*b*x*y
    h = (x*x+4*a*a+6*b*b)**2
    V = b*(x*x-3*b*b)-2*a*x*y
    assert restrict(3*G.derivative(4)-G.derivative(2)) == 18*g
    assert restrict(G) == 2*f-6*a*g
    assert (restrict(q)-g)**2 == h
    assert restrict(x*G.derivative(1)-y*G.derivative(0)) == 18*(V-b*g)

    def monomials(degree):
        return [prod(t) for t in combinations_with_replacement((x, y, a, b), degree)]

    cols = [next(iter(m.to_dict())) for m in monomials(6)]
    rows = [(p*m).to_dict() for p, r in ((g, 4), (f, 3), (h, 2), (V, 3)) for m in monomials(r)]

    def block(c):
        return (c[0]+c[1]) % 2+2*((c[0]+c[2]) % 2)

    assert len(cols) == 84 and len(rows) == 85
    assert all(len({block(c) for c in row}) == 1 for row in rows)
    for index in range(4):
        group = [c for c in cols if block(c) == index]
        assert len(group) == (24 if index == 0 else 20)
        for length, expected in ((65, (18, 14, 14, 14)), (85, (21, 17, 17, 17))):
            matrix = [[int(row.get(c, 0)) % 5 for c in group] for row in rows[:length]
                      if block(next(iter(row))) == index]
            assert nmod_mat(matrix, 5).rank() == expected[index]
    print('PASS four-sphere cubic, normal restriction and modular ranks 60 and 72.')


def verify_hemisphere_blocks():
    """Archived c7f8b0e537b4b74d. Check the angular exceptions and cutoff table."""
    from functools import cache

    def size(d, i):
        return comb(d+i-1, d-1) if i >= 0 else 0

    @cache
    def products(d, t):
        if t == 2:
            return comb(d+1, 2)-2
        if d == 4:
            return 8
        return products(d, t-1)+products(d-1, t)

    z = Poly([0, 1])
    for k, value in ((9, Q(37632)), (10, Q(2967552, 5))):
        p = sum((-1)**j*comb(k-j, j)*(2*z)**(k-2*j)
                for j in range(k//2+1))
        assert (1-z*z)*p.derivative().derivative()-3*z*p.derivative()+k*(k+2)*p == 0
        for _ in range(k-5):
            p = p.derivative()
        modulus = z*z-Q(1, 2*k)
        assert p % modulus == value*z
        for _ in range(3):
            p = p.derivative()
        assert p.degree() == 2 and p % modulus == 0

    k = 11
    for d, value, bound in ((3, Q(56700, 11), 29), (4, Q(2471040, 529), 112)):
        coeff = [Q(0)]*(k+1)
        coeff[k] = Q(1)
        for i in range(k-2, -1, -2):
            coeff[i] = -coeff[i+2]*(i+2)*(i+1)/((k-i)*(k+i+d-1))
        p = Poly(coeff)
        assert (1-z*z)*p.derivative().derivative()-d*z*p.derivative()+k*(k+d-1)*p == 0
        modulus = z*z-Q(1, 19+d)
        for _ in range(6):
            p = p.derivative()
        assert p % modulus == value*z
        for _ in range(3):
            p = p.derivative()
        assert p.degree() == 2 and p % modulus == 0
        for mask in range(1 << 9):
            if mask & (mask >> 1) or mask & (mask >> 2):
                continue
            if mask & (1 << 8) and mask & (1 << 5):
                continue
            assert sum(comb(d+a-2, d-1)-comb(d+a-4, d-1)
                       for a in range(1, 10) if mask & (1 << (a-1))) <= bound

    margins = {5: [0], 6: [0, 3], 7: [0, 3, 15], 8: [0, 3, 18, 64],
               9: [-1, 2, 20, 84, 259], 10: [-2, 0, 20, 104, 363, 1028],
               11: [-3, -3, 17, 121, 484, 1512, 4045],
               12: [-3, -6, 11, 132, 616, 2128, 6173, 15852],
               13: [-4, -10, 1, 133, 749, 2877, 9050, 24902, 62006]}
    for k, row in margins.items():
        for d, expected in enumerate(row, 3):
            # Odd normal data on one mirror versus the tangent-space sum.
            slit = sum(comb(d+k-j-3, d-2) for j in range(1, k, 2))
            assert slit == sum(comb(d+r-5-2*a, d-3)
                               for r in range(2, k+1) for a in range(r//2))
            n = k-3

            normal = sum(size(d, i)-size(d, i-3) for i in range(n, -1, -5))
            assert slit-max(size(d, n-2), normal) == expected
            if d == 3 and k >= 9:
                assert (20, 24, 29, 35, 42)[k-9] <= slit
                assert (41 if k == 13 else size(d, n-2)) <= slit
            elif k <= 8:
                assert expected >= 0
            else:
                assert d >= 4 and k <= 3*d+3  # verified by verify_uniform_hemisphere
    print('PASS hemisphere angular exceptions and 45 raw and corrected dimension counts.')

    # Additional sharp blocks from the comparison with the previous bound.
    for d0, k0 in ((12, 35), (24, 72), (37, 112), (49, 149)):
        for shift in range(4):
            d, k = d0+shift, k0+3*shift
            n, t = k-3, k-9
            assert products(d, t) == sum((comb(p+1, 2)-2)*comb(d-p+t-3, d-p)
                                         for p in range(4, d+1))
            slit = sum(comb(k+d-4-2*i, d-2) for i in range(k//2))
            normal = sum(size(d, i)-size(d, i-3) for i in range(n, -1, -5))
            correction = 1+products(d, t)//d
            assert max(size(d, n-2), normal-correction) <= slit < normal
            if d == 12:
                assert (slit, normal, correction) == (4376349287, 4383440152, 8490157)
    print('PASS 16 further sharp hemisphere blocks.')


if __name__ == '__main__':
    # Dimension counts in archived proofs of the hemisphere bound, through archive/
    # sign-domains-56046853092b3b95.tex. The current proof does not use them.
    # See check_normal_filtration.jl for tests of its replacement.
    verify_cubic_pencils()
    verify_normal_data()
    verify_null_hyperplanes()
    verify_projected_counts()
    verify_successive_primitives()
    verify_uniform_hemisphere()
    verify_four_sphere_rank()
    verify_hemisphere_blocks()
    # Checks for the current draft.
    verify_angular_tent()
    verify_gap_moments()
    verify_flat_obstruction()
    verify_explicit_range()
    verify_five_small()
    verify_five_tail()
    verify_four_layer()
    verify_four_tail()
    verify()
    verify_hyperbolic()
    verify_plane()
    verify_level_table()
    verify_plane_small()
    verify_two_sphere()
    verify_spherical_deformation()
