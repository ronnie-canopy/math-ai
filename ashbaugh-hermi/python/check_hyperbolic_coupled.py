#!/usr/bin/env python3
"""Interval verification of the coupled ball comparison in hyperbolic space, dimensions 4 to 20.

The inequalities (R0), (R1), (R2), (Rp) and (A) are stated in Theorem 4.5 of
tex/every-index.tex. The weights are the rows of TABLE. In dimensions 15 to 17 at small radii
the multiplier g also varies outside the ball. That case has its own section, FREE and WEIGHTS below,
and is proved in Theorem 4.5. The rank7 option uses the smaller angular coupling in the same paper.
Coordinate s=log(r/R), X=-s inside the ball. Arrays have shape (mesh cells, radius cells).
Interval endpoints are rounded outward. Mesh and trial slopes may be proposed in floating point.
Special functions are evaluated with Arb. Needs numpy and python-flint.

  python check_hyperbolic_coupled.py              all rows
  python check_hyperbolic_coupled.py 4 5 6        selected dimensions
  python check_hyperbolic_coupled.py 14:0-2       rows 0 and 1 of dimension 14
  python check_hyperbolic_coupled.py 15:0-3       dimension 15 up to radius one, flat space included
  python check_hyperbolic_coupled.py rank7        Euclidean dimension 16, at most seven low modes
  python check_hyperbolic_coupled.py quick        one radius cell from each row and the controls
"""
import sys
import time

import numpy as np
from flint import acb, arb, ctx

ctx.prec = 100


def UP(a):
    return np.nextafter(a, np.inf)


def DN(a):
    return np.nextafter(a, -np.inf)


class I:
    __array_priority__ = 1000
    __slots__ = ('l', 'h')

    def __init__(s, l, h=None):
        s.l = np.asarray(l, float)
        s.h = s.l if h is None else np.asarray(h, float)

    def __getitem__(s, k):
        return I(s.l[k], s.h[k])

    def __neg__(s):
        return I(-s.h, -s.l)

    def __add__(s, o):
        o = iv(o)
        return I(DN(s.l+o.l), UP(s.h+o.h))
    __radd__ = __add__

    def __sub__(s, o):
        o = iv(o)
        return I(DN(s.l-o.h), UP(s.h-o.l))

    def __rsub__(s, o):
        return iv(o)-s

    def __mul__(s, o):
        o = iv(o)
        a, b, c, d = s.l*o.l, s.l*o.h, s.h*o.l, s.h*o.h
        return I(DN(np.minimum(np.minimum(a, b), np.minimum(c, d))), UP(np.maximum(np.maximum(a, b), np.maximum(c, d))))
    __rmul__ = __mul__

    def inv(s):
        ok = (s.l > 0)|(s.h < 0)
        with np.errstate(all='ignore'):
            return I(np.where(ok, DN(1/s.h), -np.inf), np.where(ok, UP(1/s.l), np.inf))

    def __truediv__(s, o):
        return s*iv(o).inv()

    def __rtruediv__(s, o):
        return iv(o)*s.inv()

    def sq(s):
        a, b = s.l*s.l, s.h*s.h
        m = np.where((s.l <= 0)&(s.h >= 0), 0., DN(np.minimum(a, b)))
        return I(np.maximum(m, 0), UP(np.maximum(a, b)))

    def sqrt(s):
        with np.errstate(all='ignore'):
            return I(np.where(s.l >= -1e-300, np.maximum(DN(np.sqrt(np.maximum(s.l, 0))), 0), np.nan), UP(np.sqrt(s.h)))

    def cut(s, o):
        return I(np.maximum(s.l, o.l), np.minimum(s.h, o.h))


def iv(x):
    return x if isinstance(x, I) else I(x)


def hull(a, b):
    return I(np.minimum(a.l, b.l), np.maximum(a.h, b.h))


def lo(x):
    return np.nextafter(float(x.lower()), -np.inf)


def hi(x):
    return np.nextafter(float(x.upper()), np.inf)


def mapa(f, A):
    """monotone function f of exact floats, enclosure at each point"""
    v = [f(arb(float(a))) for a in np.ravel(A)]
    sh = np.shape(A)
    return I(np.array([lo(x) for x in v]).reshape(sh), np.array([hi(x) for x in v]).reshape(sh))


def expi(z):  # exp of interval array
    return I(mapa(lambda a: a.exp(), z.l).l, mapa(lambda a: a.exp(), z.h).h)


def Q(s):
    return arb(s)                         # decimal string to ball


def q(s):
    x = arb(s)
    return I(lo(x), hi(x))
# --- eigenvalues -----------------------------------------------------------------


def freq(d, n, R, guess=None):
    """enclosure of the scaled frequency kR of angular order n, by a certified change of sign"""
    N = d-1
    if R == 0:
        nu = arb(d)/2-1+n

        def f(A):
            return (arb(A)**2/-4).hypgeom_0f1(nu+1)
    else:
        R = arb(R)
        z = acb(-((R/2).sinh())**2)
        u = arb(N)/2+n
        w = acb(arb(d)/2+n)

        def f(A):
            return z.hypgeom_2f1(acb(u, arb(A)/R), acb(u, -arb(A)/R), w).real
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
    # sqrt(pi^2+u*(u-1)*sigma(R))/k and consecutive zeros differ by at least pi/k, since the
    # potential u*(u-1)*sigma/t^2 is nonnegative. So k >= 2*pi+sqrt(pi^2+u*(u-1)*sigma(R)).
    u = arb(N)/2+n
    if not (0 < a < b and arb(b) < 2*arb.pi()+(arb.pi()**2+u*(u-1)*(sig(R) if R else 1)).sqrt()):
        raise Fail('third zero bound')
    return a, b


def levels(d, Re, sub=16):
    """on each radius cell: enclosures of (aR)^2 and of (b^2-a^2)R^2. The scaled frequencies decrease in R"""
    if len(Re) == 2 and Re[0] == Re[1] == 0:
        a, b = [I(*([z] for z in freq(d, n, 0))).sq() for n in (0, 1)]
        return a, b-a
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
    q2 = [I([v[0] for v in A[n][1:]], [v[1] for v in A[n][:-1]]).sq() for n in (0, 1)]
    D = q2[1]-q2[0]
    K = len(Re)-1

    def c(v):
        return I(v.l.reshape(K, sub).min(1), v.h.reshape(K, sub).max(1))
    return c(q2[0]), c(D)
# --- scalar comparison sweeps -------------------------------------------------------


class Fail(Exception):
    pass


def sing(F, m, X, K, name):
    """X y'+m y=F(i,y) from X=0, lower and upper solutions; returns enclosure on cells and at nodes"""
    n = len(X)-1
    out = []
    for sgn in (1, -1):
        y = np.zeros(K)
        C = np.empty((2, n, K))
        f = None
        for i in range(n):
            rho = I(X[i])/I(X[i+1]) if i else I(0.)
            r = rho
            for _ in range(m-1):
                r = r*rho
            g = y if i else (F(0, I(np.zeros(K))).l if sgn > 0 else F(0, I(np.zeros(K))).h)/m
            e = 1e-9+1e-3*abs(g)
            for tr in range(40):
                Y = I(g-e, g+e)
                v = F(i, Y)
                f = v.l if sgn > 0 else v.h
                w = (I(1.)-r)*I(f)/float(m)
                z = (r*I(y)+w) if i else I(f)/float(m)
                z1 = z.l if sgn > 0 else z.h
                y0 = y if i else z1
                a, b = np.minimum(y0, z1), np.maximum(y0, z1)
                ok = (a >= Y.l)&(b <= Y.h)
                if ok.all():
                    break
                c = (a+b)/2
                g = np.where(ok, g, c)
                e = np.where(ok, e, np.maximum((b-a)*.55*(1.1**tr)+1e-9+1e-6*abs(c), e*.5))
            else:
                raise Fail(name+' %d' % i)
            C[0, i], C[1, i] = a, b
            y = z1
        out.append(C)
    return I(out[0][0], out[1][1])


def reg(F, h, y0, name):
    """y'=F(i,y) over cells of length h[i] (float upper/lower handled in F scaling), from enclosure y0"""
    n = len(h)
    out = []
    K = len(y0.l)
    for sgn in (1, -1):
        y = (y0.l if sgn > 0 else y0.h)+0.
        C = np.empty((2, n, K))
        for i in range(n):
            g = y
            e = 1e-9+1e-3*abs(y)
            for tr in range(40):
                Y = I(g-e, g+e)
                v = F(i, Y)
                f = v.l if sgn > 0 else v.h
                z = I(y)+h[i]*I(f)
                z1 = z.l if sgn > 0 else z.h
                a, b = np.minimum(y, z1), np.maximum(y, z1)
                ok = (a >= Y.l)&(b <= Y.h)
                if ok.all():
                    break
                c = (a+b)/2
                g = np.where(ok, g, c)
                e = np.where(ok, e, np.maximum((b-a)*.55*(1.1**tr)+1e-9+1e-6*abs(c), e*.5))
            else:
                raise Fail(name+' %d' % i)
            C[0, i], C[1, i] = a, b
            y = z1
        out.append(C)
    return I(out[0][0], out[1][1])


def barrier(q0, e, F, h, ph, name, stop=None):
    """lower barrier along the direction of travel. For the form q V'^2+2JC VV'+(F-C^2)V^2, q=1-J^2, it requires
    phi'<=F-phi^2-(C-J phi)^2/q. Here e=(J,C), or None for J=C=0."""
    K = len(ph)
    alive = np.ones(K, bool)
    for i in range(len(h.l)):
        qi, Fi = q0[i], F[i]
        if e is None:
            def G(p):
                return (Fi-I(p).sq()).l
        else:
            Ji, Ci = e[0][i], e[1][i]

            def G(p):
                return (Fi-I(p).sq()-(Ci-Ji*I(p)).sq()/qi).l
        f = G(ph)
        for _ in range(12):
            # Each product and the subsequent addition need separate rounding.
            p1 = DN(ph+DN(np.minimum(h.l[i]*f, h.h[i]*f)))
            f1 = np.minimum(G(ph), G(p1))
            if (f1 >= f).all():
                break
            f = np.where(f1 >= f, f, f1-1e-9*abs(f1)-.02*abs(f1-f))
        # Validate the actual affine segment, also after the last retry.
        cap = np.minimum(G(ph), G(p1))
        limit = DN(ph+DN(np.minimum(h.l[i]*cap, h.h[i]*cap)))
        good = (p1 <= limit)&np.isfinite(p1)&(p1 > -1e7)&(qi.l > 0)
        alive &= good
        ph = np.where(good, p1, -1e7)
    return ph, alive
