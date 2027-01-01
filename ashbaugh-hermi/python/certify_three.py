"""The sharp shift in three dimensions for every k. Prepared for Lotfi Hermi.

Proof in notes/three-dimensions.md. A linear program in floating point proposes
multipliers, stored in three_witnesses.json.gz. This script checks them in ball
arithmetic without any solver.
  certify_three.py             check everything
  certify_three.py --generate  recompute the witnesses first (needs scipy)
"""
import os

os.environ.setdefault("OMP_NUM_THREADS", "1")
import gzip
import json
import sys
from concurrent.futures import ProcessPoolExecutor
from functools import lru_cache

from flint import arb, arb_mat, ctx, fmpq

if not __debug__:
    raise RuntimeError("Enable assertions")
ctx.prec = 128
FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "three_witnesses.json.gz")
KMIN, KMAX = 150, 316


def f(n, d=1):
    return arb(fmpq(n, d))


def q6(x):                      # exact rational from a stored integer / 10^6
    return arb(fmpq(int(x), 10**6))


pi = arb.pi()
ZQ = fmpq(337, 200)
Z, X = arb(ZQ), f(11, 10)
H0, H1 = f(197, 200), f(1, 50)                  # h(T) = H0 + H1 T
OUT = (4, 8, 12, 17, 22, 28, 34, 40, 50, 60, 75, 95, 120, 160, 240, 360, 550)
IN = (0, 6, 12, 16, 18, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30)     # r = sqrt(Z) i/30
NI = len(IN)-1
SQ = [ZQ*i*i/900 for i in IN]+[ZQ+fmpq(v, 100) for v in OUT]
SA = [arb(v) for v in SQ]
NS = len(SQ)
# Inside weights: Z - s up to r = 20 sqrt(Z)/30, then linear in s through these
# values (thousandths) at r = 22, 24, 26, 28 and 0 at 30.
TAPER = ((720, 445, 270, 125), (779, 535, 320, 145), (560, 330, 200, 115))


def shape(taper):
    kn = [(ZQ*i*i/900, v) for i, v in zip((20, 22, 24, 26, 28, 30), [ZQ*5/9]+[fmpq(v, 1000) for v in taper]+[fmpq(0)])]
    out = []
    for s in SQ:
        if s <= kn[0][0]:
            out.append(ZQ-s)
        elif s >= ZQ:
            out.append(fmpq(0))
        else:
            (s0, v0), (s1, v1) = next((x, y) for x, y in zip(kn, kn[1:]) if x[0] <= s <= y[0])
            out.append(v0+(v1-v0)*(s-s0)/(s1-s0))
    return [arb(v) for v in out]


SHAPES = [shape(t) for t in TAPER]
CS = (None, f(5), f(5, 2), f(7, 5), f(4, 5), f(2, 5), f(3, 20), f(0))
GAU = [fmpq(v, 100) for v in (2, 5, 10, 15, 20, 25, 30, 40, 60, 100)]
YUK = [fmpq(v) for v in (1, 2, 4, 6, 10, 15, 22, 30)]
BAL = [fmpq(3*v, 20) for v in range(2, 41)]     # radii 0.3, 0.45, ..., 6
SMAX = fmpq(7, 3)


# ------------------------------------------------ eigenvalues of the ball
def roots(top=60):
    out = []
    for l in range(top):
        nu, sign = fmpq(2*l+1, 2), 1
        for m in range(max(2, l), top):
            v = sign*arb(m+1).bessel_j(nu)
            if v > 0:
                continue
            assert v < 0
            a, b = fmpq(m), fmpq(m+1)
            for _ in range(24):
                c = (a+b)/2
                w = sign*arb(c).bessel_j(nu)
                assert w > 0 or w < 0
                a, b = (c, b) if w > 0 else (a, c)
            out.append((arb(a)**2, 2*l+1))
            sign = -sign
    return out


def trace(t, ev, top=60):       # upper bound, one tenth of the time for the tail
    tail = (-t*f(9*top*top, 10)).exp()*4*pi/3/(4*pi*t/10)**f(3, 2)
    return sum((m*(-t*v).exp() for v, m in ev), arb(0))+tail


def weyl(k):
    return (f(9*k, 2)*pi)**f(2, 3)


def target(k):                  # strictly above the conjectured bound
    return f(3, 5)*(weyl(k)-weyl(1))+pi**2+f(1, 10**6)


def heat_constants(x):
    ss, u = f(7, 3), f(4, 3)
    G = (x*ss).gamma_upper(f(9, 2))*x**(-f(3, 2))/2*ss**(-f(7, 2))
    h = (-x*ss).exp()
    K = G-h*x*x/2
    P = (-x).exp()-h*(1+x*u+x*x*u*u/2)+u*u*G
    assert K > 0
    return K, P


