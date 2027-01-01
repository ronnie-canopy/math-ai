#!/usr/bin/env python3
"""Independent floating point test of the coupled ball comparison (Theorems 4.5, 5.2 and 6.5 of tex/every-index.tex).

It is not a proof. The interval programs check transformed inequalities. This one takes the quadratic form
  L = D_{1,eta}(u)+D_{1+c0,y-c0}(v)-Q_{lambda2}(F_A U)
as first defined and finds its least Ritz value in each angular degree, with cubic elements in log(r/R). Ball modes
come from a Jacobi polynomial Ritz method. Only the tables of weights are imported from the interval programs.
A negative value flags a trial field for rigorous checking. Degree zero of u must give zero, the equality case.
Codex corrected the compressed transverse term and the shift used to locate the least eigenvalue.

  python check_coupled_ritz.py [radii per row, default 2] [seed]
"""
import os
import sys
import time

for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    os.environ.setdefault(v, "1")
import numpy as np
import scipy.sparse as sp
from numpy.polynomial.legendre import leggauss
from scipy.interpolate import PchipInterpolator
from scipy.linalg import cholesky_banded, eigh
from scipy.sparse import diags
from scipy.sparse.linalg import eigsh
from scipy.special import eval_jacobi as jac

KI = [0, .025, .07, .14, .3, .6, .82, .95, 1.1]
KP = [0, .02, .05, .09, .13, .17, .21, .25, .29, .34]
KY = [0, .025, .05, .08, .12, .16, .2, .25, .3]
KG = [0, .03, .07, .12, .17, .22, .28, .36, .5]


def Sf(K, r):
    return np.sinh(r) if K < 0 else np.sin(r) if K > 0 else r


def Cf(K, r):
    return np.cosh(r) if K < 0 else np.cos(r) if K > 0 else np.ones_like(r)


def dj(j, a, b, z):
    return (j+a+b+1)/2*jac(j-1, a+1, b+1, z) if j else 0*z


def ballmodes(d, K, R, M=None):
    """returns lam1, lam2 and callables for g, g' on [0,R] (g(R)=1)"""
    M = M or 26+int(5*R)*(K < 0)
    N = d-1
    x, w = leggauss(200)
    x = (x+1)/2
    w = w/2
    r = R*x
    meas = w*R*x**N
    q = 1/r-Cf(K, r)/Sf(K, r)     # modes carry the factor (r/S)^(N/2), q=(log(r/S))'
    out = []
    for nu in (0, 1):
        z = 2*x*x-1
        be = (N-1)/2+nu
        nz = [np.sqrt(np.sum(w*x**(N+2*nu)*(1-x*x)**2*jac(j, 2, be, z)**2)) for j in range(M)]
        V = np.stack([jac(j, 2, be, z)/nz[j] for j in range(M)], 1)
        dV = np.stack([dj(j, 2, be, z)/nz[j] for j in range(M)], 1)*(4*x)[:, None]
        f = x**nu*(1-x*x)
        df = (nu*(x**(nu-1) if nu else 0)*(1-x*x)-2*x*x**nu)
        F = f[:, None]*V
        dF = (df[:, None]*V+f[:, None]*dV)/R+N/2*q[:, None]*F
        A = (dF*meas[:, None]).T@dF
        if nu:
            A += (F*(meas*N/Sf(K, r)**2)[:, None]).T@F
        B = (F*meas[:, None]).T@F
        e, c = eigh(A, B)
        out.append((e[0], c[:, 0]/np.array(nz)))

    def poly(c, x, nu):
        z = 2*x*x-1
        be = (N-1)/2+nu
        return sum(c[j]*jac(j, 2, be, z) for j in range(M)), sum(c[j]*dj(j, 2, be, z) for j in range(M))*4*x
    c0, c1 = out[0][1], out[1][1]
    g1 = poly(c1, np.array([1.]), 1)[0][0]/poly(c0, np.array([1.]), 0)[0][0]

    def g(r):
        x = r/R
        a, da = poly(c1, x, 1)
        b, db = poly(c0, x, 0)
        q = a/b
        dq = da/b-a*db/b**2
        return x*q/g1, (q+x*dq)/g1/R
    return out[0][0], out[1][0], g