# --- special functions at products R*t ------------------------------------------------


def kap(z):
    return z*z.coth()


def sig(z):
    return (z/z.sinh())**2


def kk(z):
    return (1-sig(z))/z**2   # decreasing


def table(f, at0, Re, t, dec):
    """monotone f(R t): enclosure on cells; t: list of balls at mesh nodes, increasing or decreasing"""
    V = np.empty((2, len(t), len(Re)))
    for j, R in enumerate(Re):
        for i, x in enumerate(t):
            if R == 0:
                V[0, i, j], V[1, i, j] = at0
            else:
                v = f(arb(float(R))*x)
                V[0, i, j], V[1, i, j] = lo(v), hi(v)
    L, H = V

    def c(A, op):
        return op(op(A[:-1, :-1], A[1:, :-1]), op(A[:-1, 1:], A[1:, 1:]))
    return I(c(L, np.minimum), c(H, np.maximum))


def mesh(k, xm, h):
    x = [0.]
    while x[-1] < xm:
        x.append(round((x[-1]+h*(k/2+x[-1]))*2**30)/2**30)
    return np.array(x)


def E1(a):
    return arb(1) if a == 0 else (1-(-a).exp())/a


def E2(a):
    return arb(1)/2 if a == 0 else ((1-E1(a))/a if a > 1e-12 else arb(0.5, 1e-12))


def dec(f, z):  # decreasing f on interval array z>=0
    a = mapa(f, np.maximum(z.l, 0))
    b = mapa(f, z.h)
    return I(b.l, a.h)


def shape(X, v, m, qq, w):
    """Y=v+(1-v+m x+q x^2)exp(-x^2/w^2): (Y,(Y-1)/x,Y') on cells"""
    x = I(X[:-1], X[1:])
    z = x.sq()/w.sq()
    E = I(mapa(lambda a: (-a).exp(), z.h).l, mapa(lambda a: (-a).exp(), z.l).h)
    A = 1-v+x*(m+qq*x)
    Y = v+A*E
    Y1 = (m+qq*x)*E-(1-v)*x/w.sq()*dec(E1, z)
    return Y, Y1, (m+2*qq*x-2*x/w.sq()*A)*E


def shapetail(xm, v, m, qq, w):
    xm = I(xm)

    def ab(a):
        return I(np.maximum(abs(a.l), abs(a.h)))
    E = expi(-(xm.sq()/w.sq()))
    if not (xm.sq()-1.5*w.sq()).l > 0:
        raise Fail('tail width')
    A = ab(1-v)+ab(m)*xm+ab(qq)*xm.sq()
    e = (A*E).h
    f = ((ab(m)+2*ab(qq)*xm+2*xm/w.sq()*A)*E).h
    return v+I(-e, e), I(-f, f)


def col(a):
    return I(a.l[:, None], a.h[:, None])


def mul(X, a, b):
    return a+b+X*a*b


def isq(X, u):
    r = (1+X*u).sqrt()
    return -u/(r*(1+r))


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
    Kh = table(kk, (DN(1/3), UP(1/3)), Re, tn, 1)*R2
    z1 = [sig(arb(float(r))) if r else arb(1) for r in Re]
    sR = I([lo(v) for v in z1[1:]], [hi(v) for v in z1[:-1]])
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
    km = I(1., ka.h[-1])
    Km = hull(Kh[-1], I((R2*(I(1.)/3.)).l, (R2*(I(1.)/3.)).h))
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


