"""Floating-point search for small shifted Weyl gaps. No proof of the conjecture."""
from math import e, gamma, pi

import numpy as np
from scipy.optimize import brentq
from scipy.special import jv, yv


def frequencies(nu, inner, step):
    # Outer radius one. Start above zero and at or below the first possible root.
    def det(x):
        if not inner:
            return jv(nu, x)
        a, b = jv(nu, inner * x), yv(nu, inner * x)
        scale = np.hypot(a, b)
        return jv(nu, x) * (b / scale) - yv(nu, x) * (a / scale)

    points = np.arange(max(1, nu), 50 + step, step)
    if len(points) < 2:
        return []
    values = det(points)
    assert np.isfinite(values).all()
    brackets = np.flatnonzero(np.signbit(values[1:]) != np.signbit(values[:-1]))
    roots = [brentq(det, points[i], points[i+1]) for i in brackets]
    return [x for x in roots if x <= 50]


def gap(family, parameter, step):
    d = 3 if family == "shell" else 2
    spectrum = []
    if family == "sector":
        # parameter is the angle in units of pi
        volume = parameter * pi / 2
        for m in range(1, int(50 * parameter) + 1):
            spectrum.extend(frequencies(m / parameter, 0, step))
    else:
        volume = pi ** (d/2) / gamma(1+d/2) * (1-parameter**d)
        for m in range(51):
            mult = (1 if m == 0 else 2) if d == 2 else 2*m+1
            spectrum.extend(frequencies(m+d/2-1, parameter, step) * mult)
    freqs = np.sort(spectrum)
    indices = np.arange(1, len(freqs)+1)
    gaps = (freqs**2 * volume**(2/d) - 4*pi*(gamma(1+d/2)*indices)**(2/d))/d
    i = np.argmin(gaps)
    return len(gaps), gaps[i], i+1


if __name__ == "__main__":
    for family in ("sector", "annulus", "shell"):
        results = []
        parameters = range(5, 81) if family == "sector" else range(1, 38)
        for j in parameters:
            parameter = j / 40
            n, smallest, k = gap(family, parameter, 0.5)
            n2, second, k2 = gap(family, parameter, 0.25)
            assert (n, k) == (n2, k2) and abs(smallest-second) < 1e-7
            results.append((smallest, parameter, k, n))
        value, parameter, k, _ = min(results)
        print(f"{family}, {len(results)} domains, {sum(r[3] for r in results)} ranks, "
              f"minimum {value:.8f} at {parameter=}, {k=}, target {pi*e/6:.8f}")
