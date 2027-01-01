#!/usr/bin/env python3
"""Interval verification of the coupled ball comparison on spheres S^d, dimensions 4 and up.

See Theorem 5.2 of tex/every-index.tex and the twenty-seventh reading of notes/literature-review-dec29.md.
The coefficients are those of Theorem 4.5 in tex/every-index.tex with sigma=(r/sin r)^2, kappa=r cot r,
a^2=lambda_1+rho^2, and e^2=lambda_1-d in place of a^2 in the square of f.
The form lives on the near hemisphere r<=pi/2 and has the end term
(x^2+z^2)/2 there. Odd degrees vanish at the equator. Interval arithmetic, comparison sweeps and the test of a matrix
inequality come from check_hyperbolic_coupled.py. Below are the functions that differ on the sphere.

  python check_spherical_coupled.py            all rows
  python check_spherical_coupled.py 4 5        selected dimensions
  python check_spherical_coupled.py 9:0-2      rows 0 and 1 of dimension 9
  python check_spherical_coupled.py quick      one radius cell from each row and the controls
"""
import sys
import time
from fractions import Fraction
from math import comb, factorial

import numpy as np
from check_hyperbolic_coupled import (
    DN,
    E1,
    E2,
    KG,
    KI,
    KP,
    KY,
    UP,
    Fail,
    I,
    barrier,
    big,
    coarse,
    col,
    dec,
    expi,
    hi,
    hull,
    isq,
    lo,
    mesh,
    mid,
    mul,
    positive,
    q,
    reg,
    sing,
    slopes,
    starts,
    table,
)
from flint import acb, arb

# these only steer the proposals. Degree one vanishes at the equator, so its barrier may start at any P1
JA, JB, JC, P1 = .45, .95, 7., 150.


def freq(d, n, R, guess=None):
    """enclosure of the scaled frequency kR of angular order n, by a certified change of sign"""
    N = d-1
    if R == 0:
        nu = arb(d)/2-1+n

        def f(A):
            return (arb(A)**2/-4).hypgeom_0f1(nu+1)
    else:
        R = arb(R)
        z = acb(((R/2).sin())**2)
        u = arb(N)/2+n
        w = acb(arb(d)/2+n)

        def f(A):
            return z.hypgeom_2f1(acb(u+arb(A)/R), acb(u-arb(A)/R), w).real
    a = b = None
    e = 1e-9
    while guess is not None and e < .02:
        if f(guess-e) > 0 and f(guess+e) < 0:
            a, b = guess-e, guess+e
            break
        e *= 30
    if a is None:
        a = 3.0
        if not f(a) > 0:
            raise ValueError('start')
        while True:
            b = a+.0625
            v = f(b)
            if v < 0:
                break
            if not v > 0 or a > 16:
                raise ValueError('sign')
            a = b
    while b-a > 1e-8:
        m = (a+b)/2
        v = f(m)
        if v > 0:
            a = m
        elif v < 0:
            b = m
        else:
            break
    # Opposite signs, positive first. At the third scaled frequency k the first zero is at least
    # sqrt(pi^2+u*(u-1))/k and consecutive zeros differ by at least pi/k, since the
    # potential u*(u-1)*sigma/t^2 is nonnegative. So k >= 2*pi+sqrt(pi^2+u*(u-1)).
    u = arb(N)/2+n
    if not (0 < a < b and arb(b) < 2*arb.pi()+(arb.pi()**2+u*(u-1)).sqrt()):
        raise Fail('third zero bound')
    return a, b


def levels(d, Re, sub=16):
    """on each radius cell: enclosures of (aR)^2 and of (b^2-a^2)R^2. The scaled frequencies increase in R"""
    r = []
    A = [[], []]
    for i in range(len(Re)-1):
        r += [Re[i]+(Re[i+1]-Re[i])*k/sub for k in range(sub)]
    r = np.array(r+[Re[-1]])
    if not (np.diff(r) > 0).all():
        raise Fail("grid")
    for n in (0, 1):
        for i, x in enumerate(r):
            g = None
            if i > 1:
                g = sum(A[n][-1])/2+(sum(A[n][-1])-sum(A[n][-2]))/2*(r[i]-r[i-1])/(r[i-1]-r[i-2])
            elif i:
                g = sum(A[n][-1])/2
            A[n].append(freq(d, n, float(x), g))
    q2 = [I([v[0] for v in A[n][:-1]], [v[1] for v in A[n][1:]]).sq() for n in (0, 1)]
    D = q2[1]-q2[0]
    K = len(Re)-1

    def c(v):
        return I(v.l.reshape(K, sub).min(1), v.h.reshape(K, sub).max(1))
    return c(q2[0]), c(D)


def kap(z):
    return z*z.cot()


def sig(z):
    return (z/z.sin())**2


def kk(z):
    return (1-sig(z))/z**2 if z > .02 else -(arb(1)/3+z*z/15+arb(0, 1)*z**4*.011)   # decreasing