def run(d, Re, par, node, h=1/300, xs=.5, full=False):
    b, c, a0, M, vm, vp, c0, wm, wp, mm, mp, qm, qp, aj = [q(x) for x in par]
    N = d-1
    rho = N/2.
    P = rho*(rho-1)
    K = len(Re)-1
    cs = c-.5
    if not (b.l > 0 and cs.l > 0 and a0.l > 0 and M.l > 3 and c0.l > 0 and wm.l > 0 and wp.l > 0):
        raise Fail('weight parameters')
    R = I(Re[:-1], Re[1:])
    R2 = R.sq()
    k = 2/(2+Re[-1])
    xmax = max(4., 3.2*float(wm.h))
    xsw = xs
    X = mesh(k, xmax, h)
    n = len(X)-1
    m_ = int(np.searchsorted(X, xsw))
    B = ball(d, Re, X, m_)
    x, t2, dX, ka, si, sR, D0, H0, xb, kb, sb, tau, eta, alp, s1, W1, Pb, pb, Wb, omb, th, omc, Wc, pc, Wm, W, p, om, tm, km, zst, th0, a2, dR, P, rho, N, K, n, cat = [B[v] for v in 'x,t2,dX,ka,si,sR,D0,H0,xb,kb,sb,tau,eta,alp,s1,W1,Pb,pb,Wb,omb,th,omc,Wc,pc,Wm,W,p,om,tm,km,zst,th0,a2,dR,P,rho,N,K,n,cat'.split(',')]
    # weights inside
    Y, Y1, Yx = [col(v) for v in shape(X, vm, mm, qm, wm)]
    k0 = (3/M).sqrt()
    y0 = M*sR/D0
    C0 = c0*y0
    den = 1+a0*x.sq()
    jj = (1+aj*x)/den
    j1 = (aj-a0*x)/den
    jx = (aj*(1-a0*x.sq())-2*a0*x)/den.sq()
    y = y0*Y
    T = p+y
    if not (T.l > 0).all():
        raise Fail('t')
    De = dR*t2-N*si
    Dy = -(y0*Yx)
    base = P*si-a2*t2+.25
    V0 = base+(De*W-W*om.sq()-a2*t2*(y-C0).sq()/(4*(1+C0)))/T-((Dy-2*W*om)/(2*T)).sq()
    # coupling
    Yh1 = Y1[:m_]+xb*Pb*H0/y0
    u = mul(xb, alp, Yh1)
    an = mul(xb, mul(xb, s1, W1), isq(xb, u))
    bb = mul(xb, mul(xb, W1, eta), -alp/(1+xb*alp))
    jb, j1b, jxb = jj[:m_], j1[:m_], jx[:m_]
    Cb = k0*(2*an-bb-2*j1b-xb*j1b*bb-jb*(tau+kb-.5)-jxb)
    kc = ka[m_:]
    sc = si[m_:]
    Tc = T[m_:]
    with np.errstate(all='ignore'):
        Cd = 2*sb.sqrt()*Wb/(pb*T[:m_]).sqrt()-k0*(jb*(Wb*omb/pb+1/xb+tau+kb-.5)+jxb)
    ok_ = np.isfinite(Cd.l)&np.isfinite(Cd.h)
    Cb = I(np.where(ok_, np.maximum(Cb.l, Cd.l), Cb.l), np.where(ok_, np.minimum(Cb.h, Cd.h), Cb.h))
    Cc = 2*sc.sqrt()*Wc/(pc*Tc).sqrt()-k0*(jj[m_:]*(Wc*omc/pc+t2[m_:]*th-rho+kc-.5)+jx[m_:])
    if not (Cb.l <= Cb.h).all():
        raise Fail("coupling intersection")
    C = cat(Cb, Cc)
    J = -(k0*jj)
    Qq = 1-3/M*jj.sq()

    def four(V, rat, s, Q_, J_, C_):
        ex = I(np.maximum((rat-(d/2.+1)).l, 0), np.maximum((rat-(d/2.+1)).h, 0))
        o = I(np.ones_like(V.l))
        return dict(R0=(o, None, V), R1=(o, None, V+s*(N-2*rat)), R2=(o, None, V+s*(2*d-4*rat-ex.sq())),
                    Rp=(I(Q_.l+0*V.l, Q_.h+0*V.l), (I(J_.l+0*V.l, J_.h+0*V.l), C_), V+2*(d-2)*rat*s+N*s*Q_))
    FL = four(V0, W/T, si, Qq, J, C)
    # left tail
    Yt, Yxt = shapetail(X[-1], vm, mm, qm, wm)
    yt = y0*Yt
    Wt = I(0*Wm, Wm)
    pt = I(DN(1-Wm), 1+0*Wm)
    omt = 1-tm*zst
    Tt = pt+yt
    st = I(si.l[-1], 1.)
    X_ = I(X[-1])
    aA = I(np.maximum(abs(aj.l), abs(aj.h)))
    jt = ((1+aA*X_)/(a0*X_.sq())).h
    jt = I(-jt, jt)
    jxt = (aA/(a0*X_.sq())+2*(1+aA*X_)/(a0*X_.sq()*X_)).h
    jxt = I(-jxt, jxt)
    if not ((pt.l > 0).all() and (Tt.l > 0).all() and ((1-3/M*jt.sq()).l > 0).all()):
        raise Fail("centre tail")
    Vt = P*st-a2*tm+.25+((dR*tm-N*st)*Wt-Wt*omt.sq()
                         - a2*tm*(yt-C0).sq()/(4*(1+C0)))/Tt-((I(0.)-y0*Yxt-2*Wt*omt)/(2*Tt)).sq()
    Ct = 2*st.sqrt()*Wt/(pt*Tt).sqrt()-k0*(jt*(Wt*omt/pt+tm*th0-rho+km-.5)+jxt)
    FT = four(Vt, Wt/Tt, st, 1-3/M*jt.sq(), k0*jt, Ct)
    okt = {nm: ((f-(e[1].sq()/qq if e else 0.)).l >= 0) for nm, (qq, e, f) in FT.items()}
    okl = {k: v.copy() for k, v in okt.items()}
    # outside

    def tail(sm):
        # s>=sm: t^2>=T2, the coefficient of t^2 dominates. Uses 0<=kappa-1<=r and sigma decreasing
        e = arb(sm).exp()
        T2 = I(lo(e*e))
        sg = I(0*sR.l, table(sig, (1., 1.), Re, [e, e], 1).h[0])
        yt, ys = shapetail(sm, vp, mp, qp, wp)
        sl = ys/(2*yt)
        yt = y0*yt
        if not (yt.l > 0).all():
            raise Fail('y tail')
        Bt = dR/yt-a2-a2*(yt-C0).sq()/(4*(1+C0)*yt)
        rt = 1/yt
        ex = I(np.maximum((rt-(d/2.+1)).l, 0), np.maximum((rt-(d/2.+1)).h, 0))
        Q0 = 1-3/M
        c2 = 2*((sg/sR).sqrt()*(b+I(0., (1/I(sm)).h))/(yt/y0).sqrt()-I(0., (1/I(sm)).h))-cs
        com = N*sg*rt+sl.sq()
        out = {}
        for nm, u1 in dict(R0=I(0.), R1=2*rt*sg, R2=(4*rt+ex.sq())*sg).items():
            out[nm] = (Bt.l > 0)&((Bt*T2-com-u1).l > 0)
        out['Rp'] = np.zeros(K, bool)
        for ep in (2., 1., .5, .25, .12, .06):
            co = Bt-(1+1/I(ep))*(3/M)*R2/Q0
            out['Rp'] |= (co.l > 0)&((co*T2-com-(1+I(ep))*(3/M)*c2.sq()/Q0).l > 0)
        return out
    sm = 1.
    while not (I(sm).sq()-1.5*wp.sq()).l > 0:
        sm += .125
    while True:
        tl = tail(sm)
        if all(v.all() for v in tl.values()) or sm >= 3:
            break
        sm += .125
    okt = {k: okt[k]&tl[k] for k in okt}
    Xo = mesh(k, sm, h)
    no = len(Xo)-1
    so = col(I(Xo[:-1], Xo[1:]))
    dO = [I(Xo[i+1])-I(Xo[i]) for i in range(no)]
    to = [arb(float(v)).exp() for v in Xo]
    t2o = [v*v for v in to]
    tt = col(I([lo(v) for v in t2o[:-1]], [hi(v) for v in t2o[1:]]))
    ko = table(kap, (1., 1.), Re, to, 0)
    sO = table(sig, (1., 1.), Re, to, 1)
    mo = int(np.searchsorted(Xo, min(.3, .8/Re[-1])))
    r1 = sing(lambda i, y: -((ko[i]-1)*(1+so[i]*y)), 1, Xo[:mo+1], K, 'outer')
    Yo, Yo1, Yox = [col(v) for v in shape(Xo, vp, mp, qp, wp)]
    hh = 1+b*so
    yo = y0*Yo
    if not (yo.l > 0).all():
        raise Fail('y outside')
    ao = mul(so[:mo], mul(so[:mo], r1, b+0*so[:mo]), isq(so[:mo], Yo1[:mo]))
    a_2 = ((sO[mo:]/sR).sqrt()*hh[mo:]/Yo[mo:].sqrt()-1)/so[mo:]
    Co = k0*(2*cat(ao, a_2)-cs+ko-1)
    Do = dR*tt-N*sO
    Vo = P*sO-a2*tt+.25+(Do-a2*tt*(yo-C0).sq()/(4*(1+C0)))/yo-(Yox/(2*Yo)).sq()
    FR = four(Vo, 1/yo, sO, 1-3/M, k0, Co)
    Xa = mesh(k, 4.6, h)
    sa = col(I(Xa[:-1], Xa[1:]))
    ta = [arb(float(v)).exp() for v in Xa]
    sA = table(sig, (1., 1.), Re, ta, 1)
    ha = 1+b*sa
    tA = col(I([lo(v*v) for v in ta[:-1]], [hi(v*v) for v in ta[1:]]))
    TA = lo(ta[-1]*ta[-1])
    et = [((v*v-1)/arb(float(s_)) if s_ else arb(2)) for v, s_ in zip(ta, Xa)]
    et = col(I([lo(v) for v in et[:-1]], [hi(v) for v in et[1:]]))
    dS = (sR-sA)/sa
    dS = I(np.maximum(dS.l, 0), np.maximum(dS.h, 0))
    AA = 3*ha.sq()*(dR*et+N*dS)/D0+(2*b+b.sq()*sa)*(3+1/ha.sq())-4*cs-sa*(cs.sq()+a2*tA*(1+D0/12.*(sa/ha).sq())-P*sA
                                                                          - .25)
    okA = (AA.l > 0).all(0)
    At = 3*b.sq()*dR/D0-a2*(1+D0/(12*b.sq()))   # coefficient of t^2 s^2 in s^2 A + ...
    okA &= (At.l > 0)&((At*TA-3*b.sq()*dR/D0-(cs.sq()+4*cs/float(Xa[-1]))).l > 0)
    # sweeps
    res = {}
    mar = {}
    dbg = {}
    for nm in ('R1', 'R2', 'Rp'):
        qq, e, f = FL[nm]
        pl, g1 = barrier(qq[::-1], e and (e[0][::-1], e[1][::-1]), f[::-1],
                         I(np.array([v.l for v in dX[::-1]]), np.array([v.h for v in dX[::-1]])), np.zeros(K), nm)
        qq, e, f = FR[nm]
        pr, g2 = barrier(qq[::-1], e and ((-e[0])[::-1], e[1][::-1]), f[::-1],
                         I(np.array([v.l for v in dO[::-1]]), np.array([v.h for v in dO[::-1]])), np.zeros(K), nm)
        res[nm] = g1&g2&(DN(pl+pr) > 0)&okt[nm]
        mar[nm] = (pl+pr)
        dbg[nm] = (pl, pr)
    ns = int(np.searchsorted(X, node))
    f = FL['R0'][2]
    o = FL['R0'][0]

    def hl(v):
        return I(np.array([w.l for w in v]), np.array([w.h for w in v]))
    pl, g1 = barrier(o[ns:][::-1], None, f[ns:][::-1], hl(dX[ns:][::-1]), np.zeros(K), 'R0')
    qq, e, fo = FR['R0']
    pr, g2 = barrier(qq[::-1], None, fo[::-1], hl(dO[::-1]), np.zeros(K), 'R0')
    pr, g3 = barrier(o[:ns], None, f[:ns], hl(dX[:ns]), pr, 'R0')
    res['R0'] = g1&g2&g3&okt['R0']
    mar['R0'] = np.minimum(pl, pr)
    res['A'] = okA
    mar['A'] = AA.l.min(0)
    if full:
        return res, mar, dict(X=X, W=W, om=om, p=p, V0=V0, C=C, FL=FL, FR=FR, Xo=Xo, Co=Co, AA=AA, m=m_, ns=ns,
                              okt=okt, a2=a2, dR=dR, FT=FT, okl=okl, dbg=dbg, sm=sm)
    return res, mar


# === A multiplier that also varies outside the ball ==================================
# Here g=1+u^2 g2(u) for u=s>0. The axial weight is eta-W+1=H0 u^2 p(u) outside, constant beyond the last knot, and
# y=y0*Yi inside, t=y0*Yo outside. The functions Yi, p, Yo, g2 are cubic Hermite splines, constant beyond the last knot.
# The pairs are tested in every degree by an outward sweep of a symmetric matrix Psi with d Psi/du+M-Psi^2>=0, where
#   Psi_xx=-f+gam inside, -2/u+a0+gam outside,  Psi_xz=sqrt(L sigma) k0 J,  Psi_zz=c,
# gam(0)=0, J(0)=1 and the two values c(0) add up to zero. gam, J and c are linear on each mesh cell.
KI = np.array([0, .025, .07, .14, .3, .6, .82, .95, 1.1])
KP = np.array([0, .02, .05, .09, .13, .17, .21, .25, .29, .34])
KY = np.array([0, .025, .05, .08, .12, .16, .2, .25, .3])
KG = np.array([0, .03, .07, .12, .17, .22, .28, .36, .5])


def slopes(U, v):
    """floating-point slopes at the knots. Any values are allowed"""
    h = np.diff(U)
    d = np.diff(v)/h
    s = np.zeros(len(U))
    w1, w2 = 2*h[1:]+h[:-1], h[1:]+2*h[:-1]
    with np.errstate(all='ignore'):
        s[1:-1] = np.where(d[1:]*d[:-1] > 0, (w1+w2)/(w1/d[:-1]+w2/d[1:]), 0)
    for a, h0, h1, d0, d1 in ((0, h[0], h[1], d[0], d[1]), (-1, h[-1], h[-2], d[-1], d[-2])):
        t = ((2*h0+h1)*d0-h0*d1)/(h0+h1)
        s[a] = 0 if t*d0 <= 0 else 3*d0 if d0*d1 <= 0 and abs(t) > 3*abs(d0) else t
    return s


def spline(U, v, X):
    """value, (f-f(0))/x and derivative on the cells of X. The knots belong to X"""
    s = slopes(U, v)
    n = len(X)-1
    x = I(X[:-1], X[1:])
    A = [np.zeros(n) for _ in range(6)]
    for k in range(len(U)):
        i, j = int(np.searchsorted(X, U[k])), int(np.searchsorted(X, U[k+1])) if k+1 < len(U) else n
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


def coarse(S, m):
    """coefficients on unions of m cells"""
    n = len(S['X'])-1
    i = np.arange(0, n, m)
    X = np.r_[S['X'][i], S['X'][-1]]
    T = dict(S, X=X, h=[I(X[j+1])-I(X[j]) for j in range(len(X)-1)])
    for k in ('ap', 'F1', 'X0', 'V', 's', 'rt', 'k1'):
        T[k] = I(np.minimum.reduceat(S[k].l, i, 0), np.maximum.reduceat(S[k].h, i, 0))
    return T


