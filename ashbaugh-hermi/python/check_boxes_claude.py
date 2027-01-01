"""Floating-point checks for tex/polya-boxes.tex with separate code. Needs numpy, scipy, mpmath. Under a minute.
Transition at d = 213, random and locally optimised boxes against b_{d,k}, equality at the stated shape,
perimeter constants."""
from math import exp, lgamma, log, pi

import mpmath as mp
import numpy as np
from scipy.optimize import brentq, minimize


def B(d):
    return 4 * exp(2 * lgamma(1 + d / 2) / d) / (pi * d)


def b(d, k):
    return brentq(lambda x: (d - 1) * log(x) + log(1 - (1 - x) / k**2) - d * log(B(d)), 1e-9, 1)


mp.mp.dps = 40


def gap(d):
    Bd = 4 * mp.gamma(1 + mp.mpf(d) / 2) ** (mp.mpf(2) / d) / (mp.pi * d)
    k = d + 1
    x = mp.findroot(lambda x: (d - 1) * mp.log(x) + mp.log(1 - (1 - x) / k**2) - d * mp.log(Bd), mp.mpf(b(d, k)))
    return mp.mpf(3) / d + x - Bd * mp.mpf(k) ** (mp.mpf(2) / d)


g = {d: gap(d) for d in range(2, 760)}
assert all((g[d] > 0) == (d <= 212) for d in g)
print("cube margin changes sign between", mp.nstr(g[212], 3), "at 212 and", mp.nstr(g[213], 3), "at 213")

K = 200
ks = np.arange(1, K + 1)
rng = np.random.default_rng(3)


def levels(e):
    v = np.zeros(1)
    for x in sorted(e, reverse=True):
        top = v[K - 1] if len(v) >= K else np.inf
        n = np.arange(1, K + 1)
        a = x * (n * n - 1)
        v = np.sort((v[:, None] + a[a <= top][None, :]).ravel())[:K]
    return v


for d in (2, 3, 4, 5, 6, 8):
    bb = np.array([b(d, k) for k in ks])

    def margin(le):
        e = np.exp(np.r_[0, le])
        return (levels(e) + bb * e.sum()) / (d * B(d) * exp(np.log(e).mean()) * ks ** (2 / d)) - 1
    low = min(margin(rng.normal(0, rng.choice([.1, .5, 1.5, 3]), d - 1)).min() for _ in range(200))
    best = min(minimize(lambda le: margin(le)[k - 1], rng.normal(0, .7, d - 1), method="Nelder-Mead",
                        options=dict(maxfev=120)).fun
               for k in (2, 3, d + 1, 2 * d + 1, 40) for _ in range(2))
    eq = max(abs(margin(np.r_[np.zeros(d - 2), log(bb[k - 1] / (k * k - 1 + bb[k - 1]))])[k - 1])
             for k in (2, 3, 7, 40, 200))
    assert low > 0 and best > -1e-9 and eq < 1e-9
    print("d", d, "random %.1e  optimised %.1e  equality at the stated shape %.0e" % (low, best, eq), flush=True)

i, j = np.arange(1, 260)[:, None], np.arange(1, 120)[None, :]
one = two = 9
for t in np.r_[np.linspace(1, 4, 1201), np.geomspace(4, 60, 300)]:
    r2 = np.sort((i * i + t * t * j * j).ravel())[:200]
    q = (pi * r2 - 4 * ks * t) / (2 * np.sqrt(r2) * (1 + t))
    one, two = min(one, q[0]), min(two, q[1:].min())
print("perimeter constants", one, (pi - 2) / 8**.5, two, (5 * pi - 12) / (4 * 5**.5))
assert abs(one - (pi - 2) / 8**.5) < 1e-12 and abs(two - (5 * pi - 12) / (4 * 5**.5)) < 1e-12
print("PASS")
