"""Tests for notes/memory-near-ball.md. Floating point diagnostics, not proofs.

1. Exact second variation of c(t) at the insulated disk under z + eps z^k at fixed area, by Laplace inversion.
   It is compared with the Galerkin code of check_reflected_diffusion.py and with the many-ripple limit.
2. Least value of c(t)/c_ball(t) allowed by the inequalities already proved, by linear programming.
"""
from concurrent.futures import ProcessPoolExecutor
from itertools import pairwise

import mpmath as mp
import numpy as np
from check_reflected_diffusion import disk_modes
from scipy.optimize import brentq, linprog
from scipy.special import jv, jvp

if not __debug__:
    raise SystemExit("Enable assertions")

TIMES = [mp.mpf(10)**(mp.mpf(j) / 4 - 3) for j in range(14)]


def bessel(n, x):
    return mp.besseli(abs(n), x)


def slope(n, x):
    return (bessel(n - 1, x) + bessel(n + 1, x)) / 2


def boundary(s):
    """a(s): the solution of (Laplacian - s) v = 0 with unit normal slope in degree one, at the wall."""
    x = mp.sqrt(s)
    return bessel(1, x) / (x * slope(1, x))


def second(s, k):
    """Half the second variation of the transform of c''."""
    x = mp.sqrt(s)
    unit = 1 / (x * slope(1, x))
    up = (k - unit * x / 2 * (k * bessel(0, x) + x * slope(0, x))) / (x * slope(k, x))
    down = -unit / 2 * (k * bessel(2, x) + x * slope(2, x)) / slope(k - 2, x)
    same = -(unit * s / 4 * (2 * k * bessel(1, x) + x * slope(1, x))
             + up * x / 2 * (k * bessel(k + 1, x) + x * slope(k + 1, x))
             + down * x / 2 * (k * bessel(k - 1, x) + x * slope(k - 1, x))) / (x * slope(1, x))
    a = boundary(s)
    wall_up = unit * x / 2 * bessel(0, x) + up * bessel(k, x)
    wall_same = (same * bessel(1, x) + unit * s / 4 * bessel(1, x)
                 + up * x / 2 * bessel(k + 1, x) + down * x / 2 * bessel(k - 1, x))
    return k * wall_up + wall_same - k * a + k * ((s + 1) * a * a - 1) / 2


def response(n, s):
    """D_n(s): normal derivative over value at the wall for (Laplacian - s) v = 0 in degree n."""
    x = mp.sqrt(s)
    return x * slope(n, x) / bessel(n, x)


def closed(s, k):
    """The closed form of second(s, k) in the note."""
    a = boundary(s)
    return ((1 - a)**2 - s * a) / 2 + (k * (1 - a) - s * a)**2 / (4 * response(k, s)) \
        + ((k - 2) * (1 - a) + s * a)**2 / (4 * response(k - 2, s))


def growth(k):
    """Least slope of exp(mu t) times the second variation of c, over times on the scales 1/k^2 to 1."""
    mp.mp.dps = 36
    mu = mp.findroot(lambda y: mp.besselj(0, mp.sqrt(y)) - mp.besselj(1, mp.sqrt(y)) / mp.sqrt(y), 3.39)
    times = [mp.mpf(10)**(mp.mpf(j) / 3) / k**2 for j in range(-6, 24)]
    values = [mp.exp(mu * t) * invert(lambda s: (s + mu) * (s + 2 * closed(s, k)) / s**2 - 1, t) for t in times if t
              < 4]
    return k, min(values), mu


def invert(transform, t):
    return mp.invertlaplace(transform, t, method="talbot", degree=24)


def disk_memory(t):
    return invert(lambda s: (s / 2 - 2 + 2 * boundary(s)) / s**2, t)


def variation(k):
    """h_k(t). The spread of the image is 1/2 + eps^2 to second order after rescaling the area, for k > 2."""
    mp.mp.dps = 32
    start = 0 if k == 2 else 1
    return k, [invert(lambda s: (s * start + 2 * second(s, k)) / s**2, t) / disk_memory(t) for t in TIMES]


def ripple_limit(t):
    mp.mp.dps = 32
    return invert(lambda s: (1 - boundary(s))**2 / s**2, t) / disk_memory(t)


def ball(d, wall, n=300):
    """Gaps and squared position elements of the unit ball, or of the ball with unit first eigenvalue."""
    a = d / 2 - 1
    x = np.linspace(1e-3, np.pi * (n + 2), 60 * n)
    f = (lambda y: y * jvp(a + 1, y) - a * jv(a + 1, y)) if wall == "N" else (lambda y: jv(a + 1, y))
    v = f(x)
    z = np.array([brentq(f, x[i], x[i + 1]) for i in np.where(v[:-1] * v[1:] < 0)[0]])
    if wall == "N":
        return z * z, 2 * d * (jv(a + 2, z) / z)**2 / ((1 - ((a + 1)**2 - a * a) / z**2) * jv(a + 1, z)**2)
    x = np.linspace(max(a, 0.05), a + 6 + 2 * a**0.4, 4000)
    v = jv(a, x)
    i = np.where(v[:-1] * v[1:] < 0)[0][0]
    j = brentq(lambda y: jv(a, y), x[i], x[i + 1])
    element = 2 * j * z * jv(a + 1, j) * jv(a, z) / (z * z - j * j)**2
    return (z * z - j * j) / j**2, 4 * j * j * (element / (jv(a + 1, j) * jv(a, z)))**2


