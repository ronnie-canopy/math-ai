"""Cross-check Julia against the original Python fifth-order equation and SciPy solver."""
import itertools

import julia_transfer as jt
import numpy as np
from check_ergodic_odd import family, sample_jets, step


def main():
    if jt.ENABLED:
        raise RuntimeError("Remove BSQ_TRANSFER from the environment for the SciPy comparison")
    rng = np.random.default_rng(1)
    raw = rng.normal(size=(5, 5)) + 1j*rng.normal(size=(5, 5))
    worst = np.zeros(3)
    for kind in ("weak", "strong"):
        coeffs = family(kind)
        for sign, width in ((1, 2), (-1, 3), (1, 5)):
            z = 2.5 + sign*0.04j
            q = np.linalg.qr(raw[:, :width])[0]
            grid = sign * np.linspace(-1., 0., 81)
            ref = sample_jets(coeffs, z, q, grid)
            got = jt.samples(kind, z, q, grid, rtol=1e-11)
            error = np.max(abs(ref-got)/(1+abs(ref)))
            np.testing.assert_allclose(jt.step(kind, z, q, grid[0], grid[-1]), ref[-1], rtol=1e-8, atol=1e-8)
            grid = sign*np.arange(-128, 1)
            final, rates, path = jt.flow(kind, z, q, grid, discard=32, save=True)
            np.testing.assert_array_equal(final, path[-1])
            np.testing.assert_array_equal(path[0], q)
            logs = np.zeros(width)
            distance = 0.
            for i, (a, b) in enumerate(itertools.pairwise(grid)):
                q, r = np.linalg.qr(step(coeffs, z, q, a, b))
                if i >= 32:
                    logs += np.log(abs(np.diag(r)))
                p = path[i+1]
                distance = max(distance, np.linalg.norm(p @ p.conj().T - q @ q.conj().T))
            worst = np.maximum(worst, [error, distance, np.max(abs(rates-logs/96))])
    print("max sampled error (scaled), projector distance and rate error:", worst)
    assert np.all(worst < 1e-8), worst
    print("ALL PASS")


if __name__ == "__main__":
    main()