def ball(d, Re, X, m_):
    """enclosures inside the ball on the mesh X for the radius cells Re; boundary expansions on the first m_ cells"""
    N = d-1
    rho = N/2.
    P = rho*(rho-1)
    K = len(Re)-1
    R2 = I(Re[:-1], Re[1:]).sq()
    n = len(X)-1
    a2, dR = levels(d, [float(v) for v in Re])
    tn = [(-arb(float(x))).exp() for x in X]
    t2n = [(-2*arb(float(x))).exp() for x in X]
    t2 = col(I([lo(v) for v in t2n[1:]], [hi(v) for v in t2n[:-1]]))
    x = col(I(X[:-1], X[1:]))
    dX = [I(X[i+1])-I(X[i]) for i in range(n)]
    ka = table(kap, (1., 1.), Re, tn, 0)
    si = table(sig, (1., 1.), Re, tn, 1)
    Kh = table(kk, (DN(-1/3), UP(-1/3)), Re, tn, 1)*R2
    z1 = [sig(arb(float(r))) if r else arb(1) for r in Re]
    sR = I([lo(v) for v in z1[:-1]], [hi(v) for v in z1[1:]])
    D0 = dR-N*sR
    H0 = D0/3.
    if not (D0.l > 0).all():
        raise Fail('D0')
    e2 = np.array([[lo(v), hi(v)] for v in [2*E1(arb(2*float(y))) for y in X]])
    e2 = col(I(e2[1:, 0], e2[:-1, 1]))
    # boundary region
    xb = x[:m_]
    kb = ka[:m_]
    sb = si[:m_]
    tb = t2[:m_]
    Xb = X[:m_+1]
    S1 = sing(lambda i, y: 2*sb[i]*(kb[i]-1), 1, Xb, K, 'sigma')
    s1 = sing(lambda i, y: (kb[i]-1)*(1+xb[i]*y), 1, Xb, K, 'rootsigma')
    tau = sing(lambda i, y: -1-xb[i]*(y+y.sq()+a2*tb[i]-P*sb[i]), 2, Xb, K, 'tau')
    eD = -(dR*e2[:m_]+N*S1)/D0
    eta = sing(lambda i, y: 3*eD[i]+(-1-2*tau[i])*(1+xb[i]*y)+H0*xb[i]*(1+xb[i]*y).sq(), 4, Xb, K, 'eta')
    gam = sing(lambda i, y: 2*eta[i], 3, Xb, K, 'gamma')
    # centre region
    tc = t2[m_:][::-1]
    Kc = Kh[m_:][::-1]
    hc = dX[m_:][::-1]
    tm = I(0., t2.h[-1])
    km = I(ka.l[-1], 1.)
    Km = hull(Kh[-1], -(R2*(I(1.)/3.)))
    ch = (P*Km+a2)/(N+1)
    y_h = 1.05*ch.h+.01
    if not ((P*Km+a2+tm*I(y_h).sq()).h < (I(y_h)*(N+1)).l).all():
        raise Fail('centre ground')
    th0 = I(ch.l, y_h)
    th = reg(lambda i, y: tc[i]*y.sq()-(N+1)*y+P*Kc[i]+a2, hc, th0, 'ground')
    zz = (N*Km+dR-2*th0)/(3.+N)
    y0 = I(zz.l-.05*abs(zz.l)-.05, zz.h+.05*abs(zz.h)+.05)
    zst = y0
    rr = (N*Km+dR-2*th0+tm*(y0.sq()+2*th0*y0))/(3.+N)
    if not ((rr.l > y0.l)&(rr.h < y0.h)).all():
        raise Fail('centre second')
    ze = reg(lambda i, y: tc[i]*(y.sq()+2*th[i]*y)-(N+3)*y-2*th[i]+N*Kc[i]+dR, hc, y0, 'second')
    th = th[::-1]
    ze = ze[::-1]
    omc = 1-t2[m_:]*ze
    omc = I(np.maximum(omc.l, 0), omc.h)   # g increases
    # g
    z = H0*xb.sq()*(1+xb*gam)
    e_1 = dec(E1, z)
    e_2 = dec(E2, z)
    alp = gam*e_1-H0*xb*(1+xb*gam)*e_2
    Pb = 1+xb*alp
    pb = H0*xb.sq()*Pb
    W1 = -(xb*H0*Pb)
    Wb = (1-pb).cut(I(0., 1.))
    omb = H0*xb*(1+xb*eta)
    if not ((Pb.l > 0).all() and (1+xb*gam).l.min() > 0 and (Wb.l <= Wb.h).all()):
        raise Fail('boundary factors')
    XM = I(X[m_])
    g_ = H0*XM.sq()*(1+XM*gam[-1])/2.
    Gl = [g_.l]
    Gh = [g_.h]
    for i in range(n-m_):
        w = dX[m_+i]*omc[i]
        Gl.append(DN(Gl[-1]+w.l))
        Gh.append(UP(Gh[-1]+w.h))
    Gl = np.array(Gl)
    Gh = np.array(Gh)
    Wc = I(expi(-2*I(Gh[1:])).l, expi(-2*I(Gl[:-1])).h)
    pc = 1-Wc
    Wm = expi(-2*I(Gl[-1])).h

    def cat(a, b):
        return I(np.concatenate([a.l, b.l]), np.concatenate([a.h, b.h]))
    if not ((pc.l > 0).all() and (omc.l <= omc.h).all()):
        raise Fail("centre factors")
    W = cat(Wb, Wc)
    p = cat(pb, pc)
    om = cat(omb, omc)
    return dict(x=x, t2=t2, dX=dX, ka=ka, si=si, sR=sR, D0=D0, H0=H0, xb=xb, kb=kb, sb=sb, tau=tau, eta=eta, alp=alp,
                s1=s1, W1=W1, Pb=Pb, pb=pb, Wb=Wb, omb=omb, th=th, omc=omc, Wc=Wc, pc=pc, Wm=Wm, W=W, p=p, om=om,
                tm=tm, km=km, zst=zst, th0=th0, a2=a2, dR=dR, P=P, rho=rho, N=N, K=K, n=n, cat=cat)


def spline(U, v, X):
    """value, (f-f(0))/x and derivative on the cells of X. The knots belong to X"""
    s = slopes(U, v)
    n = len(X)-1
    x = I(X[:-1], X[1:])
    A = [np.zeros(n) for _ in range(6)]
    for k in range(len(U)):
        i, j = int(np.searchsorted(X, U[k])), int(np.searchsorted(X, U[k+1])) if k+1 < len(U) else n
        if i >= n:
            break
        j = min(j, n)
        if X[i] != U[k]:
            raise Fail('knot')
        w = x[i:j]
        if k+1 < len(U):
            H = I(U[k+1])-I(U[k])
            S = (I(v[k+1])-I(v[k]))/H
            c1, c2, c3 = I(s[k]), (3*S-2*I(s[k])-I(s[k+1]))/H, (I(s[k])+I(s[k+1])-2*S)/H.sq()
            t = w-I(U[k])
            t = I(np.maximum(t.l, 0), t.h)
            m = I((t.l+t.h)/2)
            r = t-m
            g = c1+t*(2*c2+t*(3*c3))
            f = (I(v[k])+t*(c1+t*(c2+t*c3))).cut(I(v[k])+m*(c1+m*(c2+m*c3))+r*g)
            g = g.cut(c1+m*(2*c2+m*(3*c3))+r*(2*c2+6*t*c3))
            q_ = c1+t*(c2+t*c3) if k == 0 else (f-v[0])/w
        else:
            f = I(np.full(j-i, v[-1]))
            g = I(np.zeros(j-i))
            q_ = (f-v[0])/w
        for a, b in zip(A, (f.l, f.h, q_.l, q_.h, g.l, g.h)):
            a[i:j] = b
    return [col(I(A[k], A[k+1])) for k in (0, 2, 4)]


