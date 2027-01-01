"""Check the hand evaluations in tex/spectral-powers.tex. Python standard library only.

Every number is an interval with rational endpoints, rounded outward to 30 decimals. The functions
used are the exponential and logarithm series, square roots, Stirling bounds, and
log Gamma(1-x) = gamma x + sum zeta(j) x^j/j.
The proofs in the draft do not depend on this program. It confirms the arithmetic.
"""
from fractions import Fraction as F
from math import factorial, isqrt

if not __debug__:
    raise SystemExit("Run with assertions enabled")
DIG = 10**30


class I:
    def __init__(self, lo, hi=None):
        lo, hi = F(lo), F(lo if hi is None else hi)
        n, m = lo*DIG, hi*DIG
        self.lo, self.hi = F(n.numerator//n.denominator, DIG), F(-(-m.numerator//m.denominator), DIG)

    def __add__(self, o):
        o = iv(o)
        return I(self.lo+o.lo, self.hi+o.hi)

    def __neg__(self):
        return I(-self.hi, -self.lo)

    def __sub__(self, o):
        return self+(-iv(o))

    def __rsub__(self, o):
        return iv(o)-self

    def __mul__(self, o):
        o = iv(o)
        p = [a*b for a in (self.lo, self.hi) for b in (o.lo, o.hi)]
        return I(min(p), max(p))

    def __truediv__(self, o):
        o = iv(o)
        assert o.lo > 0 or o.hi < 0
        return self*I(min(1/o.lo, 1/o.hi), max(1/o.lo, 1/o.hi))

    def __rtruediv__(self, o):
        return iv(o)/self

    def __gt__(self, o):
        return self.lo > iv(o).hi

    def __lt__(self, o):
        return self.hi < iv(o).lo
    __radd__, __rmul__ = __add__, __mul__

    def __repr__(self):
        return f"{float((self.lo+self.hi)/2):.9f}"


def iv(x):
    return x if isinstance(x, I) else I(x)


def exp(x):
    x = iv(x)
    n = 1
    while max(abs(x.lo), abs(x.hi))/n > F(1, 2):
        n *= 2
    y, s, term = x/n, I(1), I(1)
    for i in range(1, 25):
        term = term*y/i
        s = s+term
    s = s+I(-F(1, 10**30), F(1, 10**30))         # remainder below 2*(1/2)^25/25!
    while n > 1:
        s, n = s*s, n//2
    return s


def log1(f):                                     # log f for 1 <= f <= 2
    q = F(f-1)/F(f+1)
    s = sum((2*q**(2*i+1)/(2*i+1) for i in range(32)), F(0))
    return I(s, s+q**65)


def log(x):
    x = iv(x)
    out = []
    for f in (x.lo, x.hi):
        n = 0
        while f < 1:
            f, n = f*2, n-1
        while f > 2:
            f, n = f/2, n+1
        out.append(log1(f)+n*log1(F(2)))
    return I(out[0].lo, out[1].hi)


def sqrt(x):
    x = iv(x)
    lo, hi = (isqrt(int(v*DIG*DIG)) for v in (x.lo, x.hi))
    return I(F(lo, DIG), F(hi+1, DIG))


PI = I(F('3.14159265358979323846264338327'), F('3.14159265358979323846264338328'))
EULER = I(F('0.57721566490153286060651209'), F('0.57721566490153286060651210'))


def zeta(j):                                     # sum below n plus the integral bounds with midpoint gain
    n = 400
    s = sum(F(1, i**j) for i in range(1, n))
    # for convex x^-j the tail from n lies between int_n + f(n)/2 and int_{n-1/2}
    return I(s+F(1, (j-1)*n**(j-1))+F(1, 2*n**j), s+F(1, (j-1))*F(2, 2*n-1)**(j-1))


ZETA = {j: zeta(j) for j in range(3, 16)}
ZETA[2] = PI*PI/6


def gamma1(x):                                   # Gamma(1-x), |x| <= 1/4
    x = iv(x)
    m = max(abs(x.lo), abs(x.hi))
    assert m <= F(1, 4)
    s, pw = EULER*x, x
    for j in range(2, 16):
        pw = pw*x
        s = s+ZETA[j]*pw/j
    return exp(s+I(-m**16/8, m**16/8))


def check(name, ok, *vals):
    print("ok  " if ok else "FAIL", name, *vals)
    assert ok, name


def negative_moment(b, c):
    # Alternating integral of y^b (1-y) exp(-cy) on [0,1].
    def partial(n):
        return sum((-c)**j / (factorial(j)*(b+j+1)*(b+j+2)) for j in range(n+1))
    return I(partial(9), partial(8))


def stirling_gamma(b):
    # Gamma(1+b), shifting twice before the signed Stirling remainder.
    x = 3+b
    main = (x-F(1, 2))*log(x) - x + log(2*PI)/2 + 1/(12*x) - 1/(360*x**3)
    return exp(main + I(0, 1/(1260*x**5))) / ((1+b)*(2+b))


def larger_powers():
    b = F(5, 6)
    A, G = negative_moment(b, F(1)), stirling_gamma(b)
    check("limiting moments", A < F(".12243") and G > F(".9406")
          and 1+b*F(".9406")/F(".12243") > F(37, 5) and 3/exp(1)-1 < F(2, 19), A, G)

    def lower(d, m):
        p, m = F(d, 2), F(m)
        c = (m-1)/m

        def moments(s):
            b = (s-1)/m
            negative = negative_moment(b, c)
            positive = negative + s/(m-1)*stirling_gamma(b)*exp(-(1+b)*log(c))
            return negative, positive

        a, pos = moments(p)
        mu = moments(p+1)[0] / a
        q = moments(p-1)[1] / pos
        return pos/a/(6+mu*q)

    beta = PI*exp(1)/6
    for d, m, bound in [(3, '11/5', '1.42'), (4, '12/5', '2.00'),
                        (5, '14/5', '2.08'), (6, '33/10', '1.96')]:
        value = lower(d, m)
        check(f"full shift d={d}, m={m}", value > F(bound)
              and (5 if d == 3 else 3)*(1-1/F(bound)) > beta, value)
    for d, m, bound in [(3, '5/2', '1.03'), (4, '3', '1.11'), (5, '15/4', '1.008'),
                        (6, '17/4', '1.065'), (7, '5', '1.00085')]:
        value = lower(d, m)
        check(f"reduced shift d={d}, m={m}", value > F(bound) > F(1200, 1199), value)


def ratios():
    G54 = PI*sqrt(I(2))/gamma1(F(1, 4))/4        # reflection: Gamma(1/4)Gamma(3/4) = pi sqrt 2
    G74 = gamma1(F(1, 4))*F(3, 4)

    def U(p):
        return 1/(p+1)-F(3, 2)/(p+3)+F(5, 8)/(p+5)-F(1, 8)/(p+7)
    r2 = sqrt(I(2))
    r4 = sqrt(r2)
    I32, I2 = F(3, 2)*r4*G54, sqrt(2*PI)
    check("Q(3/2) > 23/2", 1+I32/U(F(3, 2)) > F(23, 2), 1+I32/U(F(3, 2)))
    check("Q(2) > 23", 1+I2/U(F(2)) > 23, 1+I2/U(F(2)))
    check("Q(3) > 90", 1+6/(10*exp(F(-1, 2))-6) > 90, 1+6/(10*exp(F(-1, 2))-6))
    a = F(7, 2)*2*r4*G54*F(5, 4)
    b = F(5, 2)*r2*r4*G74+U(F(5, 2))
    W = (1+a/U(F(7, 2)))/(6+b/a)
    check("W(7/2) > 27", W > 27, W)
    check("Gamma values", G54 > F('0.9064') and G74 < F('0.9191') and G54*F(5, 4) > F('1.133'))
    # shift per dimension at unit volume for d = 3,...,6, with Gamma(5/2) = 3 sqrt(pi)/4 and so on
    for d, G in ((3, 3*sqrt(PI)/4), (4, I(2)), (5, 15*sqrt(PI)/8), (6, I(6))):
        R2 = exp(log(G)*F(2, d))/PI
        lam = PI*PI/R2 if d == 3 else F(d*d+8*d, 4)/R2
        B = (lam-F(d, d+2)*4*PI*PI*R2)/d
        check(f"B/d for d={d}", B > (5 if d == 3 else 3), B)
    check("coefficient > 1.37", (1-F(1, 27))*PI*exp(1)/6 > F(137, 100))


def plane():
    def f(T):
        return 1080-3135*T+2611*T**2-334*T**3
    for T in (F(0), F(1, 3), F(2, 3), F(7, 5), F(3), F(4)):     # identity behind the cubic
        q = T*T-10*T+30
        assert 45*q*(((10-T)/q-F(7, 15))*(9+14*T)-F(2, 9)*(4*T-9)) == f(T)
    check("cubic", 3135**2 < 4*1080*2277 and -3135+5222-1002 > 0 and -3135+5222*4-1002*16 > 0)

    def g(y):
        return exp(-y*y/2)

    def P(y):
        return (1+y*y)*g(y)

    def Y(y):
        return y*g(y)

    def h(z):
        return (sqrt(4+12*z)-2)/3
    d, one, c, k = F(10, 3), F(1), F(1, 2), F(7, 15)
    s, t = F(0), F(1)                            # int_0^1 exp(-v^2/2) by its alternating series
    for i in range(12):
        s += t/(2*i+1)
        t *= F(-1, 2)/(i+1)
    x, s1, t = F('5.78'), F(0), F(1)             # J_0(sqrt x) through degree five, a lower bound
    for i in range(6):
        s1 += t
        t *= -x/(4*(i+1)**2)
    check("first zero", s1 > 0)
    A1 = 3*g(one)-2*I(s-F(1, 10**12), s+F(1, 10**12))
    check("A(1) < 0.10835", A1 < F('0.10835'), A1)
    for x, low in ((29, '6.74'), (160, '6.92')):
        v = P(one)*h(x*P(one)/Y(one))-x*F('0.10835')
        check(f"direct s={x}", v > F(low), v)
    for u, b, ends in ((F(13, 50), F(5, 2), ((160, '6.77'), (400, '9.9'))), (F(0), F(14, 5), ((400, '7.08'),))):
        N, W = P(one)-P(u), P(one)-P(b)
        q = (Y(one)-Y(b))/W
        M = A1-(u**3/3-F(3, 10)*u**5)
        sl = W-2*N/k-M*q/c
        check(f"slack u={u} b={b}", sl > F('0.004' if u else '0.009'), sl)
        for x, low in ends:
            v = P(b)*h(x*P(b)/Y(b))-x*u**3/3
            check(f"split s={x}", v > F(low), v)

    def G(t):
        return 1/(4*t)-sqrt(PI)/(4*sqrt(t))+F(1, 6)+3*sqrt(PI*t)/64+t/40
    L, a, tau = F('5.78'), F('4.4'), F(1, 5)
    K = exp(-3*L*L/(2*a*a)+2*L*tau)
    cold = 4*(1+K*(G(iv(tau))-exp(-tau*L)))
    check("cold range", K < 1 and L/a**2 > tau and cold < F('4.47'), cold)
    check("Jensen", (d*d+d*F('7.9')+F('7.9')**2)/3 < L*L)
    th = F('1.13')
    for x, low in ((F('4.4'), '3.13'), (F(5), '3.34'), (F(29), '3.35')):
        v = x*sqrt(PI/2)-4*exp(th*th/2)*G(iv(th/x))
        check(f"tangent s={x}", v > F(low), v)
    check("cost of the shift for s <= 5", d-d**3/150+d**5/25000 < F('3.11'))


def eleven_fifths():
    """Lemma 4.6 and Theorem 4.7. Polynomials are coefficient lists, lowest degree first."""
    from math import comb, factorial
    b, k, lam = F('0.6'), F('0.519'), F('0.57')

    def add(*ps):
        return [sum((p[i] for p in ps if i < len(p)), F(0)) for i in range(max(map(len, ps)))]

    def scale(a, p):
        return [a*x for x in p]

    def at(p, x):
        return sum((c*x**i for i, c in enumerate(p)), F(0))

    def der(p):
        return [i*c for i, c in enumerate(p)][1:] or [F(0)]
    th = [F(1), F(-1, 3), F(1, 30)]
    Te = [F(0)]+add([F(1, 3), F(-1, 30)], scale(-k, th))          # T e(T)
    E = add(scale(b, th), Te)
    # E - (0.6 - 0.386 T + 0.09 T^2) >= 0 on [0,4]: the cubic coefficient is negative
    check("E > 0", E[0] == b and E[1] > F('-0.386') and E[3] < 0 and E[2]+4*E[3] > F('0.09')
          and F('0.386')**2 < 4*b*F('0.09'))
    H = [(add(scale(b, Te), scale(-lam, E)), F(3, 4)), (scale(2*lam, E), F(1, 2)), (scale(-lam, E), F(-1, 4))]

    def factor(p, a, n):                         # (p e^{aT})^(n) = factor * e^{aT}
        out, q = [F(0)], p
        for j in range(4):
            out = add(out, scale(comb(n, j)*a**(n-j) if n >= j else F(0), q))
            q = der(q)
        return out
    p1, p2, p3 = (factor(p, a, 7) for p, a in H)
    check("seventh derivative < 0", all(c < 0 for c in p1[:4]+p2[:4]) and p1[0] < F('-0.016')
          and p3[1] < 0 and p3[3] < 0 and p3[0]+16*p3[2] < F('0.014'))
    tay = [sum(factor(p, a, n)[0] for p, a in H)/factorial(n) for n in range(6)]
    low = [F(x) for x in ('0', '0.0596', '-0.13104', '0.07147', '0.00027', '0.00104')]
    check("Taylor coefficients", all(x >= y for x, y in zip(tay, low)))
    H4 = sum((at(p, F(4))*exp(4*a) for p, a in H), I(0))
    check("H(4)", H4 > F('2.96') and F('2.96')-at(tay, F(4)) > F('-0.00022')*4**6, H4)
    quad, q0 = low[1:4], F('0.9')                # tangent at 0.9, then a negative discriminant
    G = [F(0)]*3+[F('0.00027'), F('0.00077')]
    s1 = at(der(G), q0)
    line = [at(G, q0)-q0*s1, s1]
    q = add(quad, line, [F('-0.00025')])
    check("first range", F('0.00104')-F('0.00022')*F('1.2') >= F('0.00077') and F('0.00104') > 4*F('0.00022')
          and at(quad, F('1.2')) > 0 and at(der(quad), F('1.2')) > 0 and q[1]**2 < 4*q[0]*q[2])
    A, B = [lam*b, -(b-lam)*(1-k)], [b, 1-k]

    def sign(x):
        return at(A, x)*at(B, x)+4*(A[1]*at(B, x)-at(A, x)*B[1])
    check("second range", sign(F(4)) > 0 and sign(F(18)) > 0 and sign(F(19)) < 0 and exp(3) > 20
          and exp(F(19, 4)) < 116 and 116*at(A, F(18))/at(B, F(18)) < F('1.95')*lam)

    m, r, c = F(11, 5), F(6, 11), F(2, 5)

    def pw(x, e):
        return exp(log(x)*e)

    def g(y):
        return exp(-r*pw(y, m))

    def P(y):
        return (1+(m-1)*pw(y, m))*g(y)

    def Y(y):
        return (m-1)*pw(y, m-1)*g(y)

    def h(z):
        return (sqrt(4+12*z)-2)/3

    def An(u, n):
        if u == 0:
            return I(0)
        return (m-1)**2*sum(((-r)**j/F(factorial(j))*pw(u, 1+m*(j+1))
                             * (1/(1+m*(j+1))-pw(u, m)/(1+m*(j+2))) for j in range(n+1)), I(0))
    one = F(1)
    P1 = P(one)
    for s in (3, 100):
        v = P1*h(s*P1/Y(one))-s*An(one, 6)
        check(f"11/5 direct s={s}", v > F('2.26'), v)
    for ends, u, bb, sl, mn in (((100, 800), '0.30', '2.47', '0.0041', '2.45'),
                                ((800, 1600), '0.20', '2.73', '0.0015', '2.48'),
                                ((1600, 5600), '0.14', '2.91', '0.0013', '2.18'),
                                ((5600,), '0', '3.22', '0.0006', '2.09')):
        u, bb = F(u), F(bb)
        W = P1-P(bb)
        N = P1-(P(u) if u else 1)
        M = An(one, 6)-An(u, 5)
        v = W-2*N/k-M*(Y(one)-Y(bb))/W/c
        check(f"11/5 slack u={float(u)}", v > F(sl), v)
        for s in ends:
            v = P(bb)*h(s*P(bb)/Y(bb))-s*An(u, 6)
            check(f"11/5 split s={s}", v > F(mn), v)
    lm = pw(F('1.9'), m)
    check("11/5 cold range", (m-1)*lm > 1 and F('5.7')*exp(1-r*lm) < F('1.66') and 3*exp(-r) > F('1.73')
          and pw(F(1, 3), m)+pw(F(4, 3), m) < 2)


C = [F(1, 2), F(1, 8), F(1, 16), F(5, 128), F(7, 256), F(21, 1024)]


def phi(m, tau, n):
    """Interval for exp(tau) int_0^inf exp(-tau (x^2+h)^m) dx from n correction terms."""
    h, lt = exp(1)/(6*PI), log(tau)

    def a(j):
        return exp(lt*F(2*j-1)/(2*m))*gamma1(F(2*j-1)/(2*m))
    s, pw = a(0), I(1)
    for j in range(1, n+1):
        pw = pw*h
        s = s-C[j-1]*pw*a(j)
    low = s-(1-sum(C[:n]))*pw*h*a(n+1)
    e = exp(tau)
    return I((e*low).lo, (e*(s+F(1, 10**20))).hi)


def interval():
    from math import comb
    a = F('0.145')
    check("short times", exp(1)/(6*PI) < a and (1+a)**34 < 100
          and sum(comb(33, i)*(a/4)**(33-i)*F(2, 2*i+1) for i in range(34)) < F('0.101')
          and (F(1185400001, 10**9))**35/(35*F('1.02'))/1000 < F('0.011') and (F(1, 4)+a)**33 < F(1, 2)
          and 1/(exp(F('9.99'))-1) < F('0.00005') and F('0.89')*2**66*exp(-10) > 100)

    def minimum(m, taus, n):                     # equally spaced points and convexity
        x, y, z = (phi(m, F(t), n) for t in taus)
        assert x > y.hi and z > y.hi              # the middle value is the smallest
        return y.lo-max(x.hi-y.lo, z.hi-y.lo)-1, (x, y, z)
    v, w = minimum(F(33), ('0.0165', '0.0175', '0.0185'), 4)
    check("m=33", v > F('0.0006'), float(v), [float(x.lo-1) for x in w], [float(x.hi-1) for x in w])
    v = phi(F(34), F('0.017'), 3)
    check("m=34", v < F('0.9990'), v)
    v, w = minimum(F('33.385'), ('0.01711', '0.01721', '0.01731'), 6)
    check("m=33.385", v > F('0.000001'), float(v), [float(x.lo-1) for x in w], [float(x.hi-1) for x in w])
    v = phi(F('33.386'), F('0.017213'), 6)
    check("m=33.386", v < 1-F(1, 10**7), float(v.hi-1))
    # Theorem 5.3: ends of the time window at m = 33.386 and the constants in the bound for the m derivative
    for t, low in (('0.016', '0.00003'), ('0.018', '0.000007')):
        v = phi(F('33.386'), F(t), 4)
        check(f"m=33.386 tau={t}", v > 1+F(low), float(v.lo-1))
    H, y = exp(1)/(6*PI), lambda t: t*exp(-iv(t))
    check("power derivative", F('0.985')**2+H > F('1.114') and F('1.005')**2+H < F('1.1551')
          and log(F('1.114')) > F('0.1') and F('0.016')*F('1.114')**33 > F(1, 2)
          and F('0.018')*F('1.1551')**34 < F(5, 2) and y(F(1, 2)) > F('0.2') and y(F(5, 2)) > F('0.2')
          and F('0.018')*exp(F('0.018'))/(33*exp(1)) < F('0.00021')
          and F('0.00021')-F('0.02')*F('0.1')*F('0.2')+F(1, 10**12) < F('-0.00018'))


ratios()
larger_powers()
plane()
eleven_fifths()
interval()
print("PASS")
