"""One switch for every harmonic k and every width. Ball arithmetic.

Prepared for Lotfi Hermi. Derivation in notes/cosine-closed-form.md.
Wave period one, so harmonic k at time t is k periods with D in units sqrt(t/k).
Level n has E = (pi n/D)^2 and fourth-order energy coefficient (4E/D) T_n(D).
  same  : the closed form agrees with the matrix formula (test, not proof)
  near  : K < 0 for all k >= 1 when 4.17302 <= D <= 12
  far   : K < 0 for all k >= 1 when D >= 12
  small : for all k >= 4, K > 0 up to w = 10.7 and then w-derivative < 0 to 11.12
With certify_cosine_range.py three (k = 1,2,3) this gives one zero for each k.
"""
from concurrent.futures import ProcessPoolExecutor

from certify_cosine_range import PI, ball, errors, join, taylor
from flint import acb, arb

OM = 2*PI
ONE = acb(1)


def up(x):
    return arb(x.upper())


def low(x):
    return arb(x.lower())


def hull(a, b):
    return arb(a).union(arb(b))


def disk(r):
    """All complex numbers of modulus at most r."""
    r = up(r)
    return acb(arb(0, r), arb(0, r))


def T(E, D, s, u=None):
    """T for a level at energy E. s=+1 for n odd, -1 for n even.
    If u is given it encloses 1/D, D is a lower bound and exponentials are balls."""
    def q(l, s):
        m = acb(-E, OM*l).sqrt()
        if u is None:
            e = (-m*D).exp()
            me = m*D*e
        else:
            x = low(m.real)*D
            assert x > 1                      # x exp(-x) decreases
            e = disk((-x).exp())
            me = disk(up(abs(m))/low(m.real)*x*(-x).exp())
        C = (1+s*e)/(1-s*e)
        # derivative in E, using dm/dE = -1/(2m) and 2h = D
        return m*C, -(C-2*s*me/(1-s*e)**2)/(2*m)
    v = 1/D if u is None else u
    a, da = q(1, s)
    b, _ = q(2, -s)
    p, dp = a.real/2, da.real/2
    P4 = (a*a*b).real/8+E*a.real/4+OM*a.imag/8
    return P4+4*E*v*p*dp+3*p*p*v


def crude(E, D):
    """Bound for |T| at every energy, both parities, sides at least D.
    crude(E)/E^3.5 decreases in E."""
    def coth(l):
        return 1+4*(E+OM*l).sqrt()/(OM*l*D)      # 1+1/Re z, Re z = Re(m) D/2
    a = (E+OM).sqrt()*coth(1)
    b = (E+2*OM).sqrt()*coth(2)
    # |dq/dm| <= coth + |z|/(Re z)^2, and |dm/dE| <= 1/(2 sqrt(OM))
    da = (coth(1)+(E+OM).sqrt()*8*(E+OM)/(OM**2*D))/(2*OM.sqrt())
    return a*a*b/8+(E/4+OM/8)*a+E/D*a*da+3*a*a/(4*D)


def near_box(lo, hi):
    """True if sum over levels is negative for every k >= 1 and D in [lo, hi]."""
    D = hull(lo, hi)
    total, seen, n = arb(0), False, 0
    first = (PI/D)**2
    while True:
        n += 1
        E = (PI*n/D)**2
        if E > 40:
            break
        t = T(E, D, 1 if n % 2 else -1)
        if not t < 0:
            if n == 1:
                return False
            seen = True
        # weights relative to level one, E_n - E_1 = (n^2-1) E_1
        term = up(t*E*(-(n*n-1)*first).exp())
        if seen:
            term = arb(max(term, arb(0)))
        total += term
    # levels from n on: E^4.5 exp(-E) falls at least like exp(-0.88 E) for E >= 40
    x = arb(low(E))
    head = up(crude(x, arb(lo))*x*(-(x-up(first))).exp())
    ratio = (-arb('0.88')*(2*n+1)*low(first)).exp()
    total += head/(1-ratio)
    return bool(total < 0)


def near(job):
    a, b = job
    todo, count = [(a, b)], 0
    while todo:
        u, v = todo.pop()
        if near_box(u, v):
            count += 1
            continue
        if v-u < 1e-9:
            raise ArithmeticError((u, v))
        todo += [((u+v)/2, v), (u, (u+v)/2)]
    return count


