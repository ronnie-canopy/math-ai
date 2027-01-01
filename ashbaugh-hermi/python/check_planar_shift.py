"""Prepared for Lotfi Hermi. Requires python-flint and scipy. Run without -O."""
from flint import arb, ctx, fmpq
from scipy.special import jn_zeros

if not __debug__:
    raise RuntimeError("Enable assertions")
ctx.prec = 180
pi = arb.pi()


def F(n, d=1):
    return arb(fmpq(n, d))


L, K = 56, 17


def disk():
    terms = []
    for ell in range(L):
        last = fmpq(max(2, ell))
        sign = 1
        for root in jn_zeros(ell, K):
            mid = round(root*10**8)
            a, b = fmpq(mid-1, 10**8), fmpq(mid+1, 10**8)
            assert last < a < b
            while a-last > 2:
                last += 2
                assert sign*arb(last).bessel_j(ell) > 0
            assert sign*arb(a).bessel_j(ell) > 0 > sign*arb(b).bessel_j(ell)
            if not terms:
                assert arb(b)**2 < F(57832, 10000)
            terms.append((1 if ell == 0 else 2, arb(a)**2))
            last, sign = b, -sign
    return terms


def trace(t, terms):
    # j_{l,k}^2 >= l^2 + pi^2 (k-1/4)^2
    radial = pi.sqrt()/(2*pi*t.sqrt()) + 1
    angular = 1 + (pi/t).sqrt()
    a = K+F(3, 4)
    tail = 2*radial*(-t*L**2).exp()/(1-(-2*t*L).exp())
    tail += angular*(-t*pi**2*a*a).exp()/(1-(-2*t*pi**2*a).exp())
    return sum(mu*(-t*v).exp() for mu, v in terms)+tail


def high(k):
    z = 4*k+F(k).sqrt()
    loss = F(7, 25)*2/(9+12*z).sqrt()+F(18, 25)*2/(3*z*pi).sqrt()*(1-1/(6*z))
    return z*z/(8*k)*loss-F(1, 8)


def run():
    for a, b in [(F(4, 3), F(3)), (F(3), F(4)), (F(4), F(26, 5))]:
        assert F(7, 25)*a/(1+a)+F(18, 25)*b*(-b).exp() > F(2, 9)+F(8, 135)/a
    a = F(26, 5)
    assert F(7, 25)*a/(1+a) > F(2, 9)+F(8, 135)/a
    sharp = F(37832, 10000)
    lower = F(336, 100)
    assert high(34) > sharp and high(27) > lower
    print("High corrections", float(high(27)), float(high(34)))
    terms = disk()
    for k in range(2, 27):
        x = F([172, 136, 119, 109, 102, 97, 94, 91, 89, 87, 85, 84, 83, 82, 81, 81, 80, 80, 79, 79][k-2] if k <= 21
              else 75, 100)
        M = 2*k+(sharp if k <= 21 else lower)
        gap = (-x).exp()+(-3*x).exp()*(F(1, 3)+4/(9*x))-trace(x/M, terms)/k
        assert gap > F(1, 10000)
        print(k, "heat gap", float(gap))
    for k in range(22, 34):
        x = F(71, 100)
        M = 2*k+sharp
        v = F(841, 10000)
        y = 3*x
        bound = (-x).exp()+(-y).exp()*(F(1, 3)+4/(9*x)+v*(1+y+y*y/2+y**3/6)/(9*x))
        gap = bound-trace(x/M, terms)/k
        print(k, "variance gap", float(gap))
        assert gap > 0


if __name__ == "__main__":
    run()
