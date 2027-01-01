"""Codex. Check notes/bridge-referee.md with directed Arb enclosures."""
from fractions import Fraction as Q
from itertools import product

from flint import arb as A
from flint import ctx

if not __debug__:
    raise RuntimeError("Assertions required")
ctx.prec = 140
pi, e = A.pi(), A(1).exp()
B, c = A("1.424"), A("1.855")
assert pi*e/6 < B and A("2.338") > c*A(2).root(3)


def airy_check():
    # Fundamental solutions of y''=xy, indexed by initial degree i.
    def series(i, x, derivative, count):
        term = x**i
        total = Q(0)
        for k in range(count+1):
            j = 3*k+i
            total += term*j/x if derivative else term
            term *= x**3/((j+3)*(j+2))
        return total, term*(j+3)/x if derivative else term

    for derivative in (False, True):
        f, df = series(0, Q(4), derivative, 13)
        g, dg = series(1, Q(4), derivative, 13)
        assert Q(7289, 10000)*(g+2*dg) < f
        assert f+2*df < Q(7291, 10000)*g
    for x, sign in [(Q(-2338, 1000), 1), (Q(-2339, 1000), -1)]:
        f, df = series(0, x, False, 7)
        g, dg = series(1, x, False, 7)
        for b in [Q(7289, 10000), Q(7291, 10000)]:
            assert sign*(f-b*g) > abs(df)+b*abs(dg)
    theta = 2*A("2.338")**A("1.5")/3
    assert 5/(36*theta) < A(".059")
    upper = [2114, 580, 186, 66, 25, 10]
    for k, u in enumerate(upper, 1):
        x = (3*(theta+pi*k-A(".059"))/2).root(3)**2
        v = (-A(".9")*(x-A("2.339"))).exp()
        assert v < A(u)/10000
    tail = v/pi*(x.sqrt()/A(".9")+1/(2*x.sqrt()*A(".81")))
    assert tail < A(".0012") and sum(upper)+12 < 3000
    assert 1/(2*pi.sqrt()*A(".9")**A("1.5")) < A("1.3")*(
        -A("1.9")*A("2.339")*(1+(A(9)/19).log())).exp()
    print("Airy series and phase bounds passed")


def radius_factor(d):
    return ((pi*d).log()/d+1/(3*d*d)).exp()


def endpoint(d, z, t, offset):
    n = d/2+1
    m, nu = n+1, n-2
    x = nu+offset
    tau = t*2*pi*e/(d*radius_factor(d))
    y = x+c*x.root(3)
    slope = 2*y*(1+c/(3*x.root(3)**2))
    q = (-tau*slope).exp()
    g = nu+c*nu.root(3)
    rho = (-tau*pi*(2*g+pi)).exp()
    assert 0 < q < 1 and 0 < rho < 1
    logT = ((n-1)*(4*pi*t).log()-tau*(y*y-slope*offset)
            + (1+q).log()-(d-1)*(1-q).log()-(1-rho).log())
    r = t*z/n
    if r < 1:
        log2P = A(0)
    else:
        assert r > 1
        log2P = (A(2).log()-m*(r-1-r.log())-1/(12*m)
                 - (2*pi).log()/2-((1-1/r)*m.sqrt()/2).asinh())
    return log2P+n*(1-B*d/z).log()-n*(1+1/n).log()-logT


def middle(k):
    d = A(k)
    n = d/2+1
    nu = n-2
    R2 = radius_factor(d)*d/(2*pi*e)
    L = (nu+c*nu.root(3))**2/R2
    lo, mid = (n*L-B*d)/(n-1), 10*d
    hi = d*(A(".45")*d+A("3.7")) if k > 14 else mid
    assert B*d < lo < mid and (k <= 14 or hi > mid)
    high = 2*d/(d+(d*d+48*hi*R2/(d+2)).sqrt())+(1-B*d/hi)**n-1
    assert high > 0, (k, high)
    vals = [endpoint(d, z, A(".072"), A(".18")*d) for z in (lo, mid)]
    if k > 14:
        vals += [endpoint(d, z, A(".2")/d.sqrt(), 3*d/5-5) for z in (mid, hi)]
    assert all(v > 0 for v in vals), (k, vals)
    return high, vals


def large():
    d = A(45)
    E = radius_factor(d)
    u = A("8.5")
    assert 12*E*(1+u/(3*d+6))*(u/12).sinh()**2 < u
    assert A("2.338")*((1-1/d)**2/E).root(3) > A("2.22")
    assert ((1-1/d)**2/E*2*u).root(3) > A("1.9")
    loss = (A("9.01")+(pi*d).log())/d
    assert loss < A(".32")
    K = A("1.56")*A(2).root(3)
    assert 2*K/3*(2*K/A(".68")).sqrt() < A("3.2")
    assert (A("3.2")**2+A("6.4"))/(d-1-A("6.4")) < A(".45")
    assert 1-A(2).log()+(2*pi).log()/2+A(".5")-A("1.5").log()+1/(12*(d/2+2)) < A("1.325")
    a = A("1.5")
    assert a.asinh()-a/(1+a*a).sqrt() < A(".365")
    assert A(2).sqrt()/(12*(1+a*a).sqrt()) < A(".0655")
    assert A(".0275")-(1+A(".3")*(A("1.5")+3/d))**2/180 > A(".01549")
    assert A(".01549")*169 > A("1.69")+13*A(".0655")

    def margins(v):
        base = (A("2.22")*(2*v).root(3)-A("1.3").log()-(8*pi*v).log()/2
                - v*loss/6-A("1.2")*v.sqrt()/d-A("1.69")-A(".0655")*v/d.sqrt())
        h = v/6-A("1.48")*(2*v).root(3)
        assert h < 0 or h > 0
        return base-A(".45"), base-(h*h/(d-1) if h > 0 else 0)
    for v in (u, 13*d.sqrt()):
        vals = margins(v)
        assert all(w > 0 for w in vals)
        print("large dimension margins", *(float(w) for w in vals))


if __name__ == "__main__":
    airy_check()
    # Negative control: using the first time at the last endpoint fails.
    d44 = A(44)
    assert endpoint(d44, d44*A("23.5"), A(".072"), A(".18")*d44) < 0
    data = [middle(k) for k in range(11, 45)]
    vals = [x for _, row in data for x in row]
    print(len(vals), "heat comparisons; minimum log margin", min(map(float, vals)))
    print("minimum high margin", min(float(x) for x, _ in data))
    large()
    # Four triples on the six edges of K4. Exactly one or three violated signs.
    counts = [0]*5
    for a, b, c1, d, e1, f in product([-1, 1], repeat=6):
        counts[[a*b*c1, a*d*e1, b*d*f, -c1*e1*f].count(-1)] += 1
    assert counts == [0, 32, 0, 32, 0]
    print("parity counts", counts)
