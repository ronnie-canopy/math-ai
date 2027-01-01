"""Cross-check the Julia backend against the Python code of the checks: the fifth-order equations with the SciPy solver,
the potentials of check_ergodic.py, check_scattering.py and check_embedded.py, and products of random cells."""
import itertools

import check_cell_stress as cs
import check_ergodic as er
import check_scattering as sc
import check_zero_dos as zd
import julia_transfer as jt
import numpy as np
from check_embedded import Prescribed
from check_ergodic_odd import family, sample_jets, step


def both(f):
    """Largest relative difference between the arrays f() in Python and with the Julia backend. Potentials must be
    built inside f."""
    values = []
    for jt.ENABLED in (False, True):
        values.append([np.asarray(v) for v in f()])
    jt.ENABLED = False
    return max(np.max(abs(a - b)) / np.max(abs(a)) for a, b in zip(*values, strict=True))


def other_backends():
    rng = np.random.default_rng(2)
    left, right = rng.uniform(-1, 1, (2, 300, 40))
    coef, cheb = cs.taylor(0.7 + 0.01j, "Q"), zd.chebyshev()
    grid = np.linspace(0, 30, 1501)

    def scattering(pot):
        return [*sc.jost(3.0, pot=pot), *sc.jost(-20 + 1j, pot=pot), sc.jost_right(5.0, np.linspace(-1, 1, 9), pot)]

    def replaced(pot):  # the description of the old potential must not be used
        return pot[0], pot[1], lambda x: pot[2](x) + 0.5 * sc.bump(x), pot[3]

    cases = {
        "ergodic, jets and logarithms": lambda: er.run(2 + 1j, -40.0, 30.0, grid, er.make_pot(er.BETA)),
        "bumps": lambda: scattering(sc.even_family(-3.0, 2.0)),
        "table": lambda: scattering(Prescribed(-2.0, 0.4, 0.7).potential()),
        "one function replaced": lambda: scattering(replaced(Prescribed(-2.0, 0.4, 0.7).potential())),
        "cells": lambda: cs.weyl_lines(coef, 6 * left, 6 * right),
        "quartic": lambda: [*(r := zd.second_order(cheb, left, right))[:4], *r[4]],
    }
    for name, f in cases.items():
        error = both(f)
        print(f"{name}: relative difference {error:.1e}")
        assert error < 1e-8  # SciPy interpolates between its steps, Julia steps to every point
    for bad in (lambda: jt.trig_fit(lambda x: (np.cos(x), 0.0), [2.0]), lambda: jt.table(lambda x: (abs(x),), -1, 1, 3)):
        try:
            bad()
        except ValueError:
            continue
        raise AssertionError("a wrong description of the coefficients was accepted")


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
    other_backends()
    print("ALL PASS")


if __name__ == "__main__":
    main()
