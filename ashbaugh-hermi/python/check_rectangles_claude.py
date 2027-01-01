"""Floating-point checks for notes/claude-rectangle-review.md. Rectangles and boxes first,
then annular sectors at k = 2, 3."""
from math import gamma, pi

import numpy as np
from scipy.special import jn_zeros

K = np.arange(1, 401)
ck = (K**2+1-np.sqrt((K**2-1.)**2+16*K**2/pi**2))/2
tstar = 2*K/(pi*(1-ck))
T = np.unique(np.r_[np.linspace(1, 6, 1500), np.geomspace(6, 1500, 3500), tstar])
best = np.full(400, 9.)
arg = np.zeros(400)
B = np.full(400, 9.)
argB = np.zeros(400)
for t in T:
    n = int(np.sqrt(4*400/pi/1+1)*2/np.sqrt(t))+3
    i = np.arange(1, 402)[:, None]
    j = np.arange(1, max(3, n)+20)[None, :]
    e = np.sort((i*i+t*t*j*j).ravel())[:400]
    q = (e-4*K*t/pi)/(1+t*t)
    m = q < best
    best[m] = q[m]
    arg[m] = t
    b = (pi*e-4*K*t)/np.sqrt(e*(1+t*t))
    m = b < B
    B[m] = b[m]
    argB[m] = t
print("min(best-c_k)", (best-ck).min(), "max", (best-ck).max(), "argmin matches", np.abs(arg/tstar-1).max())
print("diameter: k=1", B[0], pi-2, "k>=2", B[1:].min(), (5*pi-12)/10**.5, "at k", B[1:].argmin()+2, "t",
      argB[1:][B[1:].argmin()])
# boxes d=3,4: random and near-optimal shapes
rng = np.random.default_rng(1)
c1 = 1-2/pi
ci = 1-4/pi**2
for d in (3, 4, 5):
    C = (2*c1+(d-2)*ci)/d
    w = 9
    j = jn_zeros(0, 1)[0] if d == 2 else {3: pi, 4: 3.8317059702, 5: 4.4934094579}[d]
    W = j*j/(4*gamma(1+d/2)**(4/d))
    for _ in range(1500):
        a = np.exp(rng.exponential(.8, d)*rng.choice([0, 1], d))
        g = np.zeros(1)
        M = 400
        for x in a:
            g = (g[:, None]+x*x*np.arange(1, 60)[None, :]**2).ravel()
            g = np.sort(g)[:M]
        k = np.arange(1, M+1)
        V = np.prod(1/a)
        P = 4*pi*(gamma(1+d/2)*k/V)**(2/d)/pi**2
        w = min(w, ((g-P)/g[0]).min())
    print("d", d, "smallest found %.4f" % w, "C_d %.4f" % C, "ball coefficient %.4f" % (1-1/W))

# Annular sectors: smallest (lam_k - 4 pi k / area) / lam_1, inner radius a, X = pi (1 - a) / angle
from scipy.linalg import eigh_tridiagonal
from scipy.optimize import minimize


def lev(a, X, m, n):
    h = 1-a
    s = np.arange(1, n)/n
    v = (m*m*X*X-h*h/4)/(a+h*s)**2
    return eigh_tridiagonal(2.*n*n+v, -1.*n*n*np.ones(n-2), select='i', select_range=(0, 2), eigvals_only=True)


def q(a, X, k=3):
    if not (.01 < a < .999) or X < (1-a)/2:
        return 9

    def f(n):
        return np.sort(np.concatenate([lev(a, X, m, n) for m in range(1, 7)]))[:8]
    e = (4*f(800)-f(400))/3
    return (e[k-1]-8*k*X/(1+a))/e[0]


for k in (2, 3):
    r = min((minimize(lambda z: q(*z, k), z0, method='Nelder-Mead')
             for z0 in ([.25, .5], [.3, .8], [.15, .5], [.3, 2.])), key=lambda r: r.fun)
    a, X = r.x
    print("k", k, "min %.5f a=%.4f X=%.4f angle/pi=%.4f" % (r.fun, a, X, (1-a)/X))
