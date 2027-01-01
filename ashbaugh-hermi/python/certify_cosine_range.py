"""Sign of the fourth-order cost of a*cos(2 pi s) at every side 0 < D <= 10, period one.

Prepared for Lotfi Hermi. Ball arithmetic. The formulas and tail bounds are in
notes/cosine-switch-review.md. With w = 2D^2/pi the sign is that of
  F(w) = <B> - (pi/w) Var(A),   weights exp(-(2 pi/w)(n^2-1)).
The program encloses F > 0 up to side 3.2973, F < 0 from 3.2974 to 10, and
F' < 0 between, so the sign changes exactly once in this range.
Needs python-flint. Usage: certify_cosine_range.py [low|mid|root|high|wide|all|three]
The three option covers k=1,2,3 outside the switch brackets up to D=4.
"""
import sys
from functools import lru_cache

from flint import arb, arb_mat, arb_series, ctx

if not __debug__:
    raise RuntimeError('Assertions required')
ctx.prec = 128
P = 8                       # Taylor terms in each box
ctx.cap = P
PI = arb.pi()


def ball(x):
    return arb(0, arb(x).upper())


@lru_cache(None)
def entries(N, odd):
    """X_ij for i of one parity (rows) and j of the other (columns)."""
    rows = range(2-odd, N+1, 2)
    cols = range(1+odd, N+1, 2)
    return arb_mat([[-8*i*j/(PI**2*(i*i-j*j)**2) for j in cols] for i in rows])


def errors(n, N):
    kappa = 1-arb(n*n)/(N*N)
    v = 8/(PI**2*kappa**2)
    n, N = arb(n), arb(N)
    eps = (arb(2)/9).sqrt()*v*n/kappa/(N**4*N.sqrt())
    eA = 2*v**2*n**2/(7*kappa)/N**7
    eC = v**2*n**2/(9*kappa**2)/N**9
    t0 = n**2/3+1
    t1 = t0+4/PI*(t0/3).sqrt()
    t2 = t0/3+4/PI*(t0/27).sqrt()
    eB = 2*eps*t2/N**2+eps**2/3+(t1/N**2)**2/(kappa*N**2)
    eB += eA/9+eps**2/3+eA*eps**2          # from A[g,g]
    eB += eA/18+eC/3+eA*eC                  # from A*c
    return eA, eB


def taylor(n, N, w):
    """Taylor coefficients at w (a ball is allowed) of A_n and B_n."""
    odd = n % 2
    js = range(1+odd, N+1, 2)
    xs = [-8*n*j/(PI**2*(n*n-j*j)**2) for j in js]
    # 1/(m-i(w+h)) = sum_l (i h)^l/(m-iw)^(l+1), split into real and imaginary parts
    re, im, gg = [], [], [arb(0)]*P
    a, c = [arb(0)]*P, [arb(0)]*P
    for x, j in zip(xs, js):
        m = n*n-j*j
        q = m*m+w*w
        base = (m/q, w/q)
        cur, r, s = base, [], []
        for _ in range(P):
            r.append(cur[0])
            s.append(cur[1])
            z = (cur[0]*base[0]-cur[1]*base[1], cur[0]*base[1]+cur[1]*base[0])
            cur = (-z[1], z[0])
        for l in range(P):
            a[l] += 2*x*x*r[l]
        re.append([x*t for t in r])
        im.append([x*t for t in s])
        R, S = arb_series(r), arb_series(s)
        sq = R*R-S*S
        inv = 1/arb_series([q, 2*w, 1])
        for l in range(P):
            gg[l] += 2*x*x*sq[l]
            c[l] += x*x*inv[l]
    X = entries(N, odd)
    hr, hi = X*arb_mat(re), X*arb_mat(im)
    A, C, G = arb_series(a), arb_series(c), arb_series(gg)
    B = -A*G-A*C
    for row, i in enumerate(range(2-odd, N+1, 2)):
        if i == n:
            continue
        m = n*n-i*i
        hR = arb_series([hr[row, l] for l in range(P)])
        hI = arb_series([hi[row, l] for l in range(P)])
        # zero frequency, then the pair +2,-2: resolvent 1/(m-2i(w+h))
        q = 1/arb_series([m*m+4*w*w, 8*w, 4])
        B += 4*hR*hR/m
        B += 2*q*((hR*hR-hI*hI)*m-2*hR*hI*arb_series([2*w, 2]))
    return A, B


def join(center, wide, radius):
    """Taylor enclosure on a box from the center, with the last term on the box."""
    h = arb(0, radius)
    total = wide[P-1]
    for l in reversed(range(P-1)):
        total = total*h+center[l]
    return total


def full(w, N, M, harmonic=1):
    al = 2*harmonic*PI/arb_series([w, 1])
    z = b = a = aa = arb_series([0])
    for n in range(1, M+1):
        A, B = taylor(n, N, w)
        q = (-al*(n*n-1)).exp()
        z, a, b, aa = z+q, a+q*A, b+q*B, aa+q*A*A
    return al, z, a, b, aa


