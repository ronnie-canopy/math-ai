"""Lemma VII.4.7 and Theorem VII.4.8: multiplicity n - 2r for ergodic operators of odd order.

The proof of Theorem VII.4.8 rests on three facts, tested here.

A. Lemma VII.4.7 (a subharmonic function decreases at most linearly off the real axis, at almost every point). For
   s(lam) = (1/2 pi) sum_m w_m log|lam - zeta_m|, with 400 random points zeta_m = x_m + i eta_m in the upper half plane
   accumulating at the axis (eta_m down to 1e-6) and weights w_m summing to 1, the proof bounds
       (s(E) - s(E + i eps))_+ / eps <= (1/2 pi) sum_m w_m K(E - x_m, eta_m),
       K(t, eta) = 4 eta/(t^2 + eta^2) + (1/eta) log(1 + eta^2/t^2),
   for every eps > 0, and int K(t, eta) dt = 6 pi. Checked on 2000 random E and 60 values of eps from 1e-8 to 1 (exact
   formula, double precision): the bound holds, and the integral of the right side over E is at most 6 pi * sum w / (2
   pi) = 3
   (Riemann sum on a grid of step 1e-5; the maximal function is finite almost everywhere but not bounded).
B. n = 5, H = i d^5 + (i/2)(a d^3 + d^3 a) + (i/2)(b d + d b),
   quasi-periodic coefficients of check_ergodic_odd.py (no closed form),
   at energies with r = 1 (weak, E = 2.5; strong, E = 0.5). With T_j(lam) = gamma_1 + ... + gamma_j of the whole cocycle
   (QR over [L, 2L] on one orbit, L = 2000), the one-sided increments
       d_1(eps) = (T_1(E + i eps) - T_1(E))/eps   (bounded below by the lemma; also at -eps, below the axis),
       d_3(eps) = (T_3(E + i eps) - T_3(E))/eps   (bounded above, since dT_3/d eps = Im E[G]),
   for eps = 0.04 ... 0.005; d_3 - d_1 = (kappa_2 + kappa_3)/eps up to the bias at eps = 0 (part B of
   check_window_odd.py: about 0.11 at E = 2.5). Checked: the spread of d_1 and of d_3 over eps is below 30% of their
   size (no 1/sqrt(eps) growth), and d_1 > -2 also at -eps.
C. The duality used for the U side: the exponents of Phi(x, conj(lam)) as x -> -infinity equal those of Phi(x, lam) as
   x -> +infinity (Phi(x, conj lam)^{-1} = B(0)^{-1} Phi(x, lam)^* B(x)), at lam = 2.5 + 0.05 i (weak):
   the five exponents agree to the accuracy of the finite orbits (different orbit segments; 1.2e-4 found, 3e-3 allowed).

Run from python: python check_strip_odd.py   (about 45 seconds on 7 cores)
"""

import julia_transfer as jt
import numpy as np
from check_ergodic_odd import family, step
from parallel import pmap

N = 5


def part_a() -> None:
    rng = np.random.default_rng(7)
    m = 400
    xs = rng.uniform(-1, 1, m)
    etas = 10.0 ** rng.uniform(-6, 0, m)
    w = rng.uniform(0, 1, m)
    w /= w.sum()

    def s(lam):
        return (w[None, :] * np.log(np.abs(lam[:, None] - (xs + 1j * etas)[None, :]))).sum(axis=1) / (2 * np.pi)

    def kern(t, eta):
        t = np.abs(t)
        return 4 * eta / (t**2 + eta**2) + np.log1p(eta**2 / np.maximum(t, 1e-300) ** 2) / eta

    Es = rng.uniform(-0.5, 0.5, 2000)
    bound = (w[None, :] * kern(Es[:, None] - xs[None, :], etas[None, :])).sum(axis=1) / (2 * np.pi)
    s0 = s(Es.astype(complex))
    worst = 0.0
    for eps in np.logspace(-8, 0, 60):
        drop = np.maximum(s0 - s(Es + 1j * eps), 0) / eps
        assert np.all(drop <= bound * (1 + 1e-9) + 1e-12), (eps, (drop - bound).max())
        worst = max(worst, (drop / bound).max())
    grid = np.linspace(-3, 3, 600001)
    integral = 0.0
    for j in range(0, m, 50):
        sl = slice(j, j + 50)
        integral += ((w[sl][None, :] * kern(grid[:, None] - xs[sl][None, :],
                                            etas[sl][None, :])).sum(axis=1)).sum() * (grid[1] - grid[0])
    integral /= 2 * np.pi
    assert integral <= 3.0 + 1e-6, integral
    print(f"A. drop/eps <= maximal-function bound at 2000 E x 60 eps (largest ratio {worst:.3f}); "
          f"integral of the bound over [-3, 3] = {integral:.3f} <= 3")


