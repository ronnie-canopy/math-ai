"""Part III, Theorem 2.9 and Remark 2.10, the density of states near zero energy for a bump in q_1.

Model of Theorem 2.8: p = 0, q_1 = a beta on each unit cell, amplitudes independent and uniform on [-1, 1], beta the
bump of check_cell_stress.py. At zero energy the cubic equation is the symmetric square of y'' + q_1 y / 4 = 0. Let
y_- and y_+ be the solutions decaying at the left and right ends, m_pm = y_pm'(0)/y_pm(0), Delta = m_- - m_+, and
N = N_- + N_+ with N_- = int_{-inf}^0 (y_-/y_-(0))^4 and N_+ = int_0^inf (y_+/y_+(0))^4. Theorem 2.8 has
G(0, 0, 0 + i0) = i / (2 Delta^2). The model near zero is

    G(0, 0, z) approximately i / (2 Delta^2 - i z N).                           (*)

The proof controls the scaled mean absolute error at z = ih. The real-axis comparison is exploratory.
We have sqrt(h) E Im G(0, 0, i h) -> (pi / sqrt 2) K and nu((-h, h)) ~ 2 K sqrt(h), where K is the density of Delta at
0 weighted by N^(-1/2) (cell boundary), or that weight times int_0^1 y^4 (phase average; y(0) = 1).
Tested:
  1. The residue. If Delta = 0 then y^2 is an L^2 eigenfunction of H at 0, and the spectral theorem gives
     G(0, 0, i h) ~ i y(0)^4 / (h int y^4), that is 1 / (-2 i G) = h N / 2. Samples with Delta = 0 are made by tuning
     the amplitude of the first cell right of 0; D(ih) / h from the cubic Weyl lines is compared with N / 2.
  2. (*) sample by sample, on the imaginary axis (Im G = 1 / (2 Delta^2 + h N)) and on the real axis
     (Im G = 2 Delta^2 / (4 Delta^4 + E^2 N^2)), with the cubic Weyl lines of check_cell_stress.py.
  3. The constant K by Monte Carlo from the second-order data alone, at x = 0, at x = 1/2 and averaged over the cell
     (by stationarity the cell average is E[int_0^1 y^4 N^(-1/2); density of Delta at 0], y(0) = 1); the direct mean
     sqrt(h) E Im G at h = 10^-6 against (pi / sqrt 2) K (the standard deviation of this estimator grows like
     h^(-1/4), so smaller heights are less informative); and (*) sample by sample at x = 1/2, with Delta and N
     carried through the half cell and G from half-cell cubic transfers.
Not tested: the limit itself (finite h and finite samples); the phase average beyond x = 0 and x = 1/2.
The second-order transfers and the quartic integrals int_cell y^4 are Chebyshev interpolants in the amplitude
(48 nodes, error 1e-14). Run time about 140 s on the Mac (2026-12-18).
"""

import time
from math import comb

import julia_transfer as jt
import numpy as np
from check_cell_stress import B0, DEG, bump, cells, taylor, weyl_lines
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

NODES = 48
XS = np.cos(np.pi * (np.arange(NODES) + 0.5) / NODES)
L = 300


def second_cell(a: float, end: float = 1.0) -> np.ndarray:
    """Transfer of y'' + a beta y / 4 = 0 on [0, end] (4 entries) and the five coefficients of int y^4."""
    def rhs(s: float, y: np.ndarray) -> np.ndarray:
        m = y[:4].reshape(2, 2)
        dm = np.array([[0, 1], [-a * bump(s) / 4, 0]]) @ m
        y11, y12 = m[0]
        return np.concatenate([dm.ravel(), [y11 ** (4 - k) * y12 ** k for k in range(5)]])

    sol = solve_ivp(rhs, (0, end), np.r_[1, 0, 0, 1, np.zeros(5)], method="DOP853", rtol=1e-13, atol=1e-15,
                    max_step=0.02)
    v = sol.y[:, -1]
    return np.r_[v[:4], [comb(4, k) * v[4 + k] for k in range(5)]]


def chebyshev(end: float = 1.0) -> list[np.ndarray]:
    vals = np.array([second_cell(a, end) for a in XS])
    return [np.polynomial.chebyshev.chebfit(XS, vals[:, i], NODES - 1) for i in range(9)]