def coefficients(d, Re, par, h, sub, xs=.42, sm=1.4):
    Z = [float(v) for v in par]
    M = q(par[0])
    b0 = q(par[-1])
    vI, vP, vY, vG = np.r_[1., Z[1:9]], np.r_[1., Z[9:18]], np.r_[1., Z[18:26]], np.r_[Z[26:34], 0.]
    if not (M.l > 3 and b0.l > 0 and len(par) == 35):
        raise Fail('weights')
    R = I(Re[:-1], Re[1:])
    k = 2/(2+Re[-1])
    X = np.unique(np.r_[mesh(k, 4., h/sub), KI])
    m_ = int(np.searchsorted(X, xs))
    B = ball(d, Re, X, m_)
    x, t2, dX, ka, si, sR, D0, H0, xb, sb, tau, eta, alp, s1, W1, Pb, pb, Wb, omb, th, omc, Wc, pc, Wm, W, p, om, tm, km, zst, th0, a2, dR, P, rho, N, K, cat = [B[v] for v in 'x,t2,dX,ka,si,sR,D0,H0,xb,sb,tau,eta,alp,s1,W1,Pb,pb,Wb,omb,th,omc,Wc,pc,Wm,W,p,om,tm,km,zst,th0,a2,dR,P,rho,N,K,cat'.split(',')]
    e2 = a2-(rho*rho+d)*R.sq()
    k0 = (3/M).sqrt()
    y0 = M*sR/D0
    be = 1+b0*y0

    def cl(a, b):
        return I(np.where(np.isfinite(b.l), np.maximum(a.l, b.l), a.l),
                 np.where(np.isfinite(b.h), np.minimum(a.h, b.h), a.h))
    # inside. ap=(sqrt(sigma)W/(k0 sqrt(pT))-1/x), F1=f-2/x
    Y, Y1, Yx = spline(KI, vI, X)
    y = y0*Y
    T = p+y
    if not (T.l > 0).all():
        raise Fail('t')
    V = P*si-a2*t2+.25+((dR*t2-N*si)*W-W*om.sq()-e2*t2*(y+1-be).sq()/(4*be))/T-((y0*Yx+2*W*om)/(2*T)).sq()
    u = mul(xb, alp, Y1[:m_]+xb*Pb*H0/y0)
    an = mul(xb, mul(xb, s1, W1), isq(xb, u))
    bb = mul(xb, mul(xb, W1, eta), -alp/(1+xb*alp))
    with np.errstate(all='ignore'):
        ad = sb.sqrt()*Wb/(pb*T[:m_]).sqrt()/k0-1/xb
        bd = Wb*omb/pb-1/xb
    ap = cat(cl(an, ad), si[m_:].sqrt()*Wc/(pc*T[m_:]).sqrt()/k0-1/x[m_:])
    F1 = cat(cl(bb, bd)+tau+.5, Wc*omc/pc+t2[m_:]*th-rho+.5-2/x[m_:])
    if not ((ap.l <= ap.h).all() and (F1.l <= F1.h).all()):
        raise Fail('intersection')
    In = dict(X=X, h=dX, ap=ap, F1=F1, X0=I(0*F1.l), V=V, s=si, rt=W/T, k1=ka-1, e=1)
    Wt = I(0*Wm, Wm)
    pt = I(DN(1-Wm), 1+0*Wm)
    ot = 1-tm*zst
    yt = y0*I(vI[-1])
    Tt = pt+yt
    st = I(1., si.h[-1])
    In['tail'] = dict(f=Wt*ot/pt+tm*th0-rho+.5, s=st, rt=Wt/Tt, cp=(st.sqrt()*Wt/(pt*Tt).sqrt()/k0).h, k1=km-1,
        V=P*st-a2*tm+.25+((dR*tm-N*st)*Wt-Wt*ot.sq()-e2*tm*(yt+1-be).sq()/(4*be))/Tt-(Wt*ot/Tt).sq())
    # outside, up to the equator r=pi/2 or to the start of the tail
    hp = arb.pi()/2
    ue = [hi((hp/arb(float(v))).log()) if v else 99. for v in Re[:-1]]
    ul = [lo((hp/arb(float(v))).log()) for v in Re[1:]]
    if not min(ul) > 0:
        raise Fail('equator')
    far = max(ue) >= sm
    top = sm if far else max(ue)+1e-9
    X = mesh(k, top, h/sub) if far else np.linspace(0, 1, int(np.ceil(top/(h/sub*k/2)))+1)*top
    X = np.unique(np.r_[X, [v for K_ in (KP, KY, KG) for v in K_ if v < X[-1]]])
    n_ = (len(X)-1) % sub
    if n_:
        X = np.unique(np.r_[X, X[-1]+(X[-1]-X[-2])*np.arange(1, sub-n_+1)])
    n = len(X)-1
    x = col(I(X[:-1], X[1:]))
    to = [arb(float(v)).exp() for v in X]

    def pr(f):
        return (lambda v: (np.array([lo(a) for a in v]),
                           np.array([hi(a) for a in v])))([f(t, float(v)) for t, v in zip(to, X)])
    a, b = pr(lambda t, v: t*t)
    t2 = col(I(a[:-1], b[1:]))
    a, b = pr(lambda t, v: (t*t-1)/arb(v) if v else arb(2))
    et = col(I(a[:-1], b[1:]))
    if not arb(float(Re[-1]))*to[-1] < arb.pi():
        raise Fail('exterior mesh beyond pole')
    ka = table(kap, (1., 1.), Re, to, 0)
    si = table(sig, (1., 1.), Re, to, 1)
    mo = min(int(np.searchsorted(X, .3)), len(X)-1)
    mp = min(int(np.searchsorted(X, KP[-1])), len(X)-1)
    r1 = sing(lambda i, y: -((ka[i]-1)*(1+x[i]*y)), 1, X[:mo+1], K, 'outer')
    S2 = sing(lambda i, y: -2*si[i]*(ka[i]-1), 1, X[:mo+1], K, 'outer sigma')
    Y, Y1, Yx = spline(KY, vY, X)
    g2, _, gx = spline(KG, vG, X)
    pp, p1, px = spline(KP, vP, X)
    w2 = 2*g2+(x*g2).sq()
    W = 1+x.sq()*w2
    gg = 1+x.sq()*g2
    o1 = (2*g2+x*gx)/gg       # W=1+x^2 w2, omega=x o1
    pe = I(vP[-1])*I(KP[-1]).sq()
    z = x[mp:].sq()
    pp = cat(pp[:mp], pe/z)
    p1 = cat(p1[:mp], (pe/z-1)/x[mp:])
    px = cat(px[:mp], -2*pe/(z*x[mp:]))
    if not ((gg.l > 0).all() and (Y.l > 0).all() and (pp.l > 0).all()):
        raise Fail('outer weights')
    # A0-2/x^2=mm/x+rest
    d1 = (dR*et+N*cat(-S2, (sR-si[mo:])/x[mo:]))/D0
    mm = 3*(d1*W+x*w2-p1)/pp-px/pp
    rest = P*si-a2*t2+.25-(px/(2*pp)).sq()-(W*o1.sq()+e2*t2*x.sq()*(H0*pp+w2).sq()/4)/(H0*pp)
    m0 = (3*d1[0]-4*px[0]).l
    a0 = -m0/4+.02+8*h/sub*np.maximum(abs(m0), 20.)
    ms = (mm+4*I(a0)).l
    if not (ms[0] > 0).all():
        raise Fail('exterior pole')
    # Divide by the upper endpoint for a positive numerator, including on the first cell.
    den = np.where(ms > 0, x.h, x.l)
    X0 = (I(DN(ms/den))+rest-I(a0).sq()).l
    t = y0*Y
    V = P*si-a2*t2+.25+((dR*t2-N*si)*W-W*(x*o1).sq()-e2*t2*(t+W-be).sq()/(4*be))/t-(Yx/(2*Y)).sq()
    ao = mul(x[:mo], mul(x[:mo], r1, x[:mo]*w2[:mo]), isq(x[:mo], mul(x[:mo], Y1[:mo], p1[:mo])))
    aq = ((si[mo:]/sR).sqrt()*W[mo:]/(Y[mo:]*pp[mo:]).sqrt()-1)/x[mo:]
    Out = dict(X=X, h=[I(X[i+1])-I(X[i]) for i in range(n)], ap=cat(ao, aq), F1=I(-a0)+I(0*x.l), X0=I(X0), V=V, s=si,
               rt=W/t, k1=ka-1, e=-1, a0=a0)
    Pt = H0*pe
    tt = y0*I(vY[-1])
    BA = dR/Pt-a2-e2*Pt/4
    BV = dR/tt-a2-e2*(tt+1-be).sq()/(4*be*tt)
    Out['tail'] = dict(P=Pt, t=tt, s=I(np.ones(K), 2.4675), E=I(lo(to[-1]*to[-1])), BA=BA, BV=BV, R=R)
    Out.update(far=far, ul=np.array(ul))
    o = dict(d=d, N=N, K=K, k0=k0, k2=3/M)
    return o, In, Out


