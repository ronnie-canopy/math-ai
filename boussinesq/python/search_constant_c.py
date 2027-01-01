"""Search for the best constant of Theorem I.4.5: can periodic coefficients break part (i) above 1.9499 M^3?

Theorem I.4.5(i) needs, at real lam with |lam| >= C M^3, the splitting into three lines with the rate
mu = (sqrt3/4)|lam|^(1/3): one solution decays at -infinity at rate >= mu, one at +infinity, one in between. For
periodic coefficients with period L, (i) fails at lam exactly when the largest Floquet multiplier has
log|rho_max| / L < mu (or log|rho_min| / L > -mu); that includes the case of three multipliers of modulus one.
Constant coefficients (exact, check_constant_c.py part E): the worst case is q_1 = 1, p = -1 (M = 1), where the upper transition
is at lam = 1.94986...; the multiplicity-three bound 1 + 2/(3 sqrt3) = 1.3849 is lower.

The quantity sup{|lam| : (i) fails} / M^3 is invariant under the dilation x -> x/s (q_1 -> s^2 q_1, p -> s^3 p,
lam -> s^3 lam, M -> s M), so the period can be fixed to 2 pi and no constraint is needed: we maximize
    Lambda(q_1, p) = sup{|lam| : (i) fails} / M^3,   M = max(|q_1|_inf^(1/2), (|q_1'|_inf + |p|_inf)^(1/3)),
over trigonometric polynomials of degree K (differential evolution, started at the constant corner).
We estimate M on a spatial grid and look for failures on a grid of |lam| / M^3 from 4.45 down to 1.2 (step 0.05), both signs, then refined by bisection.

Usage: python search_constant_c.py K [maxiter]      (on the Mac mini: OMP_NUM_THREADS=1, about 10 workers)
       python search_constant_c.py --corner          (100 random directions of perturbation of the corner, K = 3, at
                                                      sizes 0.3, 0.1, 0.03, 0.01: every one lowers Lambda; 30 s)
Results (2026-12-17, Mac mini, 7 workers, 40 generations): differential evolution stays at the corner,
Lambda = 1.94986, for K = 1, 2, 3 (254 s, 642 s, 1189 s). The corner test: largest Lambda 1.384, 1.721, 1.876, 1.925 at the four sizes, so the
sample suggests a strict local maximum. Lambda drops about linearly with the size of the perturbation.
"""

import os
import sys
import time

import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import differential_evolution

ROOT3 = np.sqrt(3.0)
L = 2 * np.pi
GRID = 512
XS = np.linspace(0, L, GRID, endpoint=False)


def unpack(theta: np.ndarray, k: int):
    a = theta[: 2 * k + 1]
    c = theta[2 * k + 1:]

    def series(coef, x):
        out = coef[0] + 0 * x
        for j in range(1, k + 1):
            out = out + coef[2 * j - 1] * np.cos(j * x) + coef[2 * j] * np.sin(j * x)
        return out

    def dseries(coef, x):
        out = 0 * x
        for j in range(1, k + 1):
            out = out - j * coef[2 * j - 1] * np.sin(j * x) + j * coef[2 * j] * np.cos(j * x)
        return out

    return (lambda x: series(a, x)), (lambda x: dseries(a, x)), (lambda x: series(c, x))


def m_size(q1, dq1, p) -> float:
    return max(np.max(np.abs(q1(XS))) ** 0.5, (np.max(np.abs(dq1(XS))) + np.max(np.abs(p(XS)))) ** (1 / 3))


def gap(lam: float, q1, dq1, p) -> float:
    """min(log|rho_max|, -log|rho_min|) / L - mu; (i) fails where this is negative.

    |rho_min| is taken as 1/|largest eigenvalue of the inverse monodromy|, which is obtained by integrating from L back
    to 0. Taking it from the eigenvalues of the forward monodromy loses it to round-off once the largest multiplier is
    near 1e10 (2026-12-19: a K = 4 run reported the spurious value 4.45, the top of the grid; forward moduli
    6.1e10, 6.6e-6, 1.0 with product 4e5 instead of 1, while both rates were 3.95 against mu = 1.98)."""
    def rhs(x, y):
        m = y.reshape(3, 3)
        a = np.array([[0, 1, 0], [0, 0, 1], [-1j * lam - 1j * p(x) - 0.5 * dq1(x), -q1(x), 0]], dtype=complex)
        return (a @ m).ravel()

    def largest_log_modulus(span) -> float:
        s = solve_ivp(rhs, span, np.eye(3, dtype=complex).ravel(), rtol=1e-10, atol=1e-12, method="DOP853")
        if not s.success or s.t[-1] != span[1]:
            raise RuntimeError(f"incomplete monodromy at {lam} on {span}: {s.message}")
        radius = np.abs(np.linalg.eigvals(s.y[:, -1].reshape(3, 3))).max()
        if not np.isfinite(radius) or radius <= 0:
            raise ArithmeticError(f"invalid spectral radius at {lam} on {span}")
        return float(np.log(radius))

    rate = min(largest_log_modulus((0, L)), largest_log_modulus((L, 0))) / L
    return rate - ROOT3 / 4 * abs(lam) ** (1 / 3)