def evaluate(cheb: list[np.ndarray], a: np.ndarray) -> np.ndarray:
    return np.stack([np.polynomial.chebyshev.chebval(a, ch) for ch in cheb], -1)


def quartic(co: np.ndarray, u: np.ndarray) -> np.ndarray:
    return sum(co[:, 4 + k] * u[:, 0] ** (4 - k) * u[:, 1] ** k for k in range(5))


def second_order(cheb: list[np.ndarray], left: np.ndarray, right: np.ndarray) -> tuple:
    """Delta, N, the right unit jet u_+(0), int_0^1 y^4 with y(0) = 1, and (m_-, m_+, N_-, N_+); left[:, j] is cell
    -j-1, right[:, j] cell j.

    The sums are carried with the backward (right) and forward (left) recursions P_j = Q(a_j, u_j) + P_{j+1} / n_j^4,
    so that nothing grows."""
    if jt.ENABLED:  # the far cells first
        r, v = (jt.quartic_lines(cheb, a[:, ::-1], back) for a, back in ((right, True), (left, False)))
        m_plus, m_minus = r[:, 1] / r[:, 0], v[:, 1] / v[:, 0]
        n_plus, n_minus = r[:, 2] / r[:, 0] ** 4, v[:, 2] / v[:, 0] ** 4
        return (m_minus - m_plus, n_minus + n_plus, r[:, :2], r[:, 3] / r[:, 0] ** 4,
                (m_minus, m_plus, n_minus, n_plus))
    s = left.shape[0]
    u, p = np.tile([1.0, 0.0], (s, 1)), np.zeros(s)
    for j in range(right.shape[1] - 1, -1, -1):
        co = evaluate(cheb, right[:, j])
        m = co[:, :4].reshape(s, 2, 2)
        inv = np.stack([np.stack([m[:, 1, 1], -m[:, 0, 1]], -1), np.stack([-m[:, 1, 0], m[:, 0, 0]], -1)], 1)
        w = np.einsum("sij,sj->si", inv, u)
        n = np.linalg.norm(w, axis=1)
        u = w / n[:, None]
        first = quartic(co, u)
        p = first + p / n ** 4
    n_plus, m_plus, cell0 = p / u[:, 0] ** 4, u[:, 1] / u[:, 0], first / u[:, 0] ** 4
    u_plus = u
    u, p = np.tile([1.0, 0.0], (s, 1)), np.zeros(s)
    for j in range(left.shape[1] - 1, -1, -1):
        co = evaluate(cheb, left[:, j])
        p = p + quartic(co, u)
        w = np.einsum("sij,sj->si", co[:, :4].reshape(s, 2, 2), u)
        n = np.linalg.norm(w, axis=1)
        u = w / n[:, None]
        p = p / n ** 4
    n_minus, m_minus = p / u[:, 0] ** 4, u[:, 1] / u[:, 0]
    return m_minus - m_plus, n_minus + n_plus, u_plus, cell0, (m_minus, m_plus, n_minus, n_plus)


def green(coef: np.ndarray, left: np.ndarray, right: np.ndarray, half: np.ndarray | None = None,
          half_bar: np.ndarray | None = None, a0: np.ndarray | None = None) -> np.ndarray:
    """G(x, x, z) at x = 0, or at x = 1/2 when the half-cell Taylor coefficients at z and conj(z) are given."""
    psi, chi = weyl_lines(coef, left, right)
    if half is not None:
        psi = np.einsum("sij,sj->si", cells(half, a0), psi)
        chi = np.einsum("sij,sj->si", cells(half_bar, a0), chi)
    return 1j * psi[:, 0] * chi[:, 0].conj() / np.einsum("si,ij,sj->s", chi.conj(), B0, psi)


def half_taylor(z: complex) -> np.ndarray:
    """Taylor coefficients in the amplitude of the cubic transfer over [0, 1/2] (as check_cell_stress.taylor)."""
    k0 = np.array([[0, 1, 0], [0, 0, 1], [-1j * z, 0, 0]], dtype=complex)

    def rhs(s: float, y: np.ndarray) -> np.ndarray:
        f = y.reshape(DEG + 1, 3, 3)
        b = bump(s)
        g = np.array([[0, 0, 0], [-b / 2, 0, 0], [0, -b / 2, 0]], dtype=complex)
        out = k0 @ f
        out[1:] += g @ f[:-1]
        return out.ravel()

    start = np.zeros((DEG + 1, 3, 3), complex)
    start[0] = np.eye(3)
    sol = solve_ivp(rhs, (0, 0.5), start.ravel(), method="DOP853", rtol=1e-12, atol=1e-14, max_step=0.02)
    return sol.y[:, -1].reshape(DEG + 1, 3, 3)


