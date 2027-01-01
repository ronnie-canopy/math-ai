"""Signs at the quartic zeros. See notes/cosine-sequence-referee.md."""
from math import factorial

from certify_cosine_directions import branch
from certify_cosine_range import PI, ball
from check_fast_wall import wall
from flint import acb, arb

LIMIT = 14


def estimate(k):
    # Only locate a candidate center. No sign conclusion relies on bisection.
    lo, hi = 10.7, 11.1
    for _ in range(43):
        w = arb((lo+hi)/2)
        alpha = 2*PI*k/w
        z = a = aa = b = arb(0)
        for n in range(1, 6):
            q = (-alpha*(n*n-1)).exp()
            s = acb(-n*n, w).sqrt()
            th = (s*PI/2).tanh()
            u = (s/th if n % 2 else s*th).real
            v = (8*n*n*u/PI-w*w/2)*(2/(PI*w*w))**2
            z += q
            a += q*v
            aa += q*v*v
            b += q*wall(n, w)
        if b/z-alpha*(aa/z-(a/z)**2)/2 > 0:
            lo = float(w)
        else:
            hi = float(w)
    return arb(lo)


def signs(w, k, group=False):
    # Divide the trace by its full ground multiplier before expanding.
    alpha = 2*PI*k/w
    assert alpha > arb('2.25')

    def envelope(x):
        return arb(0).union(x) if group else x
    g = branch(arb(1), 1, w/(2*PI), levels=True)
    z = arb(1)
    f = [arb(0)]*5   # coefficients of the remaining trace, divided by alpha
    h = [arb(0)]*5   # same coefficients without division
    for n in range(2, 6):
        q = (-alpha*(n*n-1)).exp()
        z += envelope(q)
        v = branch(arb(1), n, w/(2*PI), levels=True)
        delta = [x-y for x, y in zip(g, v)]
        power = [arb(1)]+[arb(0)]*4
        for j in range(1, 5):
            power = [sum((delta[l]*power[m-l] for l in range(1, m+1)), arb(0))
                     for m in range(5)]
            for m in range(j, 5):
                f[m] += envelope(q*alpha**(j-1))*power[m]/factorial(j)
                h[m] += envelope(q*alpha**j)*power[m]/factorial(j)
    tail = 2*(-31*alpha).exp()
    z += ball(tail)
    log = [arb(0)]
    for m in range(1, 5):
        f[m] += ball(tail/(alpha*4**m))
        h[m] += ball(tail/4**m)
        log.append((f[m]-sum(j*log[j]*h[m-j] for j in range(1, m))/m)/z)
    return [a-b for a, b in zip(g, log)]


if __name__ == '__main__':
    for k in range(4, LIMIT+1):
        c = estimate(k)
        r = arb('2e-7')
        w = (c-r).union(c+r)
        assert arb('10.7') < w < arb('11.12')
        left = signs(c-r, k, k == LIMIT)
        right = signs(c+r, k, k == LIMIT)
        a = signs(w, k, k == LIMIT)
        print(k, c.str(13), left[2], right[2], a[3], a[4], flush=True)
        assert left[2] > 0 and right[2] < 0
        assert a[3] > 0 and a[4] < 0
