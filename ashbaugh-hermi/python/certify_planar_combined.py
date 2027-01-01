"""Planar shift for 22 <= k <= 33. Prepared for Lotfi Hermi.

Proof in notes/planar-combined.md. A linear program in floating point proposes
the multipliers. Every inequality used is then checked in ball arithmetic, so
the solver need not be trusted. Requires python-flint, numpy, scipy.
Usage: certify_planar_combined.py [kmin kmax]
"""
import os

os.environ.setdefault("OMP_NUM_THREADS", "1")
import sys
from concurrent.futures import ProcessPoolExecutor
from math import exp, sqrt

import numpy as np
import scipy.sparse as sp
from flint import arb, arb_mat, ctx, fmpq
from scipy.optimize import linprog

if not __debug__:
    raise RuntimeError("Enable assertions")
ctx.prec = 128


def f(n, d=1):
    return arb(fmpq(n, d))


def lo(x):                      # exact lower end of a ball, so minima are decided
    return x.lower()


# Parameters. Weight theta = 1 on s < S1 and TH on S1 < s < Z.
Z, S1, TH, X = f(53, 25), f(9, 10), f(2, 5), f(4, 5)
GAUSS = ((f(1, 10), f(14940, 10000)), (f(1, 5), f(2575, 10000)))
C0 = f(17508, 10000)            # psi(K) = C0 - sum c exp(-tau K^2)
SHIFT = f(37832, 10000)         # exceeds j_{0,1}^2 - 2
CS = (None, f(3), f(6, 5), f(1, 2), f(0))   # None is the Bessel bound f <= 1


# ---------------------------------------------------------------- multiplier
def lower_cell(args):
    """W(K) >= (1-t)V0 + t V1 on a cell [K0,K1], by concavity of ab/(a+b)."""
    K0, K1 = (f(*v) for v in args)
    n, m = 30, 20
    r = [S1.sqrt()*i/n for i in range(n+1)]
    r += [S1.sqrt() + (Z.sqrt()-S1.sqrt())*i/n for i in range(1, n+1)]
    s = [v*v for v in r]
    s[n], s[2*n] = S1, Z
    cos = [(arb.pi()*j/(2*m)).cos() for j in range(2*m+1)]
    cos[m] = arb(0)
    dphi = arb.pi()/(2*m)
    grid = [[[v + K*K - Z + 2*K*q*c for c in cos] for v, q in zip(s, r)] for K in (K0, K1)]
    V = [arb(0), arb(0)]
    for i in range(2*n):
        th = f(1) if i < n else TH
        a = (th*(Z-s[i]), th*(Z-s[i+1]))
        gap = (r[i+1]-r[i])**2/(4*(r[i+1]+r[i]))
        ds = s[i+1]-s[i]
        for j in range(2*m):
            err = (K1-K0)**2/4
            if j >= m:
                err += 2*K1*(-cos[j+1])*(gap + r[i+1]*dphi**2/8)
            val = []
            for g in grid:
                tot = arb(0)
                for ii in (0, 1):
                    for jj in (0, 1):
                        b = lo(g[i+ii][j+jj]-err)
                        aa = a[ii] if i+ii < 2*n else arb(0)
                        tot += aa*b/(aa+b) if b > 0 else b
                val.append(tot/4)
            if float(val[0]+val[1]) > 0:      # any selection of cells is allowed
                V[0] += ds*val[0]/(2*m)
                V[1] += ds*val[1]/(2*m)
    return V


def psi(K):
    return C0 - sum(c*(-t*K*K).exp() for t, c in GAUSS)


def multiplier_cells():
    near = [((3*i, 100), (3*i+3, 100)) for i in range(120)]
    far, K = [], 3600
    while K < 40000:
        L = K*26//25
        far.append(((K, 1000), (L, 1000)))
        K = L
    return near, far


def cell_ok(job):
    """Check psi <= W on one cell. Workers return a float for the printout."""
    p, q, near = job
    K0, K1 = f(*p), f(*q)
    V = lower_cell((p, q))
    if near:
        bend = (K1-K0)**2/4*sum(c*t for t, c in GAUSS)   # |phi''| <= 2 tau
        gaps = [v-psi(K)-bend for K, v in zip((K0, K1), V)]
    else:                                                # both sides increase
        gaps = [V[0]-psi(K1)]
    if q[0] >= 40000:
        gaps.append(V[0]-C0)                             # covers all larger K
    assert all(g > 0 for g in gaps), (p, q, [str(g) for g in gaps])
    return min(float(g) for g in gaps)


