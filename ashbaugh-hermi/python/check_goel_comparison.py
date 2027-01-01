"""Numerical diagnostics for notes/claude-goel-comparison.md. No proof depends on this.

Goel refers to D. Goel, Polya's (1954) conjecture holds for sums of Dirichlet
eigenvalues on every finite-volume open set, version 1, 25 December 2026.
Parts 1 and 2 test statements with proofs (his Lemma 3.1(c), and the Jensen
comparison in Section 1 of the heat paper) on grids. Parts 3 to 5 are tables.
Needs mpmath. Runs in about half a minute.
"""
import mpmath as mp

mp.mp.dps = 25


def omega(d):
    return mp.pi**(mp.mpf(d)/2)/mp.gamma(mp.mpf(d)/2+1)


def W(d, k):
    """W(k) of (2.9) by direct quadrature in p=(t,y), r=|y|."""
    sph = 2*mp.pi**(mp.mpf(d-1)/2)/mp.gamma(mp.mpf(d-1)/2) if d > 2 else mp.mpf(2)

    def inner(t):
        c = k*k+2*k*t
        if c <= 0:
            return mp.mpf(0)
        q = 1-t*t
        # a = q - r^2 in (0, min(q,c)); integrand a - a^2/c ; dy = (sph/2) (q-a)^((d-3)/2) da
        top = min(q, c)

        def f(a):
            return (a-a*a/c)*(q-a)**(mp.mpf(d-3)/2)
        return sph/2*mp.quad(f, [0, top]) if top > 0 else mp.mpf(0)
    pts = [-1, -k/2, (1-k) if k < 2 else 1, 1]
    pts = sorted(set(min(max(p, -1), 1) for p in pts))
    return mp.quad(inner, pts)


print("1. Lemma 3.1(c): W(k)/Winf - tau k^2/(1+tau k^2) >= 0")
worst = mp.inf
for d in range(2, 8):
    Winf = 2*omega(d)/(d+2)
    tau = mp.mpf(d+2)/12
    for k in [mp.mpf(x)/10 for x in (1, 3, 5, 8, 10, 13, 16, 19, 20, 21, 25, 30, 40, 60, 100)]:
        w = W(d, k)/Winf
        gap = w - tau*k*k/(1+tau*k*k)
        worst = min(worst, gap)
        assert gap > -mp.mpf(10)**(-12), (d, k, gap)
        assert w < 1+mp.mpf(10)**(-12)
    if d == 2:
        for k in (mp.mpf(1)/2, mp.mpf(1), mp.mpf(3)/2, mp.mpf(2)):
            assert abs(W(2, k)-mp.pi/2*(k*k/3-k**4/30)) < mp.mpf(10)**(-12)
print("   smallest gap on the grid, d=2..7:", mp.nstr(worst, 6))

print("2. Heat form of the first line of (1.3) against the midpoint bound")
worst = mp.inf
for d in range(1, 13):
    sh = 2+mp.mpf(d)/2
    tau = mp.mpf(d+2)/12
    for x in [mp.mpf(10)**(mp.mpf(j)/4) for j in range(-12, 17)]:
        mG = mp.quad(lambda u: mp.e**(-u)*u**sh/(u+tau*x), [0, sh, mp.inf])/mp.gamma(sh)
        assert mG >= 1/(1+x/6)-mp.mpf(10)**(-15) and 1/(1+x/6) > mp.e**(-x/4)
        worst = min(worst, mG-mp.e**(-x/4))
print("   min of m_G(x)-exp(-x/4):", mp.nstr(worst, 6), "(both tend to 1 as x->0)")

print("3. Boundary coefficient as a fraction of the true one")
print("   midpoint 1/pi =", mp.nstr(1/mp.pi, 6))
for d in (2, 3, 4, 10):
    # volume line of (1.3): deficit ~ d sqrt(d+2)/(sqrt(48) R sqrt(Lambda)); heat: E[U^(-1/2)], true: (d/R) sqrt(pi)/2
    sh = 2+mp.mpf(d)/2
    frac = mp.sqrt(mp.mpf(d+2)/48)*mp.gamma(sh-mp.mpf(1)/2)/mp.gamma(sh)/(mp.sqrt(mp.pi)/2)
    print("   d=%d volume line of (1.3), heat form: %s" % (d, mp.nstr(frac, 6)))

