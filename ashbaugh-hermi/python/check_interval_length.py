"""Certified part of notes/interval-length.md. Requires python-flint.
For Lotfi Hermi. Put alpha = pi^2 t/D^2 and kappa = nu t, so an interval has response R(alpha, kappa).
This checks that alpha d/dalpha log R > 0 for 0 < alpha <= 2 and kappa >= 2 pi.
The variable om is kappa/alpha. The range alpha >= 2 has a hand proof in moving-domains.
Every comparison is between Arb enclosures. The tail bounds are derived in the note.
"""
import sys

from flint import acb, arb, ctx

if not __debug__:
    raise RuntimeError("The certificate needs assertions enabled")
if __name__ == '__main__':
    ctx.prec = int(sys.argv[1]) if len(sys.argv) > 1 else 64
PI = arb.pi()
I = acb(0, 1)
A0, A1, K1 = arb('0.1'), arb(2), arb(50)


def hull(a, b):
    m, r = (a+b)/2, (b-a)/2
    return arb(m.mid(), r.upper()+m.rad().upper())


def cutoff(low):
    m = 10
    while not low*(m*m) > 60:
        m += 1
    return m


def tail(low, m):
    """Bound for the sum of i^8 exp(-alpha(i^2-1)) over i > m, by a geometric series of ratio 1/2."""
    n = m+1
    assert (arb(n+1)/n)**8*(-low*(2*n+1)).exp() < arb('0.5')
    return 2*arb(n)**8*(-low*(n*n-1)).exp()


def pm(b):
    return arb(0, b.upper())


def errors(u2, kappa, z):
    """Relative errors from q in the term i and in its alpha derivative."""
    q = (-z).exp()
    e0 = 2*(2+2*u2/kappa)*q/(1-q)
    e1 = 2*q/(1-q)+2*(1+2*u2/kappa)*z*q/(1-q)**2
    return e0, e1


def small(limit=A0, k=2*PI, *, jensen=False):
    """0 < alpha <= 1/10 and kappa >= 2 pi. Cells in u = i sqrt(alpha)."""
    # The additional referee run takes limit=1/200 and k=1.
    h, w = limit.sqrt(), arb('0.05')
    s0 = s1 = arb(0)
    for n in range(160):
        a, b = w*n, w*(n+1)
        z = PI*k/(2*limit*(2*b*b+k)).sqrt()
        assert z > 1
        e0, e1 = errors(b*b, k, z)
        c = (w+h)*b*b*(-a*a).exp()
        s0 += c*e0
        s1 += c*(e1+b*b*e0)
    eps = arb('1e-10')               # u >= 8 and the theta tails
    mass = PI.sqrt()/4-eps
    s0, s1 = (s0+eps)/mass, (s1+eps)/mass
    top = arb('1.5')+eps
    assert s0 < 1
    err = (s1+(1+top)*s0)/(1-s0)
    theta = top/(top*top+k*k).sqrt() if jensen else top/k
    margin = (1-theta)/2-2*eps-err
    assert margin > 0
    return margin, err


def large_kappa(n=1200):
    """1/10 <= alpha <= 2 and kappa >= 50. One dimensional boxes."""
    worst = None
    for j in range(n):
        lo, hi = A0+(A1-A0)*j/n, A0+(A1-A0)*(j+1)/n
        alpha, m = hull(lo, hi), cutoff(lo)
        t = pm(tail(lo, m))
        z0 = z2 = z4 = s0 = s1 = arb(0)
        for i in range(1, m+1):
            e, u2 = (-alpha*(i*i-1)).exp(), alpha*i*i
            om = K1/hi
            z = PI*om/(2*(2*i*i+om)).sqrt()
            assert z > 1
            e0, e1 = errors(u2, K1, z)
            z0, z2, z4 = z0+e, z2+e*i**2, z4+e*i**4
            s0, s1 = s0+e*i**2*e0, s1+e*i**2*(e1+u2*e0)
        z0, z2, z4, s0, s1 = z0+t, z2+t, z4+t, s0+t, s1+t
        top, mean = alpha*z4/z2, alpha*z2/z0
        s0, s1 = abs(s0/z2), abs(s1/z2)
        assert s0 < 1
        err = (s1+(1+top)*s0)/(1-s0)
        margin = arb('1.5')-top/(2*K1)-top+mean-err
        assert margin > 0, (j, margin)
        worst = margin.lower() if worst is None else min(worst, margin.lower())
    return worst


def slope(alo, ahi, kl, kh):
    """Enclosure of alpha d/dalpha log R at fixed kappa on a box, from the closed form."""
    alpha, om = hull(alo, ahi), hull(kl/ahi, kh/alo)
    m = cutoff(alo)
    t = pm(tail(alo, m))
    z0 = z2 = n0 = n1 = arb(0)
    for i in range(1, m+1):
        a = acb(i*i, om).sqrt()
        q = (I*PI*a).exp()*(-1)**i
        d = 1+q
        g = (1-q)/d
        y = (-I*a*g).real
        dy = (-om*g/(2*a)+I*PI*om*q/(d*d)).real
        e = (-alpha*(i*i-1)).exp()
        z0, z2 = z0+e, z2+e*i*i
        w = e*i*i
        n0 += w*y
        n1 += w*(dy-alpha*i*i*y)
    z0, z2, n0, n1 = z0+t, z2+t, n0+t, n1+t
    if not (n0 > 0 and z0 > 0):
        return arb('nan')  # request subdivision
    return 2+alpha*z2/z0+n1/n0


def middle(amin=A0, kmin=2*PI, kmax=K1, goal=0):
    """Bisect closed boxes with shared exact dyadic endpoints."""
    def partition(a, b, n):
        pts = [arb((a*(b/a)**(arb(j)/n)).mid()) for j in range(n+1)]
        pts[0], pts[-1] = arb(a.lower()), arb(b.upper())
        assert all(x < y for x, y in zip(pts, pts[1:]))
        return pts

    grid, ks = partition(amin, A1, 24), partition(kmin, kmax, 12)
    todo = [(grid[a], grid[a+1], ks[b], ks[b+1], 0) for a in range(24) for b in range(12)]
    count, worst = 0, None
    while todo:
        a, b, c, d, depth = todo.pop()
        s = slope(a, b, c, d)
        if s > goal:
            count += 1
            worst = s.lower() if worst is None else min(worst, s.lower())
            continue
        assert depth < 24, (a, b, c, d, s)
        if (b/a).log() > (d/c).log()/2:
            e = arb(((a+b)/2).mid())
            assert a < e < b
            todo += [(a, e, c, d, depth+1), (e, b, c, d, depth+1)]
        else:
            e = arb(((c+d)/2).mid())
            assert c < e < d
            todo += [(a, b, c, e, depth+1), (a, b, e, d, depth+1)]
    return count, worst


if __name__ == '__main__':
    margin, err = small()
    print('alpha <= 1/10: slope >', margin.str(5), 'error', err.str(3))
    print('kappa >= 50: slope >', large_kappa().str(5))
    count, worst = middle()
    print('middle:', count, 'boxes, least lower bound', worst.str(3))
    print('PASS at', ctx.prec, 'bits')