def coefficients(d, Re, par, h, sub, xs=.42, sm=1.):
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
    V = P*si-a2*t2+.25+((dR*t2-N*si)*W-W*om.sq()-a2*t2*(y+1-be).sq()/(4*be))/T-((y0*Yx+2*W*om)/(2*T)).sq()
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
    st = I(si.l[-1], 1.)
    if not ((pt.l > 0).all() and (Tt.l > 0).all()):
        raise Fail('inner tail weights')
    In['tail'] = dict(f=Wt*ot/pt+tm*th0-rho+.5, s=st, rt=Wt/Tt, cp=(st.sqrt()*Wt/(pt*Tt).sqrt()/k0).h, k1=km-1,
        V=P*st-a2*tm+.25+((dR*tm-N*st)*Wt-Wt*ot.sq()-a2*tm*(yt+1-be).sq()/(4*be))/Tt-(Wt*ot/Tt).sq())
    # outside
    X = np.unique(np.r_[mesh(k, sm, h/sub), KP, KY, KG])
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
    ka = table(kap, (1., 1.), Re, to, 0)
    si = table(sig, (1., 1.), Re, to, 1)
    mo = int(np.searchsorted(X, .3))
    mp = int(np.searchsorted(X, KP[-1]))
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
    rest = P*si-a2*t2+.25-(px/(2*pp)).sq()-(W*o1.sq()+a2*t2*x.sq()*(H0*pp+w2).sq()/4)/(H0*pp)
    m0 = (3*d1[0]-4*px[0]).l
    a0 = -m0/4+.02+8*h/sub*np.maximum(abs(m0), 20.)
    ms = (mm+4*I(a0)).l
    # On the first cell a negative residual pole cannot be bounded below.
    if not (ms[0] > 0).all():
        raise Fail('exterior pole')
    X0 = (I(DN(ms/np.where(ms > 0, x.h, x.l)))+rest-I(a0).sq()).l
    t = y0*Y
    V = P*si-a2*t2+.25+((dR*t2-N*si)*W-W*(x*o1).sq()-a2*t2*(t+W-be).sq()/(4*be))/t-(Yx/(2*Y)).sq()
    ao = mul(x[:mo], mul(x[:mo], r1, x[:mo]*w2[:mo]), isq(x[:mo], mul(x[:mo], Y1[:mo], p1[:mo])))
    aq = ((si[mo:]/sR).sqrt()*W[mo:]/(Y[mo:]*pp[mo:]).sqrt()-1)/x[mo:]
    Out = dict(X=X, h=[I(X[i+1])-I(X[i]) for i in range(n)], ap=cat(ao, aq), F1=I(-a0)+I(0*x.l), X0=I(X0), V=V, s=si,
               rt=W/t, k1=ka-1, e=-1, a0=a0)
    Pt = H0*pe
    tt = y0*I(vY[-1])
    BA = dR/Pt-a2-a2*Pt/4
    BV = dR/tt-a2-a2*(tt+1-be).sq()/(4*be*tt)
    Out['tail'] = dict(P=Pt, t=tt, s=I(0*sR.l, si.h[-1]), E=I(lo(to[-1]*to[-1])), BA=BA, BV=BV, R=R)
    o = dict(d=d, N=N, K=K, k0=k0, k2=3/M)
    return o, In, Out


def mid(a):
    return (a.l+a.h)/2


def big(a):
    return np.maximum(abs(a.l), abs(a.h))


def starts(o, sides, L):
    """floating search for the largest starting value c(0) of a sweep that survives, middle radius cell"""
    j = o['K']//2
    k0 = float(mid(o['k0']))
    out = []
    for S in sides:
        F1, V, s, rt, k1, ap = [mid(S[k])[:, j if S[k].l.shape[1] > 1 else 0]
                                for k in ('F1', 'V', 's', 'rt', 'k1', 'ap')]
        X0 = S['X0'].l[:, j if S['X0'].l.shape[1] > 1 else 0]
        V = V+2*o.get('shift', o['d']-2)*s*rt
        x = S['X']
        a, b = np.full((len(L), 1), -200.), np.full((len(L), 1), 200.)
        for _ in range(4):
            c0 = a+(b-a)*np.linspace(0, 1, 25)
            c = c0+0.
            g = 0*c
            J = 0*c+1
            bad = c > 1e9
            for i in range(len(x)-1):
                h = x[i+1]-x[i]
                u = x[i+1]
                q_ = L*(s[i]*(1-(k0*J)**2))+o.get("extra", 0)*s[i]
                w = F1[i]-g
                g, J, c = (g-h*(X0[i]+(F1[i]+w)*g
                                + q_))/(1+4*h/u), 1+(J-1+h*(2*ap[i]-J*(w-c+S['e']*k1[i])))/(1+2*h/u), c-h*(V[i]+q_-c*c)
                if i % 8 == 0 or i < 50:
                    bad |= ~((abs(c) < 1e4)&(abs(g) < 1e4)&(abs(J) < 1e3))
                    g, J, c = [np.where(bad, 0, v) for v in (g, J, c)]
            i = np.maximum((~bad&(c < 0))*np.arange(25), 0).max(1)
            r = np.arange(len(L))
            a, b = c0[r, i][:, None], c0[r, np.minimum(i+1, 24)][:, None]
        out.append((a+b)/2)
    return out


def positive(r1, r2, q_, ee, L, un):
    """(r1+Lq)(r2+Lq)>=L*ee with positive factors. Where un is set, also for every larger L"""
    A = DN(r1+DN(L*q_))
    C = DN(r2+DN(L*q_))
    ok = (~un|(q_ > 0))&(A > 0)&(C > 0)&(DN(A*C) > UP(L*ee))
    Lq = DN(L*q_)
    # The quotient by L is q^2 L+q(r1+r2)+r1 r2/L. It increases from L on if (Lq)^2>=r1 r2. Otherwise use its minimum.

    def rt(v):
        return np.maximum(DN(np.sqrt(np.maximum(v, 0))), 0)
    w = DN(rt(r1)+rt(r2))
    mn = (r1 > 0)&(r2 > 0)&(DN(q_*DN(w*w)) > ee)
    return ok&(~un|(DN(Lq*Lq) >= UP(r1*r2))|mn)


def sweep(o, S, L, un, c):
    """outward sweep. Returns validity and the last values of gam,J,c"""
    k0, k2, X, e = o['k0'], o['k2'], S['X'], S['e']
    sh = (len(L), o['K'])
    c = c+np.zeros(sh)
    g = np.zeros(sh)
    J = np.ones(sh)
    alive = np.ones(sh, bool)
    V = S['V']+2*o.get('shift', o['d']-2)*S['s']*S['rt']
    ds = [np.zeros(sh)]*3
    cap = 1+.6*(float((1/k0).l)-1)
    rL = np.sqrt(L)*float(k0.h)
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
            if 'extra' in o:
                ex = s*o['extra']
                return X0+ex+(2*F1-G)*G, Vi+ex-C.sq(), 2*ap-JJ*(F1-G-C+e*k1), q_
            return X0+(2*F1-G)*G, Vi-C.sq(), 2*ap-JJ*(F1-G-C+e*k1), q_

        def slope(T, J1):
            D = (I(J1)-I(J))/h
            return D+2*(hull((I(J)-1)/I(u0), (I(J1)-1)/I(u1)) if i else D)-T
        for _ in range(9):
            r1, r2, T, q_ = parts(g1, J1, c1)
            A = (r1+I(L)*q_).l
            C = (r2+I(L)*q_).l
            Jn = 1+(J-1+hf*mid(T))/(1+2*hf/u1)
            Jn = np.where(un, np.minimum(Jn, cap), Jn)
            w = (big(slope(T, Jn))+1e-12)*np.sqrt(s.h)*rL*f
            e1, e2 = w/la, w*la
            if e > 0 and u0 > 1.5:
                e1 = e1+.3
                e2 = e2+.3
            if e < 0 and u0 > .7:
                v = np.maximum(L*q_.l, 0)
                e1 = e1+v+.4*np.maximum(X0.l+S['a0']**2, 0)
                e2 = e2+v+.4*np.maximum(Vi.l, 0)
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
        alive &= ok&(abs(c1) < 1e4)&(abs(g1) < 1e4)
        ds = [(a-b)/hf for a, b in zip((g1, J1, c1), (g, J, c))]
        g, J, c = [np.where(alive, v, 0) for v in (g1, J1, c1)]
        if not alive.any():
            break
    return alive, g, J, c


def ends(o, In, Out, L, un, vi, vo):
    """constant gam,J,c on the inner tail, constant gam,J,c on the outer one"""
    t = In['tail']
    g, J, c = vi
    q_ = t['s']*(1-o['k2']*I(J).sq())
    r = I(-2*t['cp'], 0*t['cp'])+I(J)*(t['f']-I(g)-I(c)+t['k1'])
    r1 = (2*t['f']-I(g))*I(g)
    r2 = t['V']+2*o.get('shift', o['d']-2)*t['s']*t['rt']-I(c).sq()
    if 'extra' in o:
        r1 = r1+t['s']*o['extra']
        r2 = r2+t['s']*o['extra']
    a = positive(r1.l, r2.l, q_.l, (t['s']*o['k2']*I(big(r)).sq()).h, L, un)
    # Outside A0>=BA*E-N*sigma/P and V>=BV*E-N*sigma/t. Both parts of the mixed term have opposite signs,
    # so the larger one bounds it.
    t = Out['tail']
    g, J, c = vo
    a_ = I(Out['a0'])+I(g)
    px = I(big(a_))+2/I(Out['X'][-1])
    E = t['E']
    u = (t['BA']-(o['N']*t['s']/t['P']+px.sq())/E).l
    v = (t['BV']-(o['N']*t['s']/t['t']+I(c).sq())/E).l
    J_ = I(np.maximum(J, 0))
    z = E.sqrt()
    p1 = (o['k0']*J_*(px+I(abs(c)))/z).h
    p2 = (2*t['s'].sqrt()/(t['P']*t['t']).sqrt()/z+t['R']*o['k0']*J_).h
    if 'extra' in o:
        # Flat only. Keep the surplus n(d-2-shift) in both diagonals.
        if not (t['R'].l == 0).all() or not (t['R'].h == 0).all():
            raise Fail('flat tail')
        base = I(((o['d']-2)/2)**2)+o['extra']
        r1 = t['BA']*E+base-o['N']/t['P']-px.sq()
        r2 = t['BV']*E+base+(2*o['shift']-o['N'])/t['t']-I(c).sq()
        q_ = 1-o['k2']*I(J).sq()
        # At sigma=k=1 the mixed entry is a difference of nonnegative terms.
        signs = (J >= 0)&(a_.h < 0)&(c < 0)&(t['BA'].l > 0)&(t['BV'].l > 0)
        pos = o['k0']*I(J)*(px+I(abs(c)))
        neg = 2/(t['P']*t['t']).sqrt()
        mix = I(np.maximum(pos.h, neg.h))
        return a, signs&positive(r1.l, r2.l, q_.l, mix.sq().h, L, un)
    m = (1-o['k2']*J_.sq())*(I(np.maximum(u, 0)).sqrt()+I(np.maximum(v, 0)).sqrt()).sq()
    return a, (J >= 0)&(a_.h < 0)&(c < 0)&(u > 0)&(v > 0)&(m.l > I(np.maximum(p1, p2)).sq().h)