def programme(job):
    d, wall = job
    gaps, squares = ball(d, wall)
    G = gaps[0]
    levels = G * np.r_[np.geomspace(1e-3, 0.5, 60), np.linspace(0.5, 3, 700), np.geomspace(3, 1e4, 250)]
    s = G * np.r_[0, np.geomspace(1e-2, 1e3, 60)]
    family = (squares / (gaps + s[:, None])).sum(1)
    rows = np.vstack([-1 / (levels + s[:, None]) / family[:, None], 0 * levels - 1 / squares.sum(), 0 * levels + G / d])
    bounds = np.r_[-np.ones(len(s)), -1, 1]
    out = []
    for scaled in (0.1, 0.3, 1, 2, 3, 5):
        t = scaled / G
        cost = np.exp(-levels * t) / (squares * np.exp(-gaps * t)).sum()
        answer = linprog(cost, rows, bounds, [levels / d], [1], method="highs")
        assert answer.success and answer.fun < 1 + 1e-6
        out.append(answer.fun)
    return job, squares[0] / squares.sum(), out


if __name__ == "__main__":
    with ProcessPoolExecutor(6) as pool:
        programmes = pool.map(programme, [(d, w) for w in "ND" for d in (2, 3, 6)])
        limit = pool.map(ripple_limit, TIMES)
        table = dict(pool.map(variation, (400, 40, 16, 9, 8, 7, 6, 5, 4, 3, 2)))
        slopes = pool.map(growth, (300, 100, 50, 30, 20, 15, 12, 10, 9, 8, 7, 6, 5, 4, 3))
        limit = [mp.re(v) for v in limit]
        mp.mp.dps = 32
        points = (mp.mpf("0.3"), 2 + 3j, mp.mpc(-2, 5), 50)
        assert max(abs(closed(s, k) - second(s, k)) for k in (2, 3, 4, 7, 30) for s in points) < mp.mpf(10)**-27
        print("closed form agrees with the mode by mode expansion")
        rows = list(slopes)
        print("least slope of exp(mu t) delta c:", *(f"k={k}: {mp.nstr(v, 5)}" for k, v, _ in rows))
        assert all(v > mu for _, v, mu in rows)
        print("h_k at t =", *(mp.nstr(t, 3) for t in TIMES[::3]))
        for k in sorted(table):
            h = table[k]
            print(f"  k={k:3d}", *(mp.nstr(v, 7) for v in h[::3]))
            assert max(map(abs, h)) < 1e-12 if k == 2 else all(b > a for a, b in pairwise(h))
        print("  h_400/400", *(mp.nstr(v / 400, 5) for v in table[400][::3]))
        print("  limit    ", *(mp.nstr(v, 5) for v in limit[::3]))
        assert all(b > a for a, b in pairwise(limit))
        rate = [invert(lambda s: 2 * (1 - boundary(s)) / s, t) / disk_memory(t) for t in TIMES]
        rest = [mp.re(h - 400 * v - r / 2) for h, v, r in zip(table[400], limit, rate)]
        print("  400 (h_400 - 400 limit - rate/2)/(1 + t): largest",
              mp.nstr(max(400 * abs(v) / (1 + t) for v, t in zip(rest, TIMES)), 4))
        assert all(400 * abs(v) / (1 + t) < 20 for v, t in zip(rest, TIMES))
        share = 2 / (ball(2, "N")[0][0] - 1)
        print(f"  share of the first mode in -c'(0): {share:.5f}, share^3/(1 - share) = {share**3 / (1 - share):.3f} > {2 / np.e:.3f}")
        assert share**3 / (1 - share) > 2 / np.e
        t = np.array([float(v) for v in TIMES]) / np.pi

        def memory(modes):
            return np.exp(-np.outer(t, modes[0])) @ modes[1]
        for k in (3, 5, 8):
            eps = 0.01
            direct = (memory(disk_modes(((k, eps),), "N")) / memory(disk_modes((), "N")) - 1) / eps**2
            gap = max(abs(direct / np.array([float(v) for v in table[k]]) - 1))
            print(f"  Galerkin at eps = 0.01, k={k}: largest relative difference {gap:.4f}")
            assert gap < 0.02
        print("least c/c_ball allowed by the proved inequalities, at gap * t = 0.1, 0.3, 1, 2, 3, 5")
        for (d, wall), share, out in programmes:
            print(f"  {wall} d={d}  share of first mode {share:.4f} ", *(f"{v:.4f}" for v in out))
    print("PASS")
