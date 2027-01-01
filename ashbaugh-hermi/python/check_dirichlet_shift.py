"""High-index range of the sharp mean shift from the Dirichlet resolvent bound.

For notes/claude-dirichlet-shift.md. Ball arithmetic (python-flint). With z = a + P_k the claim
M_k >= a + p P_k/(p+1) follows from z D(z) >= (p+1) a (Bernoulli), where
D(z) = 2d/(d+sqrt(d^2+48z/(d+2))) for sets with the volume of the unit ball.
The left side increases with z, so one index settles all larger ones.
"""
import sys

from flint import arb, ctx, fmpq

ctx.prec = int(sys.argv[1]) if len(sys.argv) > 1 else 160


def j2(d):
    """Enclose the square of the first positive zero of J_{d/2-1} by bisection with certified signs."""
    nu = arb(d)/2-1

    def J(x):
        return arb(x).bessel_j(nu)
    n = 1
    while not J(fmpq(n, 4)) < 0:   # steps of 1/4 are below the distance of zeros, which exceeds 2
        assert J(fmpq(n, 4)) > 0
        n += 1
    lo, hi = fmpq(n-1, 4), fmpq(n, 4)
    for _ in range(80):
        mid = (lo+hi)/2
        s = J(mid)
        if s > 0:
            lo = mid
        elif s < 0:
            hi = mid
        else:
            break
    return arb(lo).union(arb(hi))**2


def holds(d, k, lam):
    p = arb(d)/2
    w = arb.pi()**p/(p+1).gamma()
    P1 = (2*arb.pi())**2/w**(arb(4)/d)
    a = lam-p*P1/(p+1)
    z = a+P1*arb(k)**(arb(2)/d)
    left = 2*d*z/(d+(d*d+48*z/(d+2)).sqrt())
    return left > (p+1)*a, left < (p+1)*a


for d in range(2, 11):
    lam = j2(d)
    lo, hi = 1, 2
    while not holds(d, hi, lam)[0]:
        lo, hi = hi, 2*hi
    while hi-lo > 1:
        m = (lo+hi)//2
        if holds(d, m, lam)[0]:
            hi = m
        else:
            lo = m
    assert holds(d, hi, lam)[0] and holds(d, hi-1, lam)[1]
    print("d=%d: sharp shift for all k >= %d" % (d, hi))
print("PASS")