def axial(o, S):
    """degree zero of u outside the ball: the first entry alone with L=0"""
    X = S['X']
    g = np.zeros(o['K'])
    al = np.ones(o['K'], bool)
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
        g = np.where(al, g1, 0)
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
        ok = ((ti['V']+f(ti['s'], ti['rt'])).l >= 0)&((to['BV']-(N*to['s']*rt+u1)/to['E']).l > 0)
        F = Out['V']+f(Out['s'], Out['rt'])
        pr, g1 = barrier(one(F)[::-1], None, F[::-1], hl(Out['h'][::-1]), np.zeros(K), nm)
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


def run2(d, Re, par, node, h, sub, nmax):
    o, In, Out = coefficients(d, Re, par, h, sub)
    res, mar = singles(o, In, Out, node)
    res['R0'] &= axial(o, Out)
    In, Out = coarse(In, sub), coarse(Out, sub)
    n = np.arange(1, nmax+1)[:, None]
    L = (n*(n+d-2)).astype(float)
    un = n == nmax
    a, b = starts(o, (In, Out), L)
    c = a-.43*(a+b)
    A, B = sweep(o, In, L, un, c), sweep(o, Out, L, un, -c)
    x, y = ends(o, In, Out, L, un, A[1:], B[1:])
    res['pairs'] = (A[0]&x&B[0]&y).all(0)
    bad = [(k, (n[~v.all(1), 0]).tolist())
           for k, v in (('in', A[0]), ('in end', A[0] <= x), ('out', B[0]), ('out end', B[0] <= y)) if not v.all()]
    return res, mar, bad


