"""Arb certificates for the unrelaxed and optimized shift tests.
See notes/dirichlet-legendre.md for monotonicity and the first-root bracket.
"""
from flint import arb, ctx, fmpq

# Dimension, first index for z=P+a, first index with optimized z
TABLE = [(2, 11, 11), (3, 40, 39), (4, 153, 150), (5, 622, 608), (6, 2639, 2581),
         (7, 11639, 11389), (8, 53137, 52033), (9, 250359, 245335), (10, 1214379, 1190832)]


def first_eigenvalue(d):
    nu = arb(d)/2-1
    lo = fmpq(1)
    assert arb(lo).bessel_j(nu) > 0
    for j in range(2, 25):
        val = arb(j).bessel_j(nu)
        if val < 0:
            hi = fmpq(j)
            break
        assert val > 0
        lo = fmpq(j)
    else:
        raise ArithmeticError("first zero not found")
    for _ in range(110):
        mid = (lo+hi)/2
        val = arb(mid).bessel_j(nu)
        if val > 0:
            lo = mid
        else:
            assert val < 0
            hi = mid
    return arb(lo).union(arb(hi))**2


def verify(d, direct, optimized):
    p = arb(d)/2
    n = p+1
    w = arb.pi()**p/n.gamma()
    P1 = (2*arb.pi())**2 / w**(2/p)
    a = first_eigenvalue(d)-p*P1/n
    assert a > 0

    def margin(k):
        P = P1*arb(k)**(1/p)
        z = P+a
        x = (1+48*z/(d*d*(d+2))).sqrt()
        return (P/z)**n-(x-1)/(x+1)

    assert margin(direct-1) < 0 and margin(direct) > 0

    def curve(x):
        z = (x*x-1)*d*d*(d+2)/48
        b = 1+1/(n*x)
        P = z*((x-1)*b/(x+1))**(1/p)
        return z-z/(n*b)-p*P/n-a, (P/P1)**p

    lo, hi = fmpq(1), fmpq(32)
    assert curve(arb(hi))[0] > 0
    for _ in range(75):
        mid = (lo+hi)/2
        diff, _ = curve(arb(mid))
        if diff > 0:
            hi = mid
        else:
            assert diff < 0
            lo = mid
    left, k_lo = curve(arb(lo))
    right, k_hi = curve(arb(hi))
    assert left < 0 and right > 0
    k = k_lo.union(k_hi)
    assert k > optimized-1 and k < optimized
    print(d, direct, optimized, k.str(16))


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Run without -O to enable interval assertions")
    ctx.prec = 192
    for row in TABLE:
        verify(*row)
    print("PASS")
