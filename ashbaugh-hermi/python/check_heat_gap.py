"""Exact algebra and floating-point diagnostics for heat-gap.md."""

from math import log, sqrt, tanh

import numpy as np
import sympy as sp
from check_heat_claude import logH, spectrum
from scipy.optimize import brentq


def algebra():
    d = sp.Symbol("d", positive=True)
    h = sp.Symbol("h")

    def profile(m):
        return (
            1
            - h * sp.sqrt(3 * sp.pi)
            + 4 * (1 - 1 / m) * h**2
            + sp.sqrt(3 * sp.pi) * (1 - 1 / m) * (17 / m - 7) * h**3 / 8
        )

    norm = (
        sp.series(sp.log(profile(d + 1)) - sp.log(profile(d)), h, 0, 4).removeO()
        * d
        * (d + 1)
    )
    assert sp.simplify(norm.expand().coeff(h, 2) - 4) == 0
    c = sp.factor(norm.expand().coeff(h, 3) / sp.sqrt(3 * sp.pi))
    assert sp.simplify(c - 1 - sp.Rational(17, 8) * (1 / d + 1 / (d + 1))) == 0
    print("cubic coefficient over sqrt(3 pi)", c)


def check_cutoff():
    d = 2048
    t = log(d)
    r = sqrt(6 * t / d)
    u = brentq(lambda x: x * tanh(x) - r * r, 0, 4)
    print(
        "saddle, cutoff, log tail upper bound",
        d / (2 * tanh(u)),
        2 * d / r + 10,
        (-4 + log(2) / 2) * d,
    )


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    algebra()
    check_cutoff()
    for d in [3, 6, 12, 24, 40, 64, 95]:
        ts = np.geomspace(1, (d + 1) / 3, 40)

        def scan(m, times):
            s = spectrum(m, 2.3 * m**1.5 / (2 * sqrt(6)) + 20)
            return np.array([logH(m, s, t) for t in times])

        gap = (scan(d + 1, ts) - scan(d, ts)) * d * (d + 1) / (4 * ts)
        print(d, "minimum sampled ratio", float(gap.min()), flush=True)
        assert gap.min() > 1