def weights(d, K, R, lam, delta, g, par, typ):
    N = d-1

    def s2(r):
        return (r/Sf(K, r))**2
    D0 = delta*R*R-N*s2(R)
    H0 = D0/3
    if typ == 1:
        b, c, a0, M, vm, vp, c0, wm, wp, mm, mp, qm, qp, aj = [float(v) for v in par]
        y0 = M*s2(R)/D0
        be = 1+c0*y0

        def sh(x, v, m, q, w):
            return (v+(1-v+m*x+q*x*x)*np.exp(-x*x/w/w), ((m+2*q*x)-2*x/w/w*(1-v+m*x+q*x*x))*np.exp(-x*x/w/w))

        def f(r):
            s = np.log(r/R)
            inn = s < 0
            G = np.ones_like(r)
            dG = 0*r
            G[inn], dG[inn] = g(r[inn])
            a, da = sh(-s, vm, mm, qm, wm)
            a2, da2 = sh(s, vp, mp, qp, wp)
            y = y0*np.where(inn, a, a2)
            dy = y0*np.where(inn, -da, da2)/r
            h = 1+b*s
            eta = np.where(inn, 0, H0*s*s/h**2)
            deta = np.where(inn, 0, H0*2*s/h**3)/r
            return G, dG, eta, deta, y, dy
    else:
        Z = [float(v) for v in par]
        M = Z[0]
        y0 = M*s2(R)/D0
        be = 1+Z[-1]*y0
        P = [PchipInterpolator(k, v)
             for k, v in ((KI, [1]+Z[1:9]), (KP, [1]+Z[9:18]), (KY, [1]+Z[18:26]), (KG, Z[26:34]+[0.]))]
        kn = [KI[-1], KP[-1], KY[-1], KG[-1]]

        def ev(i, x):
            return (P[i](np.minimum(x, kn[i])), np.where(x < kn[i], P[i](np.minimum(x, kn[i]), 1), 0))

        def f(r):
            s = np.log(r/R)
            u = abs(s)
            inn = s < 0
            G = np.ones_like(r)
            dG = 0*r
            G[inn], dG[inn] = g(r[inn])
            Yi, dYi = ev(0, u)
            Po, dPo = ev(1, u)
            Yo, dYo = ev(2, u)
            g2, dg2 = ev(3, u)
            G = np.where(inn, G, 1+u*u*g2)
            dG = np.where(inn, dG, (2*u*g2+u*u*dg2)/r)
            uu = np.minimum(u, kn[1])
            ph = np.where(inn, 1-G*G, H0*uu**2*Po)
            dph = np.where(inn, -2*G*dG, np.where(u < kn[1], H0*(2*u*Po+u*u*dPo), 0)/r)
            eta = np.where(inn, 0, ph+G*G-1)
            deta = np.where(inn, 0, dph+2*G*dG)
            t = y0*Yo
            y = np.where(inn, y0*Yi, t+G*G-1)
            dy = np.where(inn, -y0*dYi/r, y0*dYo/r+2*G*dG)
            return G, dG, eta, deta, y, dy
    return f, be


def smesh(lo, hi, node, n):
    """graded mesh in s=log(r/R) with nodes at 0 and -node"""
    def a(L):
        return np.sinh(np.linspace(0, np.arcsinh(L/.01), n))*.01
    s = np.r_[-a(-lo)[::-1], a(hi)[1:]]
    i = np.argmin(abs(s+node))
    s[i] = -node
    return s, i


