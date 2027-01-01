"""The cosine switch for a wave that runs over many periods.

Prepared for Lotfi Hermi. Ball arithmetic. See notes/cosine-fast.md.
Let w = 2 D^2/(pi T0) for the wave a*cos(2 pi s/T0). Over a long time only the
ground level counts, and the fourth-order cost has the sign of B_1(w). Checks:
  1. B_1 > 0 on (0, 11.086] and B_1 < 0 on [11.087, 40],
  2. B_1' < 0 between, so there is exactly one zero,
  3. at that zero the sixth coefficient is positive and the eighth negative.
Needs python-flint. Takes a few seconds.
"""
from certify_cosine_directions import branch
from certify_cosine_range import PI, ball, errors, join, taylor
from flint import arb


def B1(lo, hi, N):
    """Enclosure of B_1 on [lo, hi]."""
    mid, rad = (lo+hi)/2, (hi-lo)/2*(1+1e-9)+1e-14
    value = join(taylor(1, N, arb(mid))[1], taylor(1, N, arb(mid, rad))[1], rad)
    return value+ball(errors(1, N)[1])


def cover(lo, hi, sign, N, step):
    todo, x, count = [], lo, 0
    while x < hi:
        todo.append((x, min(x+step, hi)))
        x += step
    while todo:
        u, v = todo.pop()
        if sign*B1(u, v, N) > 0:
            count += 1
            continue
        assert v-u > 1e-6, (u, v)
        todo += [(u, (u+v)/2), ((u+v)/2, v)]
    print(f'B_1 has sign {sign:+d} on [{lo}, {hi}], {count} boxes', flush=True)


def higher(w):
    """Coefficients 2, 4, 6, 8 of the ground level, in units of the level spacing."""
    # One level only, so the logarithm undoes the exponential in branch().
    z = branch(arb(1), 1, w/(2*PI))
    c = [arb(0)]
    for m in range(1, 5):
        c.append(-z[m]-sum(p*c[p]*z[m-p] for p in range(1, m))/m)
    # Tail bound of the paper with alpha = 1 and circle radius 2.
    return [c[m]+ball(13*arb(36)/(arb(512)**7*arb(2)**(2*m-2))) for m in range(1, 5)]


if __name__ == '__main__':
    cover(0., 11., +1, 128, .25)
    cover(11., 11.086, +1, 256, .05)
    cover(11.087, 11.2, -1, 256, .05)
    cover(11.2, 40., -1, 256, .5)
    # Each term has at most three resolvents, and w d/dw does not increase the
    # modulus of an entry. So w times the derivative has at most 3 times the error.
    bracket = arb((11.086+11.087)/2, .00051)
    slope = taylor(1, 256, bracket)[1][1]+ball(3*errors(1, 256)[1]/11)
    assert slope < 0
    print("B_1' on the bracket lies between", slope.lower().str(4, radius=False), 'and',
          slope.upper().str(4, radius=False), flush=True)

    lo, hi = arb('11.0861342'), arb('11.0861344')
    left, right = higher(lo), higher(hi)
    assert left[1] > 0 and right[1] < 0
    both = higher(lo.union(hi))
    assert both[2] > 0 and both[3] < 0
    print('sixth', both[2].str(5), ' eighth', both[3].str(5))
    print('switch at D/sqrt(T0) =', (PI*lo/2).sqrt().union((PI*hi/2).sqrt()).str(10))