def endc(o, S, L, un, g, J, c, u, s):
    """Psi<=1/2 at a radius with log at most u. Use u=None for the whole infinite tail. Where un is set J must vanish"""
    A = (I(.5)+(I(0.) if u is None else 2/I(u))-I(S['a0'])-I(g)).l
    C = (I(.5)-I(c)).l
    return (A > 0)&(C > 0)&np.where(un, J == 0,
                                    DN(np.maximum(A, 0)*np.maximum(C, 0)) >= (I(L)*I(s)*o['k2']*I(J).sq()).h)


def sweep(o, S, L, un, c, n=None):
    """outward sweep. Returns validity and the last values of gam,J,c"""
    k0, k2, X, e = o['k0'], o['k2'], S['X'], S['e']
    sh = (len(L), o['K'])
    c = c+np.zeros(sh)
    g = np.zeros(sh)
    J = np.ones(sh)
    alive = np.ones(sh, bool)
    V = S['V']+2*(o['d']-2)*S['s']*S['rt']
    ds = [np.zeros(sh)]*3
    cap = 1+.6*(float((1/k0).l)-1)
    rL = np.sqrt(L)*float(k0.h)
    if e < 0:
        ue = min(S['ul'].min(), X[-1])
        Js = J
        hiL = un|(np.sqrt(L)*ue > JC)
        fin = np.ones(sh, bool)
    for i in range(len(X)-1):
        F1, X0, Vi, s, k1, ap = S['F1'][i], S['X0'][i], V[i], S['s'][i], S['k1'][i], S['ap'][i]
        h = S['h'][i]
        hf = float(h.h)
        u0, u1 = X[i], X[i+1]
        f = 1.02
        g1, J1, c1 = [a+hf*b for a, b in zip((g, J, c), ds)]
        la = np.minimum(1, .5*np.sqrt(L)*u1+.01)

        def hu(a, b):
            return I(np.minimum(a, b), np.maximum(a, b))

        def parts(g1, J1, c1):
            G, JJ, C = hu(g, g1), hu(J, J1), hu(c, c1)
            q_ = s*(1-k2*JJ.sq())
            return X0+(2*F1-G)*G, Vi-C.sq(), 2*ap-JJ*(F1-G-C+e*k1), q_

        def slope(T, J1):
            D = (I(J1)-I(J))/h
            return D+2*(hull((I(J)-1)/I(u0), (I(J1)-1)/I(u1)) if i else D)-T
        for _ in range(9):
            r1, r2, T, q_ = parts(g1, J1, c1)
            A = (r1+I(L)*q_).l
            C = (r2+I(L)*q_).l
            Jn = 1+(J-1+hf*mid(T))/(1+2*hf/u1)
            Jn = np.where(hiL, np.minimum(Jn, Js*max(0, (JB*ue-u1)/((JB-JA)*ue))), Jn) if e < 0 and u0 >= JA*ue else Jn
            Jn = np.where(un, np.minimum(Jn, cap), Jn)
            w = (big(slope(T, Jn))+1e-12)*np.sqrt(s.h)*rL*f
            e1, e2 = w/la, w*la
            if e > 0 and u0 > 1.5:
                e1 = e1+.3+.002*L
                e2 = e2+.3+.002*L
            if e < 0 and u0 > .7 and S['far']:
                v = np.maximum(L*q_.l, 0)
                x_, v_ = np.maximum(X0.l+S['a0']**2, 1.), np.maximum(Vi.l, 1.)
                la = np.sqrt(np.clip(v_/x_, .05, 1.))
                e1 = np.maximum(w/la, v)+.4*x_
                e2 = np.maximum(w*la, v)+.4*v_
            B = e1-A
            a = (B-4*g/u1)/(1+4*hf/u1)
            gn = g+hf*(np.maximum(a, B-4*g/u0) if i else B/5)+hf*1e-10
            cn = c+hf*(e2-C+1e-10)
            # The accepted end values must satisfy the matrix inequality on the whole cell.
            r1, r2, T, q_ = parts(gn, Jn, cn)
            D = (I(gn)-I(g))/h
            r1 = r1+D+4*(hull(I(g)/I(u0), I(gn)/I(u1)) if i else D)
            r2 = r2+(I(cn)-I(c))/h
            ok = positive(r1.l, r2.l, q_.l, (s*k2*I(big(slope(T, Jn))).sq()).h, L, un)
            g1, J1, c1 = gn, Jn, cn
            if (ok|~alive).all():
                break
            f *= 1.25
        if e < 0 and u1 <= JA*ue:
            Js = J1
        g_o, J_o, c_o = g, J, c
        alive &= ok&(abs(c1) < 1e4)&(abs(g1) < 1e4)
        ds = [(a-b)/hf for a, b in zip((g1, J1, c1), (g, J, c))]
        g, J, c = [np.where(alive, v, 0) for v in (g1, J1, c1)]
        if e < 0:
            st = X[i+1] >= S['ul']
            fin &= ~st|((n % 2 == 1)&~un)|endc(o, S, L, un, np.maximum(g, g_o), np.maximum(abs(J), abs(J_o)),
                                               np.maximum(c, c_o), u1, s.h)
        if not alive.any():
            break
    if e < 0:
        o['fin'] = fin
    return alive, g, J, c


def ends(o, In, Out, L, un, vi, vo):
    """constant gam,J,c on the inner tail, constant gam,J,c on the outer one"""
    t = In['tail']
    g, J, c = vi
    q_ = t['s']*(1-o['k2']*I(J).sq())
    r = I(-2*t['cp'], 0*t['cp'])+I(J)*(t['f']-I(g)-I(c)+t['k1'])
    a = positive(((2*t['f']-I(g))*I(g)).l, (t['V']+2*(o['d']-2)*t['s']*t['rt']-I(c).sq()).l, q_.l,
                 (t['s']*o['k2']*I(big(r)).sq()).h, L, un)
    # Outside A0>=BA*E-N*sigma/P and V>=BV*E-N*sigma/t. Both parts of the mixed term have opposite signs,
    # so the larger one bounds it.
    t = Out['tail']
    g, J, c = vo
    a_ = I(Out['a0'])+I(g)
    px = I(big(a_))+2/I(Out['X'][-1])
    E = t['E']
    u = (t['BA']-(o['N']*t['s']/t['P']+px.sq())/E).l
    v = (t['BV']-(o['N']*t['s']/t['t']+I(c).sq())/E).l
    if not Out['far']:
        return a, o['fin']
    J_ = I(np.maximum(J, 0))
    z = E.sqrt()
    p1 = (o['k0']*J_*(px+I(abs(c))+1)/z).h
    p2 = (2*t['s'].sqrt()/(t['P']*t['t']).sqrt()/z).h
    m = (1-o['k2']*J_.sq())*(I(np.maximum(u, 0)).sqrt()+I(np.maximum(v, 0)).sqrt()).sq()
    return a, o['fin']&endc(o, Out, L, un, g, J, c, None,
                            2.4675)&(J >= 0)&(a_.h < 0)&(c < 0)&(u > 0)&(v > 0)&(m.l >= I(np.maximum(p1, p2)).sq().h)


