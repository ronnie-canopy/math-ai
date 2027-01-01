"""Compactly supported potentials used in the control and eigenvalue checks."""

from functools import lru_cache

import julia_transfer as jt
import numpy as np
from check_boundary_xi import Potential
from check_scattering import bump, unused


def bump_family(c: np.ndarray, centers, widths) -> Potential:
    """Snapshot real weights for one solve and share q, q' and p at each ODE stage."""
    n = len(centers)
    terms = [(float(m), float(h), float(a), float(a / h), float(b))
             for m, h, a, b in zip(centers, widths, c[:n], c[n:], strict=True)]

    @lru_cache(maxsize=1)
    def values(x):
        x = float(x)
        q = dq = p = 0.0
        for m, h, a, da, b in terms:
            t = (x - m) / h
            if abs(t) < 1:
                v = bump(t)
                q += a * v
                dq += da * (v * (-2 * t / (1 - t * t)**2))
                p += b * v
        return q, dq, p

    pot = (lambda x: values(x)[0], lambda x: values(x)[1], lambda x: values(x)[2], unused)
    return jt.attach_bumps(pot, [(m, h, a, b) for m, h, a, _, b in terms])
