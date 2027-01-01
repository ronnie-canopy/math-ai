"""Exploration for notes/three-dimensions.md. Prepared for Lotfi Hermi.

FLOATING POINT ONLY. NOT A PROOF. Evaluates the joint linear program for the
sharp shift in three dimensions near the crossover between the heat trace and
Goel's inequality. A positive value means that the bin is excluded.
About one minute with five processes. Usage: explore_three.py [k k ...]
"""
import os

os.environ.setdefault("OMP_NUM_THREADS", "1")

import sys
from concurrent.futures import ProcessPoolExecutor
from functools import lru_cache
from math import comb, exp, log, pi, sqrt

import numpy as np
import scipy.sparse as sp
from scipy.optimize import brentq, linprog
from scipy.special import gamma, gammaincc, jn_zeros, jv


def om(d):
    return pi**(d/2)/gamma(d/2+1)


def zeros(nu, top):
    x = np.arange(max(nu, .5)+1e-6, top, .25)
    v = jv(nu, x)
    i = np.where(v[:-1]*v[1:] < 0)[0]
    return [brentq(lambda t: jv(nu, t), x[a], x[a+1]) for a in i]


@lru_cache(None)
def spec(d, top=60.):
    e = []
    m = []
    l = 0
    while True:
        z = zeros(l+d/2-1, top)
        if not z:
            break
        mu = comb(l+d-1, d-1)-(comb(l+d-3, d-1) if l >= 2 else 0)
        e += [q*q for q in z]
        m += [mu]*len(z)
        l += 1
    return np.array(e), np.array(m, float)


def P1(d):
    return 4*pi*gamma(1+d/2)**(2/d)*om(d)**(-2/d)


def target(d, k):
    l1 = spec(d)[0].min()
    w = d/(d+2)*P1(d)
    return w*k**(2/d)+l1-w


def heat(d, k, M, x):
    p = d/2
    ss = 1+4/d
    e, m = spec(d)
    G = gammaincc(p+3, x*ss)*gamma(p+3)*x**(-p)/2*ss**(-p-2)
    h = exp(-x*ss)
    u = 4/d
    K = G-h*x*x/2
    Pp = exp(-x)-h*(1+x*u+x*x*u*u/2)+u*u*G
    return (m*np.exp(-e*x/M)).sum()-k*Pp, K


TG = np.array([.03, .05, .07, .1, .12, .15, .2, .25, .35, .5, .8])
KS = np.r_[np.linspace(.03, 4, 130), np.geomspace(4.1, 60, 50)]
xo, wo = np.polynomial.legendre.leggauss(300)


def overlap(d, r):  # fraction |B cap (B+r)|/|B|
    th = np.arccos(np.clip(r/2, 0, 1))
    y, w = np.polynomial.legendre.leggauss(60)
    t = th[..., None]*(y+1)/2
    return 2*om(d-1)/om(d)*(np.sin(t)**d*w).sum(-1)*th/2


def losses(d, M, TG=TG):
    out = []
    for tau in TG:
        t = tau/M
        sg = sqrt(2*t)
        R = min(2, 12*sg)
        r = R*(xo+1)/2
        out.append(1-(wo*R/2*overlap(d, r)*r**(d-1)*np.exp(-r*r/(4*t))).sum()*d*om(d)/(4*pi*t)**(d/2))
    return np.array(out)


def ups(d, y, n=60):
    r2 = (jn_zeros(1, 1)[0]/jn_zeros(0, 1)[0])**2 if d == 2 else (zeros(d/2, 12)[0]/zeros(d/2-1, 12)[0])**2
    i = np.arange(2, n)
    C = (1+4/d)*(i-1.)**(2/d)
    C[0] = r2
    for j in range(3, d+2):
        C[j-2] = min(C[j-2], (d+4-(j-2))/(d+2-j))     # sum_{2..d+1}<=(d+4)lam1

    def ca(m):
        return 2.64 if m == 1 else 2.2-4*log(1+(m-3)/50)
    for u, ii in enumerate(i):
        kk = ii-1
        if kk >= 2:
            C[u] = min(C[u], (1+ca(min(d, kk-1))/d)*kk**(2/d))
    return C*y


CS = (None, 5, 2.5, 1.4, .8, .4, .15, 0)
TGJ = np.array([.02, .05, .1, .15, .2, .25, .3, .4, .6, 1.])


def snode(Z, n1=16, n2=10):
    return np.unique(np.r_[np.linspace(0, sqrt(Z), n1)**2, np.linspace(Z, Z+.6, 7),
                           Z+np.array([.8, 1.1, 1.6, 2.4, 3.6, 5.5])])


RHO = np.linspace(.3, 6, 39)
MYU = np.geomspace(1, 30, 10)


