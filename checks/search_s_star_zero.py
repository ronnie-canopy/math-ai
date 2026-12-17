"""Search for curves y^3 + S(z) y = T(z) of weight (3, m), m = 3n + 2, with s_* = 0 (deg S <= 2n, T monic of degree m)
that have 3n solitary real double points. A small perturbation T -> T + eps g, with g(z_i) of the sign of y_i at the double
points (z_i, y_i), opens each of them into a compact oval, so the bound 3n of Proposition 10.6 of the first paper is
attained (Question 3 there). Floating point only: a hit is certified exactly in check_s_star_zero.py (part E).

F = y^3 + S y - T is linear in the coefficients c = (s_0, ..., s_{2n}, t_0, ..., t_{m-1}). A double point (z, y) gives the
three linear equations F = F_y = F_z = 0. For fixed z_1 < ... < z_{3n} the script minimizes over the y_i the residual of
the linear least-squares problem for c (variable projection), keeps solutions with residual ~ 0, and tests whether every
point is solitary: F_zz F_yy - F_zy^2 > 0 (with F_yy = 6 y).

With --free each solution of the fixed-z problem is then moved (z_i and y_i both free) by SLSQP to maximize the smallest
normalized Hessian under the node equations (useful for n >= 3: with the z_i fixed there are 9n equations for 8n + 3
unknowns, so the solutions are isolated, and for n >= 4 there are none in general).

Usage: python search_s_star_zero.py <n> <samples> <seed> [<workers>] [--free]
(set OMP_NUM_THREADS=1 with several workers)
"""

import sys

import numpy as np
from scipy.optimize import least_squares


