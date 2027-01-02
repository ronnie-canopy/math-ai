"""Ball heat trace, adjacent dimensions 3 to 96. SciPy proposes, Arb verifies.

Run with no arguments for all pairs or pass one lower dimension.
See notes/heat-ball-extension.md for the gap and tail arguments.
"""
import math
import sys
from multiprocessing import Pool

import numpy as np
from flint import arb, arb_series, ctx
from scipy.optimize import brentq
from scipy.special import jv


def bessel_sign(twice, x):
    """Forward recurrence with integer rounding. See Section 6 for error propagation."""
    start = twice % 2
    if twice <= 8 or x < 80:
        result = x.bessel_j(twice / 2)
        assert abs(result) > 0
        return 1 if result > 0 else -1
    assert x.is_exact() and twice / 2 < x < 4096
    numerator, denominator = float(x).as_integer_ratio()
    # Recover the exact endpoints even when a bracket straddles a binade.
    if x != arb(numerator)/denominator:
        return direct_sign(twice, x)
    scale = 1 << 80

    def seed(order):
        value = scale*x.bessel_j(order)
        integer = int(value.mid().floor().unique_fmpz())
        assert abs(value-integer) < 2
        return integer

    u, v = seed(start/2), seed(1+start/2)
    for i in range(start+2, twice, 2):
        u, v = v, (i*denominator*v)//numerator-u
    assert abs(v) > 1 << 20
    return 1 if v > 0 else -1


def direct_sign(twice, x):
    with ctx.workprec(3*int(float(x))+200):
        value = x.bessel_j(twice / 2)
        assert abs(value) > 0
        return 1 if value > 0 else -1


def roots(job):
    twice, cutoff = job
    order = twice / 2
    grid = np.arange(order, cutoff + 80, 3.)
    values = jv(order, grid)
    indices = np.flatnonzero(np.signbit(values[1:]) != np.signbit(values[:-1]))
    ctx.prec = 135
    turn = ((arb(twice)/2)**2 - arb(1)/4).sqrt()
    prior, candidates = turn, []

    def no_missing(end, first):
        # Sturm on [prior,end] with the largest value of the oscillation coefficient.
        phase = (end-prior) * (1-(turn/end)**2).sqrt()
        assert phase < (arb("1.5") if first else 2)*arb.pi(), (job, end, phase)

    for i in indices:
        z = brentq(lambda x: jv(order, x), grid[i], grid[i+1])
        # The float and radius are dyadic, hence exact at every precision in use.
        rad = arb(2)**-33
        lo, hi = arb(z)-rad, arb(z)+rad
        assert lo > prior
        no_missing(hi, not candidates)
        assert bessel_sign(twice, lo)*bessel_sign(twice, hi) == -1, (twice, z)
        if lo > cutoff:
            return twice, candidates
        assert hi < cutoff
        prior = lo
        candidates.append(z)
    no_missing(arb(cutoff), not candidates)
    # After a root even one more requires phase >= pi. At the turn
    # the solution and slope are positive, hence the first needs >= pi/2.
    assert (cutoff-prior)*(1-(turn/cutoff)**2).sqrt() < (1 if candidates else arb(".5"))*arb.pi()
    return twice, candidates


def multiplicity(d, ell):
    return math.comb(d+ell-1, ell) - (math.comb(d+ell-3, ell-2) if ell >= 2 else 0)


def factor(d):
    a = arb(d)/2
    return (1+a).gamma()*(arb(48)/d**2)**a


def heat(d, spectrum, t):
    # Taylor expansion in log time at t, radius h. Neglecting large
    # eigenvalues is handled separately at each center.
    x = arb_series([0, 1])
    time = t*x.exp()
    power = (arb(d)/2)*x
    return factor(d)*t**(arb(d)/2)*sum(
        mult*(time*v+power).exp() for mult, v in spectrum)


def endpoint_divisor(lower):
    return 5 if lower >= 64 else 4 if lower >= 32 else 3


