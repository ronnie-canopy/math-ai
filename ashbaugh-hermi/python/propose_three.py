"""Floating point proposals for certify_three.py. Prepared for Lotfi Hermi.

Nothing computed here is trusted. It writes three_witnesses.json.gz.
"""
import gzip
import json
import time
from concurrent.futures import ProcessPoolExecutor
from math import pi, sqrt

import certify_three as C
import numpy as np
import scipy.sparse as sp
from flint import arb
from scipy.optimize import linprog


def fl(q):
    return float(q.p)/float(q.q)


SLACK = 1e-5
G, Y, B = (np.array([fl(v) for v in s]) for s in (C.GAU, C.YUK, C.BAL))


def cells(j):
    return [float(v) for v in C.lower_cell(*j)]


def hat(z):
    return 3*(np.sin(z)-z*np.cos(z))/z**3 if z > 0 else 1.


def fit_psi(l, near, far, V, M):
    n = len(G)+len(Y)+len(B)
    rows, rhs = [], []
    bend = np.r_[2*G, 2/Y**2, B**2/5]

    def phi(K):
        return np.r_[np.exp(-G*K*K), 1/(1+K*K/Y**2), [hat(p*K) for p in B]]
    for c, v in zip(near+far, V):
        K0, K1 = c[0][0]/c[0][1], c[1][0]/c[1][1]
        if c in near:
            for K, w in zip((K0, K1), v):
                rows.append(np.r_[-phi(K)+bend*(K1-K0)**2/8, 1])
                rhs.append(w-SLACK)
        else:
            low = [hat(p*K1) if p*K1 < 4.4 else -3*sqrt(1+(p*K0)**2)/(p*K0)**3 for p in B]
            rows.append(np.r_[-phi(K1)[:len(G)+len(Y)], -np.array(low), 1])
            rhs.append(v[0]-SLACK)
    K0 = far[-1][0][0]/far[-1][0][1]
    rows.append(np.r_[np.zeros(len(G)+len(Y)), 3*np.sqrt(1+(B*K0)**2)/(B*K0)**3, 1])
    rhs.append(V[-1][0]-SLACK)
    t, X, d = G/M, Y*sqrt(M), B/sqrt(M)
    ell = np.r_[3*np.sqrt(t/pi)-2*t**1.5/sqrt(pi), 1.5/X-1.5/X**3, 9*d/16-d**3/32]
    o = linprog(np.r_[1-ell, -1], A_ub=np.array(rows), b_ub=rhs, bounds=[(0, None)]*n+[(None, None)], method="highs")
    c = np.round(o.x[:-1]*1e6).astype(int).tolist()
    i, j = len(G), len(G)+len(Y)
    return {"C0": int(o.x[-1]*1e6)-1, "g": c[:i], "y": c[i:j], "b": c[j:]}, -o.fun