def far():
    """D >= 12. Signs from boxes in E and u = 1/D."""
    D = arb(12)

    def scan(lo, hi, steps, uppers=4):
        worst = None
        for i in range(steps):
            E = hull(arb(lo)+(arb(hi)-lo)*i/steps, arb(lo)+(arb(hi)-lo)*(i+1)/steps)
            for j in range(uppers):
                u = hull(arb(j)/(12*uppers), arb(j+1)/(12*uppers))
                for s in (1, -1):
                    t = up(T(E, D, s, u))
                    worst = t if worst is None or t > worst else worst
        return worst
    assert scan(0, 5, 200) < 0                       # T < 0 for E <= 5
    core = scan(arb('.25'), arb('2.25'), 60)
    parts = [(5, scan(5, 12, 140)), (12, scan(12, 40, 280))]
    gap = PI/12                                      # spacing of x = sqrt(E)
    # Everything below is multiplied by the actual spacing pi/D <= gap.
    good = -core*(1-gap)*min(arb('.25')*(-arb('.25')).exp(), arb('2.25')*(-arb('2.25')).exp())
    # integral of x^2 exp(-x^2) past r, plus one term of the sum
    middle = arb(0)
    for e, tau in parts:
        r, g = arb(e).sqrt(), (-arb(e)).exp()
        middle += arb(max(tau, arb(0)))*(r*g/2+g/(4*r)+gap*e*g)
    c40 = crude(arb(40), D)*40*(-arb(40)).exp()
    tail = c40*(1/(arb('.88')*2*arb(40).sqrt())+gap)
    print('far   : T <=', core.str(4, radius=False), 'on [.25,2.25], T <=', *[t.str(4, radius=False) for _, t in parts],
          'past 5 and 12; good', good.str(4, radius=False), 'bad', (middle+tail).str(4, radius=False), flush=True)
    assert good > middle+tail


N, M = 128, 5


def levels(lo, hi):
    """Enclosures of A_n, B_n and their w-derivatives on [lo, hi]."""
    mid, rad = (lo+hi)/2, (hi-lo)/2*(1+1e-9)+1e-14
    out = []
    for n in range(1, M+1):
        c, b = taylor(n, N, arb(mid)), taylor(n, N, arb(mid, rad))
        eA, eB = errors(n, N)
        A, B = join(c[0], b[0], rad)+ball(eA), join(c[1], b[1], rad)+ball(eB)
        dA, dB = b[0][1], b[1][1]
        if lo > 6:                       # w d/dw at most triples the bounds
            dA, dB = dA+ball(3*eA/lo), dB+ball(3*eB/lo)
        out.append((A, B, dA, dB))
    return out


def rest(data, w, derivative):
    """Bound for |F-B_1| or |w(F-B_1)'| for every k >= 4 on w <= upper end."""
    al = 8*PI/up(w)
    A1, B1, dA1, dB1 = data[0]
    sq = sb = sd = sdd = sy = syb = syd = sydd = sDb = sDd = sdDd = arb(0)
    for n in range(2, M+2):
        y = al*(n*n-1)
        q = (-y).exp()
        if n <= M:
            A, B, dA, dB = data[n-1]
            d, b = up(abs(A-A1)), up(abs(B-B1))
            Dd, Db = up(abs(w*(dA-dA1))), up(abs(w*(dB-dB1)))
        else:
            # all remaining levels: |A|<=1/3, |B|<=1/10, w d/dw <= 3 times that
            q *= 2
            d, b, Dd, Db = arb(2)/3, arb(1)/5, arb(2), arb(1)
        sq += q
        sb += q*b
        sd += q*d
        sdd += q*d*d
        sy += q*y
        syb += q*y*b
        syd += q*y*d
        sydd += q*y*d*d
        sDb += q*Db
        sDd += q*Dd
        sdDd += q*d*Dd
    if not derivative:
        return up(sb+al/2*sdd)
    return up(sDb+syb+sb*sy+al/2*(sdd+2*sdDd+sydd+sdd*sy+sd**2+2*sd*(sDd+syd)+2*sd**2*sy))


def small(job):
    lo, hi, derivative = job
    todo, count = [(lo, hi)], 0
    while todo:
        u, v = todo.pop()
        data = levels(u, v)
        w = hull(u, v)
        if derivative:
            good = w*data[0][3]+rest(data, w, True) < 0
        else:
            good = data[0][1]-rest(data, w, False) > 0
        if good:
            count += 1
            continue
        if v-u < 1e-4:
            raise ArithmeticError((u, v, derivative))
        todo += [(u, (u+v)/2), ((u+v)/2, v)]
    return count


def same():
    for n in (1, 2, 3):
        for D in (2., 4., 6.):
            E = (PI*n/arb(D))**2
            closed = 4*E/D*T(E, arb(D), 1 if n % 2 else -1)
            w = 2*arb(D)**2/PI
            matrix = PI**2*arb(D)**10*(taylor(n, 256, w)[1][0]+ball(errors(n, 256)[1]))
            assert closed.overlaps(matrix), (n, D, closed, matrix)
    print('same  : closed form lies in the matrix enclosure at 9 points', flush=True)


if __name__ == '__main__':
    same()
    far()
    # the last end of `small` in w must pass the first D of `near`
    assert arb(11.12) > 2*arb(4.17302)**2/PI
    cuts = [4.17302, 4.1731, 4.175, 4.2, 4.4, 5., 6., 7., 8., 9., 10., 11., 12.]
    pieces = [(j*.5, min((j+1)*.5, 10.7), False) for j in range(22)]+[(10.7, 10.9, True), (10.9, 11.12, True)]
    with ProcessPoolExecutor(4) as pool:
        a = pool.map(near, list(zip(cuts, cuts[1:])))
        b = pool.map(small, pieces)
        print('near  : K < 0 for all k >= 1 on 4.17302 <= D <= 12,', sum(a), 'boxes', flush=True)
        print('small : for all k >= 4, one zero with w <= 11.12,', sum(b), 'boxes', flush=True)
