"""Supplement to certify_shift.py. Run without -O. Pass --cells to replay the independent d=11 to 119 interval check."""
import sys
from concurrent.futures import ProcessPoolExecutor

import certify_shift as c
from flint import arb, ctx, fmpq

if not __debug__:
    raise RuntimeError("Assertions required")
ctx.prec = 160
pi = arb.pi()
c.PI, c.EE = pi, arb(1).exp()
c.BETA = pi*c.EE/6


def F(a, b=1):
    return arb(fmpq(a, b))


def zeros():
    low = c.airy()
    assert len(low) == 40
    for k, a in enumerate(low, 1):
        assert arb(a) < -arb.airy_ai_zero(k) < arb(a) + F(3, 10**9)
    c.airy_sum()
    count = 0
    for d in range(2, 13):
        for ell in range(30):
            nu = fmpq(2*ell+d-2, 2)
            lower = (pi**2*F(9, 16)+arb(nu)**2).sqrt()
            if nu > 0:
                qw = arb(nu)+arb(low[0])*arb(nu/2).root(3)
                if qw > lower:
                    lower = qw
            last = None
            for i, a in enumerate(c.enclosed(nu, lower)):
                b = a + F(1, 10**6)
                assert a > 2
                assert a < lower+3 if last is None else last < a and b-last+F(1, 10**6) < 9
                assert (-1)**i*a.bessel_j(arb(nu)) > 0 > (-1)**i*b.bessel_j(arb(nu))
                last = b
                count += 1
    print("Indexed Airy roots", len(low), "Bessel brackets including repeats", count)


