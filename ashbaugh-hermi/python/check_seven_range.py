"""For Lotfi Hermi. Candidate mean shift in dimension seven, all indices."""
import sys
from fractions import Fraction as Q
from functools import lru_cache
from math import comb, factorial

from check_four_multiplier import bernstein
from flint import arb as A
from flint import ctx

if not __debug__:
    raise RuntimeError("Enable assertions")
ctx.prec = int(sys.argv[1]) if len(sys.argv) > 1 else 256
pi = A.pi()
R = 144


def num(q):
    return A(q.numerator)/q.denominator


def multiplier(d, w, h):
    assert d == 7
    a = [Q(1)]
    for j in range(1, 6):
        a.append(-a[-1]*Q(11-2*j, 2*j+1))
    p = [w*(-h)**j/factorial(j) for j in range(38)]
    p[0] += 1-w
    b = p.copy()
    for j, g in enumerate(a):
        b[j] -= g/Q(4)**j
    assert b[0] == 0 and min(bernstein(b[1:], 0, 4)) > 0
    assert min(bernstein([-Q(4, d+3)]+p, 4, 12)) > 0
    assert 12*(1-w) > Q(4, d+3)


def spectrum7():
    out = []
    for l in range(R):
        nu = A(l)+A(5)/2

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
                out.append((comb(l+6, 6)-comb(l+4, 6), a*a))
            sign, lo = s, hi
    return first, out


def cone(k):
    assert 5 <= k <= 13
    # Integrate polynomials against sin(theta)^q by recursion.

    q = k-2
    u = A({5: 58, 6: 56, 7: 54, 8: 53}.get(k, 52))/100
    v = A(1)/10
    n = {5: 600, 6: 300, 7: 300, 8: 1100}.get(k, 150)
    m = 2*n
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
        if k % 2:
            prob = t.acos()/pi
            density = 1/pi
            power = v.sqrt()
            start = 3
        else:
            prob = (1-t)/2
            density = A(1)/2
            power = v
            start = 4
        for i in range(start, k, 2):
            prob -= density*t*power/(i-2)
            density *= A(i-1)/(i-2)
            power *= v
        return prob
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


def run(d, w, h, k0):
    multiplier(d, w, h)
    w, h = num(w), num(h)
    p = A(d)/2
    volume = pi**p/(p+1).gamma()
    P1 = (2*pi)**2/volume**(2/p)
    (low, high), terms = spectrum7()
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
        assert (1+(k-1)*2**(1/p))*low/k > target(k)

    def trace(t):
        tail = (-3*t*R**2/4).exp()*volume/(pi*t)**p
        return sum(mu*(-t*v).exp() for mu, v in terms)+tail

    def base(x):
        u = 2/p
        s = 1+u
        return (-x).exp()-(-s*x).exp()*(1+x*u+(x*u)**2/2)+u*u*(s*x).gamma_upper(p+3)*x**(-p)*s**(-p-2)/2
    shift = low-p/(p+1)*P1
    assert shift > A(20574)/1000 and high-p/(p+1)*P1 < A(20575)/1000
    pairs = {5: (11372, 1130719), 6: (13107, 1127146), 7: (14958, 1124456),
           8: (12871, 1106632), 9: (13015, 1108328), 10: (9417, 1090043),
           11: (6913, 1075698), 12: (5132, 1064303), 13: (3847, 1055144)}
    for k, xx in enumerate([693, 668, 646, 631, 615, 600, 586, 573, 563, 553], 4):
        x = A(xx)/100
        M = target(k)-({4: 90, 5: 150, 6: 110, 7: 60}.get(k, 0))*A(1)/1000
        if k == 4:
            rho = 4-3*2**(1/p)*low/M
        else:
            lam, K = cone(k)
            a, b = pairs[k]
            m = len(K)-1
            for j, v in enumerate(K):
                t = (pi*min(j+1, m)/(2*m)).cos()
                assert v < (a+b*t*t)/10**6
            L = lam/(k-1)
            assert L > 1
            C = low/M*((a+A(b)/k)/10**6)**(-1/p)
            rho = (L-C)/(L-1)
        assert 0 < rho and rho < 1
        y = (k-rho)/(k-1)
        s = 1+2/p
        assert y < s
        V = (s*x).gamma_upper(p+3)*x**(-p)*s**(-p-2)/2-(-s*x).exp()*x*x/2
        assert V > 0
        gap = k*base(x)+(-rho*x).exp()+(k-1)*(-y*x).exp()-k*(-x).exp()+V*(1-rho)**2*k/(k-1)-trace(x/M)
        print('exception', k, float(rho), float(gap), flush=True)
        assert gap > 0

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
    cover(14, 30, Q(54, 10))
    cover(30, 300, Q(45, 10))
    cover(300, 5000, Q(3))
    cover(5000, k0, Q(2))


if __name__ == '__main__':
    run(7, Q(37, 40), Q(4, 5), 650000)
    print('PASS')