def kern(K):
    z = np.maximum(K, 1e-9)[:, None]*RHO
    return np.c_[np.exp(-TGJ*K[:, None]**2), 1/(1+K[:, None]**2/MYU**2), 3*(np.sin(z)-z*np.cos(z))/z**3]


@lru_cache(None)
def kloss(M):
    r = xo+1
    ov = overlap(3, r)
    y = (xo+1)/2
    return np.r_[losses(3, M, TGJ), [1-(wo*ov*r*(m*m*M)*np.exp(-m*sqrt(M)*r)).sum() for m in MYU],
                 [1-(wo/2*3*y**2*overlap(3, np.minimum(R/sqrt(M)*y, 2))).sum() for R in RHO]]


def sums(d, n=40):
    C = ups(d, 1, n+2)
    S = [1, 1+C[0]]      # S_1,S_2 in units of lambda_1
    for m in range(3, n):
        q = m-1
        mu = np.linspace(1, S[-1]/q, 200)
        v = (mu-1)**2/(q-1)
        B = ((1+2/d)*mu+np.sqrt(np.maximum((2/d*mu)**2-(1+4/d)*v, 0))).max()
        S.append(S[-1]+min(B, C[m-2]))
        if m == d+1:
            S[-1] = min(S[-1], 1+d+4)
    return np.array(S)


class Quad:
    def __init__(q, d, s, nr=48, na=48):
        q.s = s
        q.n = len(s)
        x, w = np.polynomial.legendre.leggauss(6)
        lo, hi = np.sqrt(s[:-1]), np.sqrt(s[1:])
        keep = s[1:] <= 2.2
        lo, hi = lo[keep], hi[keep]
        r = ((lo+hi)[:, None]/2+(hi-lo)[:, None]/2*x).ravel()
        wr = ((hi-lo)[:, None]/2*w).ravel()*d*r**(d-1)
        ph = (np.arange(na)+.5)*pi/na
        wa = np.sin(ph)**(d-2)
        wa /= wa.sum()
        c = np.cos(ph)
        q.K = KS
        q.A = q.hat(r*r)[0]
        sp_ = r[None, :, None]**2+KS[:, None, None]**2+2*KS[:, None, None]*r[None, :, None]*c
        q.sp = sp_
        q.w = wr[None, :, None]*wa[None, None, :]*np.ones_like(sp_)
        q.i = np.clip(np.searchsorted(s, sp_)-1, 0, q.n-2)
        q.t = (sp_-s[q.i])/(s[q.i+1]-s[q.i])
        q.over = np.maximum(sp_-s[-1], 0)
        q.t = np.where(sp_ > s[-1], 1, q.t)

    def hat(q, v):
        i = np.clip(np.searchsorted(q.s, v)-1, 0, q.n-2)
        t = (v-q.s[i])/(q.s[i+1]-q.s[i])
        H = np.zeros((len(v), q.n))
        H[np.arange(len(v)), i] = 1-t
        H[np.arange(len(v)), i+1] = t
        return H,

    def W(q, al, be, kap, grad=True):
        a = (q.A@al)[None, :, None]
        b = be[q.i]*(1-q.t)+be[q.i+1]*q.t+kap*q.over
        den = a+b+1e-12
        W = (q.w*a*b/den).sum((1, 2))
        if not grad:
            return W
        ga = (q.w*(b/den)**2).sum(2)@q.A
        gb = q.w*(a/den)**2
        nK = len(q.K)
        kk = (np.arange(nK)[:, None, None]*q.n)
        G = np.bincount((kk+q.i).ravel(), (gb*(1-q.t)).ravel(), nK*q.n)+np.bincount((kk+q.i+1).ravel(),
                                                                                    (gb*q.t).ravel(), nK*q.n)
        return W, ga, G.reshape(nK, q.n), (gb*q.over).sum((1, 2))


@lru_cache(None)
def quad(d, Z):
    return Quad(d, snode(Z))


def fitn(mg, rr, nS, nT, T, al, be):
    m = np.zeros((nT, nS))
    o = 0
    for r in rr:
        n = r.shape[0]
        c = r.tocoo()
        mu = (c.col >= 3)&(c.col < 3+nT)
        tid = np.zeros(n, int)
        tid[c.row[mu]] = c.col[mu]-3
        np.add.at(m, tid, 0)
        cnt = np.arange(n) % nS
        np.add.at(m, (tid, cnt), mg[o:o+n])
        o += n
    A = m@al
    B = m@be
    w = m.sum(1)
    ok = (w > 1e-6)&(A+B > 0)
    return T[ok], w[ok], A[ok]/w[ok], B[ok]/w[ok]


