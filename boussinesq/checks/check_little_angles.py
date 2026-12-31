"""Corner scaling for Little's monic polynomials. The finite comparison
uses the outer real roots only, without assuming any pole index. Also
check the inverse-cube locus by polynomial remainders, not root sums.
"""
from check_little_rows import orders
from flint import arb, ctx


def main():
    ctx.prec = 128
    a = 1/arb(6).root(3)
    b = arb(2).root(15)**7/arb(3).root(3)
    c = arb(2).root(15)/arb(3).root(3)
    assert (a*b/c**2).contains(1)
    assert (arb(2).root(3)*a*arb(3).root(3)).contains(1)
    old = None
    for n, p in orders(40):
        d = p.derivative()
        e = d.derivative()
        f = e.derivative()
        # log(P/(w-r))'''(r) = 2 sum_{s != r} (r-s)^(-3)
        if n <= 12:
            assert not (d*d*f.derivative()-2*d*e*f+e**3) % p
        if n not in (9, 10, 19, 20, 29, 30, 39, 40):
            continue
        roots = p.complex_roots()
        real = [z.real for z, m in roots if z.imag.is_zero()]
        assert len(real) == (n+1)//2
        top = max(real, key=float)
        assert sum(top > r for r in real) == len(real)-1
        if n % 10 == 0:
            scaled = (top-old)*(arb(n)/3).root(3)
            print(n, scaled)
            assert abs(scaled-1) < arb(1)/10
        old = top
    print("ALL PASS")


if __name__ == "__main__":
    main()
