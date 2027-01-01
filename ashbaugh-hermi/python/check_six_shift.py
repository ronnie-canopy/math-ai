"""For Lotfi Hermi. Candidate mean shift in dimension six."""
import sys
from fractions import Fraction as Q
from functools import lru_cache
from math import factorial

from check_four_multiplier import bernstein
from flint import arb as A
from flint import ctx

if not __debug__:
    raise RuntimeError("Enable assertions")
ctx.prec = int(sys.argv[1]) if len(sys.argv) > 1 else 160
pi = A.pi()
R = 106


def num(q):
    return A(q.numerator)/q.denominator


def multiplier(d, w, h):
    a = [1, -Q(8, 3), Q(16, 5), -Q(64, 35), Q(128, 315)]
    p = [w*(-h)**j/factorial(j) for j in range(28)]
    p[0] += 1-w
    b = p.copy()
    for j, g in enumerate(a):
        b[j] -= g/Q(4)**j
    assert b[0] == 0 and min(bernstein(b[1:], 0, 4)) > 0
    assert min(bernstein([-Q(4, d+3)]+p, 4, 12)) > 0
    assert 12*(1-w) > Q(4, d+3)


def spectrum6():
    out = []
    for l in range(R):
        nu = A(l)+2

        def positive(x):
            v = x.bessel_j(nu)
            assert v > 0 or v < 0, (x, nu, v)
            return v > 0
        lo = A(l)
        sign = True
        for h in range(2+l-l % 2, R+1, 2):
            hi = A(h)
            s = positive(hi)
            if s != sign:
                a, b = lo, hi
                for _ in range(38):
                    m = (a+b)/2
                    if positive(m) == sign:
                        a = m
                    else:
                        b = m
                if not out:
                    first = (a*a, b*b)
                out.append(((l+1)*(l+2)**2*(l+3)//12, a*a))
            sign, lo = s, hi
    return first, out


def cone(k):
    assert 5 <= k <= 8
    # Integrate polynomials against sin(theta)^q by recursion.

    q = k-2
    u = A(58)/100
    v = A(1)/10
    n = 360
    m = 600
    theta = [u.acos()*j/n for j in range(n+1)]
    co = [x.cos() for x in theta]
    si = [x.sin() for x in theta]

    def primitive(x, s, c):
        @lru_cache(None)
        def moment(i, j):
            if i >= 2:
                return moment(i-2, j)-moment(i-2, j+2)
            if i == 1:
                return s**(j+1)/(j+1)
            if j == 0:
                return x
            if j == 1:
                return 1-c
            return ((j-1)*moment(0, j-2)-s**(j-1)*c)/j
        mass = sum(a*b*moment(i+j, q) for i, a in enumerate([-u*v, v-u, 1])
                 for j, b in enumerate([-u*v, v-u, 1]))
        energy = 4*moment(2, q+2)+4*(v-u)*moment(1, q+2)+(v-u)**2*moment(0, q+2)
        return mass, energy
    totals = [primitive(*args) for args in zip(theta, si, co)]
    G, E = totals[-1]
    assert G > 0
    weights = [(totals[j+1][0]-totals[j][0])/G for j in range(n)]
    assert all(a > 0 for a in weights)

    def tail(t):
        # Upper bound on fraction of transverse sphere with first coordinate > t.
        if t >= 1:
            return A(0)
        if not t > -1 or not t < 1:
            return A(1)
        v = 1-t*t
        if k == 5:
            return (t.acos()-t*v.sqrt())/pi
        if k == 6:
            return (2-3*t+t**3)/4
        if k == 7:
            return (t.acos()-t*v.sqrt()*(1+2*v/3))/pi
        return (8-15*t+10*t**3-3*t**5)/16
    K = [A(1)]
    for i in range(1, m+1):
        psi = pi*i/(2*m)
        cp, sp = psi.cos(), psi.sin()
        if i == m:
            cp = A(0)
        total = A(0)
        for j in range(n):
            numerator = u-co[j]*cp
            if numerator > 0:
                prob = tail((numerator/(si[j+1]*sp)).lower())
            elif j > 0:
                prob = tail((numerator.lower()/(si[j]*sp)).lower())
            else:
                prob = A(1)
            total += weights[j]*prob
        K.append(total)
    return E/G, K


def fourth():
    # Same four-mode cap as in the dimension-five proof.
    from check_odd_multiplier import cone as cap4
    lam, K = cap4(4)
    assert len(K) == 301
    for j, v in enumerate(K):
        t = (pi*min(j+1, 300)/600).cos()
        assert v < (16+1154*t*t)/1000
    L = lam/3
    fk = A(81925)/100000
    beta = A(3045)/10000
    R4 = (L-fk*beta**(-A(1)/3))/(L-1)
    assert L > 1 and R4 < A(91292)/100000
    rho = A(899)/1000
    B = A(10322)/10000
    assert ((B-R4)/(B-rho)).sqrt() > A(946)/1000
    # Verify endpoint Y=sqrt(4-X^2) by interval subdivision.
    for i in range(2000):
        x = A(2*i+1)/2000
        y = (4-(x+A(1)/2000)**2).sqrt() if i < 1999 else A(0)
        gap = (A(i)/1000)*y-A(44)/100*(4-(A(i)/1000)**2)
        gap += A(178)/100*(A(min(abs(i-1130), abs(i+1-1130)))/1000)**2
        assert gap > 0, (i, gap)
    overlap = A(44)/100-A(178)/100*(1+(A(113)/100)**2-2*A(113)/100*A(946)/1000)
    mass = A(9)/1000
    assert overlap > 2*mass.sqrt()
    c = A(15)/100
    q = A(18)/100
    I = ((1-q*q).sqrt()-q*q.acos())/pi
    H = (q.acos()-q*(1-q*q).sqrt())/(2*pi)
    C = 3*c/(1-c)**3
    X = C*H*(1-c*c/3)**2
    Y = C*I*c*c/q
    L3 = (1+c/2)/(1-c)
    a1 = 3*((3+c)/2)**2
    var = 36/(5*(1-c))-a1
    W = 4-rho-3*B
    assert W > 0
    # Tangents at b^2=0 in the paper, independent of the older strip grid below.
    H0 = rho+L3*((4-rho)/3-rho)
    J = 3*(B-A(904)/1000)*(L3-1)
    D = 3*W/(4*B)*((A(1)/5).sqrt()+(2/(15*mass)).sqrt())
    P = (fk/H0)**3-A(1)/2+2*X/3-13*Y/12-D*var.sqrt()
    T = 3*(fk/H0)**3*J/H0-D*a1/(2*var.sqrt())
    assert P > A(54)/10000 and T > A(78)/1000 and 0 < Y and Y < A(214)/10000
    assert P-Y**2/(4*T) > A(39)/10000
    print('k=4 tangent lower bound', P-Y**2/(4*T), flush=True)
    slack = []
    for j in range(1400):
        lo = A(j)/10000
        hi = A(j+1)/10000
        centroid = (hi/(3*(B-A(904)/1000))).sqrt()
        strip = X-Y-Y*centroid-(X+Y/4)/3
        delta = 3*W/(4*B)*(var+a1*centroid**2).sqrt()*(
            (A(1)/5).sqrt()+(2/(15*mass)).sqrt())
        beta3 = A(1)/2+delta-strip
        E = rho+lo+L3*((4-rho)/3-rho-lo)
        g = (fk/E)**3-beta3
        assert strip > 0 and strip < A(1)/2 and E > 0 and g > A(4)/1000, (j, g)
        slack.append(float(g))
    print('k=4 strip argument minimum slack', min(slack), flush=True)


def run(d, w, h, k0):
    multiplier(d, w, h)
    w, h = num(w), num(h)
    p = A(d)/2
    volume = pi**p/(p+1).gamma()
    P1 = (2*pi)**2/volume**(2/p)
    (low, high), terms = spectrum6()
    print('roots', len(terms), 'first', float(low), float(high), flush=True)

    def target(k):
        return high+p/(p+1)*P1*(num(k)**(1/p)-1)
    P = P1*A(k0)**(1/p)
    c = A(8)/10
    z = P+c*P.sqrt()
    assert P.sqrt() > (p-A(1)/2)*c
    loss = w*d*(h/(pi*z)).sqrt()*(1-(d*d-1)*h/(12*z))
    assert loss > 0
    gap = z-z/(1+p)*(z/P)**p*(1-loss)-target(k0)
    print('high', d, k0, float(gap), flush=True)
    assert gap > 0

    for k in (2, 3):
        assert (low+(k-1)*2**(1/p)*low)/k > target(k)

    def trace(t):
        tail = (-3*t*R**2/4).exp()*volume/(pi*t)**p
        return sum(mu*(-t*v).exp() for mu, v in terms)+tail

    def base(x):
        u = 2/p
        s = 1+u
        return (-x).exp()-(-s*x).exp()*(1+x*u+(x*u)**2/2)+u*u*(s*x).gamma_upper(p+3)*x**(-p)*s**(-p-2)/2
    # k=4. Necessary conditions and a uniform bound on any shortfall.
    M = target(4)
    x = A(592)/100
    m = M-A(19)/1000
    B = 2**(1/p)*low
    a = 4-3*B/m

    def heat4(r, t):
        s = 1+2/p
        K = (s*x).gamma_upper(p+3)*x**(-p)*s**(-p-2)/2-(-s*x).exp()*x*x/2
        assert K > 0
        return 4*base(x)+K*(1-r)**2*4/3+(-x*r).exp()+3*(-x*(4-r)/3).exp()-4*(-x).exp()-trace(x/t)
    assert 0 < a and a < 1
    assert heat4(a, m) > 0
    rho = A(899)/1000
    assert heat4(rho, M) > A(14)/10**7
    assert 4-3*B/M < A(904)/1000
    assert B/M > A(10322)/10000 and low/M > A(81925)/100000
    assert 4-rho-2*B/M < A(1038)/1000
    print('k=4 heat margins', float(heat4(a, m)), float(heat4(rho, M)), flush=True)
    # Rational cap majorants. Numerators have denominator 10^6.
    pairs = {5: (11695, 1133571), 6: (7058, 1100407), 7: (4408, 1077237), 8: (2820, 1060588)}
    for k, xx, rho0 in [(5, 556, 895), (6, 528, 890), (7, 508, 900), (8, 490, 920)]:
        x = A(xx)/100
        rho = A(rho0)/1000
        y = (k-rho)/(k-1)
        assert y < 1+2/p
        gap = k*base(x)+(-rho*x).exp()+(k-1)*(-y*x).exp()-k*(-x).exp()-trace(x/target(k))
        assert gap > A(7)/10**7
        lam, K = cone(k)
        a, b = pairs[k]
        assert len(K) == 601
        for j, v in enumerate(K):
            t = (pi*min(j+1, 600)/1200).cos()
            assert v < (a+b*t*t)/10**6
        L = lam/(k-1)
        assert L > 1
        gain = low/target(k)*((a+A(b)/k)/10**6)**(-1/p)-(rho+(1-rho)*L)
        print('exception', k, float(gap), float(lam), float(gain), flush=True)
        assert gain > A(45)/10000

    def cover(start, end, q):
        x = num(q)
        f = base(x)
        assert f > 0

        @lru_cache(None)
        def node(k):
            t = x/target(k)
            g = (num(k)*f/trace(t)).log()
            assert g > 0, (k, g)
            return t, g

        def split(a, b, depth):
            assert depth < 32
            ta, ga = node(a)
            tb, gb = node(b)
            err = p*(ta/tb-1)**2/8
            if ga > err and gb > err:
                return [min(float(ga-err), float(gb-err))]
            m = (a+b)/2
            return split(a, m, depth+1)+split(m, b, depth+1)
        margins = split(Q(start), Q(end), 0)
        print('heat', start, end, 'nodes', len(margins)+1, 'log slack', min(margins), flush=True)
    cover(9, 60, Q(48, 10))
    cover(60, 500, Q(3))
    cover(500, k0, Q(2))


if __name__ == '__main__':
    fourth()
    run(6, Q(93, 100), Q(7, 10), 80000)
    print('PASS')
