"""Floating-point checks for notes/claude-shifted-polya-high-dimensions.md. Not a certificate.

1. The two limiting bounds against exp(-tau/6).
2. The heat kept by the ball, from its covariogram, against 2 Phi(-sqrt(tau)/2).
3. The explicit ball trace bound U_d of Paper 4, Proposition 6.1, for 2 <= tau <= d^(9/20).
4. The sharp shift tested on the spectra of balls.
5. The constants used at tau = 32/25 in the draft. This part alone is certified.
"""
import math

import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
from scipy.special import ai_zeros, betainc, erfc, gammaln
from scipy.stats import chi

KAPPA = math.pi * math.e
AIRY = -ai_zeros(600)[0]
ok = True


def report(name, passed, text):
    global ok
    ok &= bool(passed)
    print(("PASS " if passed else "FAIL ") + name + ": " + text)


def excursion(tau):
    """E exp(-2 sqrt(tau) A), A the area of the Brownian excursion."""
    b = 2 * tau
    return 2 * math.sqrt(math.pi * b) * float(np.exp(-b ** (1 / 3) * AIRY).sum())


# 1
grid = np.linspace(1e-6, 2, 4001)
low = max(erfc(math.sqrt(x / 8)) * math.exp(x / 6) for x in grid[40:])
high = max(math.e**2 / 2 * excursion(x) for x in np.linspace(2, 400, 4000))
report("limits", low < 1 and high < 1,
       f"diffusion side at most {low:.4f} for .02<=tau<=2, trace side at most {high:.4f} for tau>=2")
m = 2 * math.sqrt(2) * math.sqrt(math.pi / 8)
var = 8 * (5 / 12 - math.pi / 8)
hand = math.exp(-m) + (1 - math.exp(-m) * (1 + m)) / m**2 * var
report("hand bound at tau=2", excursion(2) <= hand < 2 / math.e**2,
       f"{excursion(2):.5f} <= {hand:.5f} < {2/math.e**2:.5f}")


# 2
def kept(d, tau):
    r2 = math.exp(2 / d * gammaln(1 + d / 2)) / math.pi
    z = KAPPA * d * d / (2 * tau)
    s = math.sqrt(2 * d / (8 * z))
    mid = math.sqrt(d - 0.5)

    def f(u):
        return betainc((d + 1) / 2, 0.5, max(0.0, 1 - s * s * u * u / (4 * r2))) * chi.pdf(u, d)
    return quad(f, max(0, mid - 9), mid + 9, limit=400, epsabs=1e-11)[0]


errs = [max(abs(kept(d, t) - erfc(math.sqrt(t / 8))) for t in (.1, .5, 1, 2)) for d in (100, 1000, 10000)]
report("ball heat", errs[2] < 3e-4 and errs[0] > errs[1] > errs[2],
       "largest errors " + ", ".join(f"{e:.1e}" for e in errs))


# 3
def trace_bound(d, tau, terms=40, blocks=60):
    """log of U_d at the time t=d/(2z)."""
    r2 = math.exp(2 / d * gammaln(1 + d / 2)) / math.pi
    b = d**3 / (2 * KAPPA * d * d / (2 * tau)) / r2
    c = b ** (1 / 3)
    eta = 1 - (d - 2.0) ** -2

    def g(s):
        return math.exp(s * math.log(d / 2) + gammaln((d - 1) / 2 - s) - gammaln((d - 1) / 2)) * (
            1 + math.sqrt(2 * b * (d - 1 - 2 * s) / (math.pi * (d - 2 - 2 * s))) / d)

    best = math.inf
    for J in range(1, terms):
        e = c * eta * AIRY[J] / 2
        if e + 1 >= (d - 2) / 2 or 2 / 3 * c * eta * AIRY[J - 1] >= (d - 2) / 2:
            break
        sg = c * eta / 4
        th = 1 / (2 * math.sqrt(math.pi * sg))
        v = sum(math.exp(-c * eta * a) * g(2 / 3 * c * eta * a) for a in AIRY[:J])
        v += math.exp(-.75 * c * eta * AIRY[J]) * (g(e) + th * g(e + 1 / 3) + g(e + 2 / 3) / sg + th * g(e + 1) / sg)
        best = min(best, v)
    return (math.log(2 * math.sqrt(math.pi * b)) - b / 6 + 1.5 * b / d + b / (4 * d * d)
            + b / (12 * (1 - b / (6 * d))) + math.log(best))