def check_multiplier(pool):
    near, far = multiplier_cells()
    assert fmpq(*near[0][0]) == 0 and far[-1][1][0] >= 40000
    cells = near+far
    assert all(fmpq(*u[1]) == fmpq(*v[0]) for u, v in zip(cells, cells[1:]))
    slack = list(pool.map(cell_ok, [(p, q, i < len(near)) for i, (p, q) in enumerate(cells)], chunksize=4))
    print("multiplier: %d cells, least slack %.1e" % (len(slack), min(slack)))


def loss(M):
    """psi averaged against the disc: a lower bound for the boundary loss."""
    out = C0
    for t, c in GAUSS:
        u = M/(2*t)
        out -= c*(1-(-u).exp()*(u.bessel_i(0)+u.bessel_i(1)))
    return out


# ---------------------------------------------------------------- disc trace
def disc_roots():
    """All zeros below 45 of J_l, l < 45, by sign changes on a unit grid."""
    out = []
    for ell in range(45):
        sign = 1
        for m in range(max(2, ell), 45):
            v = sign*arb(m+1).bessel_j(ell)
            if v > 0:
                continue
            assert v < 0
            a, b = fmpq(m), fmpq(m+1)
            for _ in range(24):
                c = (a+b)/2
                w = sign*arb(c).bessel_j(ell)
                assert w > 0 or w < 0
                a, b = (c, b) if w > 0 else (a, c)
            if not out:
                assert arb(b)**2-2 < SHIFT
            out.append((arb(a)**2, 1 if ell == 0 else 2))
            sign = -sign
    return out


def trace(t, roots):
    return sum(m*(-t*v).exp() for v, m in roots) + (-t*f(3645, 2)).exp()*5/(2*t)


# ---------------------------------------------------------------- multipliers
def mesh(U, L):
    T = np.r_[np.linspace(-1, -.3, 29), np.linspace(-.3, .4, 71),
              np.linspace(.4, 1, 19), np.linspace(1, 2, 11)]
    T = {fmpq(round(v*10**4), 10**4) for v in T}
    T = sorted({v for v in T if v > -U} | {-U, -L})
    return T


RN = [(9*i*i, 10*15*15) for i in range(16)]           # s = S1 (i/15)^2
RZ = [i/15 for i in range(16)]


def snodes():
    a, b = sqrt(.9), sqrt(2.12)
    out = [fmpq(*v) for v in RN]
    out += [fmpq(9, 10)]
    out += [fmpq(round((a+(b-a)*v)**2*10**6), 10**6) for v in RZ[1:-1]]
    out += [fmpq(53, 25)] + [fmpq(v, 10) for v in (23, 25, 28, 32, 40, 50, 70)]
    return out, 16             # nodes 15 and 16 both sit at S1


