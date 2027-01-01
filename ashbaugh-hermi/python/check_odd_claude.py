"""Separate floating point tests of notes/odd-multiplier.md.
Prepared for Lotfi Hermi · Claude. No code shared with Codex's checker."""
from math import exp, lgamma, log, pi, sqrt

import numpy as np
from scipy.integrate import quad
from scipy.special import gamma, jv


def om(n):
    return exp(n/2*log(pi)-lgamma(n/2+1))


rng = np.random.default_rng(5)


def g_direct(d, y):
    """(1/W) int over |p|<1 of a, or a^2/(a-b) where b<0, by slices r^(d-2)."""
    x, w = np.polynomial.legendre.leggauss(1200)
    m, wm = np.polynomial.legendre.leggauss(300)
    v, wv = x[:, None], w[:, None]
    c2 = 1-(v+2*y)**2
    R = np.sqrt(1-v*v)
    cut = np.minimum(np.sqrt(np.clip(c2, 0, None)), R)
    num = den = 0
    for lo, hi in ((0*R, cut), (cut, R)):
        r = lo+(hi-lo)*(m+1)/2
        a, b = 1-v*v-r*r, c2-r*r
        f = np.where(b > 0, a, a*a/np.where(b > 0, 1, a-b))
        ww = r**(d-2)*wv*wm*(hi-lo)/2
        num += (f*ww).sum()
        den += (a*ww).sum()
    return num/den


# 1. comparison (1), with the multiplier taken from its definition
for d, w, h in ((3, .94, .44), (5, .93, .625)):
    u = np.r_[np.linspace(.02, 4, 60), np.linspace(4.1, 60, 60)]
    g = np.array([g_direct(d, sqrt(t)/2) for t in u])
    s = 1-w+w*np.exp(-h*u)-g
    print("d=%d  least slack of (1) over u: %.5f at u=%.2f, near 0: %.4f" % (d, s.min(), u[s.argmin()], s[0]/u[0]))
    assert s.min() > 0


# 2. ball spectrum and heat function
def spectrum(d, R):
    lam, mu = [], []

    def dim(l):
        return gamma(l+d-1)/gamma(l+1)/gamma(d-1)*(2*l+d-2)/(l+d-2) if l else 1.
    for l in range(int(R)):
        nu = l+d/2-1
        x = np.arange(max(nu, .4), R, .4)
        v = jv(nu, x)
        i = np.where(v[1:]*v[:-1] < 0)[0]
        a, b, s = x[i], x[i+1], np.sign(v[i])
        for _ in range(48):
            c = (a+b)/2
            t = jv(nu, c)*s > 0
            a, b = np.where(t, c, a), np.where(t, b, c)
        lam.append(a*a)
        mu.append(np.full(len(a), dim(l)))
    return np.concatenate(lam), np.concatenate(mu)


def F(x, p):
    s, u = 1+2/p, 2/p

    def f(v):
        return x**3/2*exp(-x*v)*((v-1)**2 if v < s else u*u*(v/s)**(p+2))
    return quad(f, 1, s)[0]+quad(f, s, s+60/x, limit=200)[0]        # from the definition


d, p = 5, 2.5
lam, mu = spectrum(5, 112)
lB = lam.min()
P1 = (2*pi)**2/om(5)**(2/p)


def tar(k):
    return lB+p/(p+1)*P1*(k**(1/p)-1)


def Z(t):
    return mu@np.exp(-t*lam)


least = (9, 0)
for lo, hi, x in ((6, 40, 4), (40, 200, 2.5), (200, 10100, 1.65)):
    Fx = F(x, p)
    for k in range(lo, hi+1):
        least = min(least, (1-Z(x/tar(k))/(k*Fx), k))
print("d=5 heat, all k from 6 to 10100: least relative slack %.2e at k=%d" % least)
assert least[0] > 0