def test_residue(cheb: list[np.ndarray]) -> None:
    rng = np.random.default_rng(3)
    coef = taylor(1e-8j, "Q")
    done = 0
    while done < 4:
        left, right = rng.uniform(-1, 1, (2, 1, L))
        grid = np.linspace(-1, 1, 81)
        rows = np.repeat(right, len(grid), 0)
        rows[:, 0] = grid
        delta = second_order(cheb, np.repeat(left, len(grid), 0), rows)[0]
        hits = np.nonzero(np.sign(delta[:-1]) != np.sign(delta[1:]))[0]
        hits = [i for i in hits if abs(delta[i]) < 1 and abs(delta[i + 1]) < 1]  # not a pole of the slope
        if not hits:
            continue

        def f(a0: float, left: np.ndarray = left, right: np.ndarray = right) -> float:
            r = right.copy()
            r[0, 0] = a0
            return float(second_order(cheb, left, r)[0][0])

        right[0, 0] = brentq(f, grid[hits[0]], grid[hits[0] + 1], xtol=1e-15)
        delta, n = second_order(cheb, left, right)[:2]
        if n[0] > 300:  # a long localization length needs a smaller height; skip
            continue
        ratio = (1 / (-2j * green(coef, left, right)[0]) / 1e-8).real / n[0]
        print(f"   Delta = {delta[0]:.1e}, N = {n[0]:.4f}, D(ih)/(h N) = {ratio:.7f} (1/2 by the residue)")
        assert abs(ratio - 0.5) < 1e-4
        done += 1


def test_pathwise(cheb: list[np.ndarray]) -> None:
    rng = np.random.default_rng(5)
    s = 20000
    left, right = rng.uniform(-1, 1, (2, s, L))
    delta, n = second_order(cheb, left, right)[:2]
    absolute_errors = []
    for h in (1e-6, 1e-8):
        g = green(taylor(1j * h, "Q"), left, right).imag
        diff = np.sqrt(h) * (g - 1 / (2 * delta ** 2 + h * n))
        absolute_errors.append(np.mean(np.abs(diff)))
        print(f"   z = i {h:.0e}: sqrt(h) E Im G = {np.sqrt(h) * g.mean():.4f}, mean difference from (*) "
              f"{diff.mean():+.5f} +- {diff.std() / np.sqrt(s):.5f}, scaled mean absolute error {absolute_errors[-1]:.5f}")
        assert abs(diff.mean()) < 0.01 * np.sqrt(h) * g.mean() + 3 * diff.std() / np.sqrt(s)
    # Regression on this fixed sample, with no claimed rate in the theorem.
    assert absolute_errors[1] < absolute_errors[0]
    for e in (1e-6, 1e-8):
        g = green(taylor(e, "Q"), left, right).imag
        model = 2 * delta ** 2 / (4 * delta ** 4 + e ** 2 * n ** 2)
        diff = np.sqrt(e) * (g - model)
        print(f"   z = {e:.0e}: sqrt(E) E Im G = {np.sqrt(e) * g.mean():.4f}, mean difference from (*) "
              f"{diff.mean():+.5f} +- {diff.std() / np.sqrt(s):.5f}")
        assert abs(diff.mean()) < 0.01 * np.sqrt(e) * g.mean() + 3 * diff.std() / np.sqrt(s)