def axial(o, S):
    """degree zero of u outside the ball: the first entry alone with L=0"""
    X = S['X']
    g = np.zeros(o['K'])
    al = np.ones(o['K'], bool)
    fin = al.copy()
    F1 = S['F1'][0]
    for i in range(len(X)-1):
        X0, h = S['X0'][i], S['h'][i]
        hf = float(h.h)
        u0, u1 = X[i], X[i+1]
        g1 = g+0.
        f = 1e-6
        ex = .4*np.maximum(X0.l+S['a0']**2, 0) if u0 > .7 else 0
        for _ in range(9):
            G = I(np.minimum(g, g1), np.maximum(g, g1))
            B = f+ex-(X0+(2*F1-G)*G).l
            a = (B-4*g/u1)/(1+4*hf/u1)
            g1 = g+hf*(np.maximum(a, B-4*g/u0) if i else B/5)
            G = I(np.minimum(g, g1), np.maximum(g, g1))
            D = (I(g1)-I(g))/h
            ok = (X0+(2*F1-G)*G+D+4*(hull(I(g)/I(u0), I(g1)/I(u1)) if i else D)).l >= 0
            if ok.all():
                break
            f = f*4+1e-3
        al &= ok&(abs(g1) < 1e4)
        g_o = g
        g = np.where(al, g1, 0)
        fin &= ~(X[i+1] >= S['ul'])|(UP(S['a0']+np.maximum(g, g_o)) <= (I(.5)+2/I(u1)).l-.001)
    al &= fin&(S['a0']+g <= .49)
    if not S['far']:
        return al
    t = S['tail']
    px = I(big(I(S['a0'])+I(g)))+2/I(X[-1])
    return al&((t['BA']-(o['N']*t['s']/t['P']+px.sq())/t['E']).l > 0)


def singles(o, In, Out, node):
    """(R0), (R1), (R2) by inward barriers"""
    d, N, K = o['d'], o['N'], o['K']

    def pos(v):
        return I(np.maximum(v.l, 0), np.maximum(v.h, 0))

    def ex(r):
        return pos(r-(d/2.+1)).sq()

    def hl(v):
        return I(np.array([w.l for w in v]), np.array([w.h for w in v]))
    res = {}
    mar = {}

    def one(F):
        return I(np.ones_like(F.l))
    ti, to = In['tail'], Out['tail']
    rt = 1/to['t']
    for nm, f, u1 in (('R0', lambda s, r: 0*s, 0*rt), ('R1', lambda s, r: s*(N-2*r), 2*rt*to['s']),
                      ('R2', lambda s, r: s*(2*d-4*r-ex(r)), (4*rt+ex(rt))*to['s'])):
        ok = ((ti['V']+f(ti['s'], ti['rt'])).l
              >= 0)&(~np.bool_(Out['far'])|((to['BV']-(N*to['s']*rt+u1)/to['E']).l > 0))
        F = Out['V']+f(Out['s'], Out['rt'])
        pr, g1 = strip(F, Out, 0., .5 if nm != 'R1' else None) if nm != 'R1' or Out['far'] else strip(F, Out, P1, None)
        F = In['V']+f(In['s'], In['rt'])
        ns = int(np.searchsorted(In['X'], node)) if nm == 'R0' else 0
        pl, g2 = barrier(one(F)[ns:][::-1], None, F[ns:][::-1], hl(In['h'][ns:][::-1]), np.zeros(K), nm)
        if ns:
            pr, g3 = barrier(one(F)[:ns], None, F[:ns], hl(In['h'][:ns]), pr, nm)
            res[nm] = ok&g1&g2&g3
        else:
            res[nm] = ok&g1&g2&(DN(pl+pr) > 0)
            mar[nm] = pl+pr
    return res, mar


def strip(F, Out, start, cap):
    # Inward barrier from beyond the equator. It must not exceed cap at any equator position of the radius cell.
    n, K = F.l.shape
    ph = np.full(K, float(start))
    g = np.ones(K, bool)
    ph = ph if cap is None else np.minimum(ph, cap-.02-1.1*np.maximum(F.h[n-1], 0)*Out['h'][n-1].h)
    j = max(int(np.searchsorted(Out['X'], Out['ul'].min(), side='right'))-1, 0) if cap is not None else n
    j = min(j, n)

    def H(v):
        return I(np.array([w.l for w in v]), np.array([w.h for w in v]))
    for i in range(n-1, j-1, -1):
        ph, a = barrier(I(np.ones((1, K))), None, F[i:i+1], H(Out['h'][i:i+1]), ph, '')
        st = Out['X'][i+1] >= Out['ul']
        g &= a&(~st|(ph <= cap))
        ph = np.where(st, np.minimum(ph, cap-.02-1.1*np.maximum(F.h[i], 0)*Out['h'][i].h), ph)   # lowering is allowed
    if j:
        ph, a = barrier(I(np.ones((j, K))), None, F[:j][::-1], H(Out['h'][:j][::-1]), ph, '')
        g &= a
    return ph, g


def run2(d, Re, par, node, h, sub, nmax):
    global JC
    o, In, Out = coefficients(d, Re, par, h, sub)
    res, mar = singles(o, In, Out, node)
    res['R0'] &= axial(o, Out)
    In, Out = coarse(In, sub), coarse(Out, sub)
    n = np.arange(1, nmax+1)[:, None]
    L = (n*(n+d-2)).astype(float)
    un = n == nmax
    a, b = starts(o, (In, Out), L)
    good = np.zeros((nmax, o['K']), bool)
    # Several ways to divide the free interval for c(0). Any accepted pair of sweeps is a proof for its degree.
    for th, JC in ((.43, 7.), (.25, 4.), (.12, 4.), (.6, 7.), (.25, 12.), (.12, 12.), (.05, 7.), (.05, 12.),
                   (.02, 12.), (.43, 12.), (.43, 30.), (.6, 20.)):
        j = np.flatnonzero(~good.all(1))
        if not len(j):
            break
        c = (a-th*(a+b))[j]
        A, B = sweep(o, In, L[j], un[j], c), sweep(o, Out, L[j], un[j], -c, n[j])
        x, y = ends(o, In, Out, L[j], un[j], A[1:], B[1:])
        good[j] |= A[0]&x&B[0]&y
    res['pairs'] = good.all(0)
    mar['pairs'] = np.full(o['K'], (a+b).min())
    return res, mar, n[~good.all(1), 0].tolist()