# d R0 R1 mesh step node | b c a0 M v- v+ c0 w- w+ m- m+ q- q+ a1. A negative step is a step in R^2.
TABLE = """
4 0 0.5 300 0.04 0.374 3.0351 5.9767 0.7499 3.8319 1.1245 0.1729 0.7417 0.083 0.2594 0 0.2294 1.2982 0.3498 0.052
4 0.5 1 300 0.04 0.378 2.8999 6.1377 0.7313 3.8319 1.1908 0.1318 0.8828 0.0673 0.2413 0.8695 0.2239 1.7134 0.0906 0.052
4 1 2 300 0.04 0.399 3.5 5.5 1 3.8 0.94 0.2 0.7 0.13 0.28 0 0.1 0 0 0
4 2 3 300 0.04 0.424 3.5 5.5 1 3.8 0.94 0.2 0.7 0.13 0.28 0 0.1 0 0 0
4 3 4 300 0.04 0.438 6.25 9.8214 3.1888 3.8 0.94 0.2 0.7 0.0728 0.1568 0 0.1786 0 0 0
4 4 5 450 0.02 0.446 7.5 11.686 4.5918 3.8703 0.94 0.2072 0.774 0.059 0.1307 0 0.1722 0.0239 0 0
5 0 0.5 300 0.04 0.328 2.8999 6.1377 0.7313 3.8319 1.1908 0.1318 0.8828 0.0673 0.2413 0.8695 0.2239 1.7134 0.0906 0.052
5 0.5 1 300 0.02 0.345 3.5 5.5 1.0692 3.8319 0.94 0.1903 0.6901 0.1247 0.2669 0.8695 0.2466 0 -0.3711 0.052
5 1 2 300 0.04 0.361 3.5 5.5 1 3.8 0.94 0.2 0.7 0.13 0.28 0 0.1 0 0 0
5 2 3 300 0.04 0.396 3.5 5.5 1 3.8 0.94 0.2 0.7 0.13 0.28 0 0.1 0 0 0
5 3 4 300 0.02 0.419 4.375 6.875 1.5625 3.8 0.94 0.2 0.7 0.104 0.224 0 0.125 0 0 0
5 4 5.2 300 0.04 0.432 8.1871 11.788 4.5703 4.7017 0.9152 0.2061 0.7472 0.0636 0.1432 0 0.2143 -1.7571 0.6978 0
5 5.2 7 450 0.02 0.438 7.7932 10.236 6.94 9.6449 1.2868 0.2084 0.1214 0.152 0.1347 -1.3042 1.5561 1.5518 3.3847 -1.2253
5 7 8.2 450 0.01 0.414 27.409 13.033 3.3651 114.23 0.0309 0.3423 0.104 1.1955 0.0276 -15.363 -1.7018 -19.652 -2.4537 0.4761
6 0 0.5 300 0.04 0.294 3.5 5.61 0.9938 4.0202 0.9327 0.2 0.6746 0.13 0.3001 -0.0192 0.0181 0.5884 -0.4961 0.2094
6 0.5 1 300 0.02 0.31 3.5 5.56 1 3.8 0.9327 0.2 0.7074 0.13 0.28 -0.0192 0.1 0.5884 -0.4961 0.1118
6 1 2 300 0.04 0.328 3.5 5.5 1 3.8 0.94 0.2 0.7 0.13 0.28 0 0.1 0 0 0
6 2 3 300 0.04 0.369 3.5 5.5 1 3.8 0.94 0.2 0.7 0.13 0.28 0 0.1 0 0 0
6 3 4 300 0.04 0.4 6.25 9.8214 3.1888 3.8 0.94 0.2 0.7 0.0728 0.1568 0 0.1786 0 0 0
6 4 5.2 450 0.02 0.422 5.8374 10.333 2.3366 3.4938 0.8505 0.2336 0.5687 0.1022 0.1924 -0.219 0.3176 -1.8286 -0.6382 -0.7148
6 5.2 6.5 450 0.01 0.397 11.741 21.442 1.3711 12.461 0.0518 0.2061 0.1816 1.2383 0.1837 -11.483 -2.1001 -11.421 -10.951 -0.5985
7 0 0.5 300 0.04 0.261 3.5 5.56 1 3.9541 0.9327 0.2 0.6746 0.13 0.28 -0.0192 0.0181 0.5884 -0.4961 0.2094
7 0.5 1 300 0.02 0.276 3.5 5.56 1 3.8 0.9327 0.2 0.7074 0.13 0.28 -0.0192 0.1 0.5884 -0.4961 0.1118
7 1 2 300 0.04 0.297 3.5 5.5 1 3.8 0.94 0.2 0.7 0.13 0.28 0 0.1 0 0 0
7 2 3 300 0.04 0.345 3.5 5.5 1 3.8 0.94 0.2 0.7 0.13 0.28 0 0.1 0 0 0
7 3 4 300 0.04 0.381 6.25 9.8214 3.1888 3.8 0.94 0.2 0.7 0.0728 0.1568 0 0.1786 0 0 0
7 4 5.2 450 0.02 0.406 7.5 11.786 4.5918 3.8 0.94 0.2 0.7 0.0607 0.1307 0 0.2143 0 0 0
7 5.2 6.4 450 0.01 0.388 4.4438 8.2666 0.9287 11.529 0.0495 0.3408 0.1285 1.1185 0.0163 -9.957 1.3488 -12.05 -8.2679 0.0559
8 0 0.5 300 0.04 0.246 3.471 6.7626 0.9783 3.8 0.8282 0.1631 0.7877 0.1326 0.2335 -0.0192 0.1 1.1518 -0.7063 -0.0003
8 0.5 1 300 0.02 0.257 4.0448 7.3254 0.9975 3.8 0.7919 0.1536 0.8731 0.1257 0.2902 0.3338 -0.2228 0.7766 -0.9881 -0.0004
8 1 2 300 0.04 0.271 3.5 5.5 1 3.8 0.94 0.2 0.7 0.13 0.28 0 0.1 0 0 0
8 2 3 300 0.02 0.324 3.5 5.5 1 3.8 0.94 0.2 0.7 0.13 0.28 0 0.1 0 0 0
8 3 4 300 0.04 0.364 6.25 9.8214 3.1888 3.8 0.94 0.2 0.7 0.0728 0.1568 0 0.1786 0 0 0
8 4 5.2 300 0.01 0.376 11.133 20.639 9.7693 3.5511 0.0083 0.4787 0.0677 2.5474 0.0494 -8.1467 2.2662 -1.3477 -5.9317 0.5056
8 5.2 6.6 700 0.01 0.378 20.051 20.212 4.7271 7.8281 0.0908 0.5495 0.3117 1.1576 0.0529 -9.9021 -0.2823 -19.127 2.5538 0.7999
9 0 0.5 450 0.02 0.23 3.3804 8.2015 0.8543 3.5698 0.8067 0.2269 0.7215 0.1906 0.28 1.1185 -0.9412 0.8298 -7.7262 0.4033
9 0.5 1 450 0.01 0.241 3.4161 8.2015 0.8543 3.5698 0.8046 0.2509 0.7215 0.1906 0.28 0.875 -0.9755 0.8728 -7.5699 0.4033
9 1 2 450 0.01 0.257 3.4402 7.1845 0.8002 3.718 0.9433 0.2397 0.7215 0.1826 0.28 -0.2486 -0.7548 0.043 -3.7376 0.3342
9 2 3 300 0.02 0.304 3.5 5.5 1 3.8 0.94 0.2 0.7 0.13 0.28 0 0.1 0 0 0
9 3 4 300 0.02 0.347 6.25 9.8214 3.1888 3.8 0.94 0.2 0.7 0.0728 0.1568 0 0.1786 0 0 0
9 4 5.2 700 0.01 0.363 7.3091 12.905 21.818 3.332 0.0314 0.1333 0.1931 0.9853 0.0649 -5.6339 0.5589 -11.927 -10.197 0.9965
9 5.2 6.6 700 0.01 0.37 5.7451 9.5986 16.724 7.6095 0.0506 0.7949 0.2065 1.1068 0.0134 -8.3357 -3.8266 -19.135 3.5281 0.4148
10 0 0.5 300 0.02 0.216 3.8631 9.1339 0.7365 3.3901 0.973 0.1434 0.8894 0.105 0.1962 0.7149 -1.4171 2.6945 -0.4274 0.1598
10 0.5 1 1200 0.006 0.23 3.7102 9.5578 0.5407 3.4582 0.7509 0.0875 0.7892 0.0852 0.2074 -1.6945 0.8055 3.4847 -11.632 0.2803
10 1 2 700 0.006 0.244 3.7725 6.4244 1.2477 3.6312 0.8003 0.2128 0.7172 0.0934 0.1841 0.8895 -1.021 3.3845 -3.1336 0.5715
10 2 3 300 0.02 0.286 3.6917 5.5 1 3.8603 0.94 0.2035 0.7 0.13 0.28 0 0.1 -0.2981 0.4006 0
10 3 4 300 0.02 0.333 6.25 9.8214 3.1888 3.8 0.94 0.2 0.7 0.0728 0.1568 0 0.1786 0 0 0
10 4 5.2 700 0.01 0.377 11.387 16.387 9.7533 3.2989 0.0315 0.1507 0.297 0.0719 0.1867 -2.1846 2.218 -6.6302 -12.071 1.1691
10 5.2 6.9 700 0.006 0.361 13.474 14.825 22.739 6.4042 0.3433 0.7523 0.1747 1.5466 0.2692 -8.8793 0.3125 -16.207 -12.5 0.4238
11 0 0.5 450 0.02 0.209 4.1208 10.557 1.1284 3.3292 0.7085 0.2018 0.7562 0.0855 0.1796 0.5918 -1.6038 2.6228 -3.1471 0.3998
11 0.5 1 700 0.006 0.219 4.1108 10.463 1.1558 3.358 0.7112 0.1808 0.7728 0.0867 0.1702 0.2122 -1.8909 3.8006 -0.468 0.4893
11 1 2 300 0.01 0.236 3.8946 8.3673 0.8643 3.4361 0.7148 0.0923 0.7508 0.0735 0.1715 1.8517 -0.4167 -2.8457 -5.1281 0.1524
11 2 3 300 0.01 0.275 4.193 6.2424 0.8336 4.1195 0.784 0.1891 0.7251 0.0919 0.1333 -1.2854 1.0487 -0.2981 -0.1648 0.3058
11 3 4 700 0.006 0.331 4.8746 9.7395 4.411 3.466 0.5619 0.0577 0.7154 0.0373 0.132 -0.5016 1.2637 6.4035 -9.0008 1.0756
11 4 5.2 700 0.01 0.366 9.5471 18.307 9.378 3.276 0.0285 0.1549 0.3564 0.0767 0.0609 -1.8362 1.3676 0.662 -4.1964 0.7835
11 5.2 7 700 0.006 0.354 7.7182 9.0936 4.0748 5.8126 0.1008 0.6743 0.3517 1.2168 0.0223 -6.442 0.0436 -23.741 4.7312 -1.3611
11 7 7.1 700 0.01 0.3 8.332 2.2471 47.418 3.238 0.0152 1.0919 1.0327 0.0146 0.0689 -6.3192 2.6681 -11.44 10.011 0.4234
12 0 0.5 450 0.01 0.197 3.8498 10.334 0.734 3.2244 0.7564 0.1825 0.8063 0.0763 0.1777 1.4341 -2.1364 -0.2804 -1.5232 0.1883
12 0.5 1 450 0.01 0.205 3.8981 10.26 1.1357 3.2452 0.7154 0.1829 0.7568 0.09 0.1439 0.9237 -1.4246 -1.1244 1.4126 0.1476
12 1 2 1200 0.003 0.229 4.0849 9.8306 0.8954 3.3702 0.6487 0.1618 0.7708 0.1547 0.1798 -1.3235 -0.9591 0.903 -10.95 0.3806
12 2 3 700 0.01 0.271 4.1397 6.2176 0.747 4.1168 0.4134 0.2961 0.7111 0.0817 0.1213 -1.2854 1.403 -0.2981 -3.7464 0.3049
12 3 4 450 0.01 0.323 5.8151 9.0679 5.6749 3.3615 0.2369 0.2233 0.4886 0.0934 0.1561 -1.7843 -0.3373 -5.8313 -8.2781 0.736
12 4 5.2 700 0.01 0.356 10.292 18.965 14.553 3.2586 0.0565 0.168 0.3669 0.0806 0.0679 -1.6454 0.3904 -3.982 -2.9286 1.4117
12 5.2 7 1200 0.006 0.349 7.9186 8.2273 17.358 7.5633 0.1761 0.2662 0.4065 1.4725 0.1534 -6.6446 -2.4929 -11.644 -8.4584 -0.1626
12 7 7.5 700 0.01 0.3 12.55 8.9011 27.592 3.8045 0.02 0.406 1.6093 0.0155 0.0643 -8.6353 -0.3865 -11.562 12.924 -0.4097
13 0 0.5 700 0.006 0.184 3.9634 10.767 1.4148 3.1167 0.7488 0.1702 0.7953 0.0822 0.1431 0.4469 -1.2698 -0.0474 -0.5503 0.2855
13 0.5 1 700 0.006 0.195 4.0264 10.739 1.1117 3.1423 0.6904 0.1581 0.7442 0.0928 0.162 0.9092 -1.7362 -1.0285 -0.3871 0.2046
13 1 2 700 0.006 0.214 4.4666 10.814 1.5693 3.2849 0.7046 0.196 0.7562 0.0769 0.159 0.5189 -1.9387 1.0187 -5.4343 0.5118
13 2 3 1200 0.006 0.261 4.1492 6.9687 0.9107 3.699 0.6352 0.0921 0.6715 0.0924 0.1359 -1.8903 0.6354 3.6349 -10.803 0.3906
13 3 4 1200 0.006 0.313 5.6474 11.491 5.5935 3.3419 0.2895 0.1052 0.4362 0.0975 0.117 -2.0426 -1.8127 -8.2766 -11.424 0.5558
13 4 5.2 700 0.006 0.338 11.199 20.856 3.3944 3.3328 0.0235 0.4223 0.2529 2.1579 0.0658 -6.7526 2.229 2.1773 0.2523 0.2362
13 5.2 7 1200 0.006 0.348 15.856 18.445 9.0792 4.7086 0.2535 0.6028 1.1347 1.4019 0.254 -8.4392 1.2527 -14.043 -4.0937 -0.4783
13 7 7.7 700 0.006 0.372 20.741 15.627 6.429 23.128 0.1075 0.3354 0.1636 1.0935 0.0154 -14.984 4.0519 -15.446 -4.4422 1.2775
14 0 0.12 4800 -0.0002 0.176 4.0613 11.157 0.6158 3.0317 0.7959 0.1001 0.8015 0.0649 0.1394 2.2049 -2.2984 3.4422 5.5522 0.1129
14 0.12 0.25 4800 -0.0003 0.176 4.0733 11.17 0.7433 3.0307 0.7841 0.0874 0.8009 0.0643 0.1401 2.036 -2.1015 4.3831 5.24 0.1187
14 0.25 0.35 4800 -0.0006 0.178 4.0953 11.207 0.6739 3.0297 0.8047 0.0852 0.8019 0.0633 0.1449 2.473 -2.468 3.5455 5.8863 0.098
14 0.35 0.5 4800 -0.001 0.180 4.17 11.31 0.6359 3.0422 0.7855 0.0894 0.7994 0.0645 0.1404 1.9932 -2.1619 2.915 5.205 0.1317
14 0.5 0.7 4800 -0.001 0.180 4.1639 11.295 0.998 3.1297 0.8275 0.0905 0.8159 0.0553 0.1577 1.8801 -2.7021 2.8048 2.9454 0.2831
14 0.7 1 2400 -0.003 0.188 4.4392 11.684 1.439 3.1325 0.8353 0.0793 0.8324 0.0522 0.154 1.2381 -2.3471 1.9859 2.9725 0.3435
14 1 2 1200 0.003 0.3 4.3414 10.744 1.2249 3.1993 0.6137 0.1523 0.7599 0.1285 0.1225 -0.8391 -0.5076 3.1805 -1.2802 0.3858
14 2 3 1200 0.003 0.3 4.6385 8.0307 0.9693 3.5892 0.4615 0.1749 0.5823 0.0822 0.1114 0.2171 0.482 1.8991 -3.5742 0.4126
14 3 4 700 0.01 0.3 10.006 19.624 6.1786 3.3238 0.1558 0.1078 0.1703 0.1661 0.1136 -2.3091 0.2066 -8.9125 -19.74 0.7684
14 4 5.2 1200 0.006 0.3 9.3519 17.936 13.52 3.277 0.0368 0.4186 0.2882 0.1081 0.0515 -3.6386 -1.2018 1.6694 -2.2908 1.1335
14 5.2 7 1200 0.006 0.3 5.0735 7.4155 2.6183 5.8356 0.5013 0.5329 0.3566 1.2537 0.058 -5.9617 -0.2381 -13.665 -12.303 -0.532
14 7 8.1 1200 0.003 0.3 12.602 12.198 8.4018 28.11 0.2923 0.4116 0.33 1.3205 0.0236 -13.476 -0.7005 -12.348 -12.38 3.5241
15 1 1.5 2400 0.003 0.194 4.3692 11.38 1.2989 3.2038 0.70201 0.079993 0.77052 0.071063 0.15064 1.2154 -2.7854 3.0793 4.773 0.36611
15 1.5 2 700 0.006 0.224 4.4678 10.791 1.3171 3.2826 0.46045 0.12512 0.56739 0.099355 0.11122 -1.507 0.9748 2.0006 -2.4194 0.38433
15 2 3 1200 0.003 0.248 4.4316 9.3741 0.97497 3.4117 0.42981 0.10189 0.56742 0.08925 0.11443 -0.47657 -0.53361 1.8298 -5.4378 0.32628
15 3 4 700 0.006 0.293 9.7524 19.306 6.7877 3.3447 0.16184 0.070374 0.19807 0.18021 0.1269 -2.8607 -0.93458 -4.2161 -18.065 0.8582
15 4 5.2 700 0.006 0.331 7.6365 15.213 22.231 3.2936 0.015989 0.21436 0.25357 0.14154 0.060043 -4.5924 -0.20765 4.1576 -8.0049 1.0493
15 5.2 6.6 1200 0.003 0.135 3.7432 6.803 5.0063 4.6712 0.53342 0.43625 0.16063 1.2653 0.021116 -6.5671 0.048753 -12.535 -13.536 -1.1032
15 6.6 7.99 1200 0.003 0.355 9.4693 13.644 7.4771 20.081 0.25851 0.29875 0.20299 1.7551 0.010698 -10.684 -2.4371 -7.837 -17.613 2.4595
16 1.1 1.25 4800 0.0015 0.19 4.4896 11.864 1.3452 3.1839 0.61519 0.1163 0.72615 0.10165 0.12528 -0.81693 -1.2411 5.3858 0.62701 0.35022
16 1.25 1.6 2400 0.003 0.196 4.6335 11.878 1.4155 3.2294 0.64052 0.082722 0.69822 0.078393 0.15225 1.3691 -3.5852 3.6912 4.8267 0.42114
16 1.6 2 1200 0.003 0.22 4.8471 11.707 1.4456 3.2707 0.51048 0.096348 0.58209 0.099882 0.12255 -1.5173 -0.7349 1.4335 -2.5329 0.47267
16 2 3 2400 0.003 0.24 4.6957 10.305 1.0336 3.4034 0.41993 0.092753 0.48422 0.08388 0.1117 -1.0001 -0.022273 1.9159 -6.8757 0.39697
16 3 4 700 0.006 0.284 8.2562 16.588 10.712 3.2925 0.28371 0.073023 0.2122 0.16043 0.12769 -2.2544 -2.369 -9.3786 -13.984 1.2257
16 4 5.2 700 0.006 0.317 4.1961 7.9118 30.32 3.2432 0.037337 0.22228 0.065478 0.77027 0.081372 -4.4179 -2.904 -4.1275 -27.708 1.6629
16 5.2 6.6 1200 0.006 0.135 3.6739 5.8386 3.1897 3.8088 0.1727 0.5409 0.18835 1.3138 0.023852 -5.8101 -1.5004 -12.179 -16.893 -1.1672
16 6.6 8.2 1200 0.003 .3 9.9109 14.076 6.8302 15.478 0.21767 0.31271 0.14571 1.6759 0.016647 -11.267 -2.0202 -12.101 -14.8 1.5301
17 1.4 1.8 2400 0.0015 0.196 4.8369 12.204 1.3584 3.2122 0.66756 0.072399 0.78164 0.067622 0.12868 1.0021 -2.736 0.71536 6.5358 0.39247
17 1.8 2.3 2400 0.003 0.22 5.0971 12.015 0.98628 3.2941 0.49848 0.06468 0.55542 0.080442 0.12641 -1.6573 0.51097 -0.71661 -12.425 0.35958
17 2.3 3 2400 0.003 0.248 4.9408 10.776 1.1258 3.3735 0.34579 0.098297 0.41301 0.097573 0.1143 -3.0794 1.6811 -0.010383 -12.908 0.42226
17 3 4 1200 0.006 0.277 8.7516 17.603 17.843 3.2842 0.15233 0.063574 0.12804 0.20389 0.10411 -2.6759 0.30699 -3.377 -14.143 1.3927
17 4 5.2 700 0.006 0.314 8.0564 15.912 9.1759 3.2655 0.023548 0.30103 0.094599 0.18995 0.053116 -2.16 -1.4145 1.3982 -0.51335 0.58516
17 5.2 6.8 1200 0.003 0.135 3.5527 7.3322 2.8739 4.8473 0.35632 0.35605 0.29099 1.4362 0.023241 -4.8792 -0.35882 -13.111 -14.031 -1.4306
17 6.8 8.39 1200 0.003 .3 12.999 14.932 7.6884 19.856 0.14829 0.2237 0.16428 1.4117 0.014976 -10.896 -2.2441 -8.106 -20.152 2.4
18 1.45 1.6 4800 0.0007 0.193 4.7489 12.275 2.005 3.2533 0.52536 0.14065 0.64197 0.12177 0.11227 -1.9844 -1.0871 2.0723 -3.9677 0.52645
18 1.6 2 2400 0.0015 0.203 5.1532 12.707 1.583 3.2374 0.52962 0.074861 0.59765 0.095445 0.11714 -1.6932 -0.24051 -3.0431 -4.0657 0.4495
18 2 2.25 2400 0.003 0.224 5.5082 12.89 1.1083 3.2707 0.41571 0.065458 0.5515 0.076869 0.10722 -1.1862 0.60496 9.022 -4.5159 0.37137
18 2.25 2.5 2400 0.003 0.235 4.7631 10.945 1.4456 3.3216 0.40557 0.11982 0.53156 0.075633 0.10056 -1.1061 -0.34939 5.2222 -5.9637 0.506
18 2.5 3.2 1200 0.003 0.252 9.7584 19.992 5.496 3.4363 0.21387 0.08127 0.18882 0.10949 0.13422 -2.7048 0.2108 -13.951 -19.361 0.96044
18 3.2 4.2 1200 0.006 0.277 6.3397 13.084 9.7075 3.2998 0.17435 0.069638 0.17673 0.26003 0.10559 -2.7148 -1.9693 -2.1468 -18.44 0.67204
18 4.2 5.4 1200 0.003 0.311 3.9271 7.3846 2.7962 3.4479 0.28416 0.24745 0.077221 0.92934 0.060424 -3.2553 -3.3673 -4.905 -11.187 0.22261
18 5.4 7 1200 0.003 0.333 5.6877 10.966 4.8645 4.2231 0.15773 0.37093 0.23103 1.2368 0.024629 -4.7656 1.1434 -17.813 -12.759 -0.85915
18 7 8.57 1200 0.003 .3 7.2152 9.0688 8.4974 20.424 0.23065 0.27072 0.20336 1.256 0.017718 -11.672 -1.5638 -9.2345 -25.317 3.2034
19 1.6 1.8 4800 0.0007 0.192 5.0916 12.899 1.609 3.2649 0.59177 0.062706 0.67702 0.070305 0.11493 -0.53842 -1.466 -5.4138 0.19595 0.49044
19 1.8 2.1 2400 0.0015 0.206 5.6862 13.725 0.92339 3.283 0.48832 0.061555 0.55693 0.07466 0.11665 -1.1497 -0.21889 4.0416 -8.7382 0.33293
19 2.1 2.6 2400 0.0015 0.224 5.1444 11.877 1.2508 3.2502 0.32903 0.10722 0.47937 0.10147 0.10348 -1.5404 -0.31917 1.8088 -3.7636 0.41491
19 2.6 3.3 2400 0.0015 0.248 4.8222 10.415 0.97453 3.3785 0.24306 0.053051 0.44211 0.094934 0.10935 -2.7074 1.4826 -5.2465 -16.603 0.35166
19 3.3 4.2 1200 0.003 0.274 8.988 18.096 14.621 3.272 0.21852 0.12077 0.12959 0.2713 0.10431 -2.5094 -2.4254 -3.1074 -19.008 1.2599
19 4.2 5.4 1200 0.003 0.135 4.2034 7.9855 2.6579 3.4378 0.46601 0.22648 0.1414 0.74258 0.057686 -2.2357 -3.0653 -7.7427 -9.0972 0.010005
19 5.4 7 1200 0.003 0.135 5.0153 5.9425 3.8005 3.9336 0.17799 0.39511 0.28588 1.3069 0.035553 -4.3099 2.0865 -18.64 -13.351 -1.0458
19 7 8.73 2400 0.003 .3 28.83 6.1146 13.612 15.743 0.35283 0.18884 0.16343 1.2195 0.045576 -12.939 -2.2557 -16.264 -9.3412 2.8567
20 1.95 2.3 2400 0.0015 0.205 6.3242 14.849 1.2605 3.2615 0.45392 0.054143 0.5331 0.080515 0.11458 -1.0542 -1.1068 -0.80351 0.83862 0.41404
20 2.3 2.8 2400 0.0015 0.227 5.1951 11.802 1.237 3.2739 0.36764 0.14737 0.42012 0.0796 0.092678 -1.2436 0.86938 -2.5399 -9.166 0.39624
20 2.8 3.5 1200 0.003 0.252 10.156 20.647 8.7239 3.3072 0.27777 0.11585 0.26475 0.12454 0.13675 -3.6987 -0.37698 -4.4353 -25.87 1.1246
20 3.5 4.4 1200 0.003 0.275 7.8893 15.862 12.303 3.2172 0.10245 0.17659 0.069793 0.33807 0.089001 -1.4841 -3.0315 -5.235 -20.286 1.2148
20 4.4 5.5 1200 0.003 0.306 3.9356 5.4947 3.0507 3.8771 0.26283 0.22041 0.060417 1.6832 0.053818 -2.7744 -4.2776 -2.0734 -13.27 0.50238
20 5.5 7 2400 0.003 0.329 4.478 6.4431 3.5712 4.7162 0.32895 0.39357 0.34547 1.4952 0.020826 -5.5157 0.38245 -11.715 -15.766 -1.0347
20 7 8.88 2400 0.003 .3 6.3352 6.6052 9.8617 11.138 0.42342 0.70209 0.17364 1.0986 0.079698 -11.156 0.23954 -31.618 -12.536 -0.60514
"""
# The same columns up to the node, for the second method. Each dimension has one line of weights:
# M, Yi at the other knots, p at the other knots, Yo at the other knots, g2 at all knots but the last, (beta-1)/y0.
FREE = """
15 0 0.25 4800 -0.0004 0.3
15 0.25 0.5 3600 -0.0012 0.3
15 0.5 1 2400 -0.004 0.3
16 0.8 0.9 4800 -0.003 0.3
16 0.9 1.1 3600 -0.0055 0.3
17 1.05 1.15 4800 -0.004 0.3
17 1.15 1.4 3600 -0.007 0.3
"""
WEIGHTS = {15: "3.076 0.9867 0.8978 0.8125 0.7573 0.7700 0.7758 0.3906 0.4051 1.0846 1.3115 1.5682 1.8639 1.3072 1.8434 1.3473 0.7598 0.2690 0.8952 0.7283 0.5225 0.2931 0.1553 0.1144 0.1365 0.1439 6.0191 4.4820 6.0262 4.2822 2.8631 1.6049 0.9508 0.5763 0.8352",
    16: "3.084 0.9700 0.8490 0.7433 0.6697 0.7084 0.7384 0.3264 0.4400 1.1633 1.2415 1.6166 1.9007 1.8698 1.6872 1.4048 0.7319 0.1938 0.8842 0.7012 0.4788 0.2528 0.1317 0.1161 0.1465 0.1096 4.7734 4.9757 4.8932 3.4417 2.6367 1.6554 0.7183 0.5405 0.7698",
    17: "3.073 0.9577 0.8155 0.7003 0.6279 0.7057 0.8599 0.2798 0.2400 1.0457 1.2278 1.4799 2.0809 1.2833 1.6195 1.1539 0.6337 0.1801 0.8874 0.6996 0.4742 0.2409 0.1296 0.1133 0.1349 0.1475 5.9737 3.6734 5.0588 3.8655 2.1119 1.4994 1.0206 0.6514 0.7473"}
