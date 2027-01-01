"""For Lotfi Hermi. Sharp mean shift in d=5 and upper range in d=3."""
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
R = 112


def num(q):
    return A(q.numerator)/q.denominator


def multiplier(d, w, h):
    a = [1, -Q(5, 3), 1, -Q(1, 7)] if d == 3 else [1, -Q(7, 3), Q(7, 3), -1, Q(1, 8)]
    p = [w*(-h)**j/factorial(j) for j in range(22)]
    p[0] += 1-w
    b = p.copy()
    for j, g in enumerate(a):
        b[j] -= g/Q(4)**j
    assert b[0] == 0 and min(bernstein(b[1:], 0, 4)) > Q(1, 500)
    assert min(bernstein([-Q(4, d+3)]+p, 4, 12)) > Q(1, 50)
    assert 12*(1-w) > Q(4, d+3)


def spectrum5():
    out = []
    for l in range(R):
        nu = A(l)+A(3)/2

        def positive(x):
            v = x.bessel_j(nu)
            assert v > 0 or v < 0
            return v > 0
        lo = A(0)
        sign = True
        for h in range(2, R+1, 2):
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
                out.append(((l+1)*(l+2)*(2*l+3)//6, a*a))
            sign, lo = s, hi
    return first, out


def cone(k):
    assert k in (4, 5)
    # Integrate polynomials against sin(theta)^q by recursion.
    # cos(theta)=s, g(s)=(s-3/5)(s+2/5) inside the cap.
    q = k-2
    u = A(3)/5
    v = A(2)/5
    n = 160
    m = 300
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
        if k == 4:
            return (1-t)/2
        return (t.acos()-t*(1-t*t).sqrt())/pi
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
    if d == 5:
        (low, high), terms = spectrum5()
        print('roots', len(terms), 'first', float(low), float(high), flush=True)
    else:
        low = high = pi*pi

    def target(k):
        return high+p/(p+1)*P1*(num(k)**(1/p)-1)
    P = P1*A(k0)**(1/p)
    c = A(7)/10
    z = P+c*P.sqrt()
    assert P.sqrt() > (p-A(1)/2)*c
    loss = w*d*(h/(pi*z)).sqrt()*(1-(d*d-1)*h/(12*z))
    assert loss > 0
    gap = z-z/(1+p)*(z/P)**p*(1-loss)-target(k0)
    print('high', d, k0, float(gap), flush=True)
    assert gap > 0
    if d == 3:
        return
    for k in (2, 3):
        assert (low+(k-1)*2**(1/p)*low)/k > target(k)

    def trace(t):
        tail = (-3*t*R**2/4).exp()*volume/(pi*t)**p
        return sum(mu*(-t*v).exp() for mu, v in terms)+tail

    def base(x):
        u = 2/p
        s = 1+u
        return (-x).exp()-(-s*x).exp()*(1+x*u+(x*u)**2/2)+u*u*(s*x).gamma_upper(p+3)*x**(-p)*s**(-p-2)/2
    for k, a, b in [(4, 16, 1154), (5, 9, 1113)]:
        x = A(9)/2
        rho = A(9)/10
        y = (k-rho)/(k-1)
        assert y < 1+2/p
        gap = k*base(x)+(-rho*x).exp()+(k-1)*(-y*x).exp()-k*(-x).exp()-trace(x/target(k))
        assert gap > 0
        lam, K = cone(k)
        assert len(K) == 301
        for j, v in enumerate(K):
            t = (pi*min(j+1, 300)/600).cos()
            assert v < (a+b*t*t)/1000
        L = lam/(k-1)
        assert L > 1
        gain = low/target(k)*((a+A(b)/k)/1000)**(-1/p)-(rho+(1-rho)*L)
        print('exception', k, float(gap), float(lam), float(gain), flush=True)
        assert gain > 0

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
    cover(6, 40, Q(4))
    cover(40, 200, Q(5, 2))
    cover(200, k0, Q(33, 20))


if __name__ == '__main__':
    run(3, Q(94, 100), Q(11, 25), 218)
    run(5, Q(93, 100), Q(5, 8), 10100)
    print('PASS')