def test_constant(cheb: list[np.ndarray]) -> None:
    rng = np.random.default_rng(11)
    deltas, ns, mids, cell0s = [], [], [], []
    half = chebyshev(0.5)
    for _ in range(10):
        left, right = rng.uniform(-1, 1, (2, 20000, L))
        delta, n, u_plus, cell0 = second_order(cheb, left, right)[:4]
        y_half = np.einsum("sij,sj->si", evaluate(half, right[:, 0])[:, :4].reshape(-1, 2, 2),
                           u_plus)[:, 0] / u_plus[:, 0]
        deltas.append(delta), ns.append(n), mids.append(y_half ** 4), cell0s.append(cell0)
    delta, n, mid, cell0 = map(np.concatenate, (deltas, ns, mids, cell0s))
    eps = 0.025
    near = np.abs(delta) < eps
    k0, k_mid, k_avg = ((near * w / np.sqrt(n)).mean() / (2 * eps) for w in (1, mid, cell0))
    se = (near / np.sqrt(n)).std() / np.sqrt(len(n)) / (2 * eps)
    print(f"   {len(n)} samples, {near.sum()} with |Delta| < {eps}: density of Delta at 0 {near.mean() / (2 * eps):.3f}; "
          f"K = {k0:.4f} +- {se:.4f} at x = 0, {k_mid:.4f} at x = 1/2, {k_avg:.4f} averaged over the cell")
    print(f"   predicted: sqrt(h) E Im G(ih) -> {np.pi / np.sqrt(2) * k0:.4f} (x = 0), {np.pi / np.sqrt(2) * k_mid:.4f} "
          f"(x = 1/2); nu((-h, h)) ~ {2 * k_avg:.4f} sqrt(h); limiting rescaled density {k_avg / 2:.4f} |t|^-1/2")

    rng = np.random.default_rng(17)
    left, right = rng.uniform(-1, 1, (2, 40000, L))
    h = 1e-6
    g = green(taylor(1j * h, "Q"), left, right).imag
    boot = np.std([g[rng.integers(0, len(g), len(g))].mean() for _ in range(200)])
    print(f"   x = 0: sqrt(h) E Im G(ih) at h = 1e-6 is {np.sqrt(h) * g.mean():.4f} +- {np.sqrt(h) * boot:.4f} "
          f"(test 2: about 0.006 above the limit at this height), predicted limit {np.pi / np.sqrt(2) * k0:.4f}")
    assert abs(np.sqrt(h) * g.mean() - np.pi / np.sqrt(2) * k0) < 3 * np.sqrt(h) * boot + 0.02

    # (*) at x = 1/2, with Delta and N carried through the half cell [0, 1/2] of cell 0.
    left, right = left[:20000], right[:20000]
    m_minus, m_plus, n_minus, n_plus = second_order(cheb, left, right)[4]
    co = evaluate(half, right[:, 0])
    t = co[:, :4].reshape(-1, 2, 2)
    ym = np.einsum("sij,sj->si", t, np.stack([np.ones_like(m_minus), m_minus], -1))
    yp = np.einsum("sij,sj->si", t, np.stack([np.ones_like(m_plus), m_plus], -1))
    on_minus = quartic(co, np.stack([np.ones_like(m_minus), m_minus], -1))
    on_plus = quartic(co, np.stack([np.ones_like(m_plus), m_plus], -1))
    delta = ym[:, 1] / ym[:, 0] - yp[:, 1] / yp[:, 0]
    n = (n_minus + on_minus) / ym[:, 0] ** 4 + (n_plus - on_plus) / yp[:, 0] ** 4
    h = 1e-8
    g = green(taylor(1j * h, "Q"), left, right, half_taylor(1j * h), half_taylor(-1j * h), right[:, 0]).imag
    diff = np.sqrt(h) * (g - 1 / (2 * delta ** 2 + h * n))
    print(f"   x = 1/2, z = i 1e-08: mean difference of sqrt(h) Im G from (*) {diff.mean():+.5f} +- "
          f"{diff.std() / np.sqrt(len(g)):.5f}; median relative difference {np.median(np.abs(diff) / (np.sqrt(h) * g)):.1e}")
    assert abs(diff.mean()) < 0.01 * np.sqrt(h) * g.mean() + 3 * diff.std() / np.sqrt(len(g))


def main() -> None:
    start = time.time()
    cheb = chebyshev()
    test = np.array([-1, -0.37, 0.81, 1.0])
    err = np.abs(evaluate(cheb, test) - np.array([second_cell(a) for a in test])).max()
    print(f"Chebyshev interpolation of the second-order cell data: error {err:.1e}")
    assert err < 1e-12
    print("1. Residue at an eigenvalue of H at zero (Delta = 0 made by tuning one amplitude):")
    test_residue(cheb)
    print(f"2. The approximation (*) sample by sample, 20000 samples ({time.time() - start:.0f} s):")
    test_pathwise(cheb)
    print(f"3. The constant ({time.time() - start:.0f} s):")
    test_constant(cheb)
    print(f"ALL PASS ({time.time() - start:.0f} s)")


if __name__ == "__main__":
    main()
