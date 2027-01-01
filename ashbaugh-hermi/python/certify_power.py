"""Certificate for the theorem in polya-low-eigenvalues.tex on all k <= d^{d/2} and all d >= 9. Needs python-flint,
numpy and scipy.

One check per dimension suffices, since t^{d/2} Z_B(t) is nonincreasing. With k = d^{d/2} (a real number),
w = om d/2 and t = w/P_k the claim is T = (4 pi t)^{d/2} Z_B(t) < psi_d(w). Put b = t/R_d^2 and beta = b d^2,
so that beta = om e^2/(2 G_d^2).
  exact    9 <= d < 75     levels of the ball from certified Bessel zeros, as in certify_polya.py
  single   75 <= d < 200   the upper bound U_d(beta) of the paper for T, against a ball enclosure of psi_d(w)
  uniform  d >= 200        U_{200}(beta) for all beta that can occur, against 2 e^{-2} times a Chernoff bound
Every comparison is decided in ball arithmetic. Floating point only proposes t and approximate Bessel zeros.
"""
import math
import time
from concurrent.futures import ProcessPoolExecutor

from certify_polya import half, lower, one_trace, psi, upper, zeros_from_below
from flint import arb, ctx, fmpq

if not __debug__:
    raise RuntimeError("Run this certificate without -O or PYTHONOPTIMIZE")

ctx.prec = 128
PI, EE = arb.pi(), arb(1).exp()
EXACT, UNIFORM = 75, 200


def airy_zeros(count):
    """Certified lower bounds, exact balls, for the first zeros alpha_1 < alpha_2 < ... of Ai(-x).
    Consecutive zeros below y are at least pi/sqrt(y) apart, so a shorter interval ending at y holds at most one.
    The sign of Ai(-x) at both ends then decides whether it holds one or none."""
    out, x, s = [], arb(0), 1
    assert arb(0).airy_ai() > 0
    while len(out) < count:
        y = x+arb(fmpq(math.floor(2900/math.sqrt(float(x)+2)), 1000)).mid()
        y = y.mid()
        v = (-y).airy_ai()
        assert (v > 0 or v < 0) and y > x and (y-x)*y.sqrt() < PI
        if v*s < 0:
            lo, hi = x, y
            for _ in range(45):
                mid = ((lo+hi)/2).mid()
                q = (-mid).airy_ai()*s
                assert q > 0 or q < 0
                lo, hi = (mid, hi) if q > 0 else (lo, mid)
            out.append(lo)
            s = -s
        x = y
    return out


AL = airy_zeros(11)


def bound(d, beta):
    """U_d(beta) of the paper with J = 10 and eta = 1-(d-2)^{-2}. It bounds T in dimension d and, with eta
    unchanged, in every higher dimension."""
    c, n = beta.root(3), 1-arb(fmpq(1, (d-2)**2))
    y = beta/(6*d)
    assert y < 1
    pre = 2*(PI*beta).sqrt()*(-beta/6+3*beta/(2*d)+beta/(12*(1-y))+beta/(4*d**2)).exp()

    def moment(s):
        a = d-2-2*s
        assert a > 0 and s >= 0
        g = (s*half(d).log()+(half(d-1)-s).lgamma()-half(d-1).lgamma()).exp()
        return g*(1+(2*beta*(a+1)/(PI*a)).sqrt()/d)

    main = sum(((-c*n*al).exp()*moment(2*c*n*al/3) for al in AL[:-1]), arb(0))
    # zeros from AL[-1] on: exp(-v al) <= exp(-3 v AL[-1]/4) exp(-v al/4) and
    # sum exp(-s al_m) <= (1+1/(2 sqrt(pi s)))(1+1/s) with s = v/4
    s0, e0 = c*n/4, c*n*AL[-1]/2
    h = 1/(2*(PI*s0).sqrt())
    third = arb(fmpq(1, 3))
    tail = (-3*c*n*AL[-1]/4).exp()*(moment(e0)+h*moment(e0+third)+moment(e0+2*third)/s0+h/s0*moment(e0+1))
    return pre*(main+tail)


def geometry(d):
    g = 2*EE/d*(1+half(d)).gamma()**arb(fmpq(2, d))
    return g, g*d/(2*PI*EE)                                  # G_d, R_d^2


def exact(d):
    g, r2 = geometry(d)
    t = float((arb(fmpq(95, 100))*EE**2/(2*g**2*d**2)*r2).mid())
    w = arb(t)*4*PI**2*r2*d                                  # t P_k, enclosed for this float t
    top = (d/2+18+4*math.sqrt(d))/t
    cut = float(upper((arb(top)*r2).sqrt()))*(1+1e-12)+1e-9
    count = max(0, math.ceil(cut-d/2+1))+1
    assert arb(cut)**2 > arb(top)*r2 and arb(count)+half(d)-1 >= arb(cut)
    rows = [(math.comb(d+l-1, l)-(math.comb(d+l-3, l-2) if l > 1 else 0), zeros_from_below((2*l+d-2, cut)))
            for l in range(count)]
    left, right = arb(one_trace((d, t, top, rows))), psi(w, d)
    return float(lower(right/left)) if left < right else 0


def single(d):
    g, _ = geometry(d)
    best = 0
    for n in range(70, 100, 5):
        om = arb(fmpq(n, 100))
        left, right = bound(d, om*EE**2/(2*g**2)), psi(om*half(d), d)
        if left < right:
            best = max(best, float(lower(right/left)))
    return best


def uniform(d0):
    om = arb(fmpq(80, 100))
    g0 = (PI*d0).root(d0)*(arb(1)/(3*d0**2)).exp()           # 1 < G_d < g0 for all d >= d0
    lo, hi = om*EE**2/(2*g0**2), om*EE**2/2
    q = half(d0)+3
    right = 2*arb(-2).exp()*(1-(-q*(om-1-om.log())).exp())
    worst, pieces = 1e9, 200
    for i in range(pieces):
        cell = (lo+(hi-lo)*i/pieces).union(lo+(hi-lo)*(i+1)/pieces)
        left = bound(d0, cell)
        if not left < right:
            return 0
        worst = min(worst, float(lower(right/left)))
    return worst


if __name__ == '__main__':
    start = time.time()
    u = uniform(UNIFORM)
    print(f'uniform d >= {UNIFORM}: least ratio {u:.4f}', flush=True)
    ds = range(EXACT, UNIFORM)
    s = [single(d) for d in ds]
    print(f'single {EXACT} <= d < {UNIFORM}: least ratio {min(s):.4f} at d = {ds[s.index(min(s))]}, {time.time()-start:.1f}s', flush=True)
    with ProcessPoolExecutor(5) as pool:
        e = list(pool.map(exact, range(EXACT-1, 8, -1)))[::-1]
    print(f'exact 9 <= d < {EXACT}: least ratio {min(e):.5f} at d = {9+e.index(min(e))}, {time.time()-start:.1f}s')
    assert u > 1 and min(s) > 1 and min(e) > 1
    print('ALL PASS')