print("4. Lemma 5.5, d=2: reflection bound in place of the table of 40 disc eigenvalues")


def Zref(t):
    return (1-mp.sqrt(mp.pi*t)*mp.erf(1/mp.sqrt(t))+t*(1-mp.e**(-1/t)))/(4*t)


for n in range(1, 16):
    best = max(((n/t)*mp.log(n/Zref(t)), t) for t in [mp.mpf(j)/1000 for j in range(10, 400)])
    target = 2*n*(n+1)
    print("   n=%2d  best lower bound %8s at t=%s  Polya sum %d  %s" %
          (n, mp.nstr(best[0], 7), mp.nstr(best[1], 3), target, "ok" if best[0] >= target else "not reached"))
    assert (best[0] >= target) == (n <= 12)

print("5. Bounds on A(t), unit volume, d=2 and 3")


def Fy(a, t):
    return a*mp.log(4*a/(mp.pi*t))-(1+a)*mp.log1p(a)+(1-a)*mp.log1p(-a)


def young(d, t):
    b = mp.pi*mp.e*t/4
    a = 2*b/(1+mp.sqrt(1+4*b*b))
    return mp.e**(mp.mpf(d)/2*Fy(a, t))


def Hbound(d, s):
    y = mp.pi*mp.e*s
    u = mp.findroot(lambda u: u*mp.tanh(u)-y, mp.sqrt(y)+y)
    return (mp.e**(u/mp.tanh(u)/2)/(2*mp.sinh(u))*mp.sqrt(4*mp.pi*s))**d


def goel_heat(d, t):
    R = (1/omega(d))**(mp.mpf(1)/d)
    sh = 2+mp.mpf(d)/2

    def f(u):
        return mp.e**(-u)*u**(sh-1)*(1-d/mp.sqrt((d+1)**2+48*u*R*R/((d+2)*t)))
    return mp.quad(f, [0, sh, mp.inf])/mp.gamma(sh)


def midpoint_ball(d, t):
    # 1/V int 1_B (g_{t/4} * 1_B): Fourier side, |hat 1_B(K)|^2 = (2 pi R/|K|)^d J_{d/2}(R|K|)^2
    R = (1/omega(d))**(mp.mpf(1)/d)
    sph = 2*mp.pi**(mp.mpf(d)/2)/mp.gamma(mp.mpf(d)/2)

    def f(k):
        return sph*k**(d-1)*(2*mp.pi*R/k)**d*mp.besselj(mp.mpf(d)/2, R*k)**2*mp.e**(-t*k*k/4)/(2*mp.pi)**d
    top = 12/mp.sqrt(t)
    n = int(top*R/mp.pi)+2
    return mp.quad(f, mp.linspace(0, top, 4*n+1))


def reflect(d, t):
    R = (1/omega(d))**(mp.mpf(1)/d)
    return 1-mp.quad(lambda r: d*r**(d-1)/R**d*mp.e**(-(R-r)**2/t), [0, R])


for d in (2, 3):
    print("   d=%d      t   powers H^d   Young     midpoint(ball)  Goel(1.3) heat  reflection" % d)
    for t in (mp.mpf('0.005'), mp.mpf('0.02'), mp.mpf('0.05'), mp.mpf('0.1'), mp.e/(4*mp.pi)):
        row = [Hbound(d, t), young(d, t), midpoint_ball(d, t), goel_heat(d, t), reflect(d, t)]
        assert row[4] < row[2] < row[1] and row[2] < row[3]
        print("        %6s  %s   %s   %s      %s       %s" % ((mp.nstr(t, 3),)+tuple(mp.nstr(x, 6) for x in row)))
print("PASS")