SUB = 4                          # coefficient cells per sweep cell
NMAX = {15: 40, 16: 60, 17: 60}       # first degree of the uniform inequality


def rows():
    T = [w.split() for w in TABLE.strip().splitlines()]
    F = [w.split() for w in FREE.strip().splitlines()]
    return sorted([w+WEIGHTS[int(w[0])].split() for w in F]+T, key=lambda w: int(w[0]))    # stable, so FREE comes first


def grid(w):
    A, B, s = float(w[1]), float(w[2]), float(w[4])

    def up(x):
        return np.ceil(x*2**20)/2**20
    if s > 0:
        n = int(np.ceil((B-A)/s-1e-9))
        g = A+(B-A)*np.arange(n+1)/n
    else:
        n = int(np.ceil((B*B-A*A)/-s-1e-9))
        g = np.sqrt(A*A+(B*B-A*A)*np.arange(n+1)/n)
    g = up(g)
    g[0] = up(A)
    g[-1] = up(B)
    # Interior joins use the same rounding on both sides. The leftmost
    # positive endpoint must be rounded down to cover the stated radius.
    if w[1] == {16: '0.8', 17: '1.05', 18: '1.45', 19: '1.6', 20: '1.95'}.get(int(w[0])):
        g[0] = np.floor(A*2**20)/2**20
    return g