def F(lo, hi, N, M, slope=False, harmonic=1):
    """Enclosure of F on [lo, hi], or of its derivative there."""
    # Widen the radius a little to cover rounding of the endpoints.
    mid, rad = arb((lo+hi)/2), (hi-lo)/2*(1+1e-9)+1e-14
    box = arb((lo+hi)/2, rad)

    def body(w):
        al, z, a, b, aa = full(w, N, M, harmonic)
        return b/z-al*(aa/z-(a/z)**2)/2
    main = body(box)[1] if slope else join(body(mid), body(box), rad)
    # errors: truncation at each level, and levels past M (|A|<=1/3, |B|<=1/10)
    al = 2*harmonic*PI/box
    tail = (-al*((M+1)**2-1)).exp()/(1-(-al*(2*M+3)).exp())
    err = tail*(arb(1)/5+al*arb(4)/9)
    for n in range(1, M+1):
        eA, eB = errors(n, N)
        # Var changes by at most 2*(2/3)*eA+eA^2 per unit weight
        err += (-al*(n*n-1)).exp()*(eB+al*(2*eA+eA**2)/2)
    # Cauchy on a complex disk of radius 1/10. The bounds there grow by less
    # than a factor 100 for w > 6, see the note.
    assert not slope or lo > 6
    return main+ball(1000*err if slope else err)


def low():
    """0 < w <= 1.05, that is alpha >= 5.98. Only n=1 matters."""
    N, steps = 64, 12
    al = 2*PI/arb('1.05')
    w2 = (-3*al).exp()/(1-(-5*al).exp())
    others = w2*(arb(1)/5+al*arb(4)/9)     # decreasing in alpha
    eA, eB = errors(1, N)
    least = None
    for s in range(steps):
        rad = 1.05/(2*steps)
        mid = (2*s+1)*rad
        value = join(taylor(1, N, arb(mid))[1], taylor(1, N, arb(mid, rad*1.0000001))[1], rad*1.0000001)
        value += ball(eB+others)
        assert value > 0, (s, value)
        least = value.lower() if least is None else min(least, value.lower())
    print('low  : F > 0 for 0 < w <= 1.05, smallest lower bound', least, flush=True)


def cover(name, lo, hi, sign, N, M, step, harmonic=1):
    todo, count, least = [], 0, None
    x = lo
    while x < hi:
        y = min(x+step, hi)
        todo.append((x, y))
        x = y
    todo.reverse()
    while todo:
        u, v = todo.pop()
        value = sign*F(u, v, N, M, harmonic=harmonic)
        if value > 0:
            count += 1
            least = value.lower() if least is None else min(least, value.lower())
        else:
            if v-u < 1e-7:
                raise ArithmeticError((name, u, v, value))
            mid = (u+v)/2
            todo += [(mid, v), (u, mid)]
    print(f'{name:5}: sign {sign:+d} on w in [{lo}, {hi}], {count} boxes, margin', least, flush=True)


# w = 2D^2/pi. Rational bounds for D = 3.2973, 3.2974 and 10.
W1, W2, W3 = 6.92147, 6.92184, 63.662
assert arb(W1) > 2*arb('3.2973')**2/PI and arb(W2) < 2*arb('3.2974')**2/PI and arb(W3) > 200/PI

if __name__ == '__main__':
    part = sys.argv[1] if len(sys.argv) > 1 else 'all'
    if part in ('low', 'all'):
        low()
    if part in ('mid', 'all'):
        cover('mid', 1.05, 6.8, +1, 64, 5, .25)
        cover('mid', 6.8, W1, +1, 256, 5, .06)
    if part in ('high', 'all'):
        cover('high', W2, 7.1, -1, 256, 5, .06)
        cover('high', 7.1, 12., -1, 128, 6, .25)
        cover('high', 12., 23., -1, 256, 9, .5)
    if part in ('root', 'all'):
        value = F(W1, W2, 256, 5, slope=True)
        assert value < 0
        print('root : dF/dw on the bracket', value, flush=True)
    if part in ('wide', 'all'):
        cover('wide', 23., 40., -1, 512, 14, 1.)
        cover('wide', 40., W3, -1, 512, 19, 1.)
    if part == 'three':
        # Codex extension. w = 2*k*D^2/pi. The low test uses the worst k=1.
        low()
        for k, left, right, u, v in [(1, '3.2973', '3.2974', W1, W2),
                                (2, '2.690', '2.691', 9.214, 9.219),
                                (3, '2.330', '2.335', 10.370, 10.411)]:
            assert 2*k*arb(left)**2/PI < arb(u) < arb(v) < 2*k*arb(right)**2/PI
            assert arb(10.19*k) > 32*k/PI
            cover(f'k={k}', 1.05, u-.12, 1, 96, 6, .3, k)
            cover(f'k={k}', u-.12, u, 1, 256, 6, .06, k)
            cover(f'k={k}', v, v+.12, -1, 256, 6, .06, k)
            cover(f'k={k}', v+.12, 10.19*k, -1, 160, 8, .4, k)