def bin_lp(job):
    g, a, w, psis, avs = job
    ks = sorted({g[0], (g[0]+g[1])//2, g[1]})
    U, L, tb = C.geometry(a, w)
    T = np.array([fl(v) for v in C.mesh(U, L, tb)])
    s = np.array([fl(v) for v in C.SQ])
    nT, nS, nc, J = len(T), len(s), len(tb), len(C.CS)
    x, z = 1.1, 1.685
    K, _ = map(float, C.heat_constants(C.X))
    q, W = C.cost_weights(arb(1-a).sqrt())
    q, W = np.array([float(v) for v in q]), np.array([[float(v) for v in r] for r in W])
    al = np.array([[float(v) for v in r] for r in C.SHAPES])
    be = np.maximum(s-z, 0)
    h = .985+.02*T
    nl = len(al)
    # layout: t, lam, sig, nu, mu, N, h1, hs, h2
    o_l, o_s, o_n, o_m = 1, 1+nl, 2+nl, 3+nl
    o_N = o_m+nT
    o_1 = o_N+J*nS
    o_h, o_2 = o_1+1, o_1+1+nc
    o_e = o_2+1                 # positive part of the slope term of mu
    nv = o_e+nT-1
    heat = K*T*T+np.exp(-x)*(np.exp(-x*T)-1+x*T)
    blocks, rhs = [], []

    dT = np.diff(T)
    base = 2*K+x*x*np.exp(-x*(1+T[:-1]))

    def rows(upto, col, slope):
        """H at both ends of every T cell, less the curvature loss of the cell."""
        cell = np.where(T[1:] <= upto+1e-12)[0]
        cl, t = np.r_[cell, cell], np.r_[cell, cell+1]
        cl, t = np.repeat(cl, nS), np.repeat(t, nS)
        n = np.tile(np.arange(nS), 2*len(cell))
        r = np.arange(len(t))
        d8 = dT[cl]**2/8
        e = [(r, 0*r+col, 1.+0*r), (r, 0*r+o_s, -T[t]), (r, o_m+t, s[n]-1-T[t]), (r, o_e+cl, d8)]
        e += [(r, 0*r+o_l+i, -(al[i][n]*(2*h[t]-h[t]**2)-be[n]*h[t]**2)) for i in range(nl)]
        e += [(r, o_N+j*nS+n, -1/(1+q[j]*T[t])+d8*2*q[j]**2/(1+q[j]*T[cl])**3) for j in range(J)]
        if slope:
            e.append((r, 0*r+o_n, -slope*T[t]))
        R, Cc, V = (np.concatenate([u[i] for u in e]) for i in range(3))
        blocks.append(sp.csr_matrix((V, (R, Cc)), shape=(len(r), nv)))
        rhs.append(heat[t]-d8*base[cl])
    sr, sc = fl(C.SUMR), [fl(v) for v in C.SUMC]
    rows(-fl(L), o_1, -sr)
    for i in range(nc):
        rows(fl(tb[i]), o_h+i, sc[i] if i < 3 else 0)
    rows(4/3, o_2, 0)
    A = np.zeros((nT+nT-1+len(ks), nv))
    bb = np.zeros(len(A))
    A[np.arange(nT), o_m+np.arange(nT)] = 1
    A[:nT, o_l:o_l+nl] = (h*h)[:, None]
    bb[:nT] = -1e-5
    i = np.arange(nT-1)
    A[nT+i, o_m+i+1], A[nT+i, o_m+i], A[nT+i, o_e+i] = 2/dT, -2/dT, -1
    for u, k in enumerate(ks):
        M = C.target(k)
        BB = float(2*M**C.f(3, 2)/(9*C.pi))
        r = 2*nT-1+u
        A[r, 0], A[r, o_1], A[r, o_h:o_h+nc], A[r, o_2] = 1, -1, -1, -(k-1-nc)
        A[r, o_N:o_1] = BB*W.ravel()
        A[r, o_l:o_l+nl] = [BB*(al[i]@W[0]-float(C.loss(M, p))) for i, p in enumerate(psis)]
        A[r, o_n] = sr-sum(sc)
        bb[r] = -float(arb(*avs[str(k)]))
    lo, up = np.full(nv, -np.inf), np.full(nv, np.inf)
    lo[o_l:o_s], up[o_l:o_s] = 0, 3
    lo[o_e:] = 0
    lo[o_s], up[o_s], lo[o_n], up[o_n] = -5, 5, 0, 5
    lo[o_N:o_1], up[o_N:o_1] = 0, 8
    NN = up[o_N:o_1].reshape(J, nS)
    NN[:, -1] = 0
    NN[-1, :C.ZERO0] = 0
    up[0] = 3
    c = np.zeros(nv)
    c[0] = -1
    o = linprog(c, A_ub=sp.vstack(blocks+[sp.csr_matrix(A)]).tocsr(), b_ub=np.r_[np.concatenate(rhs), bb],
                bounds=np.c_[lo, up], method="highs-ipm")
    if o.x is None:
        return None, (g, fl(a), o.message)
    v = o.x

    def r6(u):
        return np.round(np.asarray(u)*1e6).astype(int).tolist()
    N = np.clip(v[o_N:o_1].reshape(J, nS), 0, NN)
    N[N < 2e-6] = 0
    lam = np.maximum(v[o_l:o_s], 0)
    wit = dict(k=list(g), a=[int(a.p), int(a.q)], w=[int(w.p), int(w.q)], lam=r6(lam), sig=r6(v[o_s]),
               nu=r6(max(v[o_n], 0)), mu=r6(v[o_m:o_N]), N=r6(N))
    return wit, (g, fl(a), v[0])


def generate(path, groups=None, only=None):
    t0 = time.time()
    ev = C.roots()
    avs = C.available(ev)
    near, far = C.kcells()
    with ProcessPoolExecutor(7) as pool:
        psis = []
        for l in range(len(C.SHAPES)):
            V = list(pool.map(cells, [(l, c) for c in near+far], chunksize=8))
            p, d = fit_psi(l, near, far, V, float(C.target(185)))
            print("shape", l, "loss %.5f" % d, flush=True)
            psis.append(p)
        jobs = [(g, a, w, psis, avs) for g in (groups or C.GROUPS) for a, w in C.bins(g[1])
                if (only is None or fl(a) in only) and not C.heat_only(a, w, *g, avs)]
        print(len(jobs), "programs", round(time.time()-t0, 1), flush=True)
        res = list(pool.map(bin_lp, jobs, chunksize=2))
    bad = [m for w, m in res if w is None]
    assert not bad, bad[:3]
    for g in (groups or C.GROUPS):
        r = [m for w, m in res if m[0] == g]
        if r:
            u = min(r, key=lambda m: m[2])
            print(g, "least %.4f at %.2f" % (u[2], u[1]), flush=True)
    print("proposals in %.0f s" % (time.time()-t0))
    if groups is None:
        with gzip.open(path, "wt") as fh:
            json.dump(dict(psi=psis, bins=[w for w, m in res]), fh, separators=(",", ":"))
    return psis, [w for w, m in res], avs
