"""Codex and Claude. Certify the finite checks in plate-ratios.tex with Arb.

Run without -O using python-flint. Floats only propose root brackets and
summarize margins after certification. No data files or internet required.
"""
from fractions import Fraction as Q
from math import ceil, floor

from flint import arb as R
from flint import ctx

if not __debug__:
    raise RuntimeError("This certificate requires assertions.")
ctx.prec = 160


def ratios(d, k, first):
    """R_j=k J_{nu+j+1}/J_{nu+j} and H_j with I replacing J."""
    last = 2*d + 60
    assert k > 0 and 2*k < d - 2 + 2*last
    r = h = R(0).union(k)
    rows = {}
    for j in range(last-1, first-1, -1):
        a = d + 2*j
        assert a-r > 0
        r, h = k*k/(a-r), k*k/(a+h)
        rows[j] = r, h
    return rows


def proposal(d, ell):
    def above(k):
        r = h = 0.0
        for j in range(2*d+59, ell, -1):
            a = d + 2*j
            if r >= a:
                return True
            r, h = k*k/(a-r), k*k/(a+h)
        return r - h >= 2*(d+2*ell)

    lo, hi = 0, d+10
    for _ in range(51):
        mid = (lo+hi)/2
        if above(mid):
            hi = mid
        else:
            lo = mid
    return R(floor(lo*2**30)-1)/2**30, R(ceil(hi*2**30)+1)/2**30


def response(d, ell):
    lo, hi = proposal(d, ell)

    def equation(k):
        r, h = ratios(d, k, ell+1)[ell+1]
        return r - h - 2*(d+2*ell)

    assert lo < hi and equation(lo) < 0 and equation(hi) > 0
    k = lo.union(hi)
    table = ratios(d, k, ell+1)
    p = ell + k*k/(d+2*ell+table[ell+1][1])

    def m(j):
        r, h = table[j+1]
        a = d + 2*j
        assert a-r > 0
        return 1+2*j-(r-h)/2-(r+h)**2/(4*a-2*(r-h))

    return k, p, m