# d R0 R1 mesh step node weights
TABLE = """
4 0 .37 400 .05 .3 t4
4 .37 .6 400 .025 .3 t4
4 .6 1.18 400 .02 .3 t4
4 1.18 1.2162 400 .01 .2 t4
5 0 .37 400 .05 .3 t5
5 .37 1.2 400 .02 .3 t5
5 1.2 1.2567 400 .01 .2 t5
6 0 .37 400 .04 .3 t6
6 .37 .9 400 .015 .3 t6
6 .9 1.08 500 .008 .3 t6
6 1.08 1.2859 500 .005 .17 t6
7 0 .37 400 .04 .3 w7
7 .37 1.04 500 .01 .3 w7
7 1.04 1.1 700 .005 .3 u7
7 1.1 1.15 1000 .0025 .3 u7
7 1.15 1.3083 700 .005 .12 t7
8 0 .37 400 .04 .3 w8
8 .37 1 500 .01 .3 w8
8 1 1.08 700 .005 .3 w8
8 1.08 1.16 900 .004 .3 n8
8 1.16 1.195 900 .004 .17 m8
8 1.195 1.23 900 .004 .17 p8
8 1.23 1.3262 700 .005 .12 u8
9 0 .37 400 .04 .3 w9
9 .37 1 500 .008 .3 w9
9 1 1.14 900 .004 .3 w9
9 1.14 1.17 1000 .003 .3 y9
9 1.17 1.185 1000 .003 .3 b9
9 1.185 1.21 1000 .003 .17 a9
9 1.21 1.22 1000 .003 .17 c9
9 1.22 1.32 900 .004 .1 v9
9 1.32 1.3408 700 .004 .1 x9
10 0 .37 500 .03 .3 p10
10 .37 .75 700 .006 .3 p10
10 .75 .95 800 .006 .3 k10
10 .95 1.06 1000 .004 .3 q10
10 1.06 1.145 1400 .003 .3 k10
10 1.145 1.183 1800 .002 .3 r10
10 1.183 1.195 1800 .002 .1 p10
10 1.195 1.215 1800 .002 .06 s10
10 1.215 1.2575 1400 .003 .06 h10
10 1.2575 1.285 900 .004 .06 i10
10 1.285 1.3531 900 .004 .06 j10
11 0 .37 500 .03 .3 w11
11 .37 .8 700 .008 .3 w11
11 .8 1 1200 .003 .3 x11
12 0 .37 500 .03 .3 w12
12 .37 .7 700 .006 .3 w12
12 .7 .85 1500 .003 .3 x12
13 0 .37 700 .02 .3 w13
13 .37 .6 900 .005 .3 w13
13 .6 .7 1800 .002 .3 w13
14 0 .3 1500 .015 .3 w14
14 .3 .4 2400 .003 .3 w14
"""
# M, Yi at the other knots, p at the other knots, Yo at the other knots, g2 at all knots but the last, (beta-1)/y0
WEIGHTS = {
    "t4": "3.8319 1.0115 1.0665 1.1187 1.1245 1.1245 1.1245 1.1245 1.1245 0.8888 0.7538 0.6169 0.5142 0.4351 0.3730 0.3233 0.2829 0.2422 0.9983 0.9817 0.9437 0.8669 0.7695 0.6624 0.5309 0.4163 0.0000 0.0000 0.0000 0.0000 0.0000 0.0000 0.0000 0.0000 0.7417",
    "t5": "3.8319 1.0445 1.1496 1.1903 1.1908 1.1908 1.1908 1.1908 1.1908 0.8934 0.7628 0.6289 0.5274 0.4486 0.3863 0.3361 0.2951 0.2535 0.9963 0.9745 0.9262 0.8318 0.7157 0.5929 0.4497 0.3329 0.0000 0.0000 0.0000 0.0000 0.0000 0.0000 0.0000 0.0000 0.8828",
    "t6": "4.0202 0.9974 0.9842 0.9566 0.9333 0.9327 0.9327 0.9327 0.9327 0.8734 0.7243 0.5783 0.4724 0.3931 0.3322 0.2844 0.2463 0.2085 0.9946 0.9778 0.9435 0.8776 0.7947 0.7027 0.5864 0.4801 0.0000 0.0000 0.0000 0.0000 0.0000 0.0000 0.0000 0.0000 0.6746",
    "t7": "3.9541 0.9974 0.9842 0.9566 0.9333 0.9327 0.9327 0.9327 0.9327 0.8734 0.7243 0.5783 0.4724 0.3931 0.3322 0.2844 0.2463 0.2085 0.9938 0.9746 0.9357 0.8616 0.7701 0.6706 0.5485 0.4414 0.0000 0.0000 0.0000 0.0000 0.0000 0.0000 0.0000 0.0000 0.6746",
    "w7": "3.2468 0.9743 0.9945 0.9124 1.0756 1.2315 1.3733 1.5140 1.2380 0.7423 0.6928 0.6907 0.7975 0.1791 0.3677 0.2808 0.4522 0.1737 0.9843 0.9813 0.8854 0.7185 0.6417 0.5681 0.4331 0.2955 0.0867 -0.1356 -0.1986 -0.0690 0.0245 -0.0784 -0.1215 -0.0032 0.9861",
    "u8": "3.2043 1.0498 1.1065 1.0833 0.8286 0.7969 1.0520 1.1396 0.8932 0.9340 0.8914 0.4798 0.5097 0.3664 0.3519 0.3125 0.2540 0.1470 1.0127 1.0058 0.9217 0.9548 0.7827 0.6418 0.4981 0.3807 -0.0103 -0.0332 -0.0299 0.0462 -0.0018 0.0143 -0.1198 0.0177 0.7501",
    "w8": "3.1354 0.9652 0.9274 0.9615 0.9784 0.7922 1.3094 1.7476 0.9382 1.1057 1.0462 0.4387 0.4525 0.4020 0.3025 0.4047 0.3238 0.1191 0.9751 0.8939 0.7781 0.6858 0.5644 0.5270 0.4063 0.3074 -0.0651 -0.1833 -0.0154 0.0991 -0.0976 -0.0342 -0.1599 -0.0007 0.8042",
    "p8": "3.2458 0.9985 1.0417 0.9957 0.9544 0.7980 0.9504 0.7658 0.9054 0.9722 0.9536 0.4448 0.4162 0.3426 0.4001 0.3659 0.3053 0.1361 0.9644 0.9235 0.8580 0.7712 0.6347 0.5944 0.5461 0.4249 -0.0551 0.0495 -0.0402 0.0683 -0.0199 0.0128 -0.1024 -0.0005 0.8373",
    "n8": "3.0981 0.9948 1.0231 0.9731 0.9223 0.8134 1.2323 1.5779 0.9328 1.1393 0.9759 0.4629 0.4549 0.4024 0.3496 0.3929 0.2928 0.1470 0.9572 0.9013 0.8349 0.7382 0.6045 0.5336 0.4205 0.3211 -0.0638 -0.1889 -0.0291 0.0928 -0.1448 0.0018 -0.1555 0.0057 0.8135",
    "m8": "3.1771 0.9877 0.9124 0.9154 0.8613 0.8567 0.9252 1.0411 1.0565 0.9845 0.9309 0.4938 0.5646 0.3646 0.3550 0.3082 0.2913 0.1276 0.9392 0.8738 0.7983 0.7415 0.6729 0.5887 0.5131 0.3753 0.0205 -0.0086 -0.0269 0.0111 0.0693 0.0728 -0.1720 0.0597 0.7977",
    "w9": "3.0541 1.0121 0.9836 0.9361 0.8989 0.9496 0.6858 0.8792 0.4761 0.9161 0.9187 0.8922 0.6025 0.4947 0.4382 0.3298 0.2928 0.2275 0.9360 0.8652 0.7635 0.6244 0.5036 0.4097 0.3441 0.2850 0.2873 -0.1593 0.1636 0.1253 -0.0424 -0.0139 -0.1439 -0.0722 0.8143",
    "c9": "3.2161 1.0173 0.9700 0.8441 0.8771 0.8160 0.6020 0.9645 1.0145 0.6569 0.8311 0.8235 0.5035 0.4068 0.4179 0.3748 0.2808 0.1485 0.9597 0.8621 0.8001 0.6236 0.5709 0.4518 0.4468 0.1917 -0.0053 -0.1060 0.1279 0.1655 -0.1774 0.2512 -0.1985 -0.1023 0.9712",
    "b9": "3.0407 1.0067 0.9642 0.9174 0.8263 0.6879 0.6784 1.0669 0.4837 0.8249 0.8361 0.9585 0.7524 0.6159 0.7241 0.4498 0.2873 0.1228 0.9687 0.9024 0.8020 0.6702 0.5435 0.4401 0.2800 0.2230 -0.0667 0.0803 0.1134 0.0916 -0.2053 0.1841 -0.1802 -0.2550 0.6763",
    "a9": "3.0196 1.0107 1.0547 0.9980 0.9360 0.7648 0.6764 0.9341 1.0253 0.7586 0.8795 0.8708 0.6448 0.4212 0.4625 0.2906 0.2815 0.1762 0.9892 0.9277 0.8126 0.7113 0.6025 0.5199 0.4136 0.1932 -0.0395 -0.1313 0.1037 0.1259 -0.0952 0.2955 -0.2394 -0.0055 0.8684",
    "y9": "3.0810 1.0170 1.0221 0.9971 0.8641 0.8597 0.7977 1.1210 0.5992 0.6295 0.6968 0.8489 0.6738 0.7704 0.6684 0.3989 0.2588 0.3105 0.9326 0.8704 0.7517 0.6152 0.5010 0.3971 0.2915 0.2279 -0.0611 0.1580 0.2056 0.0882 -0.1813 0.1265 -0.2664 -0.4127 0.7950",
    "v9": "3.2279 1.0130 0.9377 0.8923 0.9041 0.9228 0.8555 0.7339 0.9677 0.6665 0.8445 0.6123 0.5923 0.5664 0.3963 0.2526 0.2596 0.2249 1.0434 1.0020 0.8671 0.7312 0.6550 0.5629 0.3414 0.1425 0.0272 -0.0131 0.0780 0.0597 -0.0569 0.0338 -0.1330 -0.0874 0.8465",
    "x9": "3.4502 1.0960 1.2507 1.0913 0.9729 0.7119 0.8324 0.8471 0.9210 0.9620 0.6875 0.6131 0.5066 0.3428 0.3492 0.2822 0.1864 0.2510 0.9558 0.8466 0.8144 0.7191 0.6516 0.3980 0.2751 0.1952 0.0192 0.0385 -0.0172 0.0278 -0.0021 0.0387 -0.0361 -0.0281 0.8313",
    "u7": "3.1374 1.0645 1.0867 1.0767 1.0480 1.3560 1.0724 1.6361 1.2916 0.7510 0.6741 0.7370 0.6192 0.2234 0.3489 0.3042 0.4211 0.1792 0.9561 0.9131 0.8432 0.7549 0.6354 0.5376 0.4438 0.2782 0.0641 -0.1002 -0.1978 -0.0553 -0.0042 -0.0865 -0.0884 0.0572 0.9625",
    "s10": "3.0050 1.0204 1.0009 0.9804 0.9470 0.9754 0.9539 1.1619 0.7876 0.7734 0.8778 0.8962 0.5718 0.4261 0.4406 0.3480 0.1635 0.1243 0.9644 0.8971 0.8250 0.7411 0.6691 0.6109 0.4874 0.1850 0.0945 -0.0169 -0.0768 -0.1068 -0.3039 -0.0047 0.0181 -0.2673 0.9655",
    "r10": "3.0505 1.0234 1.0029 0.9584 0.9014 0.8842 0.7830 0.8629 1.5512 1.0615 1.0427 1.0783 1.0343 1.1102 0.8831 0.7786 0.4324 0.2814 0.9284 0.8279 0.6969 0.5415 0.4116 0.3096 0.2232 0.1497 0.0036 -0.1867 0.2258 0.3073 0.1621 0.3754 0.0142 -0.0631 0.8277",
    "p10": "3.0206 1.0163 0.9905 0.9474 0.8924 0.8228 0.8920 0.9333 1.3703 0.9763 1.0104 1.0305 0.8075 0.4729 0.4310 0.3811 0.3185 0.1599 0.9418 0.8680 0.7713 0.6557 0.5656 0.5093 0.4810 0.1738 -0.0453 -0.1418 0.0708 0.1741 -0.0307 0.3515 -0.1544 -0.0174 0.8569",
    "k10": "3.0664 1.0232 1.0028 0.9557 0.9095 0.8851 0.6942 1.0661 1.6765 1.1327 1.2422 1.2264 1.1339 1.2512 0.8400 0.5871 0.4845 0.2198 0.9197 0.8092 0.6680 0.5004 0.3608 0.2539 0.1720 0.1432 0.0954 -0.2028 0.2880 0.3060 0.1473 0.2798 -0.0279 -0.0484 0.8005",
    "q10": "3.0692 1.0265 0.9931 0.9379 0.8763 0.7952 0.6250 0.9893 1.0365 1.1281 1.2248 1.3009 1.2750 1.0895 0.6150 0.4965 0.4107 0.3803 0.9189 0.8032 0.6586 0.4830 0.3346 0.2289 0.1561 0.1450 0.0142 0.0939 0.1620 -0.0026 0.0066 0.5204 0.1686 0.0101 0.7829",
    "h10": "3.0243 1.0130 0.9929 0.9650 0.9184 0.8464 0.6143 1.2490 1.0760 0.8812 0.8067 0.6351 0.6872 0.4828 0.4651 0.2404 0.2513 0.1005 0.9524 0.8898 0.8261 0.7379 0.6725 0.6118 0.5041 0.0921 -0.1287 -0.1892 -0.0535 0.0701 -0.1009 0.2010 -0.1154 -0.0478 0.9357",
    "i10": "3.1261 0.9809 1.0073 1.0088 0.8904 0.8767 0.7783 1.1257 0.8503 0.9743 0.7232 0.5635 0.4777 0.5112 0.3774 0.2088 0.2489 0.1522 0.9859 0.9431 0.8893 0.7367 0.6329 0.5320 0.2924 0.1786 -0.1294 -0.0500 -0.0549 0.0705 -0.0483 0.0843 -0.0646 0.0029 0.9650",
    "j10": "3.4373 0.9400 0.9344 0.9097 0.7318 0.8291 0.6439 1.0113 0.7947 0.8497 0.7400 0.6056 0.5329 0.5015 0.3511 0.1994 0.2531 0.1428 0.9284 0.8740 0.7932 0.7104 0.5980 0.4908 0.2623 0.1573 -0.1244 -0.0663 -0.0626 0.0477 -0.0341 0.0810 -0.0884 0.0045 0.9448",
    "w11": "3.0562 1.0161 0.9818 0.9268 0.8491 0.8091 0.7914 1.1850 1.1570 0.9229 1.1082 1.1768 0.9474 0.6635 0.4371 0.3389 0.3340 0.1702 0.9184 0.8027 0.6525 0.4607 0.3104 0.1946 0.1227 0.1439 -0.0137 -0.3860 -0.0441 0.2795 -0.1064 0.0780 -0.0306 0.1296 0.7890",
    "w12": "3.0651 1.0190 0.9577 0.8985 0.8240 0.7797 0.6669 1.0889 0.6704 0.8957 0.9763 0.7938 0.6013 0.4898 0.3588 0.3350 0.3915 0.2814 0.9044 0.7721 0.6189 0.4264 0.2715 0.1704 0.1039 0.1317 -0.0459 -0.1728 0.0899 0.0399 0.1206 0.0082 -0.1067 0.0652 0.7690",
    "w13": "3.0507 1.0053 0.9327 0.8426 0.7537 0.6188 0.5650 1.3154 0.3340 1.1515 1.1713 0.9948 0.6244 0.4375 0.3166 0.3839 0.2119 0.1621 0.9075 0.7684 0.5892 0.3861 0.2337 0.1369 0.1037 0.1237 -0.1503 -0.1351 0.1256 0.0310 0.1144 0.1011 -0.1244 -0.0494 0.7932",
    "w14": "3.0596 0.9899 0.9045 0.8065 0.7082 0.7064 0.8117 0.5639 0.7722 1.0132 1.0103 1.0474 0.7449 0.3188 0.4324 0.3713 0.1813 0.0919 0.9003 0.7474 0.5536 0.3375 0.1834 0.1058 0.1218 0.1420 0.0873 -0.2624 0.0970 -0.1178 0.0637 0.1276 0.0858 -0.0456 0.7512",
    "x11": "3.0437 1.0270 0.9922 0.9349 0.8616 0.7737 0.6048 1.0430 1.6317 1.0975 1.2099 1.2747 1.1411 1.2698 0.8705 0.4764 0.4959 0.1640 0.9111 0.7926 0.6423 0.4524 0.3034 0.1957 0.1266 0.1448 0.1150 -0.1689 0.2618 0.3257 0.2005 0.3416 0.0315 0.0153 0.7802",
    "x12": "3.0461 1.0273 0.9901 0.9219 0.8503 0.8017 0.6617 1.0598 1.6838 1.1289 1.3443 1.4034 1.0340 1.2501 0.8131 0.5834 0.5504 0.2618 0.8999 0.7639 0.6054 0.4210 0.2776 0.1808 0.1255 0.1422 0.1132 -0.1954 0.3480 0.3441 0.1780 0.2822 -0.0527 -0.0483 0.7608", }