def threshold(theta: np.ndarray, k: int) -> float:
    q1, dq1, p = unpack(theta, k)
    m = m_size(q1, dq1, p)
    if m < 1e-6:
        return 0.0
    best = 0.0
    for sign in (1, -1):
        grid = np.arange(4.45, 1.2, -0.05)
        prev = None
        for t in grid:
            # The second sign can improve best within the same mesh cell.
            if prev is not None and prev <= best:
                break
            if gap(sign * t * m**3, q1, dq1, p) < 0:
                if prev is None:
                    print(f"  warning: numerical gap < 0 at grid ceiling 4.45 M^3 (sign {sign}). "
                          f"Recheck M and both rates for theta = {list(theta)}", flush=True)
                    best = t
                    break
                lo, hi = t, prev
                for _ in range(20):
                    mid = 0.5 * (lo + hi)
                    if gap(sign * mid * m**3, q1, dq1, p) < 0:
                        lo = mid
                    else:
                        hi = mid
                best = max(best, lo)
                break
            prev = t
    return best


def objective(theta: np.ndarray, k: int) -> float:
    return -threshold(theta, k)


def _corner_item(item) -> float:
    k, size, d = item
    corner = np.zeros(2 * (2 * k + 1))
    corner[0], corner[2 * k + 1] = 1.0, -1.0
    return threshold(corner + size * d, k)


def corner_test(k: int = 3, n_dirs: int = 100) -> None:
    from parallel import pmap

    rng = np.random.default_rng(5)
    dirs = rng.normal(size=(n_dirs, 2 * (2 * k + 1)))
    dirs /= np.linalg.norm(dirs, axis=1)[:, None]
    sizes = (0.3, 0.1, 0.03, 0.01)
    vals = pmap(_corner_item, [(k, sz, d) for sz in sizes for d in dirs])
    for j, sz in enumerate(sizes):
        v = vals[j * n_dirs:(j + 1) * n_dirs]
        print(f"perturbation size {sz}: Lambda in [{v.min():.4f}, {v.max():.4f}]")
        assert v.max() < 1.94986
    print("every perturbation of the corner lowers Lambda")


def main() -> None:
    if "--corner" in sys.argv:
        corner_test()
        return
    k = int(sys.argv[1]) if len(sys.argv) > 1 else 1
    maxiter = int(sys.argv[2]) if len(sys.argv) > 2 else 30
    n = 2 * (2 * k + 1)
    corner = np.zeros(n)
    corner[0], corner[2 * k + 1] = 1.0, -1.0
    t0 = time.time()
    print(f"constant corner q_1 = 1, p = -1: Lambda = {threshold(corner, k):.5f}", flush=True)
    bounds = [(-1.5, 1.5)] * n
    rng = np.random.default_rng(1)
    init = rng.uniform(-1.5, 1.5, size=(15 * n, n))
    init[0] = corner
    res = differential_evolution(objective, bounds, args=(k,), init=init, maxiter=maxiter, tol=1e-6, seed=1,
                                 workers=int(os.environ.get("WORKERS", "10")), updating="deferred", polish=False,
                                 callback=lambda xk, convergence=None: print(
                                     f"  {time.time() - t0:7.0f} s: best Lambda so far {threshold(xk, k):.5f}",
                                     flush=True))
    q1, dq1, p = unpack(res.x, k)
    print(f"K = {k}: best Lambda = {-res.fun:.5f} at theta = {np.array2string(res.x, precision=4)}; "
          f"M = {m_size(q1, dq1, p):.4f}; {time.time() - t0:.0f} s")


if __name__ == "__main__":
    main()
