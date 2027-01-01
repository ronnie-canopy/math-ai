"""Optional exact cross-check of the hand comparisons in the sharp box theorem."""
from fractions import Fraction as Q
from math import e, log

from check_boxes_referee import exp_hi, exp_lo

if not __debug__:
    raise RuntimeError("Enable assertions")

A = Q("12.81")
pi0, pi1 = Q("3.14159"), Q("3.14160")
e0, e1 = exp_lo(Q(1)), exp_hi(Q(1))
assert 3*pi1*e1/2 < A
assert (1+A/249)**249 < 1+A*249*251/3
assert exp_hi(1+(A-1)**2/422) < 4
assert exp_hi(Q(5, 8)+(A-Q(5, 8))**2/424) < Q(8, 3)
assert A**2/2*(Q(1, 208)-Q(1, 261))+Q(23, 40)*A/213 < Q(".115")
assert A**2/2*(Q(1, 209)-Q(1, 217)) < Q(".015")

# Factors are reconstructed from the allocation to each excitation.


def product(vectors):
    h = sum(p for p, v in vectors)
    factors = [Q(1)] * len(vectors[0][1])
    for p, v in vectors:
        for i, f in enumerate(v):
            factors[i] += p*Q(f*f-1, 3)
    c = Q(1)
    for f in factors:
        c *= f
    return c, h, len(factors)


def star(q, p):
    return [(p, [2]+[2 if i == l else 1 for i in range(q)]) for l in range(q)]


def disjoint(q, f, p):
    return [(p, [f if i == l else 1 for i in range(q)]*(2 if f == 2 else 1))
            for l in range(q)]


for rows in [[(Q(7, 8), [5])], [(1, [3, 2])], [(2, [2, 2, 2])],
             disjoint(3, 3, Q(5, 8)), disjoint(3, 2, 1), star(12, Q(1, 4))]:
    c, h, s = product(rows)
    assert c > exp_hi(h+Q(".65")+(A-h)**2/(2*(213-s)))

for rows in [[(Q(4, 5), [4])], disjoint(2, 3, Q(5, 8)), disjoint(2, 2, 1), star(4, Q(1, 2))]:
    c, h, s = product(rows)
    assert c > exp_hi(h+Q(".71"))

for rows in [[(Q(1, 2), v) for v in [[1, 2, 2], [2, 1, 2], [2, 2, 1]]],
             star(3, Q(1, 2)), [(Q(5, 8), [3, 1, 1]), (1, [1, 2, 2])], star(2, Q(2, 3))]:
    c, h, s = product(rows)
    assert c > exp_hi(h+(Q(".535") if h == Q(4, 3) else Q(".579")))


def envelope(d):
    # Bracket log(2d/e) by two inverse exponential tests.
    t = Q(round(10**7*log(2*d/e)), 10**7)
    l, r = t-Q(1, 10**7), t+Q(1, 10**7)
    assert exp_hi(l)*e1 < 2*d < exp_lo(r)*e0
    return 3*pi0*e0/2/exp_hi(r/(d-1)), 3*pi1*e1/2/exp_lo(l/(d-1))


assert envelope(213)[0] > Q("12.507")
assert A*(Q(1, 3*213)+Q(1, 213**2-1))/212 < Q(".0001")
for n, switch, low, high, left, right, margin in [
    (2, 273, "12.5614", "12.5624", ".004", ".001", ".356"),
    (3, 292, "12.5746", "12.5755", ".0009", ".004", ".451"),
    (4, 311, "12.5863", "12.5872", ".0013", ".003", ".546"),
]:
    q = n-2
    C, D = Q(8, 3)*Q(8, 5)**q, Q(5+3*q, 8)
    assert exp_hi(D+Q(margin)-Q(".001")) < C < exp_lo(D+Q(margin))
    for R in [Q(1), Q("1.061")]:  # linear weights
        w = Q(8, 5)*R-1
        m = Q(3, 8)*(Q(8, 3)*R-1-q*w)
        assert m > 0 and w > 0 and m+q*w == (1+q)*(R-1)+D
        assert product(star(q, w)+[(m, [3]+[1]*q)])[0] == C*R**(1+q)
    assert Q(low) < envelope(switch-1)[0]-Q(".0001")
    assert Q(high) > envelope(switch)[1]

    def ratio(d, x):
        return C*(1+(x-D)/d)**d/(1+x*((d+n)**2-1)/3)
    assert ratio(switch-1, Q(low)) > exp_hi(Q(left))
    assert ratio(switch, Q(high))*exp_hi(Q(right)) < 1
    print("PASS", n, switch)


