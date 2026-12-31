"""Diagnostics for the uniform ripple estimates: (Scale), its Bessel input, and both ends of time."""
import numpy as np
from mpmath import besseli, exp, linspace, mp, mpc, mpf, pi, sqrt

mp.dps = 30


def a(m, s):
    z = sqrt(s)
    return 1 / (m + z * besseli(m + 1, z) / besseli(m, z))


def q2(k, s):
    x = a(1, s)
    return (1 - x)**2 - s*x + sum((m*(1-x) - s*x)**2 * a(abs(m), s) for m in (k, 2-k)) / 2


def talbot(f, t, n=28):
    # fixed Talbot; all singularities lie on the negative axis
    r = mpf(2*n) / (5*t)
    total = (exp(r*t) * f(mpc(r))).real / 2
    for j in range(1, n):
        th = j*pi/n
        c = mp.cot(th)
        s = r*th*mpc(c, 1)
        total += (exp(t*s) * f(s) * mpc(1, th + (th*c - 1)*c)).real
    return total * r / n


rows = []
for k in (3, 5, 10, 30, 100, 300):
    row_a = row_q = 0
    for ratio in (0.02, 0.1, 0.3, 1, 2, 3, 10, 100):
        radius = max(mpf(3), ratio*k)
        for angle in linspace(0, 3*pi/8, 5):
            z = radius * mp.expj(angle)
            s, b = z*z, sqrt(k*k + z*z)
            row_a = max(row_a, abs(b**3 * (a(k, s) - 1/b - s/(2*b**4))))
            row_q = max(row_q, abs(q2(k, s) - b + z) * abs(z) / k)
    print(f"k={k:3d}  sup |b^3 error in a_k| {float(row_a):.4f}   sup |z/k error in (Scale)| {float(row_q):.4f}")
    rows.append((row_a, row_q))
# (Scale) claims bounds uniform in k: large k must not exceed the small-k maxima.
assert all(max(r[i] for r in rows[3:]) <= max(r[i] for r in rows[:3]) for i in (0, 1))

G = mp.findroot(lambda x: mp.besselj(1, x, derivative=1), 1.84)**2
for k in (3, 10, 30, 100):
    def v_hat(s, k=k):
        return (s + q2(k, s)) / s**2

    def c_hat(s):
        return (2*a(1, s) - 2 + s/2) / s**2

    slope, short, late = [], [], []
    for t in np.geomspace(1e-4 / k**2, 3, 30):
        t = mpf(t)
        v, dv = talbot(v_hat, t), talbot(lambda s, f=v_hat: s*f(s) - 1, t)
        c, dc = talbot(c_hat, t), talbot(lambda s: s*c_hat(s) - mpf(1)/2, t)
        scale = min(k*k*sqrt(t), k)
        slope.append((dv*c - v*dc) / c**2 / scale)      # h_k' over its short-time size
        if t < 0.05:
            short.append(dv / scale)
        if t > 0.05:
            late.append((dv + G*v) * exp(G*t) / k)
    print(f"k={k:3d}  h'/min(k^2 sqrt t,k) >= {float(min(slope)):.4f}   v'/same, t<.05 >= "
          f"{float(min(short)):.4f}   e^(Gt)(v'+Gv)/k, t>.05 >= {float(min(late)):.4f}")
    assert min(slope) > 0 and min(short) > 0 and min(late) > 0