def certify(d):
    """Check all degrees below the analytic tail, including the first failure."""
    assert 11 <= d <= 1105
    _, p0, m0 = response(d, 0)
    _, p1, m1 = response(d, 1)
    values = {}
    for n in range(3, 10+(3*d+24)//25):
        w = R(n)/(2*n+d-2)
        g = 4*(p1-p0+m0(n)-w*m1(n-1)-(1-w)*m1(n+1))
        if d <= 1104:
            assert g > R(3)/5, (d, n, g)
        values[n] = g
    if d >= 1104:
        g = values[46]
        assert all(v > g for j, v in values.items() if j != 46)
        if d == 1104:
            assert R('.6000682') < g < R('.6000684')
        else:
            assert R('.5998216') < g < R('.5998218') < R(3)/5
        print(f"PASS unique minimum at d={d}, n=46, 4G={g}", flush=True)
    return min((float(g), d, n) for n, g in values.items())


def vibration_tail():
    """Rational comparisons in Section 7. Zero denotes an infinite endpoint."""
    for s, b, h in [(Q(7, 2), Q(17), Q('18.4')), (Q(4), Q(35, 2), Q('19.7'))]:
        A = (s+1)*(s+2)*(s+3)
        assert 16*A > 50**2
        assert A/(2*(s+2)*(s+4)*(s+5)) >= Q(11, 50)
        assert A/(3*(s+3)*(s+6)*(s+7)) <= Q(1, 11)
        z = Q(4, 3)
        assert 1-z+Q(11, 50)*(1-z/11)*z*z > 0
        c = 16*z*(s+2)*(s+3)
        assert c*(2*s+5) > b*b
        assert (c*(2*s+5)-b*b)**2 > 4*c*c*(s+1)*(s+4)
        assert h*h > 4*s*s+4*s+2+(8*s+20)*b/3 > 18**2
        assert 4*((2*s+1)/(h-Q(1, 2))+b/(h+Q(3, 2))-2*s/(s+3)) > Q(3, 5)
    rows = [('5.5', '7.5', '.9', '2.166'), ('7.5', '11.5', '.82', '1.984'),
            ('11.5', 19, '.7', '1.808'), (19, 33, '.6', '1.674'),
            (33, 58, '.5', '1.582'), (58, 101, '.4', '1.523'),
            (101, 170, '.34', '1.487'), (170, 310, '.3', '1.464'),
            (310, 608, '.24', '1.447'), (608, 2300, '.19', '1.435'),
            (2300, 0, '.12', '1.423')]
    end = Q(11, 2)
    for row in rows:
        u, v, a, r = map(Q, row)
        assert u == end
        end = v
        k = (1+1/u)**2*(1+a*a/2)*(1+1/(a*(u+1)))**4
        assert r*r > 1+k
        C = (2-1/u)*(1+(1-1/u-1/(2*u*u))/((r*r-1)*(1+1/u)**2))
        H = (Q('.24')+10/v)*(Q('2.24')+8/v) if v else Q('.24')*Q('2.24')
        e = 1/r-Q(601, 2000)/C
        assert e > 0 and e*e*(r*r+H) > Q(10001, 10000)
    assert end == 0
    print("PASS vibration d=9,10 and analytic tail for d >= 11.", flush=True)


def small_orders():
    """Independent rational cross-check of the analytic argument in Section 5."""
    z = [393, 461, 527, 591, 653, 714, 775, 835, 894, 953]
    y = [293, 322, 350, 378, 405, 432, 459, 485, 511, 537]
    for m, (center, hcenter) in enumerate(zip(z, y), 1):
        for direction in (-1, 1):
            x = Q(center+direction, 100)
            assert x < Q(m, 2)+9
            rlo = hlo = Q(0)
            rhi = hhi = x
            for j in range(8, 0, -1):
                a = m+2*j+2
                assert a > rhi
                rlo, rhi = x*x/(a-rlo), x*x/(a-rhi)
                hlo, hhi = x*x/(a+hhi), x*x/(a+hlo)
            if direction < 0:
                assert rhi-hlo-2*(m+2) < -Q(8, 100)
            else:
                assert rlo-hhi-2*(m+2) > Q(16, 100)
            assert hcenter-2 < 100*x*x/(m+2+hhi)
            assert 100*x*x/(m+2+hlo) < hcenter+2
        if m <= 8:
            assert y[m+1]-hcenter-4 > 40
            assert Q(z[m+1]-1, center+1) > 1+Q(2, m+8)
    print("PASS independent small-order check, dimensions 3 through 10.", flush=True)


def buckling_ratios(d, k, first, top):
    """R_j for first <= j <= top, downward from the interval [0, k]."""
    last = 2*top + 2*d + 60
    assert k > 0 and 2*k < d - 2 + 2*last
    r = R(0).union(k)
    rows = {}
    for j in range(last-1, first-1, -1):
        a = d + 2*j
        assert a-r > 0
        r = k*k/(a-r)
        if j <= top:
            rows[j] = r
    return rows


def bessel_zero(d, ell):
    """Enclose the first zero of J_{nu+ell} for ell >= 1."""
    def slope(k):
        return d + 2*ell - buckling_ratios(d, k, ell+1, ell+1)[ell+1]

    def below(q):
        try:
            return slope(R(q)/2**30) > 0
        except AssertionError:
            return False  # proposal only

    order = d/2 - 1 + ell
    lo = floor(order*2**30)
    hi = ceil((order+2.6*order**(1/3)+1.2)*2**30)
    while hi-lo > 1:
        mid = (lo+hi)//2
        lo, hi = (mid, hi) if below(mid) else (lo, mid)
    lo, hi = R(lo)/2**30, R(hi)/2**30
    # At hi the denominators for R_{ell+1} are still positive.
    assert slope(lo) > 0 and slope(hi) < 0
    return lo.union(hi)


def buckling_excess(d, k0, k1, degrees):
    """Enclose G_n - 1 for buckling."""
    top = max(degrees)+2
    r0 = buckling_ratios(d, k0, 3, top)
    r1 = buckling_ratios(d, k1, 3, top)
    rows = {}
    for n in degrees:
        w = R(n)/(2*n+d-2)
        rows[n] = (w*r1[n]+(1-w)*r1[n+2]-r0[n+1]
                   - R(2*(d-2))/(2*n+d-2))
    return rows


def buckling_threshold(stop=400):
    for d in range(3, 17):
        nu = R(d-2)/2
        k0, k1 = bessel_zero(d, 1), bessel_zero(d, 2)
        rows = buckling_excess(d, k0, k1, range(3, stop))
        assert all(v > 0 for v in rows.values())
        assert k1/k0 > 1+nu/((3+nu)*(5+nu))
        big, tau = stop+nu, nu/(stop+nu)
        tail = (big*((k1*k1-k0*k0)*(big+2)-k0*k0*tau)
                / (2*(big+2)*(big+2+tau))-2*nu)
        assert tail > 0
        if d == 16:
            assert all(v > R(9)/10000 for v in rows.values())
    k0, k1 = bessel_zero(17, 1), bessel_zero(17, 2)
    assert k1*k1-k0*k0 > 30
    assert buckling_excess(17, k0, k1, [25])[25] < -R(8)/1000
    for d in range(18, 30):
        assert bessel_zero(d, 2)**2-bessel_zero(d, 1)**2 < 2*d-4
    assert bessel_zero(30, 1)**2/225 < R(56)/31
    print("PASS buckling coefficient 2 through dimension 16, "
          "below 2 from dimension 17.", flush=True)


def exact_threshold():
    """Section 8. Four brackets and one polynomial in order and degree."""
    from flint import fmpq as Rat
    from flint import fmpq_mpoly_ctx
    from flint import fmpq_poly as Poly

    bound = Q(4)
    for j in (4, 3, 2):
        bound = 14/(2*j+2-bound)
    assert bound < 4  # j_{1,1}^2 > 14
    K = dict(enumerate((14945, 16360, 17833, 19365), 16))
    for d, m in K.items():
        for side in (0, 1):
            x = Q(m+side, 100)
            assert x < min((Q(d, 2)+13)**2, 225)
            rlo, rhi = Q(0), Q(15)
            for j in range(12, 0, -1):
                a = d+2*j+2
                assert a > rhi
                rlo, rhi = x/(a-rlo), x/(a-rhi)
            if side:
                assert rlo > d+2
            else:
                assert rhi < d+2

    def convergent(u, v, x):
        return (x*v*(4*(u+v)*(u+2*v)-x*v*v),
                2*(u+v)*(4*u*(u+2*v)-2*x*v*v))

    assert Q(K[18]-K[16]-1, 1700) > Q('1.698')
    assert Q(14946, 100)-Q('1.698')*64 < 41
    assert Q('2.15')*63+14 == Q(K[16], 100)
    for v in (0, 2, 7):
        x = 2*(v+2)*(v+4) if v == 0 else 41+Q('1.7')*(v+1)**2
        assert x+Q('1.698')*(2*v+3) < Q(9, 8)*(v+5)*(v+7)
    assert 48+Q('1.698')*7 < Q(9, 8)*7*9
    assert 4*Q('.396')*Q('15.282') > (Q('11.1')-Q('6.282'))**2
    assert Q(9, 4)+Q(7, 16)+Q(7, 16)**3+Q(7, 48) < 3

    v, Y = fmpq_mpoly_ctx.get(("v", "Y")).gens()
    M = v+3+Y
    A = 14+Rat(43, 20)*v*(v+2)
    B = A+Rat(849, 500)*(2*v+3)
    n0, d0 = convergent(M+2, 1, A)
    n1, d1 = convergent(M*(M+2)+v, M, B)
    P = M*(n1*d0-n0*d1)-2*v*d0*d1
    assert P.degrees() == (10, 9)
    coeff = Poly([1, 1])
    rows = [Poly([]) for _ in range(10)]
    for (j, i), value in P.to_dict().items():
        rows[i] += value*7**j*coeff**(10-j)
    assert all(row[j] > 163 for row in rows for j in range(1, 11))
    q = Poly([row[0] for row in rows])
    assert q[5] < 0  # unsplit coefficient test fails
    right = q(Poly([16, 1]))
    left = sum((q[i]*Poly([0, 16])**i*coeff**(9-i)
                for i in range(10)), Poly([]))
    assert all(right[i] > 27*10**(9-i) for i in range(10))
    assert all(left[i] > 155*10**9 for i in range(10))

    def endpoint(j, x, seed):
        r = Q(seed)
        for i in range(j+3, j-1, -1):
            assert 17+2*i > r
            r = x/(17+2*i-r)
        return r

    a, b = Q(K[17], 100), Q(K[19]+1, 100)
    w = Q(25, 65)
    upper = (w*endpoint(25, b, 15)+(1-w)*endpoint(27, b, 15)
             - endpoint(26, a, 0)-Q(30, 65))
    assert upper < -Q(8, 1000)
    assert K[19]-K[17]-1 > 3000
    assert Q(K[19]+1-K[17], 1800) < Q(32, 19)
    print("PASS rational buckling threshold by three-level continued fractions "
          "and one bivariate polynomial.", flush=True)


def long_domains():
    """Constants for planar convex domains with diameter at least 8.5 widths."""
    pi = R.pi()
    xi, mu = R("1.199"), R("2.798")
    assert xi*xi.tanh() < 1 and pi/2 < mu < pi and -mu*mu.tan() > 1
    assert 4*(xi**2+mu**2) > 37
    b = R("4.73")
    assert b.cos()*b.cosh() < 1 and b > 3*pi/2 and b**4 > R("500.5")
    diameter = R(17)/2
    h, length = R(4)/5, diameter/5
    t = (h/length)**2
    for a, q in [(R(4)/3, R(16)/3), (R(5), R(41))]:
        assert (pi/h)**2*(3*q*t*t+8*a*t+16)/(3*a*t+4) < R("65.1")
    assert R("65.1")/37 < R("1.76")
    h, length = R("0.77"), R("0.23")*diameter
    assert 504/h**4 < R("4.32")*R("500.5")
    assert 504/h**4+1056/(h*length)**2+3960/length**4 < 2171
    assert R("4.32")*(R("500.5")+2*pi**4/diameter**2) > 2173
    # F_p(B) from sign changes of the clamped characteristic functions

    def sign(k, n, p):
        if p == 2:
            return R(k).bessel_j(n+1)
        k = R(k)
        return k.bessel_j(n)*k.bessel_i(n+1)+k.bessel_i(n)*k.bessel_j(n+1)
    for p, k0, k1, low in [(2, "3.832", "5.135", "1.79"),
                           (4, "3.197", "4.610", "4.32")]:
        assert sign("2.5", 0, p) > 0 and sign(k0, 0, p) < 0
        assert sign("3.9", 1, p) > 0 and sign(k1, 1, p) > 0
        assert (R(k1)/R(k0))**p > R(low)
    print("PASS constants for long planar convex domains.", flush=True)


def universal_bounds():
    """Certificates for the bounds valid on every bounded domain."""
    def poly(*terms):
        out = {}
        for q, n in terms:
            out[n] = out.get(n, 0)+Q(q)
        return out

    def mul(p, q):
        out = {}
        for i, a in p.items():
            for j, b in q.items():
                out[i+j] = out.get(i+j, 0)+a*b
        return out

    def add(*ps):
        out = {}
        for p in ps:
            for i, a in p.items():
                out[i] = out.get(i, 0)+a
        return {i: a for i, a in out.items() if a}

    # g=(ma+bz)/(m+z), e=da. Expand (13) from scratch.
    for d, mu, a, m, b, bound, target in [
            (2, '1.43', '.64', 8, '4.32', '.05', '1.8304'),
            (3, '1.68', '.69', 9, '4.58', '.12', '3.4776'),
            (4, '2', '.70', 9, '4.45', '.31', '5.6'),
            (5, '2.2', '.75', 10, '4.7', '.64', '8.25'),
            (6, '2.375', '.80', 11, '4.95', '.58', '11.4')]:
        a, b, mu = map(Q, (a, b, mu))
        den = poly((m, 0), (1, 1))
        num = poly((m*a, 0), (b, 1))
        left = add(mul(poly((1, 2), (-mu, 1), (-d*a, 0)), mul(den, den)),
                   mul(poly((d, 0)), mul(num, den)),
                   poly((2*m*(b-a), 1)), mul(poly((-1, 1)), mul(num, num)))
        assert set(left) == {1, 2, 3, 4} and left[4] == 1 and left[1] > 0
        assert left[2]-left[3]**2/4 > Q(bound)
        assert mu*d*a == Q(target) > d*(Q(d, 4)+Q(19, 50))
        if d <= 3:
            assert 1+(2*d+4)/Q(target) == {2: Q(768, 143), 3: Q(16847, 4347)}[d]

    # Cleared polynomial 2f/5-W in y=v-1.
    from flint import arb_poly
    v = arb_poly([1, 1])
    b = R(2).sqrt()
    num_w = v**4+2*b*v**3+13*v**2-2*b*v-10
    s = (R(8)/5)*v**4*(v+b)**2*(v*(v+1)-1) - num_w*(v+1)
    assert s[0] > 1 and s[1] > -3 and s[2] > 100
    assert s.degree() == 8 and all(s[i] > 0 for i in range(3, 9))
    # p^2 - d^2/4 - 19d/50 for d>=7, using p>=d/2.
    assert 7*(b-1-R(19)/50)+(b-1)**2-R(2)/5-R(4)/(25*49) > 0
    # Tanaka's cubic at s=x*d, b=19/50.
    x, b = Q(7, 25), Q(19, 50)
    t = Q(1, 4)-(Q(1, 2)+x)*b
    assert t < 0 and x**3+x*x/2+(1+b)*t < 0 and x*x+3*t < 0
    # buckling in the plane, sigma=2/3
    s = Q(2, 3)
    assert 2*(4+2*s)**2 == 32*s*(s+2) and Q(2)/(s*(s+2)) == Q(9, 8)
    # independent test on the disk, u=J_0(kr)-J_0(k) with J_1(k)=0.
    # G=k^2 J_0^2/2, N=J_0^2, I=k^2 int r^3 J_1(kr)^2 dr (all without 2 pi)
    k = R("3.8317059702075123156")
    n = 4000
    vals = [R(i)/n for i in range(n+1)]
    inner = sum((r**3*(k*r).bessel_j(1)**2 for r in vals[1:-1]), R(0))/n
    j2 = k.bessel_j(0)**2
    quotient = (8*k*k*j2/2-2*k*k*j2)/(k*k*k*k*inner)
    assert R("0.796") < quotient < R("1.125")
    print("PASS universal bounds 17/8, 768/143, 16847/4347 and cubic comparison. "
          f"Trial quotient on the disk {float(quotient):.4f}.", flush=True)


def hand_sum_bounds():
    """Repeat the eight rows of the hand proof using only rational arithmetic."""
    def discriminant(a, b, c, d):
        return 18*a*b*c*d-4*b**3*d+b*b*c*c-4*a*c**3-27*a*a*d*d

    rows = [
        (2, '3.85', '1', '-3.618', '3.563', '1.172'),
        (2, '3.85', '1.52', '-3.211', '3.185', '.751'),
        (2, '3.70', '1.52', '-3.18', '3.23', '.752'),
        (2, '3.70', '1.75', '-2.94', '3.01', '.58'),
        (3, '4.70', '1', '-4.3', '5.22', '.58'),
        (3, '4.70', '1.30', '-3.982', '4.77', '.427'),
        (3, '4.50', '1.30', '-3.934', '4.824', '.414'),
        (3, '4.50', '1.50', '-3.687', '4.495', '.319')]
    for i, (d, *params) in enumerate(rows):
        k, y, A, B, C = map(Q, params)
        T = Q('2.29') if d == 2 else Q('2.68')
        if i % 4 == 0:
            assert y == 1
        if i % 4 == 2:
            assert y == Q(rows[i-1][2])
        if i % 2:
            assert k == Q(rows[i-1][1]) and Q(rows[i-1][2]) < y < 2
        if i % 4 == 3:
            assert y*T > 4
        assert T*y-k*(y-1)-A-B-d*C >= Q('.001')
        assert 4*k*(A+B+C)-B**2 > Q('.08') and k > 0
        assert C >= Q('.319')
        assert discriminant(4*k, 2*B-16, 2*C+B+A-8+4*y, C) < -14
        u, v = 16+4*k-B, 8-4*y-A-C
        c0 = 16*k*(2-y)-v*v
        assert c0 >= Q('3.5104')
        assert discriminant(64*k, 16*k*(10-y)-u*u,
                            16*k*(8-2*y)-2*u*v, c0) < -10**6
        if i == 0:
            assert Q('2.25')*y < k*(y-1)+A+B+d*C
    print("PASS hand proof for the buckling sums 4.29 and 5.68.", flush=True)


def sum_every_dimension():
    """Exact polynomial identities in d and h=sqrt(2) for the hand proof."""
    from flint import fmpq_mpoly_ctx

    d, h = fmpq_mpoly_ctx.get(("d", "h")).gens()
    a, p, D = h-1, d+2, d*d+3*d-2
    V = [5*d**7+36*d**6+76*d**5+160*d**4+544*d**3-224*d**2-768*d+384,
         d**7+8*d**6+4*d**5-96*d**4-32*d**3-288*d**2-128*d+384]
    W = [11*d**7+66*d**6+124*d**5+64*d**4-32*d**3-32*d**2,
         31*d**7+206*d**6+484*d**5+576*d**4+544*d**3+288*d**2-128*d]
    for j in (0, 1):
        E = D-4*j*a*d
        U = E+a*d*d*(p-4*j)/2  # w=U/(pE)
        L = d*p*p*E             # common denominator of A, B and C
        C = 32*U
        B = 8*L+16*d*d*U-32*d*p*E
        A = 4*(D-4*a*d)*d*p*p-8*d*d*p*(D-E)-B-d*C
        # Compare the cubic with 4 kappa (g-1/d)^2 (g+w).
        assert 2*B-16*L == 32*d*d*U-64*d*p*E
        assert 2*C+B+A-8*L+4*D*d*p*p == 32*p*E-64*d*U
        # Independently expand 32 d L^2 H and check the printed decomposition.
        gap = 32*d*L*(A+B+C)-p*B*B
        rhs = 32*d*d*p*(V[j]+(17-12*h)*W[j])
        assert (3*gap-rhs) % (h*h-2) == 0
        for poly in (V[j], W[j]):
            assert all(c > 0 for c in poly.compose(d+4, h).coeffs())
            assert poly(4, 0) > 0
    assert 17**2 > 2*12**2
    for n, t in ((2, Q(229, 100)), (3, Q(268, 100))):
        assert (4-t)*(n*n+3*n-2) > 16*n*(Q(17, 12)-1)
    print("PASS buckling sums, exact polynomial proof for all d >= 4,"
          " and comparison in d = 2, 3.", flush=True)


def vibration_sum():
    """Complete the two quartic squares for the d+120/13 vibration sum."""
    from flint import fmpq as Rat
    from flint import fmpq_poly as Poly

    x = Poly([0, 1])
    p, q, h = Rat(2159, 2000), Rat(1201, 2500), Rat(719, 12500)
    k = Rat(13, 15)
    D = 1+h*x
    P = p*D+q*x
    assert P.derivative()*D-P*h == q
    F = (x*x-k*x-2)*D**2+2*P*D-x*P**2/2
    for j, poly in enumerate((F, F+4*q*x-2*k*x*D**2)):
        a = Rat((184, 398)[j], 1000)
        b = poly[3]/(2*h)
        E, L, C = (poly-(h*x*x+b*x+a)**2).coeffs()
        assert E == Rat((125144, 596)[j], 10**6)
        assert C > Rat((250000, 42)[j], 10**6)
        assert 4*C*E-L*L > Rat((160000, 26)[j], 10**9)
    assert 8/k == Rat(120, 13)
    print("PASS vibration sum d+120/13.", flush=True)


if __name__ == "__main__":
    small_orders()
    universal_bounds()
    hand_sum_bounds()
    sum_every_dimension()
    vibration_sum()
    vibration_tail()
    long_domains()
    exact_threshold()
    buckling_threshold()  # independent direct checks on the first 397 modes
    # The d=2 gap at n=3 is strictly below 3.1. A sign test that
    # accepted the stronger lower bound would be unsound.
    _, p, g = response(2, 0)
    _, q, h = response(2, 1)
    control = q-p+g(3)-(h(2)+h(4))/2
    assert control > 3 and control < R(31)/10
    print("Negative control passed. A lower bound of 3.1 fails at (2,3).")
    for start, end in [(11, 128), (129, 512), (513, 1024), (1025, 1104)]:
        best = min(certify(d) for d in range(start, end+1))
        print(f"PASS dimensions {start} through {end}. "
              f"Smallest displayed 4G {best[0]:.7f} at {best[1:]}", flush=True)
    certify(1105)
