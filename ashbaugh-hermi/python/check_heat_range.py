"""For Lotfi Hermi. Rigorous outer ranges via heat and resolvent bounds. Requires python-flint."""
import argparse
from fractions import Fraction as Q
from functools import lru_cache

from flint import arb as A
from flint import ctx

if not __debug__:
    raise RuntimeError("Enable assertions")
ctx.prec = 180
if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('precision', type=int, nargs='?', default=180)
    parser.add_argument('--adaptive', action='store_true',
                        help='choose the interpolation center from the endpoint gaps')
    args = parser.parse_args()
    ctx.prec = args.precision
pi = A.pi()
R = 72


def spectrum(d):
    # All roots below R. Sign checks on a mesh finer than the Sturm spacing.
    p = A(d)/2
    out = []
    for l in range(R):
        nu = p-1+l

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
                out.append((2*l+1 if d == 3 else (l+1)**2, a*a))
            sign, lo = s, hi
    return first, out


def number(q):
    return A(q.numerator)/q.denominator


def run(d, adaptive=False):
    p = A(d)/2
    volume = pi**p/(p+1).gamma()
    w = p/(p+1)*(2*pi)**2/volume**(2/p)
    (low, high), terms = spectrum(d)
    assert low > w
    print('dimension', d, 'roots', len(terms), 'first eigenvalue', float(low), float(high))

    def target(k):
        return high+w*(number(k)**(1/p)-1)
    for k in range(2, d):
        assert (low+(k-1)*2**(1/p)*low)/k > target(k)
    k0, c = (286, A(1)/2) if d == 3 else (2088, A(3)/5)
    P = w*(p+1)/p*A(k0)**(1/p)
    z = P+c*P.sqrt()
    mass = (12*z/(d+2)).sqrt()
    assert (p-A(1)/2)*c < P.sqrt()
    loss = d/(2*mass)*(1-(d*d-1)/(8*mass**2))
    gap = z-P/(1+p)*(z/P)**(1+p)*(1-loss)-target(k0)
    assert gap > A(1)/5000
    print('high', k0, 'gap', float(gap))

    def trace(t):
        # Split the exponent, use the free heat bound at t/4.
        tail = (-3*t*R**2/4).exp()*volume/(pi*t)**p
        return sum(mu*(-t*z).exp() for mu, z in terms)+tail

    def base(x):
        u = 2/p
        s = 1+u
        g = (s*x).gamma_upper(p+3)*x**(-p)*s**(-p-2)/2
        return (-x).exp()-(-s*x).exp()*(1+x*u+(x*u)**2/2)+u*u*g
    if d == 4:
        x = A(333)/100
        y = 2**(1/p)*low/target(4)
        assert 1 < y and y < A(4)/3
        gap = 4*base(x)+3*(-x*y).exp()+(-x*(4-3*y)).exp()-4*(-x).exp()-trace(x/target(4))
        assert gap > A(35)/10000
        print('k=4 gap', float(gap))

    def cover(start, end, q):
        x = number(q)
        bound = base(x)
        assert bound > 0

        @lru_cache(None)
        def node(k):
            t = x/target(k)
            gap = (number(k)*bound/trace(t)).log()
            assert gap > 0, (d, k, gap)
            return t, gap

        def split(a, b, depth):
            assert depth < 32
            ta, ga = node(a)
            tb, gb = node(b)
            err = p*(ta/tb-1)**2/8
            ea = eb = err
            if adaptive:
                # HeatRange.interval with center ta + r*(tb-ta).
                # The positive node gaps are lower bounds for the true gaps.
                r = ga.sqrt()/(ga.sqrt()+gb.sqrt())
                ea, eb = 4*err*r*r, 4*err*(1-r)**2
            if ga > ea and gb > eb:
                return [min(float(ga-ea), float(gb-eb))]
            c = (a+b)/2
            return split(a, c, depth+1)+split(c, b, depth+1)
        margins = split(Q(start), Q(end), 0)
        print(start, end, 'x', q, 'nodes', len(margins)+1, 'min log slack', min(margins),
              'end gap', float(number(end)*bound-trace(x/target(end))), flush=True)
    if d == 3:
        cover(3, 12, Q(12, 5))
        cover(12, 153, Q(11, 10))
    else:
        cover(5, 30, Q(3))
        cover(30, 1361, Q(281, 200))


if __name__ == '__main__':
    run(3, args.adaptive)
    run(4, args.adaptive)
    print('PASS')