def cube_test():
    """Optional floating checks of Section 8. No estimate in the proof uses these."""
    from mpmath import mp
    mp.dps = 55
    squares = [n*n for n in range(1, 10)]

    def trace(x):
        return sum(mp.exp(-x*i) for i in squares)

    def g(x):
        return -mp.log(2*mp.sqrt(x/mp.pi)*trace(x))

    u = mp.findroot(lambda x: x*mp.diff(g, x)-g(x), (2, 2.2))
    c = g(u)/u
    prob = [mp.exp(-u*i)/trace(u) for i in squares]
    mu = sum(i*p for i, p in zip(squares, prob))
    assert mp.almosteq(mu, c+1/(2*u))
    var, third, fourth = [sum((i-mu)**j*p for i, p in zip(squares, prob))
                          for j in (2, 3, 4)]
    fourth -= 3*var**2
    b = 1/mp.expm1(u)
    K = (1+b)/mp.sqrt(2*var)
    L = mp.log(K)/u

    def quadratic(z):
        return (mp.mpf(1)/6+(u*z+mp.log(K))**2-((b-z)**2+b*(1+b))/(2*var)
                + (fourth+4*third*(b-z))/(8*var**2)-5*third**2/(24*var**3))

    center = mp.diff(quadratic, 0)/(1/var-2*u*u)
    for label, val in zip(("u", "c", "mu", "L", "rate", "z*", "F(z*)/u"),
                          (u, c, mu, L, u*mu+mp.log(trace(u)), center, quadratic(center)/u)):
        print(label, mp.nstr(val, 15))

    def exact_count(d, excess):
        # Coefficients of P^d for P=sum t^(n^2-1), via P(P^d)'=dP'P^d.
        from math import isqrt
        steps = [n*n-1 for n in range(2, isqrt(excess+1)+1)]
        coeffs = [1]
        for j in range(1, excess+1):
            num = sum(((d+1)*s-j)*coeffs[j-s] for s in steps if s <= j)
            q, rem = divmod(num, j)
            assert rem == 0 and q >= 0
            coeffs.append(q)
        return sum(coeffs)

    def counts(d, levels, mesh):
        # Integrate the generating function on |t|=exp(-u) near each of
        # 0, +/-2pi/3. The rare n=3 makes the latter two peaks important.
        scale = mp.sqrt(var*d)
        total = [mp.mpf(0)]*len(levels)
        for peak in (-1, 0, 1):
            for j in range(-14*mesh, 14*mesh+1):
                t = 2*mp.pi*peak/3+j/(mesh*scale)
                w = mp.exp(-u+1j*t)
                phi = sum(w**i for i in squares)/trace(u)
                factor = phi**d/(1-w)
                for i, level in enumerate(levels):
                    total[i] += (factor*mp.exp(-1j*t*level)).real
        return [u*m+d*mp.log(trace(u))+mp.log(a/(mesh*scale*2*mp.pi))
                for m, a in zip(levels, total)]

    for d in (100000, 10**9, 10**10):
        mid = int(mp.nint(d*mu+center))
        levels = list(range(mid-2, mid+3))
        logcounts = counts(d, levels, 4)
        check = counts(d, levels, 6)
        assert max(abs(x-y) for x, y in zip(logcounts, check)) < mp.mpf("1e-25")
        if d == 100000:
            for level, a in zip(levels, logcounts):
                assert abs(mp.log(exact_count(d, level-d))-a) < mp.mpf("1e-25")
            print("Exact counts agree at five levels in dimension", d)
        # Recover the Weyl term from its definition, without Stirling.
        p = mp.mpf(d)/2
        obs = []
        for level, logk in zip(levels, logcounts):
            weyl = 4/mp.pi*mp.exp((mp.loggamma(1+p)+logk)/p)
            obs.append(((level-weyl)/d-c+L/d)*d*d)
        best = obs.index(min(obs))
        err = max(abs(a+quadratic(m-d*mu)/u) for a, m in zip(obs, levels))
        print("d", d, "local best minus predicted level", best-2,
              "max error after scaling by d^2", mp.nstr(err, 9))
        if d >= 10**9:
            assert best == 2 and err < mp.mpf("0.001")