def job(item):
    kind, E, eps, L, backward = item
    coeffs = family(kind)
    Q = np.eye(N, dtype=complex)
    if jt.ENABLED:
        grid = (-1 if backward else 1) * np.arange(2*L+1)
        return np.sort(jt.flow(kind, E + 1j*eps, Q, grid, discard=L)[1])[::-1]
    acc = np.zeros(N)
    lam = E + 1j * eps
    for i in range(2 * L):
        a, b = (-i, -i - 1) if backward else (i, i + 1)
        Q, R = np.linalg.qr(step(coeffs, lam, Q, a, b))
        if i >= L:
            acc += np.log(np.abs(np.diag(R)))
    return np.sort(acc / L)[::-1]


def part_bc() -> None:
    L = 2000
    es = (0.04, 0.02, 0.01, 0.005)
    cases = (("weak", 2.5), ("strong", 0.5))
    items = [(k, E, e, L, False) for k, E in cases for e in (0.0, *es, -0.02, -0.01)]
    items += [("weak", 2.5, 0.05, L, False), ("weak", 2.5, -0.05, L, True)]
    res = dict(zip(items, pmap(job, items), strict=True))
    for k, E in cases:
        g0 = res[(k, E, 0.0, L, False)]
        assert g0[0] > 0.3 and abs(g0[1]) < 2e-3 and abs(g0[2]) < 2e-3, g0  # r = 1
        d1 = [(res[(k, E, e, L, False)][0] - g0[0]) / e for e in es]
        d3 = [(res[(k, E, e, L, False)][:3].sum() - g0[:3].sum()) / e for e in es]
        below = [(res[(k, E, e, L, False)][0] - g0[0]) / abs(e) for e in (-0.02, -0.01)]
        for d in (d1, d3):
            assert max(d) - min(d) < 0.3 * max(abs(np.array(d))), d
        assert min(d1 + below) > -2.0, (d1, below)
        print(f"B. {k}, E = {E} (r = 1), eps = {es}:\n   d_1 = " + ", ".join(f"{v:.3f}" for v in d1)
              + "   (at -0.02, -0.01: " + ", ".join(f"{v:.3f}" for v in below) + ")\n   d_3 = "
              + ", ".join(f"{v:.3f}" for v in d3) + "\n   d_3 - d_1 = "
              + ", ".join(f"{a - b:.3f}" for a, b in zip(d3, d1, strict=True)))
    fwd = res[("weak", 2.5, 0.05, L, False)]
    bwd = res[("weak", 2.5, -0.05, L, True)]
    diff = np.abs(fwd - bwd).max()
    assert diff < 3e-3, (fwd, bwd)
    print("C. exponents forward at 2.5 + 0.05i: " + ", ".join(f"{v:.4f}" for v in fwd)
          + "\n   backward at 2.5 - 0.05i:        " + ", ".join(f"{v:.4f}" for v in bwd)
          + f"   (max difference {diff:.1e})")


def main() -> None:
    part_a()
    part_bc()
    print("ALL PASS")


if __name__ == "__main__":
    main()
