"""Independent numerical test of the two-sided estimate in notes/oscillator-shell.md, floating point.

The lower bound uses the cutoff sin(pi (R - r) / h) on a shell of width h, which vanishes on the sphere
and is extended by zero. It is a limit of admissible smooth cutoffs in the form norm.
"""
from concurrent.futures import ProcessPoolExecutor

import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq, minimize_scalar
from scipy.special import gammaln, logsumexp


def log_trace(d, s, count=60, top=4000):
    r2 = np.exp(2 * gammaln(1 + d / 2) / d) / np.pi
    ell = np.arange(0, top)
    total = []
    for block in np.array_split(ell, 20):
        nu = block + d / 2 - 1
        low = nu**2 / r2
        if s * (low[0] - (d / 2 - 1)**2 / r2) > 60 + 3 * d:
            break
        z = np.array([bessel(v, count) for v in nu])
        logm = np.log(2 * block + d - 2) + gammaln(block + d - 2) - gammaln(block + 1) - gammaln(d - 1)
        total.append(logsumexp(logm[:, None] - s * z**2 / r2))
    return logsumexp(total), np.sqrt(r2)


def bessel(nu, count):
    from scipy.special import jv
    step = 0.5
    x = np.arange(max(nu, 0.5), 1.6 * nu + np.pi * count + 20, step)
    f = jv(nu, x)
    k = np.flatnonzero(f[:-1] * f[1:] < 0)[:count]
    assert len(k) == count
    return np.array([brentq(lambda t: jv(nu, t), x[i], x[i + 1], xtol=1e-12) for i in k])


def lower(d, s, omega, radius, h):
    u = s * omega
    var = 1 / (2 * omega * np.tanh(u))

    def logp(r):
        return (np.log(2) + (d - 1) * np.log(r) - r * r / (2 * var) - d / 2 * np.log(2 * var) - gammaln(d / 2))
    q = np.pi / h
    a = quad(lambda r: np.sin(q * (radius - r))**2 * np.exp(logp(r)), radius - h, radius)[0]
    e = quad(lambda r: (q**2 * np.cos(q * (radius - r))**2
                        + omega**2 * (radius**2 - r * r) * np.sin(q * (radius - r))**2) * np.exp(logp(r)),
             radius - h, radius)[0]
    return np.log(a) - s * e / a


def case(item):
    d, s = item
    logz, radius = log_trace(d, s)
    out = []
    for scale in (0.6, 1.0, 1.6):
        u = scale * brentq(lambda v: v * np.tanh(v) - np.pi * np.e * s, 1e-9, 60)
        omega = u / s
        ratio = logz + d * np.log(2 * np.sinh(u)) - s * omega**2 * radius**2
        best = -minimize_scalar(lambda h, omega=omega: -lower(d, s, omega, radius, h),
                                bounds=(0.05 * radius, radius), method="bounded").fun
        assert best < ratio < 0, (d, s, scale, best, ratio)
        out.append(f"d={d:3} s={s:4} omega={omega:8.3f}  lower {best:9.4f} < log ratio {ratio:9.4f} < 0")
    return "\n".join(out)


if __name__ == "__main__":
    with ProcessPoolExecutor(3) as pool:
        for text in pool.map(case, [(3, 0.05), (3, 0.3), (10, 0.05), (10, 0.3), (40, 0.1)]):
            print(text)
    print("PASS")
