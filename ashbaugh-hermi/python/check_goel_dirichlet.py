"""Numerical diagnostics for the Dirichlet resolvent bound in tex/berezin-volume-shift.tex, last section.

No proof depends on this. s is the resolvent time, R the radius of the unit-volume ball,
loss(s) = 1 - <1,(1+sA)^{-1}1> for the Dirichlet Laplacian A of that ball. Needs mpmath.
"""
import mpmath as mp

mp.mp.dps = 25


def radius(d):
    return mp.gamma(1+mp.mpf(d)/2)**(mp.mpf(1)/d)/mp.sqrt(mp.pi)


def loss(d, s):
    z = radius(d)/mp.sqrt(s)
    nu = mp.mpf(d)/2
    return d*mp.besseli(nu, z)/(z*mp.besseli(nu-1, z))


def closed(d, s):
    return 2*d/(d+mp.sqrt(d*d+4*radius(d)**2/s))


print("1. loss of the ball > closed bound; closed bound > Goel (1.3) at order one")
for d in (1, 2, 3, 5, 10, 50, 300):
    R = radius(d)
    for j in range(-8, 13):
        z = d*mp.mpf(10)**(mp.mpf(j)/4)
        s = (d+2)/(12*z)
        old = d/mp.sqrt((d+1)**2+48*z*R*R/(d+2))
        assert loss(d, s) > closed(d, s) > old

print("2. Multiplier: T(k)(1+(d+2)k^2/12) <= 1, d=1 by the closed chord formula")
for i in range(1, 200):
    k = mp.mpf(i)/20
    t0 = max(-1, -k/2)

    def T1(t):
        c = k*k+2*k*t
        a = 1-t*t
        return a if c <= 0 else a*min(1, a/c)
    pts = sorted({mp.mpf(-1), mp.mpf(1), min(max(-k/2, -1), 1), min(max(1-k, -1), 1)})
    T = mp.quad(T1, pts)*mp.mpf(3)/4
    assert T*(1+k*k/4) <= 1+mp.mpf(10)**(-15)

print("3. Riesz deficits of real spectra: unit interval, against the loss of the same set")
for z in [mp.mpf(x) for x in (12, 30, 100, 400, 2000)]:
    R1 = mp.fsum(max(z-(mp.pi*j)**2, 0) for j in range(1, 40))
    D = 1-R1/(z**1.5*2/(3*mp.pi))
    s = 3/(12*z)
    q = 1/(2*mp.sqrt(s))
    assert D >= mp.tanh(q)/q
    print("   interval z=%s deficit %s loss %s" % (z, mp.nstr(D, 6), mp.nstr(mp.tanh(q)/q, 6)))

print("4. Heat trace: upper bounds for A(t) on the unit-volume ball")
print("   d   t      Dirichlet resolvent, time t/6   midpoint   ratio of boundary terms to the true one")
for d in (2, 3):
    R = radius(d)
    sph = 2*mp.pi**(mp.mpf(d)/2)/mp.gamma(mp.mpf(d)/2)
    for t in (mp.mpf('0.0005'), mp.mpf('0.005'), mp.mpf('0.05'), mp.e/(4*mp.pi), mp.mpf(1), mp.mpf(4)):
        def f(k):
            return sph*k**(d-1)*(2*mp.pi*R/k)**d*mp.besselj(mp.mpf(d)/2, R*k)**2*mp.e**(-t*k*k/4)/(2*mp.pi)**d
        top = 12/mp.sqrt(t)
        mid = mp.quad(f, mp.linspace(0, top, 4*(int(top*R/mp.pi)+2)+1))
        true1 = d/R*mp.sqrt(mp.pi*t)/2
        print("  ", d, mp.nstr(t, 4), mp.nstr(1-loss(d, t/6), 6), mp.nstr(mid, 6),
              mp.nstr(loss(d, t/6)/true1, 4), mp.nstr((1-mid)/true1, 4))
print("   limits", mp.nstr(2/mp.sqrt(6*mp.pi), 5), mp.nstr(1/mp.pi, 5))

print("5. Exponential rate for t<=e/(4 pi) from the closed bound at s=t/6 (then for all t by the cutoff)")
T = mp.e/(4*mp.pi)
for d in (1, 2, 3, 4, 5, 10, 50):
    rate = min(-mp.log(1-closed(d, T*i/2000/6))/(T*i/2000) for i in range(1, 2001))
    print("   d=%d rate %s, pi e d/6 = %s" % (d, mp.nstr(rate, 5), mp.nstr(mp.pi*mp.e*d/6, 5)))
print("PASS")
