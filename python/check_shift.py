"""Floating checks of the last section of berezin-volume-shift.tex. Needs numpy, scipy, python-flint.
1. The two bounds for the normalized heat trace of the ball against its spectrum from Bessel zeros.
2. The shifted inequality on balls and cubes."""
from math import exp, log, pi, sqrt
import numpy as np
from scipy.optimize import brentq
from scipy.special import comb, gammaln, jv, logsumexp
import certify_shift as C


def ball(d, top):
    """Squared Bessel zeros below top**2 and the logarithms of their multiplicities."""
    E, M, l = [], [], 0
    while l + d / 2 - 1 < top:
        nu = l + d / 2 - 1
        x = np.arange(max(nu, .3), top, .05)
        y = jv(nu, x)
        mult = C.binom_mult(d, l)
        for i in np.nonzero(y[:-1] * y[1:] < 0)[0]:
            E.append(brentq(lambda t: jv(nu, t), x[i], x[i + 1])**2)
            M.append(log(mult))
        l += 1
    return np.array(E), np.array(M)


for d in (2, 3, 5, 10, 20, 44, 60, 100, 200):
    R2 = exp(2 / d * gammaln(1 + d / 2)) / pi
    out = []
    for u in (2, 4, 8, 20, .6 * d):
        t = u / (pi * exp(1) * d)
        tau = t / R2
        E, M = ball(d, sqrt((d / 2 + 6 * sqrt(d) + 40) / tau))
        true = d / 2 * log(4 * pi * t) + logsumexp(M - tau * E)
        AR = C.arb(C.fmpq(d + 2, 2)).gamma()**C.arb(C.fmpq(2, d)) / C.PI
        if d < C.SUM:
            bound = float(C.bound_D(d, C.arb(t), AR).log())
        else:
            f = min((.8, .9, 1., 1.1), key=lambda f: C.fE(t, d, R2, f))
            bound = float(C.bound_E(d, t, AR, C.q(f)).log())
        assert bound > true - 1e-9, (d, u, bound, true)
        out.append(f"{true:.2f}<{bound:.2f}")
    n = d / 2 + 1
    note = ""
    if d <= 44:
        E, M = ball(d, sqrt(R2 * max(400, 2 * d * d)))
        E, w = E / R2, np.exp(M)
        z = np.linspace(E.min() * 1.0001, max(400, 2 * d * d) * .99, 2000)
        S = (np.clip(z[:, None] - E[None], 0, None) * w).sum(1) * exp(d / 2 * log(4 * pi) + gammaln(n + 1)) / z**n
        note = f" best shift on the ball / d = {(z * (1 - S**(1 / n)) / d).min():.2f}"
        assert (z * (1 - S**(1 / n)) / d).min() > C.beta
    print(d, "log T:", "  ".join(out), note)
print("PASS")