rows = []
for d in (1e4, 1e6, 1e8):
    taus = np.geomspace(2, d**0.45, 60)
    rows.append(max(trace_bound(d, t) + t / 6 - math.log(excursion(t)) for t in taus))
report("ball trace", rows[0] > rows[1] > rows[2] and rows[2] < .01,
       "log of U_d over its limit, largest value " + ", ".join(f"{r:.2e}" for r in rows))
margin = max(2 + trace_bound(1e6, t) - 5e5 * math.log1p(-t / 3e6) for t in np.geomspace(8, 1e6**0.45, 60))
report("step 3 at d=10^6", margin < 0, f"log of e^2 T over the target at most {margin:.3f} for 8<=tau<=d^.45")


# 4
def zeros(nu, x_max):
    out = []
    for a in AIRY:
        zeta = -a * nu ** (-2 / 3)
        L = 2 / 3 * (-zeta) ** 1.5
        w = brentq(lambda v: math.sqrt(v * v - 1) - math.acos(1 / v) - L, 1 + 1e-15, 2 + 2 * L + 3)
        h2 = math.sqrt(4 * zeta / (1 - w * w))
        s = math.sqrt(w * w - 1)
        x = nu * w + w * h2 * (-5 / (48 * zeta**2) + (5 / (24 * s**3) + 1 / (8 * s)) / math.sqrt(-zeta)) / (2 * nu)
        if x > x_max:
            return out
        out.append(x)
    raise RuntimeError("more zeros needed")


worst = {}
for d, k in ((3, 60), (4, 40), (6, 20), (10, 15), (20, 12), (40, 8), (100, 4)):
    r2 = math.exp(2 / d * gammaln(1 + d / 2)) / math.pi
    ev, mult, l = [], [], 0
    while True:
        nu = l + d / 2 - 1
        zs = zeros(nu, d * math.sqrt(k * r2))
        if not zs:
            break
        lm = 0.0 if l == 0 else math.log((2 * l + d - 2)
                                         / (l + d - 2)) + gammaln(l + d - 1) - gammaln(l + 1) - gammaln(d - 1)
        ev += [x * x / r2 for x in zs]
        mult += [lm] * len(zs)
        l += 1
    order = np.argsort(ev)
    ev, mult = np.array(ev)[order], np.array(mult)[order]
    count = np.logaddexp.accumulate(mult)
    weyl = d / 2 * np.log((ev - KAPPA * d / 6) / (4 * math.pi)) - gammaln(1 + d / 2)
    worst[d] = float((count - weyl).max())
report("balls", max(worst.values()) < 0,
       "largest log N/W(z-shift) " + ", ".join(f"d={d}: {v:.3f}" for d, v in worst.items()))
# 5, the two constants at tau = 32/25 in tex/shifted-polya-high-dimensions.tex, in ball arithmetic
from flint import arb

T, half = arb(32) / 25, arb(1) / 2
left, right = T.sqrt() / 6, half * (1 - T / 24) / (2 * arb.pi()).sqrt()
mean, variance = (arb.pi() * T / 2).sqrt(), T * (arb(5) / 3 - arb.pi() / 2)
bound = (-mean).exp() + (1 - (-mean).exp() * (1 + mean)) / mean**2 * variance
report("split at 32/25", left < arb("0.18857") and right > arb("0.18883")
       and bound < arb("0.2675") and arb("0.2675") < 2 * arb(-2).exp(),
       f"{float(left):.6f} < {float(right):.6f} and {float(bound):.6f} < 2/e^2 (certified)")

print("ALL PASS" if ok else "SOME CHECKS FAILED")
raise SystemExit(not ok)