def propose(k, a, T, L, s, n1, D, av):
    """Floating point dual solution. Nothing here is trusted."""
    x, z, M = .8, 2.12, 2*k+float(SHIFT)
    b, s, T = sqrt(1-a), np.array([float(v.p)/float(v.q) for v in s]), np.array([float(v.p)/float(v.q) for v in T])
    r, nS, nT = np.sqrt(s), len(s), len(T)
    w = np.where(np.arange(nS) < n1, z-s, np.where(s < z, .4*(z-s), z-s))
    K = exp(-3*x)*(1/(9*x)+1/3+x/2)
    g = K*T*T+np.exp(-x)*(np.exp(-x*T)-1+x*T)
    ds, q, Fw = np.diff(s), [], []
    for c in CS:
        if c is None:
            q.append(0.)
            F = np.ones(nS)
        else:
            c = float(c)
            A = 1+2*b*c+c*c
            q.append((1+c/b)/A)
            F = A/np.maximum(r+c, .3)**2
        W = np.zeros(nS)
        W[:-1] += ds*(F[:-1]/3+F[1:]/6)
        W[1:] += ds*(F[1:]/3+F[:-1]/6)
        Fw.append(W)
    J, m = len(CS), nS*nT
    ta = z*.9-.405+.4*(z-.9)**2/2
    nv = 4+nT+J*nS
    cost = np.zeros(nv)
    cost[0], cost[2], cost[3] = M/4*(ta-D), -1, -(k-1)
    cost[4+nT:] = M/4*np.concatenate(Fw)
    tt, st, wt, gg = np.repeat(T, nS), np.tile(s, nT), np.tile(w, nT), np.repeat(g, nS)

    def rows(col, sel):
        R = np.where(sel)[0]
        i = np.arange(len(R))
        d = [(i, 0*i, -wt[R]), (i, 0*i+1, -tt[R]), (i, 0*i+col, 1.+0*i), (i, 4+R//nS, st[R]-1-tt[R])]
        d += [(i, 4+nT+j*nS+R % nS, -1/(1+q[j]*tt[R])) for j in range(J)]
        I, C, Y = (np.concatenate([e[h] for e in d]) for h in range(3))
        return sp.csr_matrix((Y, (I, C)), shape=(len(R), nv)), gg[R]
    A1, b1 = rows(2, tt <= -L+1e-12)
    A2, b2 = rows(3, np.ones(m, bool))
    i = np.arange(nT)
    A3 = sp.csr_matrix((np.ones(2*nT), (np.r_[i, i], np.r_[0*i, 4+i])), shape=(nT, nv))
    i = np.arange(nT-1)                               # mu rises slowly, so dips stay small
    A4 = sp.csr_matrix((np.r_[1+0.*i, -1-0.*i], (np.r_[i, i], np.r_[5+i, 4+i])), shape=(nT-1, nv))
    low, up = np.full(nv, -np.inf), np.full(nv, np.inf)
    low[0], up[0], low[1], up[1] = 0, 1.5, -5, 5
    low[4+nT:], up[4+nT:] = 0, 5
    N0 = up[4+nT:].reshape(J, nS)
    N0[:, -1] = 0                                     # no caps beyond the last node
    N0[-1, s < .3] = 0                                # c = 0 is singular at s = 0
    o = linprog(cost, A_ub=sp.vstack([A1, A2, A3, A4]).tocsr(), b_ub=np.r_[b1, b2, np.zeros(nT), .3*np.diff(T)],
                bounds=np.c_[low, up], method="highs-ipm")
    assert o.x is not None, o.message
    v = o.x
    N = np.minimum(np.maximum(v[4+nT:].reshape(J, nS), 0), N0)
    lam = max(v[0], 0.)
    return lam, v[1], np.minimum(v[4:4+nT], -lam), N


def verify(k, a, U, L, T, s, n1, lam, sig, mu, N, D, av):
    """Ball arithmetic check of one bin. Returns the certified margin."""
    M, x = 2*k+SHIFT, X
    b = arb(1-a).sqrt()
    S = [arb(v) for v in s]
    TT = [arb(v) for v in T]
    nS, nT = len(S), len(T)
    lam, sig = arb(float(lam)), arb(float(sig))
    mu = [arb(float(v)) for v in mu]
    assert lam >= 0 and all(v+lam <= 0 for v in mu)
    Na = [[arb(float(v)) for v in row] for row in N]
    assert all(v >= 0 for row in Na for v in row) and all(row[-1] == 0 for row in Na)
    e1, e3 = (-x).exp(), (-3*x).exp()
    K = e3*(1/(9*x)+f(1, 3)+x/2)
    g = [K*t*t+e1*((-x*t).exp()-1+x*t) for t in TT]
    # integral of sum N_j F_j over s, with chords of the convex functions F_j
    q, cost = [], arb(0)
    for c, row in zip(CS, Na):
        if c is None:
            q.append(arb(0))
            F = [arb(1)]*nS
        else:
            A = 1+2*b*c+c*c
            q.append((1+c/b)/A)
            F = [None if (c == 0 and v == 0) else A/(v.sqrt()+c)**2 for v in S]
        for i in range(nS-1):
            if row[i] == 0 and row[i+1] == 0:
                continue
            d = S[i+1]-S[i]
            cost += d*(row[i]*(2*F[i]+F[i+1])+row[i+1]*(2*F[i+1]+F[i]))/6
    ta = Z*S1-S1**2/2+TH*(Z-S1)**2/2
    cost += lam*(ta-D)
    assert ta > D and cost >= 0
    w = [Z-v if (i < n1 or v >= Z) else TH*(Z-v) for i, v in enumerate(S)]
    # sum_j N_j(s)/(1+q_j T) at all nodes
    inv = [[1/(1+qq*t) for t in TT] for qq in q]
    assert all(v > 0 for row in inv for v in row)
    G = arb_mat([[Na[j][n] for j in range(len(CS))] for n in range(nS)])*arb_mat(inv)
    val = [[g[t]+sig*TT[t]+lam*w[n]+G[n, t]-mu[t]*(S[n]-1-TT[t]) for t in range(nT)] for n in range(nS)]
    h1 = h2 = None
    for t in range(nT-1):
        d = TT[t+1]-TT[t]
        slope = 2*(mu[t+1]-mu[t])/d
        base = 2*K+x*x*e1*(-x*TT[t]).exp()+(slope if slope > 0 else arb(0))
        crv = [2*qq*qq*inv[j][t]**3 for j, qq in enumerate(q)]
        for n in range(nS):
            dip = d*d/8*(base+sum(Na[j][n]*crv[j] for j in range(1, len(CS))))
            for v in (val[n][t], val[n][t+1]):
                v = lo(v-dip)
                if h2 is None or v < h2:
                    h2 = v
                if T[t+1] <= -L and (h1 is None or v < h1):
                    h1 = v
    return h1+(k-1)*h2-av-M/4*cost


def one(job):
    k, a, U, L, D, av = job
    D, av = arb(*D), arb(*av)
    T = mesh(U, L)
    s, n1 = snodes()
    a_f, L_f = float(a.p)/float(a.q), float(L.p)/float(L.q)
    lam, sig, mu, N = propose(k, a_f, T, L_f, s, n1, float(D), float(av))
    m = verify(k, a, U, L, T, s, n1, lam, sig, mu, N, D, av)
    assert m > 0, (k, str(a), str(m))
    return k, float(m), a_f


def pack(x):                    # an outward decimal ball that can be pickled
    out = x.mid().str(40, radius=False), 1e-25
    assert arb(*out).contains(x)
    return out


def run(kmin=22, kmax=33):
    x = X
    with ProcessPoolExecutor(min(6, os.cpu_count() or 1)) as pool:
        check_multiplier(pool)
        roots = disc_roots()
        jobs, heat = [], 0
        e1, e3 = (-x).exp(), (-3*x).exp()
        K, P = e3*(1/(9*x)+f(1, 3)+x/2), e1+e3*(f(1, 3)+4/(9*x))
        for k in range(kmin, kmax+1):
            M = 2*k+SHIFT
            assert M*f(8, 100) < f(578, 100)          # Faber-Krahn: y_1 > 0.08
            av, D = trace(x/M, roots)-k*P, loss(M)
            assert av.rad() < 1e-26 and D.rad() < 1e-26
            for j in range(8, 61, 2):
                a = fmpq(j, 100)
                U, L = 1-a, (1-a-fmpq(1, 50) if j < 60 else fmpq(0))
                l = arb(L)
                if K*l*l+e1*((x*l).exp()-1-x*l) > av:
                    heat += 1                         # excluded by the heat trace alone
                    continue
                jobs.append((k, a, U, L, pack(D), pack(av)))
        res = list(pool.map(one, jobs, chunksize=2))
    for k in range(kmin, kmax+1):
        r = [(m, a) for kk, m, a in res if kk == k]
        print("k=%d: %2d bins, least margin %.4f at y_1=%.2f" % ((k, len(r))+min(r)) if r
              else "k=%d: heat trace alone" % k)
    print("%d bins by heat alone, %d by multipliers" % (heat, len(res)))
    print("PASS: mean > 2k + 3.7832 for %d <= k <= %d (area pi)" % (kmin, kmax))


if __name__ == "__main__":
    run(*map(int, sys.argv[1:3]))