def job(a):
    i, d, g, h, w = a
    np.seterr(all='ignore')
    try:
        if len(w) == 41:
            r, m, _ = run2(d, g, w[6:], float(w[5]), 1/h, SUB, NMAX[int(w[0])])
        else:
            r, m = run(d, g, w[6:], float(w[5]), 1/h, min(.9, .42+.05*float(w[2])))
        ok = np.logical_and.reduce([v for v in r.values()])
        return i, g, h, ok, {k: float(np.min(np.where(r[k], m[k], np.inf))) for k in r if k in m}
    except (Fail, ValueError):
        return i, g, h, np.zeros(len(g)-1, bool), {}


def main(arg):
    from multiprocessing import Pool
    T = rows()
    quick = 'quick' in arg
    arg = [a for a in arg if a not in ('quick', '--progress')]
    J = []
    t = time.time()
    for i, w in enumerate(T):
        k = sum(v[0] == w[0] for v in T[:i])
        if arg and not any(a == w[0] or (':' in a and a.split(':')[0] == w[0] and int(a.split(':')[1].split('-')[0])
                                         <= k < int(a.split('-')[1])) for a in arg):
            continue
        g = grid(w)
        h = int(w[3])
        n = 1 if quick else 8 if len(w) == 41 else 16
        if not (np.diff(g) > 0).all():
            sys.exit('non-increasing radius mesh')
        if k and grid(T[i-1])[-1] != g[0]:
            sys.exit('gap in radius mesh')
        J += [(i, int(w[0]), g[j:j+n+1], h, w) for j in range(0, 1 if quick else len(g)-1, n)]
    J.sort(key=lambda a: -a[3])
    done = {}
    cells = {}
    bad = []
    if not J:
        sys.exit('no such rows')
    with Pool() as P:
        for lev in range(3):
            nxt = []
            for i, g, h, ok, m in P.imap_unordered(job, J, chunksize=1):
                cells[i] = cells.get(i, 0)+int(ok.sum())
                if '--progress' in sys.argv and sum(cells.values())//500 > (sum(cells.values())-int(ok.sum()))//500:
                    print('accepted', sum(cells.values()), flush=True)
                for k, v in m.items():
                    done.setdefault(i, {})[k] = min(v, done.get(i, {}).get(k, np.inf))
                for j in np.flatnonzero(~ok):
                    nxt.append((i, int(T[i][0]), np.array([g[j], (g[j]+g[j+1])/2, g[j+1]]), int(h*1.6), T[i]))
            J = nxt
            if not J:
                break
        bad = J
        for i in sorted(cells):
            w = T[i]
            print('d=%s  %s<=R<=%s  cells %d  least margins ' % (w[0], w[1], w[2], cells[i])
                  + '  '.join('%s %.10g' % (k, v) for k, v in done.get(i, {}).items() if k != 'R0')
                  + ('  OPEN %d' % sum(b[0] == i for b in bad) if any(b[0] == i for b in bad) else ''))
        if quick:
            # controls that must fail: a height above one, a doubled exterior constant, and a deformed transverse weight
            w = next(v for v in T if v[0] == '6')
            z = next(v for v in T if v[0] == '14')
            g = np.array([.5, .505])
            C = []
            u = list(w)
            u[9] = '2.9'
            C.append((0, 6, g, 300, u))
            u = list(w)
            u[7] = repr(2*float(w[7]))
            C.append((1, 6, g, 300, u))
            u = list(z)
            u[10] = '-50'
            C.append((2, 14, np.array([0., .01]), 2400, u))
            u = list(next(v for v in T if len(v) == 41))
            u[0] = '17'
            C.append((3, 17, np.array([0., .01]), 2400, u))    # the weights of dimension 15 in dimension 17
            for i, _, _, ok, _ in P.imap(job, C):
                print('control', i+1, 'fails as required' if not ok.any() else 'PASSED, ERROR')
                bad += [i] if ok.any() else []
    print('PASS' if not bad else 'FAIL', '%.0f s' % (time.time()-t))
    sys.exit(bool(bad))


# M, the Hermite ordinates for Y_i, P_0, Y_o and G, then beta_0.
# The original rank5 data also cover ranks six and seven by Lemma 6.4 of every-index.tex.
RANK5 = """
3.055000 0.900157 0.779922 0.691163 0.632125 0.616742 0.731926 0.335792 0.439844 1.173934 1.343775 1.622685 1.868642 1.800825 1.624156 1.352298 0.704712 0.186906 0.796610 0.607236 0.414498 0.226004 0.130828 0.119727 0.145165 0.168677 4.774184 5.008102 4.961959 3.601585 2.504088 1.581404 0.756926 0.519194 0.717881
""".split()


def rank5(mesh=4800, last=190, shift=10):
    """Single flat endpoint. Use L=n(n+shift) in the square and keep
    n(14-shift) on both diagonals. At the final degree freeze only this
    nonnegative surplus at its lower endpoint, not L.
    """
    np.seterr(all='ignore')
    start = time.time()
    o, inner, outer = coefficients(16, np.array([0., 0.]), RANK5, 1/mesh, SUB)
    scalar, margin = singles(o, inner, outer, .3)
    scalar['axial'] = axial(o, outer)
    print('scalar', scalar, 'trace bounds', margin, flush=True)
    inner, outer = coarse(inner, SUB), coarse(outer, SUB)
    n = np.arange(1, last+1)[:, None]
    uniform = n == last
    L = (n*(n+shift)).astype(float)
    o.update(shift=shift, extra=n*(14-shift))
    a, b = starts(o, (inner, outer), L)
    c = a-.43*(a+b)
    vi = sweep(o, inner, L, uniform, c)
    vo = sweep(o, outer, L, uniform, -c)
    ti, to = ends(o, inner, outer, L, uniform, vi[1:], vo[1:])
    tests = {'inside': vi[0], 'outside': vo[0], 'inner tail': ti, 'outer tail': to}
    for name, valid in tests.items():
        print(name, 'failed degrees', n[~valid].tolist(), flush=True)
    passed = all(v.all() for v in [*scalar.values(), *tests.values()])
    print('PASS' if passed else 'FAIL', 'flat d=16, mesh', mesh, 'last', last, 'shift', shift,
          '%.0f s' % (time.time()-start))
    return passed


if __name__ == '__main__':
    # Keep rank5 as an alias for earlier verification records.
    if sys.argv[1:] in (['rank5'], ['rank7']):
        sys.exit(not rank5())
    main(sys.argv[1:])