def system(n: int, zs: np.ndarray, ys: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    m = 3 * n + 2
    ds, dt = 2 * n + 1, m
    a_rows, b = [], []
    for zv, yv in zip(zs, ys, strict=True):
        zp_s = zv ** np.arange(ds)
        zp_t = zv ** np.arange(dt)
        dzp_s = np.r_[0.0, np.arange(1, ds) * zv ** np.arange(ds - 1)]
        dzp_t = np.r_[0.0, np.arange(1, dt) * zv ** np.arange(dt - 1)]
        a_rows.append(np.r_[yv * zp_s, -zp_t])
        b.append(-yv**3 + zv**m)
        a_rows.append(np.r_[zp_s, np.zeros(dt)])
        b.append(-3 * yv * yv)
        a_rows.append(np.r_[yv * dzp_s, -dzp_t])
        b.append(m * zv ** (m - 1))
    return np.array(a_rows), np.array(b)


def coefficients(n: int, zs: np.ndarray, ys: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    a, b = system(n, zs, ys)
    scale = np.linalg.norm(a, axis=0)
    c, *_ = np.linalg.lstsq(a / scale, b, rcond=None)
    c = c / scale
    return c, (a @ c - b) / (1 + np.abs(b))


def hessians(n: int, c: np.ndarray, zs: np.ndarray, ys: np.ndarray) -> np.ndarray:
    m = 3 * n + 2
    s = np.polynomial.Polynomial(c[: 2 * n + 1])
    t = np.polynomial.Polynomial(np.r_[c[2 * n + 1 :], 1.0])
    s1, s2, t2 = s.deriv(), s.deriv(2), t.deriv(2)
    assert t.degree() == m
    return (s2(zs) * ys - t2(zs)) * 6 * ys - s1(zs) ** 2


def one(args: tuple[int, int]) -> tuple[int, list]:
    n, seed = args
    rng = np.random.default_rng(seed)
    zs = np.sort(rng.uniform(-2.5, 2.5, 3 * n))
    y0 = rng.uniform(-3, 3, 3 * n)
    try:
        sol = least_squares(lambda yv: coefficients(n, zs, yv)[1], y0, xtol=1e-15, ftol=1e-15, gtol=1e-15, max_nfev=400)
    except (np.linalg.LinAlgError, ValueError):
        return -1, []
    ys = sol.x
    c, res = coefficients(n, zs, ys)
    if np.max(np.abs(res)) > 1e-9 or np.min(np.abs(np.diff(zs))) < 1e-3:
        return -1, []
    h = hessians(n, c, zs, ys)
    return int(np.sum(h > 1e-9 * (1 + np.abs(h).max()))), [zs.tolist(), ys.tolist(), c.tolist(), h.tolist()]


def normalized_hessians(n: int, c: np.ndarray, zs: np.ndarray, ys: np.ndarray) -> np.ndarray:
    """F_zz F_yy - F_zy^2 divided by |F_zz F_yy| + F_zy^2, in [-1, 1]."""
    s = np.polynomial.Polynomial(c[: 2 * n + 1])
    t = np.polynomial.Polynomial(np.r_[c[2 * n + 1 :], 1.0])
    fzz = s.deriv(2)(zs) * ys - t.deriv(2)(zs)
    fzy = s.deriv()(zs)
    return (6 * ys * fzz - fzy**2) / (np.abs(6 * ys * fzz) + fzy**2 + 1e-300)


def one_free(args: tuple[int, int]) -> tuple[int, list]:
    """A solution of the fixed-z problem, then SLSQP over (z, y, t): maximize t subject to the node equations and to
    normalized Hessian >= t at every point, with the z_i at least 0.05 apart. Ends with all points solitary if t > 0."""
    from scipy.optimize import minimize

    n, seed = args
    k = 3 * n
    count, data = one((n, seed))
    if count < 0:
        return -1, []
    zs, ys = np.array(data[0]), np.array(data[1])
    c = np.array(data[2])
    h0 = normalized_hessians(n, c, zs, ys)
    x0 = np.r_[zs, ys, min(h0.min(), 0.0) - 0.01]

    def eq(x: np.ndarray) -> np.ndarray:
        return coefficients(n, x[:k], x[k : 2 * k])[1]

    def ineq(x: np.ndarray) -> np.ndarray:
        cc = coefficients(n, x[:k], x[k : 2 * k])[0]
        h = normalized_hessians(n, cc, x[:k], x[k : 2 * k])
        return np.r_[h - x[-1], np.diff(x[:k]) - 0.05, 0.5 - x[-1], 3 - np.abs(x[:k])]

    try:
        sol = minimize(lambda x: -x[-1], x0, method="SLSQP",
                       constraints=[{"type": "eq", "fun": eq}, {"type": "ineq", "fun": ineq}],
                       options={"maxiter": 500, "ftol": 1e-12})
    except (np.linalg.LinAlgError, ValueError):
        return count, data
    zs, ys = sol.x[:k], sol.x[k : 2 * k]
    c, res = coefficients(n, zs, ys)
    if not np.all(np.isfinite(c)) or np.max(np.abs(res)) > 1e-9 or np.min(np.diff(zs)) < 1e-3:
        return count, data
    h = normalized_hessians(n, c, zs, ys)
    return int(np.sum(h > 1e-6)), [zs.tolist(), ys.tolist(), c.tolist(), hessians(n, c, zs, ys).tolist()]


def main() -> None:
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    n = int(args[0]) if args else 1
    samples = int(args[1]) if len(args) > 1 else 200
    seed = int(args[2]) if len(args) > 2 else 0
    workers = int(args[3]) if len(args) > 3 else 1
    func = one_free if "--free" in sys.argv else one
    jobs = [(n, seed * 10**7 + k) for k in range(samples)]
    if workers > 1:
        from multiprocessing import Pool

        with Pool(workers) as pool:
            results = pool.map(func, jobs, chunksize=1)
    else:
        results = list(map(func, jobs))
    counts = [r[0] for r in results]
    best = max(counts)
    print(f"n = {n}: {samples} samples, {sum(k >= 0 for k in counts)} converged; solitary counts",
          {k: counts.count(k) for k in sorted(set(counts))}, flush=True)
    for k, data in results:
        if k == best and data:
            print(f"solitary {k}: z = {data[0]}\n  y = {data[1]}\n  c = {data[2]}\n  hessians = {data[3]}")
            break


if __name__ == "__main__":
    main()
