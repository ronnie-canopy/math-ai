"""Confirm the first Bessel zeros used by certify_gw.py for d = 2 to 634, without the Qu-Wong bound.

Follows the argument in notes/codex-heat-certificate.md. J is positive up to max(1, nu - 1).
Positive signs in steps of two then exclude a zero, because consecutive zeros differ by at least pi
(by more than 3 for order zero beyond 2). One sign change follows within a distance of three.
"""
from concurrent.futures import ProcessPoolExecutor

import certify_gw as g
from flint import arb, ctx


def one(d):
    nu = arb(d)/2-1
    z = g.first_zero(nu)
    n = float(nu.mid())
    ctx.prec = 200+4*int(n)
    lo = arb((z-arb("1e-9")).lower().mid())
    hi = arb((z+arb("1e-9")).upper().mid())
    x = arb(max(1.0, n-1)) if d > 2 else arb(2)
    while bool(x+2 < lo):
        assert bool(x.bessel_j(nu) > 0), d
        x = arb((x+2).mid())
    assert bool(x < lo) and bool(x.bessel_j(nu) > 0) and bool(lo.bessel_j(nu)
                                                              > 0) and bool(hi.bessel_j(nu) < 0) and bool(hi-x < 3), d
    return 1


if __name__ == "__main__":
    with ProcessPoolExecutor(6) as ex:
        n = sum(ex.map(one, range(2, 635), chunksize=20))
    assert n == 633
    print('first zeros confirmed', n, 'PASS')