def form(d, K, R, par, node, typ, degs, n=160, shi=None, rank=None):
    N = d-1
    l1, l2, g = ballmodes(d, K, R)
    rho2 = N*N/4
    pen = (l1-rho2) if K < 0 else l1 if K == 0 else l1-d
    wf, be = weights(d, K, R, l1, l2-l1, g, par, typ)
    c0 = be-1
    hi = np.log(np.pi/2/R) if K > 0 else (shi or 2.2)
    lo = -7.
    s, inode = smesh(lo, min(hi, 40), node, n)
    ne = len(s)-1
    q, w = leggauss(8)
    # P3 Lagrange
    nd = np.array([-1, -.5, .5, 1.])
    co = np.linalg.inv(np.vander(nd, 4, increasing=True))
    Vq = np.vander(q, 4, increasing=True)
    phi = Vq@co
    dphi = np.c_[0*q, Vq[:, 0], 2*q, 3*q*q]@co
    h = np.diff(s)[:, None]
    S = (s[:-1, None]+s[1:, None])/2+h/2*q
    r = R*np.exp(S)
    ww = h/2*w
    G, dG, eta, deta, y, dy = [v.reshape(r.shape) for v in wf(r.ravel())]
    W = G*G
    # field = xi*chi, chi=sqrt(r)/S^(N/2). measure S^N dr = S^N r ds. d/dr=(1/r)d/ds
    ct = r*Cf(K, r)/Sf(K, r)
    lch = .5-N/2*ct     # d log chi/ds
    J = r*r                                    # S^N*chi^2*r = r^2
    B0 = phi[None]*np.ones((ne, 1, 1))
    D0 = dphi[None]*(2/h)[:, :, None]+lch[:, :, None]*B0   # chi^-1 d/ds (chi xi)
    Dr = D0/r[:, :, None]
    idx = 3*np.arange(ne)[:, None]+np.arange(4)
    nn = 3*ne+1

    def asm(c, A, B):
        return np.einsum('eq,eqi,eqj->eij', c*ww*J, A, B)
    sig = 1/Sf(K, r)**2

    def D(beta, f, df, L):
        m = beta+f
        return asm(m, Dr, Dr)+.5*(asm(df, B0, Dr)+asm(df, Dr, B0))+asm(m*(L*sig-l1)-pen/(4*beta)*f*f, B0, B0)
    dg = (dG/1)[:, :, None]*B0+G[:, :, None]*Dr

    def QF(L, k):
        return asm(np.ones_like(r), dg, dg)+asm(W*(sig*(L+N+2*k)-l2), B0, B0)
    ph = 1+eta-W
    t = 1+y-W
    if not (ph.min() > 0 and t.min() > 0):
        raise ValueError('weights')

    def band(E, m=1):
        M = np.zeros((4, nn))
        for a in range(4):
            for b in range(a+1):
                np.add.at(M, (a-b, idx[:, b]), E[:, a, b])
        return M

    def mass(c):
        return np.einsum('eq,eqi,eqj->eij', c*ww, B0, B0)

    def mineig(A, Mm, free):
        """banded lower storage, removing dofs not in free"""
        n_ = A.shape[1]
        off = np.zeros(n_, bool)
        off[free] = True
        for k in range(A.shape[0]):
            j = np.arange(n_-k)
            z = ~(off[j]&off[j+k])
            A[k, j[z]] = 0
            Mm[k, j[z]] = 0
        A[0, ~off] = 1e6*1.
        Mm[0, ~off] = 1.
        return eigh_band(A, Mm)
    allf = np.arange(nn)
    res = {}

    def ends(nd_):
        return allf[1:] if K > 0 and nd_ % 2 == 0 else allf[1:-1]
    # axial degree 0
    res['ax0'] = mineig(band(D(1, eta, deta, 0)-QF(0, 0)), band(mass(ph)), ends(0))
    f = ends(0)
    f = f[f != 3*inode]
    res['R0'] = mineig(band(D(be, y-c0, dy, 0)-QF(0, 0)), band(mass(t)), f)
    for n_ in degs:
        L = n_*(n_+d-2)
        res['s%d' % n_] = mineig(band(D(be, y-c0, dy, L)-QF(L, n_)), band(mass(t)), ends(n_))
        # The compressed block changes both entries of K, while L stays fixed.
        shift = d-2 if rank is None else rank
        A = D(1, eta, deta, L)-QF(L, 0)
        B = D(be, y-c0, dy, L)-QF(L, -shift)
        C = -2*np.sqrt(n_*(n_+shift))*asm(W*sig, B0, B0)
        # interleave
        M = np.zeros((8, 2*nn))
        Mm = np.zeros((8, 2*nn))
        for a in range(4):
            for b in range(4):
                j = idx[:, b]
                if a >= b:
                    np.add.at(M, (2*(a-b), 2*j), A[:, a, b])
                    np.add.at(M, (2*(a-b), 2*j+1), B[:, a, b])
                    np.add.at(M, (2*(a-b)+1, 2*j), C[:, a, b])      # row 2i+1 (v), col 2j (u)
                if a > b:
                    np.add.at(M, (2*(a-b)-1, 2*j+1), C[:, a, b])     # row 2i (u), col 2j+1 (v)
        m1, m2 = mass(ph), mass(t)
        for a in range(4):
            for b in range(a+1):
                np.add.at(Mm, (2*(a-b), 2*idx[:, b]), m1[:, a, b])
                np.add.at(Mm, (2*(a-b), 2*idx[:, b]+1), m2[:, a, b])
        e = ends(n_)
        res['p%d' % n_] = mineig(M, Mm, np.r_[2*e, 2*e+1])
    return l1, l2, res


