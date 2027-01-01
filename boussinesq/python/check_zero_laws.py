"""Part III, Theorem 2.9 for two more amplitude laws (2026-12-18, Claude's review of the proof by Codex).

check_zero_dos.py uses amplitudes uniform on [-1, 1]. Here: uniform on [-3, 3] (strong disorder) and uniform on
[-0.5, 1.5] (not symmetric, weak localization at zero). Both satisfy the hypotheses of Theorem 2.8. For each law:
  - gamma(0), the Lyapunov exponent of y'' + q_1 y / 4 = 0, from 2000 chains of 4000 cells;
  - K by the window |Delta| < 0.025 (weight N^(-1/2)), and the mean of sqrt(h) / (2 Delta^2 + h N) on the same samples,
    which should be within 5% of (pi / sqrt 2) K: at h = 10^-4 for [-3, 3], at h = 10^-6 for [-0.5, 1.5] (there N
    is about 150 at the matches, and at h = 10^-4 the model mean is still 15% low, 0.125 against 0.147);
  - the identity (eq:zeroh) through its consequence (eq:zerolorentz): sqrt(h) Im G(0, 0, ih) from the cubic Weyl
    lines against sqrt(h) / (2 Delta^2 + h N), sample by sample, at h = 10^-8.
Trap met: for [-0.5, 1.5], gamma(0) = 0.010, and with 300 cells per side the cubic decaying lines have not converged
(2 gamma L = 6): the cubic Green function fell below the model by 0.03 to 0.06 at h = 10^-8. With 1200 cells the
mean difference is 1e-5 +- 2e-4. The cell count is therefore chosen with 2 gamma L >= 20.
Trap met: on 4 * 10^4 samples of [-3, 3] the direct mean at h = 10^-6 was 0.39 +- 0.03 against the limit 0.30. On
4 * 10^5 samples the model mean is 0.288 +- 0.002 at h = 10^-4. N has heavy tails (99% quantile near 5 * 10^4 at
the matches), so small samples at small h are unreliable.
Run time about 10 min on the Mac.
"""

import time

import check_zero_dos as z
import numpy as np
from check_cell_stress import taylor


def law(lo: float, hi: float, length: int, samples: int, green_samples: int, height: float) -> None:
    start = time.time()
    z.L = length

    def to_t(a: np.ndarray) -> np.ndarray:
        return (2 * a - lo - hi) / (hi - lo)

    vals = np.array([z.second_cell((hi - lo) / 2 * x + (hi + lo) / 2) for x in z.XS])
    cheb = [np.polynomial.chebyshev.chebfit(z.XS, vals[:, i], z.NODES - 1) for i in range(9)]
    test = np.array([lo, (lo + hi) / 2 + 0.123, hi])
    err = np.abs(z.evaluate(cheb, to_t(test)) - np.array([z.second_cell(a) for a in test])).max()
    assert err < 1e-12

    rng = np.random.default_rng(1)
    u, acc = np.tile([1.0, 0.0], (2000, 1)), 0.0
    amps = rng.uniform(lo, hi, (2000, 4000))
    for j in range(4000):
        w = np.einsum("sij,sj->si", z.evaluate(cheb, to_t(amps[:, j]))[:, :4].reshape(-1, 2, 2), u)
        n = np.linalg.norm(w, axis=1)
        u = w / n[:, None]
        if j >= 500:
            acc += np.log(n).mean()
    gamma = acc / 3500
    print(f"Uniform on [{lo}, {hi}], {length} cells per side: gamma(0) = {gamma:.4f}, 2 gamma L = {2 * gamma * length:.1f}")
    assert 2 * gamma * length >= 20

    rng = np.random.default_rng(11)
    deltas, ns = [], []
    for _ in range(samples // 20000):
        left, right = rng.uniform(lo, hi, (2, 20000, length))
        d, n = z.second_order(cheb, to_t(left), to_t(right))[:2]
        deltas.append(d)
        ns.append(n)
    delta, n = np.concatenate(deltas), np.concatenate(ns)
    near = np.abs(delta) < 0.025
    k = (near / np.sqrt(n)).mean() / 0.05
    model = np.sqrt(height) / (2 * delta ** 2 + height * n)
    se = model.std() / np.sqrt(len(model))
    print(f"   {len(n)} samples: K = {k:.4f}, (pi / sqrt 2) K = {np.pi / np.sqrt(2) * k:.4f}; model mean at h = {height:.0e} "
          f"{model.mean():.4f} +- {se:.4f}")
    assert abs(model.mean() - np.pi / np.sqrt(2) * k) < 0.05 * np.pi / np.sqrt(2) * k + 3 * se

    rng = np.random.default_rng(17)
    left, right = rng.uniform(lo, hi, (2, green_samples, length))
    d, n = z.second_order(cheb, to_t(left), to_t(right))[:2]
    h = 1e-8
    g = z.green(taylor(1j * h, "Q"), left, right).imag
    diff = np.sqrt(h) * (g - 1 / (2 * d ** 2 + h * n))
    print(f"   h = 1e-8, {green_samples} samples: mean difference {diff.mean():+.5f} +- "
          f"{diff.std() / np.sqrt(green_samples):.5f}, scaled mean absolute error {np.abs(diff).mean():.5f} "
          f"({time.time() - start:.0f} s)")
    assert abs(diff.mean()) < 3 * diff.std() / np.sqrt(green_samples) + 1e-4
    assert np.abs(diff).mean() < 0.003


def main() -> None:
    start = time.time()
    law(-3.0, 3.0, 300, 400000, 20000, 1e-4)
    law(-0.5, 1.5, 1200, 100000, 20000, 1e-6)
    print(f"ALL PASS ({time.time() - start:.0f} s)")


if __name__ == "__main__":
    main()
