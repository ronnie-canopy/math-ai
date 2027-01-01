"""The cheapest direction loses one coordinate at a time, for every k >= 4.

Prepared for Lotfi Hermi. Ball arithmetic. See notes/cosine-sequence.md.
At the zero of the fourth coefficient the sixth must be positive and the eighth
negative. This is checked one k at a time for 4 <= k < K, by the program for
k = 1,2,3, and then for all k >= K at once. Unit w = 2 k D^2/pi at unit time.
"""
from concurrent.futures import ProcessPoolExecutor

from certify_cosine_directions import cost
from certify_cosine_fast import higher
from certify_cosine_range import PI, F, ball
from flint import arb

K = 20
RAD = arb('3e-8')


def root(k):
    """Ordinary bisection for a center. The signs are certified afterwards."""
    lo, hi = 10.7, 11.0861345
    for _ in range(45):
        mid = (lo+hi)/2
        if F(mid, mid, 96, 6, harmonic=k).mid() > 0:
            lo = mid
        else:
            hi = mid
    return lo


def one(k):
    side = (PI*arb(root(k))/(2*k)).sqrt().mid()
    left, right = cost(side-RAD, k), cost(side+RAD, k)
    assert left[2] > 0 and right[2] < 0, f'{k} {left[2]} {right[2]}'
    sixth = eighth = None
    # the eighth coefficient shrinks like k^-7, so larger k need shorter pieces
    parts = 4 if k < 10 else 24 if k < 15 else 80
    for j in range(parts):
        middle = side+RAD*(2*j+1-parts)/parts
        box = cost(middle+ball(RAD/parts), k)
        assert box[3] > 0 and box[4] < 0, f'{k} {box[3]} {box[4]}'
        sixth = box[3] if sixth is None else sixth.union(box[3])
        eighth = box[4] if eighth is None else eighth.union(box[4])
    # text, since balls cannot be passed between processes
    return k, ((side+ball(RAD))*arb(k).sqrt()).str(9), sixth.str(4), eighth.str(3)


def uniform():
    """All k >= K on one short interval that contains all their zeros."""
    lo, hi = arb('11.0861336'), arb('11.0861350')

    def allowance(w, m):
        """Excited levels, divided by alpha, in the coefficient of force^m.
        On |force| = 2 every level moves by less than 0.115. Use
        |log(1+x)| <= 2|x| and Cauchy. This decreases in k."""
        alpha = 2*PI*K/w
        x = 2*(-alpha*(3-arb('0.23'))).exp()
        assert x < arb('0.01')
        return 2*x/(alpha*2**m)

    assert higher(lo)[1]-allowance(lo, 4) > 0
    assert higher(hi)[1]+allowance(hi, 4) < 0
    w = lo.union(hi)
    c = higher(w)
    assert c[2]-allowance(w, 6) > 0 and c[3]+allowance(w, 8) < 0, (w, c)


if __name__ == '__main__':
    uniform()
    print('all k >=', K, 'at once: sixth > 0, eighth < 0 at the zero', flush=True)
    with ProcessPoolExecutor(4) as pool:
        rows = list(pool.map(one, range(4, K)))
    print(' k   D sqrt(k/t) at the zero   sixth   eighth')
    for row in rows:
        print(*row)