def eigh_band(A, M):
    n = A.shape[1]
    o = list(range(A.shape[0]))

    def f(B):
        return (lambda T: T+sp.tril(T, -1).T)(diags([B[k, :n-k] for k in o], [-k for k in o], format='csc')).tocsc()
    # Shift-invert returns the nearest Ritz value. Start below the spectrum,
    # including for controls with strongly negative eigenvalues.
    cholesky_banded(M, lower=True)
    sigma = -1.
    for _ in range(60):
        try:
            cholesky_banded(A-sigma*M, lower=True)
            break
        except np.linalg.LinAlgError:
            sigma *= 2
    else:
        raise ArithmeticError("could not bracket the least Ritz value")
    return float(eigsh(f(A), k=1, M=f(M), sigma=sigma, which='LM', return_eigenvectors=False, tol=1e-9)[0])


DEG = [1, 2, 3, 4, 6, 10, 20, 40, 120]


def one(a):
    K, d, R, par, node, typ, rank = a
    return a, form(d, K, R, par, node, typ, DEG, shi=2.5 if R < 3 else 1.6, rank=rank)[2]


def least(r):
    # s: unpaired degrees, p: pairs
    return {k: min(v for q, v in r.items() if q.startswith(k)) for k in ('ax', 'R0', 's', 'p')}


def main():
    from multiprocessing import Pool

    import check_hyperbolic_coupled as H
    import check_spherical_coupled as Q
    k = int(sys.argv[1]) if len(sys.argv) > 1 else 2
    rng = np.random.default_rng(int(sys.argv[2]) if len(sys.argv) > 2 else 1)
    t = time.time()
    J = []
    for w in H.rows():
        A, B = float(w[1]), float(w[2])
        for R in [A, B, *rng.uniform(A, B, k)]:
            J.append((-1 if R > 0 else 0, int(w[0]), float(R) or 1., w[6:], float(w[5]), 2 if len(w) == 41 else 1,
                      None))
    for w in Q.rows():
        A, B = float(w[1]), float(w[2])
        for R in [A or 1e-3, B, *rng.uniform(A, B, k)]:
            J.append((1, int(w[0]), float(R), Q.WEIGHTS[w[6]].split(), float(w[5]), 2, None))
    J.append((0, 16, 1., H.RANK5, .3, 2, 10))
    free = next(w for w in H.rows() if len(w) == 41)[6:]
    const = next(w for w in H.rows() if w[0] == '14')[6:]
    C = [(0, d, 1., free, .3, 2, None) for d in (16, 17, 18)]+[(0, d, 1., const, .176, 1, None) for d in (15, 16, 18)]
    bad = 0
    low = {}
    with Pool(max(1, min(8, (os.cpu_count() or 2)-2))) as P:
        for a, r in P.imap_unordered(one, J, chunksize=4):
            m = least(r)
            ok = abs(m['ax']) < 1e-4 and min(m['R0'], m['s'], m['p']) > 0
            bad += not ok
            if not ok:
                print('NEGATIVE', a[:3], m)
            for q, v in m.items():
                low[q] = min(low.get(q, (9e9,)), (v,)+a[:3])
        for a, r in P.imap(one, C):
            m = least(r)
            ok = min(m.values()) < -1e-2
            bad += not ok
            print('control, weights moved to flat dimension', a[1],
                  'negative as required' if ok else 'POSITIVE, ERROR', {q: round(float(v), 3) for q, v in m.items()})
    print(len(J), 'cases. Least values with (geometry, dimension, radius):')
    for q, v in low.items():
        print('  %-3s %.6g' % (q, v[0]), v[1:])
    print('PASS' if not bad else 'FAIL', '%.0f s' % (time.time()-t))
    sys.exit(bool(bad))


if __name__ == '__main__':
    main()