SUB = 4


def rows():
    return [w.split() for w in TABLE.strip().splitlines()]


def grid(w):
    A, B, s = float(w[1]), float(w[2]), float(w[4])
    n = int(np.ceil((B-A)/s-1e-9))
    g = np.ceil((A+(B-A)*np.arange(n+1)/n)*2**20)/2**20
    return g


def radius_checks(T):
    # The parity of the spherical extension is chosen to match the degree k.
    # A negative zonal polynomial at x>cos(R) gives a first zero before R.
    F = Fraction
    for d, k, v, j in zip(range(4, 15), [2]*7+[4, 6, 8, 19],
                       [111, 116, 119, 122, 124, 125, 127, 100, 85, 70, 40],
                       [445, 400, 372, 345, 325, 316, 297, 541, 660, 765, 922]):
        R = F(v, 100)
        x = F(j, 1000)
        last = [w for w in T if int(w[0]) == d][-1]
        if F(float(grid(last)[-1])) < R:
            raise Fail('missing final radius')
        cos_upper = sum((-1)**i*R**(2*i)/factorial(2*i) for i in range(5))
        p, q = F(1), x
        for i in range(1, k):
            p, q = q, ((2*i+d-1)*x*q-i*p)/(i+d-1)
        if not cos_upper < x < 1 or q >= 0:
            raise Fail('cap comparison')
        print('cap', d, 'degree', k, 'sufficient index', 1+comb(d+k-2, d))