def printed_bounds():
    """Codex. Independent Section 4 checks, including the current d >= 45 cut."""
    # Lemma 4.3. Reconstruct the Rayleigh sum from its recurrence and
    # integrate the squared divergence and field from radial moments.
    assert F(1424, 1000) > c.BETA
    low = [178, 246, 295, 322, 325, 302, 252, 174, 66]
    high = [66, 68, 70, 74, 78, 82, 87, 92, 98]
    for k in range(2, 11):
        d = F(k)
        p, n = d/2, d/2+1
        R2 = n.gamma()**(1/p)/pi
        sums = [None, 1/(4*p)]
        for j in range(2, 5):
            sums.append(sum(sums[i]*sums[j-i] for i in range(1, j))/(p+j-1))
        lam = 1/(sums[4].root(4)*R2)
        z, shift = F(78, 10)*d, F(1424, 1000)*d
        assert n*lam-p*z-shift > F(low[k-2], 10)
        a = (d+4)/9

        def square_integral(u, v, offset):
            return sum(t*d/(d+2*(offset+j)) for j, t in enumerate((u*u, 2*u*v, v*v)))
        div2 = square_integral(d*(1-a), (d+2)*a, 0)
        field2 = R2*square_integral(1-a, a, 1)
        psi = (div2+12*z*field2/(d+2))/d**2-1
        y = (1-shift/z)**n
        assert psi*(1/y-1) < F(high[k-2], 100)
    print("Lemma 4.3: all 18 printed small-dimension bounds passed")
    # Replay the middle proof using the actual gamma survival functions
    # and ball radii, with all angular lines and exterior joins.
    from certify_shift_endpoints import ROWS
    rows = [tuple(map(arb, line.split())) for line in ROWS.splitlines() if line.strip()]
    for k in range(11, 45):
        d = F(k)
        p, n, m = d/2, d/2+1, d/2+2
        R2 = n.gamma()**(1/p)/pi
        v = p-1
        C = F(1855, 1000)
        lam = (v+C*v.root(3))**2/R2
        B = F(1424, 1000)
        end = None
        for a, b, l, u, t, S, A, h, *_ in rows:
            if not a <= d <= b:
                continue
            if end is None:
                assert n*lam > d*(p*l+B)
            else:
                assert end == l
            end = u
            x = v+h*d
            y = x+C*x.root(3)
            slope = 2*y*(1+C/(3*x.root(3)**2))
            assert y*y-(slope-S*R2)**2/4 > R2*d*(A+S*h)
            assert pi*(2*(lam*R2).sqrt()+pi)/R2 > 53
            q = (-t*S).exp()
            T = ((4*pi*t)**p*(-t*A*d).exp()*(1+q) /
                 ((1-q)**(k-1)*(1-(-53*t).exp())))
            for w in (l, u):
                P = (t*w*d*m/n).gamma_upper(m+1, regularized=1)
                assert T*(1+1/n)**n < 2*P*(1-B/w)**n
        assert end is not None
        assert 2*d/(d+(d*d+48*end*d*R2/(d+2)).sqrt())+(1-B/end)**n > 1
    print("All 34 middle dimensions passed")
    d = F(45)
    E = ((pi*d).log()/d+1/(3*d*d)).exp()
    u0 = F(17, 2)
    assert 12*E*(1+u0/(3*d+6))*(u0/12).sinh()**2 < F(845, 100)
    base = 1-F(2).log()+(2*pi).log()/2+1/(12*(d/2+2))+F(1, 2)-F(3, 2).log()
    assert base < F(1325, 1000)
    v = F(3, 2)
    assert F(1325, 1000)+v.asinh()-v/(1+v*v).sqrt() < F(169, 100)
    assert F(2).sqrt()/12/(1+v*v).sqrt() < F(655, 10000)
    coef = F(1549, 100000)
    assert F(11, 400)-(1+F(3, 10)*(v+3/d))**2/180 > coef
    assert 169*coef > F(261, 100) and F(169, 100)+13*F(655, 10000) < F(255, 100)
    assert 26*coef > F(655, 10000)
    al = -arb.airy_ai_zero(1)
    shrink = ((1-1/d)**2/E).root(3)
    assert al*shrink > F(222, 100) and al < F(234, 100)
    assert shrink*(2*u0).root(3) > F(19, 10)
    ell = (F(901, 100)+(pi*d).log())/d
    assert ell < F(32, 100)
    peak = (4*F(156, 100)/F(68, 100)).sqrt()**3/2
    delta = F(16, 5)
    assert F(156, 100)*(2*peak).root(3)-F(68, 100)*peak/6 < delta
    assert d/2-1-delta > 18
    assert (delta**2+2*delta)/(d-1-2*delta) < F(45, 100)
    assert 2*((1+F(1, 36))/pi).sqrt() < F(6, 5)
    assert F(222, 600)*(26*d.sqrt()).root(3)-F(1, 4) > F(18, 10)
    assert d/(d-1)*F(13, 6)**2/6 < F(81, 100)
    for u, slack in [(u0, F(2, 100)), (13*d.sqrt(), F(1, 10))]:
        t = (2*u).root(3)
        h = u/6-F(148, 100)*t
        assert h < 0 or h > 0
        j = h**2/(d-1) if h > 0 else F(0)
        margin = (F(222, 100)*t-F(13, 10).log()-(8*pi*u).log()/2
                  - ell*u/6-F(6, 5)*u.sqrt()/d-F(169, 100)-F(655, 10000)*u/d.sqrt())
        assert margin > slack+F(45, 100) and margin > slack+j
    print("d>=45 printed bounds verified")


def replay(d):
    original = c.bound_E
    used = []

    def checked(dim, t, R2, f):
        assert t > 0 and f > 0 and dim >= 45
        w = (t/R2*(arb(f)*dim)**2).root(3)
        al = arb(c.airy()[0])
        assert al*w > F(3, 2)
        if not al*w > F(19, 10)*(al+F(1, 10**8)):
            used.append(float(w))
        return original(dim, t, R2, f)
    c.bound_E = checked
    try:
        _, counts, _ = c.dimension(d)
        return sum(counts.values()), used
    finally:
        c.bound_E = original


if __name__ == "__main__":
    zeros()
    printed_bounds()
    if "--cells" in sys.argv:
        with ProcessPoolExecutor(5) as pool:
            rows = list(pool.map(replay, range(11, 120), chunksize=3))
        ws = [w for _, values in rows for w in values]
        print(sum(n for n, _ in rows), "cells,", len(ws), "fallbacks in",
              sum(bool(v) for _, v in rows), "dimensions, approximate w range",
              (min(ws), max(ws)) if ws else None)
