"""Certify projected rows in three directions. Sorting uses floats only to
propose groups. Arb proves every separation and the conjugate obstruction.
"""
from math import isqrt

from flint import acb, arb, ctx, fmpz_poly


def orders(limit):
    x = fmpz_poly([0, 1])
    prev, q = x**0, x
    for n in range(1, limit+1):
        assert q.degree() == n*(n+1)//2
        yield n, q
        d = q.derivative()
        nxt, rem = divmod(x*q*q+3*(q*d.derivative()-d*d), prev)
        assert not rem
        prev, q = q, nxt


def verify(n, points, straight):
    omega = acb(-1, arb(3).sqrt())/2
    labels = [[] for _ in points]
    gap = arb(100)
    for rot in (1, omega, omega.conjugate()):
        p = [(z*rot).real for z in points]
        order = sorted(range(len(p)), key=lambda i: -float(p[i]))
        for j, i in enumerate(order):
            row = (isqrt(8*j+1)-1)//2
            labels[i].append(n-1-row)
            if j and j == row*(row+1)//2:
                upper = min((p[k].lower() for k in order[:j]), key=float)
                lower = max((p[k].upper() for k in order[j:]), key=float)
                cut = (upper+lower)/2
                if not upper > lower and straight and n == 37:
                    # Exactly two possible roots at the cut. Conjugation must
                    # exchange them, since the first is provably nonreal.
                    a, b = order[j-1:j+1]
                    assert all(p[k] > p[a] for k in order[:j-1])
                    assert all(p[k] < p[a] for k in order[j+1:])
                    assert j == 378 and rot == 1 and not points[a].imag.contains(0)
                    assert points[a].conjugate().overlaps(points[b])
                    print("split conjugates", j, points[a])
                    return None
                margin = arb(1)/2000 if straight else arb(1)/4
                assert all(p[k] > cut+margin for k in order[:j])
                assert all(p[k] < cut-margin for k in order[j:])
                gap = gap.min(upper-lower)
    assert all(sum(t) == n-1 for t in labels)
    assert len(set(map(tuple, labels))) == len(points)
    return float(gap)


def main():
    ctx.prec = 96
    for n, q in orders(40):
        roots = q.complex_roots()
        assert len(roots) == q.degree() and all(m == 1 for _, m in roots)
        z = [r for r, _ in roots]
        c = 1/(25*arb(n*n).root(3))
        assert all(2*c*abs(r) < 1 for r in z)
        warped = [r+c*r.conjugate()**2 for r in z]
        curved = verify(n, warped, False)
        straight = verify(n, z, True) if n <= 37 else "skipped"
        assert (straight is None) == (n == 37)
        print(n, straight, curved, flush=True)
    print("ALL PASS")


if __name__ == "__main__":
    main()