# ------------------------------------------------ the multiplier W and psi
def kcells():
    near = [((15*i, 1000), (15*i+15, 1000)) for i in range(240)]
    near += [((360+4*i, 100), (364+4*i, 100)) for i in range(110)]
    far, K = [], 8000
    while K < 60000:
        far.append(((K, 1000), (K*51//50, 1000)))
        K = K*51//50
    return near, far


FINE = (120, 48)                # cells in r (a multiple of 30) and in angle


def lower_cell(l, c):
    """W(K) >= (1-t)V0+tV1 on the cell, W for the weight number l."""
    K0, K1 = f(*c[0]), f(*c[1])
    n, m = FINE
    al = SHAPES[l]
    r = [Z.sqrt()*i/n for i in range(n+1)]
    a, cell = [], 0
    for i in range(n+1):
        while cell < NI-1 and 30*i > n*IN[cell+1]:
            cell += 1
        s = Z*i*i/n**2
        a.append(al[cell]+(al[cell+1]-al[cell])*(s-SA[cell])/(SA[cell+1]-SA[cell]))
    a[n] = arb(0)
    for j in range(NI):         # decreasing, so a is concave in r on each piece
        assert al[j+1] < al[j]
    err = (r[1]**2+(K1-K0)**2)/4
    tab = []
    for K in (K0, K1):
        T = []
        for i, ri in enumerate(r):
            row, base, step = [], ri*ri+K*K-Z-2*K*ri-err, 4*K*ri/m
            for j in range(m+1):
                b = (base+step*j).lower()
                row.append(a[i]*b/(a[i]+b) if b > 0 else b)
            T.append([row[j]+row[j+1] for j in range(m)])
        tab.append(T)
    V = [arb(0), arb(0)]
    for i in range(n):
        r0, r1 = r[i], r[i+1]
        tot = r1**3-r0**3
        w1 = (f(3, 4)*(r1**4-r0**4)-r0*tot)/(r1-r0)
        w0 = tot-w1
        for j in range(m):
            v = [w0*T[i][j]+w1*T[i+1][j] for T in tab]
            if float(v[0]+v[1]) > 0:
                V[0] += v[0]
                V[1] += v[1]
    return V[0]/(2*m), V[1]/(2*m)


def ball_hat(z):
    return 3*(z.sin()-z*z.cos())/z**3 if z > 0 else arb(1)


def cell_ok(job):
    l, c, near, last, psi = job
    C0 = q6(psi["C0"])
    cg, cy, cb = ([q6(v) for v in psi[n]] for n in ("g", "y", "b"))
    assert all(v >= 0 for v in cg+cy+cb)
    V = lower_cell(l, c)
    K0, K1 = f(*c[0]), f(*c[1])

    def mono(K):
        return sum((v*(-t*K*K).exp() for v, t in zip(cg, map(arb, GAU))),
                   arb(0))+sum((v/(1+K*K/arb(m)**2) for v, m in zip(cy, YUK)), arb(0))
    if near:
        bend = sum((v*2*arb(t) for v, t in zip(cg, GAU)), arb(0))+sum((2*v/arb(m)**2 for v, m in zip(cy, YUK)), arb(0))
        bend += sum((v*arb(p)**2/5 for v, p in zip(cb, BAL)), arb(0))
        bend *= (K1-K0)**2/8
        gaps = [V[e]-bend-C0+mono(K)+sum((v*ball_hat(arb(p)*K) for v, p in zip(cb, BAL)), arb(0))
                for e, K in enumerate((K0, K1))]
    else:
        def low(p, Ka, Kb):         # lower bound of the transform on [Ka,Kb], Kb None = infinity
            if Kb is not None and arb(p)*Kb < f(22, 5):
                return ball_hat(arb(p)*Kb)
            z = arb(p)*Ka
            return -3*(1+z*z).sqrt()/z**3
        gaps = [V[0]-C0+mono(K1)+sum((v*low(p, K0, K1) for v, p in zip(cb, BAL)), arb(0))]
        if last:
            gaps.append(V[0]-C0+sum((v*low(p, K0, None) for v, p in zip(cb, BAL)), arb(0)))
    assert all(g > 0 for g in gaps), (l, c, [str(g) for g in gaps])
    return min(map(float, gaps))


def loss(M, psi):
    """average of psi against the ball: C0 - sum c (1 - loss of each kernel)"""
    out = q6(psi["C0"])
    for v, t in zip(psi["g"], GAU):
        t = arb(t)/M
        out -= q6(v)*(1-(3*(t/pi).sqrt()-2*t**f(3, 2)/pi.sqrt()))
    for v, m in zip(psi["y"], YUK):
        Y = arb(m)*M.sqrt()
        out -= q6(v)*(1-(3/(2*Y)-3/(2*Y**3)))
    for v, p in zip(psi["b"], BAL):
        d = arb(p)/M.sqrt()
        assert d < 2
        out -= q6(v)*(1-(9*d/16-d**3/32))
    return out


# ------------------------------------------------ dual certificates
def mesh(U, L, tb):
    T = {fmpq(-1)+fmpq(i, 40) for i in range(28)} | {fmpq(-3, 10)+fmpq(i, 80) for i in range(57)}
    T |= {fmpq(4, 10)+fmpq(14*i, 150) for i in range(11)}
    return sorted({v for v in T if v > -U} | {-U, -L} | {v for v in tb if v > -U})


R2 = fmpq(2046, 1000)           # above (j_{3/2,1}/j_{1/2,1})^2 = 2.04575
RATIO = [R2, fmpq(2985, 1000), fmpq(3662, 1000)]


def check_ratios():
    # g = sin z - z cos z has g' = z sin z, so its first zero is where g turns negative
    z = f(44935, 10000)
    assert pi < z < 2*pi and z.sin()-z*z.cos() < 0 and (z/pi)**2 < arb(R2)
    # Cheng-Yang constants 1+a(1)/3 and 1+a(2)/3
    assert f(188, 100)*arb(2)**f(2, 3) < arb(RATIO[1])
    a2 = f(11, 5)-4*f(49, 50).log()             # above 2.27, the published bound
    assert a2 > f(227, 100)
    assert (1+a2/3)*arb(3)**f(2, 3) < arb(RATIO[2])


FIFTH = fmpq(1, 5)


def bounds(y, limit=FIFTH):
    """Upper bounds of T_2, T_3, ... when y_1 <= y (Ashbaugh-Benguria, Cheng-Yang)."""
    out = [c*y-1 for c in RATIO]
    i = 5
    while True:
        c = fmpq(int(float(fmpq(26, 15))*(i-1)**(2/3)*1000)+2, 1000)
        assert arb(c) > f(26, 15)*arb(i-1)**f(2, 3)
        if c*y-1 > limit or i > 40:
            break
        out.append(c*y-1)
        i += 1
    return [min(v, fmpq(4, 3)) for v in out]


SUMC = [1+1/R2, fmpq(1), fmpq(1)]       # SUMC.(y_2,y_3,y_4) <= SUMR y_1
SUMR = 7+1/R2


@lru_cache(None)
def moments():
    """Each s cell cut in PIECES: end points r and the four integrals of
    (hat function of the cell) x (hat function of the piece) x 3r^2 dr."""
    out = []
    for i in range(NS-1):
        s0, d = SA[i], SA[i+1]-SA[i]
        cell = []
        for u in range(PIECES):
            p0, p1 = s0+d*u/PIECES, s0+d*(u+1)/PIECES
            r0, r1 = p0.sqrt(), p1.sqrt()
            I = [3*(r1**(n+3)-r0**(n+3))/(n+3) for n in (0, 2, 4)]
            e = p1-p0
            t1 = (I[1]-p0*I[0])/e
            t2 = (I[2]-2*p0*I[1]+p0*p0*I[0])/e**2
            m = (I[0]-2*t1+t2, t1-t2, t2)                    # 00, 01, 11 on the piece
            # cell hats at the two ends of the piece
            lf, rg = (1-f(u, PIECES), 1-f(u+1, PIECES)), (f(u, PIECES), f(u+1, PIECES))
            w = [(h[0]*m[0]+h[1]*m[1], h[0]*m[1]+h[1]*m[2]) for h in (lf, rg)]
            cell.append((r0, r1, w))
        out.append(cell)
    return out


def cost_weights(b):
    """Upper bounds for int N F 3r^2 dr, N linear in s on cells, F below its chords."""
    q, W = [], []
    for c in CS:
        if c is None:
            q.append(arb(0))
        else:
            A = 1+2*b*c+c*c
            q.append((1+c/b)/A)
        w = [arb(0)]*NS
        for i, cell in enumerate(moments()):
            if c is not None and c == 0 and i < ZERO0-1:
                continue
            for r0, r1, m in cell:
                F0, F1 = (arb(1), arb(1)) if c is None else (A/(r0+c)**2, A/(r1+c)**2)
                w[i] += m[0][0]*F0+m[0][1]*F1
                w[i+1] += m[1][0]*F0+m[1][1]*F1
        W.append(w)
    return q, W


PIECES = 8
ZERO0 = 5                       # the cap c = 0 is not used on nodes 0..4


def geometry(a, w):
    U = 1-a
    L = U-w if a+w < 1 else fmpq(0)
    tb = bounds(1-L)
    return U, L, tb


def verify(wit, psis, avs):
    """Certify one bin for all k in the group. Returns the least margin."""
    a, w = fmpq(*wit["a"]), fmpq(*wit["w"])
    U, L, tb = geometry(a, w)
    T = mesh(U, L, tb)
    TT = [arb(v) for v in T]
    nT, nc = len(T), len(tb)
    K, P = heat_constants(X)
    x, e1 = X, (-X).exp()
    b = arb(1-a).sqrt()
    q, W = cost_weights(b)
    lam = [q6(v) for v in wit["lam"]]
    sig, nu = q6(wit["sig"]), q6(wit["nu"])
    mu = [q6(v) for v in wit["mu"]]
    N = [[q6(v) for v in row] for row in wit["N"]]
    assert all(v >= 0 for v in lam) and nu >= 0 and all(v >= 0 for r in N for v in r)
    assert all(r[-1] == 0 for r in N) and all(v == 0 for v in N[-1][:ZERO0])
    tot = sum(lam, arb(0))
    hT = [H0+H1*t for t in TT]
    assert all(-tot*h*h-m >= 0 for h, m in zip(hT, mu))
    alpha = [sum((l*s[n] for l, s in zip(lam, SHAPES)), arb(0)) for n in range(NS)]
    beta = [tot*(SA[n]-Z) if n >= NI else arb(0) for n in range(NS)]
    inv = [[1/(1+qq*t) for t in TT] for qq in q]
    assert all(v > 0 for r in inv for v in r)
    G = arb_mat([[N[j][n] for j in range(len(CS))] for n in range(NS)])*arb_mat(inv)
    lowest = []                 # per T cell: certified minimum over s without the class terms
    g = [K*t*t+e1*((-x*t).exp()-1+x*t)+sig*t for t in TT]
    ends = []
    for t in range(nT):
        ca, cb = 2*hT[t]-hT[t]**2, hT[t]**2
        ends.append([g[t]+alpha[n]*ca-beta[n]*cb+G[n, t]-mu[t]*(SA[n]-1-TT[t]) for n in range(NS)])
    for t in range(nT-1):
        d = TT[t+1]-TT[t]
        sl = 2*(mu[t+1]-mu[t])/d
        base = 2*K+x*x*e1*(-x*TT[t]).exp()+(sl if sl > 0 else arb(0))
        crv = [2*qq*qq*inv[j][t]**3 for j, qq in enumerate(q)]
        lo0 = lo1 = None
        for n in range(NS):
            dip = d*d/8*(base+sum((N[j][n]*crv[j] for j in range(1, len(CS))), arb(0)))
            u, v = (ends[t][n]-dip).lower(), (ends[t+1][n]-dip).lower()
            lo0 = u if lo0 is None or u < lo0 else lo0
            lo1 = v if lo1 is None or v < lo1 else lo1
        lowest.append((lo0, lo1))   # H >= chord-free lower values at the two ends

    def least(upto, slope):     # minimum over [-U, upto] of H + slope T
        best = None
        for t in range(nT-1):
            if T[t+1] <= upto:
                for v, e in zip(lowest[t], (t, t+1)):
                    v = (v+slope*TT[e]).lower()
                    best = v if best is None or v < best else best
        return best
    h1 = least(-L, -nu*arb(SUMR))
    hs = [least(tb[i], nu*arb(SUMC[i]) if i < 3 else arb(0)) if tb[i] > -U else None for i in range(nc)]
    assert all(v is not None for v in hs+[h1])
    h2 = least(fmpq(4, 3), arb(0))
    nucost = nu*(arb(SUMR)-sum((arb(c) for c in SUMC), arb(0)))
    capcost = sum((N[j][n]*W[j][n] for j in range(len(CS)) for n in range(NS) if N[j][n] != 0), arb(0))
    out = []
    _, WB = q, W[0]
    ints = [sum((s[n]*WB[n] for n in range(NS)), arb(0)) for s in SHAPES]   # exact: F = 1
    for k in range(wit["k"][0], wit["k"][1]+1):
        M = target(k)
        B = 2*M**f(3, 2)/(9*pi)
        br = capcost+sum((l*(i-loss(M, p)) for l, i, p in zip(lam, ints, psis)), arb(0))
        assert all(i-loss(M, p) > 0 for i, p in zip(ints, psis))
        m = h1+sum(hs, arb(0))+(k-1-nc)*h2-arb(*avs[str(k)])-B*br-nucost
        out.append((m.lower(), k))
    worst = min(float(m) for m, k in out)
    assert all(m > 0 for m, k in out), (wit["k"], str(a), worst)
    return worst, wit["k"][0], float(a)


def heat_only(a, w, k1, k2, avs):
    """The first eigenvalue alone costs more heat than is available."""
    U, L, _ = geometry(a, w)
    K, P = heat_constants(X)
    l = arb(L)
    v = K*l*l+(-X).exp()*((X*l).exp()-1-X*l)
    return all(v > arb(*avs[str(k)]) for k in range(k1, k2+1))


GROUPS = []
_k = KMIN
while _k <= KMAX:
    _n = 4 if _k < 202 else 8 if _k < 250 else 17
    GROUPS.append((_k, min(_k+_n-1, KMAX)))
    _k += _n


def bins(k2):
    a = fmpq(int(float(pi**2/target(k2))*100), 100)
    assert arb(a)*target(k2) < pi**2             # Faber-Krahn
    out = []
    while a < fmpq(6, 10):
        w = fmpq(1, 100) if fmpq(17, 100) <= a < fmpq(40, 100) else fmpq(2, 100)
        out.append((a, w))
        a += w
    return out+[(a, 1-a)]


def small_k(ev):
    """2 <= k < KMIN, and the start of Goel's range."""
    ks = (arb(2)**f(2, 3))*pi**2                 # Krahn-Szego
    assert (pi**2+ks)/2 > target(2) and (pi**2+2*ks)/3 > target(3)

    def xs(k):
        return fmpq(max(107, round(100*(1.06+1.9/k**.75))), 100)
    worst = None
    for k in range(4, KMIN):
        best = None
        for dx in (0, 5, 10, -5, 20, -10, 35, 60, 90, 130):
            x = arb(xs(k)+fmpq(dx, 100))
            K, P = heat_constants(x)
            m = k*P-trace(x/target(k), ev)
            if m > 0:
                best = float(m)
                break
        assert best is not None, k
        worst = min(worst, (best, k)) if worst else (best, k)
    z = weyl(KMAX+1)                             # z = P_k in Goel's Theorem 1.1
    assert f(6, 5)*z/(16+f(48, 5)*z).sqrt() > target(1)-f(3, 5)*weyl(1)
    print("heat trace alone for 4 <= k < %d, least margin %.4f at k=%d" % (KMIN, *worst))


def available(ev):
    K, P = heat_constants(X)
    out = {}
    for k in range(KMIN, KMAX+1):
        v = trace(X/target(k), ev)-k*P
        out[str(k)] = (v.mid().str(40, radius=False), 1e-24)
        assert arb(*out[str(k)]).contains(v)
    return out


def _v(j):
    return verify(*j)


def main():
    check_ratios()
    ev = roots()
    avs = available(ev)
    data = json.load(gzip.open(FILE))
    psis = data["psi"]
    near, far = kcells()
    jobs = [(l, c, i < len(near), i == len(near+far)-1, psis[l]) for l in range(len(SHAPES))
            for i, c in enumerate(near+far)]
    index = {(tuple(w["k"]), tuple(w["a"])): w for w in data["bins"]}
    todo, heat = [], 0
    for g in GROUPS:
        for a, w in bins(g[1]):
            if heat_only(a, w, *g, avs):
                heat += 1
                continue
            wit = index[g, (int(a.p), int(a.q))]
            assert fmpq(*wit["w"]) == w
            todo.append((wit, psis, avs))
    with ProcessPoolExecutor(min(7, os.cpu_count() or 1)) as pool:
        res = pool.map(_v, todo, chunksize=3)
        sl = list(pool.map(cell_ok, jobs, chunksize=6))
        res = list(res)
    small_k(ev)
    print("multipliers: %d cells, least slack %.1e" % (len(sl), min(sl)))
    for g in GROUPS:
        r = [v for v in res if v[1] == g[0]]
        print("k=%d..%d: %d bins, least margin %.4f at y_1=%.2f" % (*g, len(r), *[(min(r)[0]), min(r)[2]]) if r
              else "k=%d..%d: heat" % g)
    print("%d bins by heat alone, %d by multipliers" % (heat, len(res)))
    print("PASS: sharp shift for d = 3 and every k (Goel's theorem from %d on)" % (KMAX+1))


if __name__ == "__main__":
    if "--generate" in sys.argv:
        from propose_three import generate
        generate(FILE)
    main()
