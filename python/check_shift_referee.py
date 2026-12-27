"""Supplement to certify_shift.py. Run without -O. Pass --cells for the full replay."""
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
F = lambda a,b=1: arb(fmpq(a,b))


def zeros():
    low = c.airy()
    assert len(low) == 40
    for k, a in enumerate(low, 1):
        assert arb(a) < -arb.airy_ai_zero(k) < arb(a) + F(3,10**9)
    c.airy_sum()
    count = 0
    for d in range(2,13):
        for ell in range(30):
            nu = fmpq(2*ell+d-2,2)
            lower = (pi**2*F(9,16)+arb(nu)**2).sqrt()
            if nu > 0:
                qw = arb(nu)+arb(low[0])*arb(nu/2).root(3)
                if qw > lower:
                    lower = qw
            last = None
            for i, a in enumerate(c.enclosed(nu,lower)):
                b = a + F(1,10**6)
                assert a > 2
                assert a < lower+3 if last is None else last < a and b-last+F(1,10**6) < 9
                assert (-1)**i*a.bessel_j(arb(nu)) > 0 > (-1)**i*b.bessel_j(arb(nu))
                last = b
                count += 1
    print("Indexed Airy roots", len(low), "Bessel brackets including repeats", count)


def printed_bounds():
    d = F(1000)
    root = d.sqrt()
    G = ((pi*d).log()/d+1/(3*d*d)).exp()
    assert 12*G*(1+4/(6*(d/2+1))) < F(1213,100)
    grid = [F(x,100) for x in (200,280,335,370,390,400)]
    for a,b in zip(grid,grid[1:]):
        assert 1-(-b/6).exp() < 1/((1+1/d)**2+F(1213,100)/a).sqrt()
    base = 1-F(2).log()+(2*pi).log()/2+F(1,12*502)+F(1,2)-F(3,2).log()
    assert base < F(13206,10000)
    al = -arb.airy_ai_zero(1)
    h = F(9966,10000)
    assert ((1-1/d)**2/G).root(3) > h
    for low,U,A,B,C in [(F(4),1,209,16,144),(root,5,568,117,189),(5*root,14,1146,674,261)]:
        gain = h*al*(2*low).root(3)-F(13,10).log()-(8*pi*low).log()/2
        s = 2*al*(2*U*root).root(3)/3
        assert d/2-1-s > 480
        losses = U*(F(901,100)+(pi*d).log())/(6*root)+F(6,5)*(U*root).sqrt()/d
        N = (d-1)/2
        need = F(13206,10000)+(F(2).sqrt()*U/12).asinh()
        assert gain > F(A,100) and need < F(C,100)
        for term in (U**2*d/(36*(d-1)), (s*s/2+s)/(N-s)):
            assert losses+term < F(B,100)
        print("U <=",U,"printed bounds verified")


def replay(d):
    original = c.bound_E
    used = []
    def checked(dim,t,R2,f):
        assert t > 0 and f > 0 and dim >= 45
        w = (t/R2*(arb(f)*dim)**2).root(3)
        al = arb(c.airy()[0])
        assert al*w > F(3,2)
        if not al*w > F(19,10)*(al+F(1,10**8)):
            used.append(float(w))
        return original(dim,t,R2,f)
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
            rows = list(pool.map(replay,range(2,1000),chunksize=3))
        ws = [w for _,values in rows for w in values]
        print(sum(n for n,_ in rows),"cells,",len(ws),"fallbacks in",
              sum(bool(v) for _,v in rows),"dimensions, approximate w range",
              (min(ws),max(ws)) if ws else None)