def certified_cube():
    """Global minima for the cube in Section 8. The proof excludes all higher levels."""
    from math import isqrt

    from flint import arb, ctx
    ctx.prec = 192

    def data(x):
        # For x >= 1.5 the omitted zeroth and second moments after n=11
        # are less than 2*144*exp(-216).
        z = s = arb(0, '1e-89')
        for n in range(1, 12):
            w = (-x*n*n).exp()
            z += w
            s += n*n*w
        g = -(2*(x/arb.pi()).sqrt()*z).log()
        return g, x*s/z-arb(1)/2-g

    lo, hi = arb(2), arb('2.1')
    assert data(lo)[1] < 0 < data(hi)[1]
    for _ in range(145):
        x = (hi+lo)/2
        h = data(x)[1]
        if h > 0:
            hi = x
        else:
            assert h < 0
            lo = x
    u = lo.union(hi)
    c = data(u)[0]/u
    assert arb('0.76494445') < c < arb('0.76494447')
    for x, margin in [('1.5', '0.018'), ('2.05', '0.00002')]:
        assert data(arb(x))[0]-arb(x)*c > arb(margin)
    print('Certified u, c', u, c, flush=True)
    # Central moments under the tilted law. The same tail with n^6
    # weights is less than 2*12^6*exp(-216).
    mu = c+1/(2*u)
    prob = [(-u*n*n).exp() for n in range(1, 12)]
    z = sum(prob)+arb(0, '1e-89')
    var, third = [(sum(w*(n*n-mu)**i for n, w in enumerate(prob, 1))
                   + arb(0, '1e-85'))/z for i in (2, 3)]
    assert arb('6.16e-8') < prob[2]/z < arb('6.18e-8')
    logK = -((1-(-u).exp())*(2*var).sqrt()).log()
    L3 = (3/((1-(-3*u).exp())*(2*var).sqrt())).log()/u
    center = (2*u*logK+1/(u.expm1()*var)-third/(2*var**2))/(1/var-2*u*u)
    print("Spacing three and center", L3, center)

    def scan(d, cutoff=None):
        stop = d//(10 if d < 10000 else 100)
        steps = [n*n-1 for n in range(2, 1+(isqrt(stop+1) if cutoff is None else cutoff))]
        size = steps[-1]+1
        a = [0]*size
        a[0] = 1
        k = 1
        if cutoff:
            assert cutoff == 9 and 100*stop <= d
            # All missing summands together are below 10^-50 of a_j.
            assert 2*sum(s for s in range(99, 102))*10**50 < 299**29
            swell = arb(1, '1e-49')
        p = arb(d)/2
        gamma = (1+p).lgamma()
        peak = arb(0)
        index = None
        for j in range(stop+1):
            if j:
                num = sum(((d+1)*s-j)*a[(j-s) % size] for s in steps if s <= j)
                if cutoff:
                    v = arb(num)*swell/j
                else:
                    v, rem = divmod(num, j)
                    assert rem == 0
                a[j % size] = v
                k += v
            gain = 4/arb.pi()*((gamma+arb(k).log())/p).exp()-j-d*(1-c)
            if gain > peak:
                peak, index = gain, j
            else:
                assert gain < peak
        assert peak > 0
        offset = index-d*(mu-1)-center
        print(d, index, peak, "offset", offset, flush=True)
        if d == 10**7:
            assert arb('-4.14') < offset < arb('-4.13')
        return index, peak

    # Compare the truncated recurrence against the full integer recurrence
    # at an overlapping dimension. A one-level test would miss the minimum.
    a, b = scan(10000)
    i, v = scan(10000, 9)
    assert a == i and b.overlaps(v)
    cases = [(1000, 3, '1.322223'), (2000, 9, '1.329522'), (4000, 21, '1.333122'),
           (10**6, 5928, '1.308875'), (10**7, 59295, '1.092187'),
           (3*10**7, 177899, '0.908108'), (5*10**7, 296501, '0.875827'),
           (10**8, 593004, '0.869078')]
    for d, level, value in cases:
        i, v = scan(d, 9 if d >= 10**6 else None)
        assert i == level and abs(v-arb(value)) < arb('0.0000005')


if __name__ == "__main__":
    import sys
    if "--cube" in sys.argv:
        cube_test()
    if "--certify-cube" in sys.argv:
        certified_cube()