# 3. high range
for d_, w, h, k0 in ((3, .94, .44, 218), (5, .93, .625, 10100)):
    q = d_/2
    P1_ = (2*pi)**2/om(d_)**(2/q)
    A = (pi**2 if d_ == 3 else lB)-q/(q+1)*P1_
    vol = om(d_-1)/om(d_)

    def loss(s):
        return vol*quad(lambda v: (1-v*v/4)**((d_-1)/2), 0, min(s, 2))[0]
    c = 2*pi**(d_/2)/gamma(d_/2)

    def exact(z):               # overlap loss of the Gaussian mixture, from the definition
        sd = sqrt(2*h/z)
        return w*quad(lambda t: c*t**(d_-1)*exp(-t*t/2)/(2*pi)**(d_/2)*loss(sd*t), 0, 11)[0]

    def excess(k):
        P = P1_*k**(1/q)
        z = P+.7*sqrt(P)
        return z-z*(z/P)**q/(q+1)*(1-exact(z))-q/(q+1)*P-A
    v = [excess(k) for k in (k0-1, k0, 2*k0, 10*k0, 100*k0)]
    print("d=%d  excess with the exact overlap at k0-1, k0, 2k0, 10k0, 100k0:" % d_, np.round(v, 4))
    assert v[1] > 0 and (np.diff(v) > 0).all()

# 4. the two exceptional indices
for k, a, b in ((4, .016, 1.154), (5, .009, 1.113)):
    x, rho = 4.5, .9
    y = (k-rho)/(k-1)
    gap = k*F(x, p)+exp(-rho*x)+(k-1)*exp(-y*x)-k*exp(-x)-Z(x/tar(k))
    scan = [r for r in np.linspace(.5, 1, 501) if max(
        k*F(q, p)+exp(-r*q)+(k-1)*exp(-(k-r)/(k-1)*q)-k*exp(-q)-Z(q/tar(k)) for q in (3.5, 4, 4.5, 5)) > 0]
    # random points on the sphere S^(k-1)
    e = rng.standard_normal((6_000_000, k))
    e /= np.linalg.norm(e, axis=1)[:, None]
    s = e[:, 0]
    G2 = (np.maximum(s-.6, 0)*(s+.4))**2
    dG = np.where(s > .6, 2*s-.2, 0)
    Lam = ((1-s*s)*dG**2).mean()/G2.mean()
    psi = np.linspace(0, pi, 73)
    kap = np.array([(G2*(s*np.cos(q)+e[:, 1]*np.sin(q) > .6)).mean() for q in psi])/G2.mean()
    slack = (a+b*np.cos(psi)**2-kap)
    L = Lam/(k-1)
    fin = lB/tar(k)*(a+b/k)**(-1/p)-(rho+(1-rho)*L)
    print("k=%d  heat gap %.6f, heat gives y_1 > %.3f, Lambda %.3f, least slack of the cap bound %.4f at %.0f deg, final %.4f"
          % (k, gap, max(scan), Lam, slack.min(), np.degrees(psi[slack.argmin()]), fin))
    assert gap > 0 and slack.min() > -1e-3 and fin > 0

# 5. the cone inequality itself on eigenfunctions of cubes, d = 2 to keep sampling honest


def box_test(k, sides, n=400_000):
    from itertools import product
    m = sorted(product(range(1, 8), repeat=2), key=lambda q: sum((pi*i/s)**2 for i, s in zip(q, sides)))[:k]
    X = rng.random((n, 2))*sides
    V = sides[0]*sides[1]
    U = np.array([2/sqrt(V)*np.sin(pi*i*X[:, 0]/sides[0])*np.sin(pi*j*X[:, 1]/sides[1]) for i, j in m])
    D = np.array([[2/sqrt(V)*pi*i/sides[0]*np.cos(pi*i*X[:, 0]/sides[0])*np.sin(pi*j*X[:, 1]/sides[1]),
                   2/sqrt(V)*pi*j/sides[1]*np.sin(pi*i*X[:, 0]/sides[0])*np.cos(pi*j*X[:, 1]/sides[1])] for i, j in m])
    r = np.sqrt((U*U).sum(0))
    gr = np.einsum('in,icn->cn', U, D)/r
    R = V*(gr**2).sum(0).mean()/k
    M = V*(D**2).sum((0, 1)).mean()/k
    lhs = R+{4: 10.50108, 5: 15.21107}[k]/(k-1)*(M-R)
    a, b = {4: (.016, 1.154), 5: (.009, 1.113)}[k]
    return R, M, lhs, 5.7831859629*pi/V/(a+b/k)


for k, sd in ((4, (1, 1.01)), (5, (1, 3.9)), (5, (2, 2.2))):
    R, M, l, r = box_test(k, sd)
    print("cone inequality on a %s x %s box, k=%d: %.1f >= %.1f" % (*sd, k, l, r))
    assert l > r
print("PASS")