def solve(d, k, M, a, w, Z, xs, it=6, start=None, ratio=True, slack=3e-4, nT0=57, verbose=False, cap=4., h=None):
    p = d/2
    b = sqrt(1-a)
    U = 1-a
    L = max(0, 1-a-w)
    BB = om(d)**2/(2*pi)**d*M**p
    s = snode(Z)
    nS = len(s)
    Q = quad(d, Z)
    nx = len(xs)
    hv = [heat(d, k, M, x) for x in xs]
    av = np.array([h[0] for h in hv])
    tm = 4/d
    tb = ups(d, 1-L)-1 if ratio else np.array([])
    tb = tb[:max(3, int((tb < .25).sum()))]
    tb = np.minimum(tb, 4/d)
    T = np.concatenate([np.linspace(-1, -.3, 20), np.linspace(-.3, .4, nT0), np.linspace(.4, tm, 10)])
    T = np.unique(np.round(np.concatenate([T[T > -U], [-U, -L], tb[tb > -U]]), 9))
    nT = len(T)
    g = np.array([h[1]*T*T+np.exp(-x)*(np.exp(-x*T)-1+x*T) for h, x in zip(hv, xs)])
    y, wy = np.polynomial.legendre.leggauss(6)
    lo, hi = s[:-1], s[1:]
    ss = (lo+hi)[:, None]/2+(hi-lo)[:, None]/2*y
    ww = (hi-lo)[:, None]/2*wy*BB*p*ss**(p-1)
    tl = (ss-lo[:, None])/(hi-lo)[:, None]
    q = []
    Fw = []
    for c in CS:
        if c is None:
            q.append(0.)
            F = np.ones_like(ss)
        else:
            A = 1+2*b*c+c*c
            q.append((1+c/b)/A)
            F = A/np.maximum(np.sqrt(ss)+c, .3)**2
        W = np.zeros(nS)
        W[:-1] += (ww*F*(1-tl)).sum(1)
        W[1:] += (ww*F*tl).sum(1)
        Fw.append(W)
    q = np.array(q)
    J = len(q)
    nc = len(tb)
    nG = len(TGJ)
    de = kloss(M)
    Ph = kern(KS)
    nG = len(de)
    # layout
    o = 3+nT
    iN = o
    o += J*nS
    ic = o
    o += nc
    iw = o
    o += nx
    ia = o
    o += nS
    ib = o
    o += nS
    ik = o
    o += 1
    iC = o
    o += nG
    i0 = o
    o += 1
    iS = o
    o += nc
    nv = o
    Sm = sums(d)
    cst = np.zeros(nv)
    cst[1] = -1
    cst[2] = -(k-1-nc)
    cst[ic:ic+nc] = -1
    cst[iw:iw+nx] = av
    cst[iN:iN+J*nS] = np.concatenate(Fw)
    cst[ia:ia+nS] = Fw[0]
    cst[iC:iC+nG] = BB*(1-de)
    cst[i0] = -BB
    r2 = ups(d, 1)[0]
    CO = np.tril(np.ones((nc, nc)))
    RH = np.array([Sm[c+1]-1 for c in range(nc)])      # row e: modes 2..e+2
    if nc >= d:
        CO[d-1, 0] = 1+1/r2
        RH[d-1] = d+4+1/r2      # chord of lam1/lam2
    cst[iS:iS+nc] = RH-CO.sum(1)
    hT = np.ones(nT) if h is None else np.clip(h[0]+h[1]*T, 0, 1)
    ca = 2*hT-hT**2
    cb2 = hT**2
    tt = np.repeat(T, nS)
    st = np.tile(s, nT)

    def rows(col, sel, first=None):
        R = np.where(sel)[0]
        i = np.arange(len(R))
        n = R % nS
        e = [(i, 0*i, -tt[R]), (i, 0*i+col, 1.+0*i), (i, 3+R//nS, st[R]-1-tt[R]), (i, ia+n, -ca[R//nS]),
             (i, ib+n, cb2[R//nS])]+[(i, iN+j*nS+n, -1/(1+q[j]*tt[R]))
                                     for j in range(J)]+[(i, iw+0*i+u, -g[u][R//nS])
                                                         for u in range(nx)]+([] if first is None
                                                                              else ([(i, iS+0*i+c, tt[R]*RH[
                                                                                  c]) for c in range(nc)] if first < 0
                                                                                    else [(i, iS+0*i+c, -tt[R]*CO[c, first]) for c in range(first, nc)]))
        I, C, Y = (np.concatenate([z[h] for z in e]) for h in range(3))
        return sp.csr_matrix((Y, (I, C)), shape=(len(R), nv))
    m = nS*nT
    rr = [rows(1, tt <= -L+1e-12, -1),
          rows(2, np.ones(m, bool))]+[rows(ic+c, tt <= max(tb[c], -L)+1e-9, c) for c in range(nc)]
    i = np.arange(nT)
    A3 = sp.csr_matrix((np.ones(2*nT), (np.r_[i, i], np.r_[0*i+ik, 3+i])), shape=(nT, nv))
    i = np.arange(nT-1)
    A4 = sp.csr_matrix((np.r_[1+0.*i, -1-0.*i], (np.r_[i, i], np.r_[4+i, 3+i])), shape=(nT-1, nv))
    z0 = np.zeros((1, nv))
    z0[0, iC:iC+nG] = -1
    z0[0, i0] = 1
    base = sp.vstack(rr+[A3, A4, sp.csr_matrix(z0)]).tocsr()
    bb = np.concatenate([np.zeros(base.shape[0]-(nT-1)-1), .3*np.diff(T), [-slack]])
    low = np.full(nv, -np.inf)
    up = np.full(nv, np.inf)
    low[0], up[0] = -5, 5
    low[iN:iN+J*nS] = 0
    up[iN:iN+J*nS] = 8
    N0 = up[iN:iN+J*nS].reshape(J, nS)
    N0[:, -1] = 0
    N0[-1, s < .3] = 0
    low[iw:] = 0
    up[iw:iw+nx] = 1
    low[i0] = -np.inf
    Aeq = np.zeros((1, nv))
    Aeq[0, iw:iw+nx] = 1
    al, be, kap = start if start is not None else (np.maximum(np.where(s < .9, 1, .6)*(Z-s), 0), np.maximum(s-Z, 0), 1.)
    cuts = []
    cr = []
    best = (-1e9, None)

    def cut(al, be, kap):
        W, ga, gb, gk = Q.W(al, be, kap)
        C = np.zeros((len(KS), nv))
        C[:, i0] = 1
        C[:, iC:iC+nG] = -Ph
        C[:, ia:ia+nS] = -ga
        C[:, ib:ib+nS] = -gb
        C[:, ik] = -gk
        return C, np.full(len(KS), -slack)
    C, cb = cut(al, be, kap)
    cuts.append(C)
    cr.append(cb)
    tr = .35
    for t in range(it):
        # step LP with accumulated cuts and trust region; then true value at fixed weights
        up[ia:ia+nS] = np.minimum(cap, al+tr)
        low[ia:ia+nS] = np.maximum(0, al-tr)
        up[ib:ib+nS] = np.minimum(3*cap, be+tr)
        low[ib:ib+nS] = np.maximum(0, be-tr)
        up[ik] = kap+tr
        low[ik] = max(0, kap-tr)
        if t == 0:
            low[ia:ia+nS] = up[ia:ia+nS] = al
            low[ib:ib+nS] = up[ib:ib+nS] = be
            low[ik] = up[ik] = kap
        z = linprog(cst, A_ub=sp.vstack([base, sp.csr_matrix(np.vstack(cuts))]).tocsr(),
                    b_ub=np.r_[bb, np.concatenate(cr)], A_eq=Aeq, b_eq=[1], bounds=np.c_[low, up], method='highs-ipm')
        if z.x is None:
            print("FAIL", z.message, flush=True)
            return best+(z.message,)
        na, nb, nk = z.x[ia:ia+nS], z.x[ib:ib+nS], z.x[ik]
        # true: rescale psi down by worst violation
        W = Q.W(na, nb, nk, False)
        ps = z.x[i0]-Ph@z.x[iC:iC+nG]
        viol = max(0, (ps-W+slack).max())
        val = -z.fun-BB*viol
        if verbose:
            print(t, 'model', round(-z.fun, 4), 'true', round(val, 4), 'tr', round(tr, 3), flush=True)
        if val > best[0]:
            best = (val, (na, nb, nk, z.x), fitn(-z.ineqlin.marginals[:base.shape[0]], rr, nS, nT, T, na, nb))
        else:
            tr *= .4
        if t and viol*BB < 3e-4:
            break
        al, be, kap = na, nb, nk
        C, cb = cut(al, be, kap)
        cuts.append(C)
        cr.append(cb)
    return best


XS = (1., 1.1, 1.2)


def point(t):
    k, a, w = t
    M = target(3, k)*(1+1e-5)
    L = max(0, 1-a-w)
    for x in XS:
        av, K = heat(3, k, M, x)
        if K*L*L+exp(-x)*(exp(x*L)-1-x*L) > av:
            return t, None
    o = solve(3, k, M, a, w, 1.685, XS, it=4, slack=1.5e-4, h=(.985, .02))
    return t, round(float(o[0]), 3)


if __name__ == '__main__':
    ks = [int(v) for v in sys.argv[1:]] or [165, 175, 185, 195, 210]
    ts = [(k, a, .01) for k in ks for a in (.15, .2, .25, .28, .32, .4)]
    with ProcessPoolExecutor(5) as ex:
        R = dict(ex.map(point, ts))
    for k in ks:
        print(k, '  '.join('%.2f: %s' % (t[1], 'heat' if R[t] is None else '%+.3f' % R[t]) for t in ts if t[0] == k),
              flush=True)