def job(a):
    i, d, g, h, w = a
    np.seterr(all='ignore')
    try:
        r, m, _ = run2(d, g, WEIGHTS[w[6]].split(), float(w[5]), 1/h, SUB, 40)
        ok = np.logical_and.reduce([v for v in r.values()])
        return i, g, h, ok, {k: float(np.min(np.where(r[k], m[k], np.inf))) for k in r if k in m}
    except (Fail, ValueError):
        return i, g, h, np.zeros(len(g)-1, bool), {}


def main(arg):
    from multiprocessing import Pool
    T = rows()
    quick = 'quick' in arg
    arg = [a for a in arg if a != 'quick']
    J = []
    t = time.time()
    radius_checks(T)
    for i, w in enumerate(T):
        k = sum(v[0] == w[0] for v in T[:i])
        if arg and not any(a == w[0] or (':' in a and a.split(':')[0] == w[0] and int(a.split(':')[1].split('-')[0])
                                         <= k < int(a.split('-')[1])) for a in arg):
            continue
        g = grid(w)
        h = int(w[3])
        if not (np.diff(g) > 0).all():
            sys.exit('non-increasing radius mesh')
        if k == 0 and g[0] != 0:
            sys.exit('first radius')
        if k and grid(T[i-1])[-1] != g[0]:
            sys.exit('gap in radius mesh')
        J += [(i, int(w[0]), g[j:j+5], h, w) for j in range(0, 1 if quick else len(g)-1, 4)]
        if quick:
            J[-1] = J[-1][:2]+(g[:2],)+J[-1][3:]
    if not J:
        sys.exit('no such rows')
    J.sort(key=lambda a: -a[3])
    done = {}
    cells = {}
    with Pool() as P:
        for lev in range(4):
            nxt = []
            for count, (i, g, h, ok, m) in enumerate(P.imap_unordered(job, J, chunksize=1), 1):
                if count % 25 == 0:
                    print('level', lev, 'groups', count, 'of', len(J), flush=True)
                cells[i] = cells.get(i, 0)+int(ok.sum())
                for k, v in m.items():
                    done.setdefault(i, {})[k] = min(v, done.get(i, {}).get(k, np.inf))
                for j in np.flatnonzero(~ok):
                    nxt.append((i, int(T[i][0]), np.array([g[j], (g[j]+g[j+1])/2, g[j+1]]), int(h*1.5), T[i]))
            J = nxt
            if not J:
                break
        bad = [b[0] for b in J]
        for i in sorted(cells):
            w = T[i]
            print('d=%s  %s<=R<=%s  cells %d  least margins ' % (w[0], w[1], w[2], cells[i])
                  + '  '.join('%s %.6g' % (k, v) for k, v in done.get(i, {}).items() if k != 'R0')
                  + ('  OPEN %d' % bad.count(i) if i in bad else ''))
        if quick:
            # controls that must fail: weights in the wrong dimension, a radius beyond the equator,
            # and a transverse weight that is too small
            w = next(v for v in T if v[0] == '4')
            u = WEIGHTS[w[6]].split()
            C = [(0, 12, np.array([1.1, 1.102]), 400, w), (1, 4, np.array([1.57, 1.58]), 400, w)]
            WEIGHTS['bad'] = ' '.join(u[:18]+[repr(.2*float(v)) for v in u[18:26]]+u[26:])
            C.append((2, 4, np.array([.5, .51]), 400, w[:6]+['bad']))
            for i, _, _, ok, _ in map(job, C):
                print('control', i+1, 'fails as required' if not ok.any() else 'PASSED, ERROR')
                bad += [i] if ok.any() else []
    print('PASS' if not bad else 'FAIL', '%.0f s' % (time.time()-t))
    sys.exit(bool(bad))


if __name__ == '__main__':
    main(sys.argv[1:])