def windows(lower, upper):
    wide = lower >= 12
    left, radius = arb(1)/(400 if wide else 1000), arb("1.3")
    end = endpoint_divisor(lower)
    if lower >= 32:
        left, radius = arb(1)/(50 if lower >= 64 else 120), arb(1)
    while left < arb(upper)/end:
        if lower >= 32 and left < arb(".22"):
            h = arb(".18")
        elif left < arb(".22"):
            h = arb(".25" if wide else ".36")
        elif left < 1:
            h = arb(".08")
        elif left < 4:
            h = arb(".020")
        else:
            h = arb(".008")
        t = left*(h-arb(".001")).exp()
        assert t*(-h).exp() < left
        yield left, t, h, radius
        left = t*h.exp()
    assert left > arb(upper)/end


def cutoff(j, left):
    extra = 20+.7*j if j >= 32 else 22+j
    return math.ceil(j*math.sqrt((extra+10*float(left))/(9*float(left))))


def compare(d, left, t, h, radius, a, b):
    shift = 4*t/(d*(d+1))
    gap = b-a*(arb_series([0, 1]).exp()*shift).exp()
    assert gap.prec >= ctx.cap
    q = h/radius
    cauchy = sum(radius.cos()**(-arb(j)/2) for j in (d, d+1))*q**ctx.cap/(1-q)
    tail = (arb(2)**d)*(-9*left*cutoff(d, left)**2/d**2).exp()
    cauchy *= (shift*radius.exp()).exp()
    tail *= (shift*h.exp()).exp()
    margin = gap[0]-sum(abs(gap[k])*h**k for k in range(1, ctx.cap))
    margin -= cauchy+tail
    assert margin > arb("1e-30"), (d, left, t, margin, gap[0], cauchy, tail)
    return margin


def init_sums(roots_by_order, lower, upper):
    global isolated, segments
    ctx.prec, ctx.cap = 135, 32
    isolated = roots_by_order
    segments = list(windows(lower, upper))


def sum_dimension(j):
    stop = cutoff(j, segments[0][0])
    data = sorted((z, multiplicity(j, (twice-j+2)//2))
                  for twice in range(j-2, 2*(stop+1), 2) for z in isolated[twice])
    results = []
    for i, (left, t, _, _) in enumerate(segments):
        limit = cutoff(j, left)
        assert limit <= stop
        spectrum = []
        for z, mult in data:
            ball = arb(z, 2**-33)
            if ball > limit:
                break
            assert ball < limit
            spectrum.append((mult, -arb(12)*ball**2/j**2))
        if i == 0:
            print("Dimension", j, "cutoff", stop, "roots", len(spectrum), flush=True)
        poly = heat(j, spectrum, t)
        assert poly.prec >= ctx.cap
        # Verify that coefficient transport between processes only widens the balls.
        row = [poly[k].str(44, more=True) for k in range(ctx.cap)]
        assert all(arb(s).contains(poly[k]) for k, s in enumerate(row))
        results.append(row)
    return results


def run(dimensions):
    ctx.prec, ctx.cap = 135, 32
    lower, upper = dimensions[0], dimensions[-1]-1
    end = endpoint_divisor(lower)
    cover = list(windows(lower, upper))
    limits = {}
    for j in dimensions:
        stop = cutoff(j, cover[0][0])
        # Omitted orders have turning point above the cutoff.
        for twice in range(j-2, 2*(stop+1), 2):
            limits[twice] = max(stop, limits.get(twice, 0))
    with Pool(6) as pool:
        found = dict(pool.map(roots, limits.items(), chunksize=4))
    print("Isolated", sum(map(len, found.values())), "roots for", len(found), "orders", flush=True)
    print("Log intervals", len(cover), flush=True)
    previous = []
    with Pool(min(6, len(dimensions)), initializer=init_sums, initargs=(found, lower, upper)) as pool:
        for j, rows in zip(dimensions, pool.imap(sum_dimension, dimensions), strict=True):
            assert len(rows) == len(cover)
            current = [arb_series(row) for row in rows]
            if previous:
                margins = [compare(j-1, left, t, h, radius, previous[i], current[i])
                           for i, (left, t, h, radius) in enumerate(cover) if not left > arb(j-1)/end]
                print("PASS", j-1, j, len(margins), "smallest lower bound", min(margins, key=float), flush=True)
            previous = current


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    if len(sys.argv) > 1:
        index = int(sys.argv[1])
        assert 3 <= index <= 95
        run([index, index+1])
    else:
        run(range(3, 13))
        run(range(12, 33))
        run(range(32, 65))
        run(range(64, 97))
