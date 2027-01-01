"""Tests for notes/large-shakes.md. Floating point diagnostics, not proofs.

1. The force condition (Force) of the heat draft on an interval, over all times and forces.
2. A disk carried around a circle: cost against the support function bound, the Airy bound and the next term.
3. Disk against rectangles of the same area carried around the same circle.
4. The taut string bound for an interval, up to high frequency, with a scheme that keeps every number positive.
"""
from concurrent.futures import ProcessPoolExecutor

import numpy as np
from scipy.optimize import brentq
from scipy.special import ai_zeros, jn_zeros, jv

if not __debug__:
    raise SystemExit("Enable assertions")
AIRY = -ai_zeros(1)[0][0]


def interval(size):
    """Dirichlet energies and position matrix (from the midpoint) on the unit interval."""
    k = np.arange(1, size + 1)
    diff, add = k[:, None] - k[None, :], k[:, None] + k[None, :]
    X = np.where(diff % 2 == 0, 0, 2 / (np.pi * add)**2 - 2 / (np.pi * np.where(diff == 0, 1, diff))**2)
    return (np.pi * k)**2, X


def force():
    """Largest value of (g^2/2) * second derivative of p_t(q). The conjecture is that it is at most one."""
    E0, X = interval(90)
    g, best = 3 * np.pi**2, (0, 0, 0)
    for q in (0, 1, 3, 10, 20, 30, 50, 80, 120, 200, 300, 500, 1000):
        E, U = np.linalg.eigh(np.diag(E0) - q * X)
        B = U.T @ X @ U
        gap = E[None, :] - E[:, None]
        for t in np.geomspace(0.002, 3, 60):
            r = np.exp(-t * (E - E[0]))
            r /= r.sum()
            integral = np.where(gap == 0, t * r[:, None], (r[:, None] - r[None, :]) / np.where(gap == 0, 1, gap))
            value = ((B**2 * integral).sum() - t * (r @ np.diag(B))**2) * g**2 / 2
            best = max(best, (value, q, t))
    assert best[0] < 1
    return best


def disk(top=13, radial=20):
    r, w = np.polynomial.legendre.leggauss(200)
    r = (r + 1) / 2
    w = w / 2 * r
    zeros = [jn_zeros(m, radial) for m in range(top + 1)]
    waves = [np.array([np.sqrt(2) * jv(m, z * r) / abs(jv(m + 1, z)) for z in zeros[m]]) for m in range(top + 1)]
    spins = np.repeat(np.arange(-top, top + 1), radial)
    E = np.concatenate([zeros[abs(m)]**2 for m in range(-top, top + 1)])
    X = np.zeros((len(E), len(E)))
    for m in range(-top, top):
        i, j = (m + top) * radial, (m + 1 + top) * radial
        block = (waves[abs(m)] * w * r) @ waves[abs(m + 1)].T / 2
        X[i:i + radial, j:j + radial] = block
        X[j:j + radial, i:i + radial] = block.T
    return E, spins, X


def disk_saving(data, nu, a):
    """Free action minus cost, per unit time, for the unit disk.
    In the rotating frame the problem does not depend on time."""
    E, spins, X = data
    return E.min() - np.linalg.eigvals(np.diag(E + 1j * nu * spins) - a * nu**2 / 2 * X).real.min()


def interval_saving(length, nu, a, size=30, steps=900):
    """Free action minus cost, per unit time, for an interval shaken by a sin(nu s)."""
    nu, a = nu * length**2, a / length
    E, X = interval(size)
    ev, U = np.linalg.eigh(X)
    t = 2 * np.pi / nu
    A = np.exp(-t / steps * (E - E[0]) / 2)[:, None] * U
    M, scale = np.eye(size), 0.0
    for f in -nu**2 * a * np.sin(2 * np.pi * (np.arange(steps) + 0.5) / steps):
        M = M @ (A * np.exp(t / steps * f * ev / 2)) @ A.T
        m = abs(M).max()
        M, scale = M / m, scale + np.log(m)
    return (np.log(abs(np.linalg.eigvals(M)).max()) + scale) / t / length**2


def circle():
    big, small = disk(), disk(9, 14)
    rows = []
    for nu in (2.0, 8.0):
        for a in (0.05, 0.5, 2, 10, 40):
            q = a * nu**2 / 2
            if q > 700:
                continue
            saving = disk_saving(big, nu, a)
            assert abs(saving - disk_saving(small, nu, a)) < 2e-3 * (1 + abs(saving))
            free, ground = a**2 * nu**2 / 4, big[0].min()
            support = q
            airy = q - AIRY * q**(2 / 3) + ground
            assert -1e-9 < saving <= min(support, airy) + 1e-9
            g = 3 * np.pi**2 / 4      # the string for the disk runs on a circle of radius a - 1
            lower = (nu * max(a - 1, 0))**2 / 4 + (nu * min(a, 1))**2 / 4 * g**2 / (g**2 + nu**2)
            assert free - saving > lower
            rows.append((nu, a, 1 - saving / free, airy - saving, np.sqrt(q / 2)))
    return rows


def taut(a, half):
    """min of the mean of |h'|^2 / 4 over paths with |h - a sin s| <= half.
    The slope a cos s is clipped at a level m."""
    if a <= half:
        return 0.0
    m = brentq(lambda v: np.sqrt(a * a - v * v) - v * np.arccos(v / a) - half, 0, a)
    angle = np.arccos(m / a)
    return (m * m * angle + a * a * ((np.pi / 2 - angle) / 2 - np.sin(2 * angle) / 4)) / (2 * np.pi)


def positive_rate(a, nu, n):
    """Growth rate of the killed heat flow in (b, b+1), b = a sin(nu s).
    Gaussian steps with exact crossing factors for each wall."""
    h = 1 / n
    y = (np.arange(n) + 0.5) * h
    period = 2 * np.pi / nu
    steps = int(np.ceil(period / (8 * h * h)))
    dt = period / steps
    b = a * np.sin(2 * np.pi * np.arange(steps + 1) / steps)
    walls = (1 - np.exp(-np.outer(y, y) / dt)) * (1 - np.exp(-np.outer(1 - y, 1 - y) / dt))
    walls *= h / np.sqrt(4 * np.pi * dt)
    delta = y[:, None] - y[None, :]
    maps = [walls * np.exp(-(delta + b[j + 1] - b[j])**2 / (4 * dt)) for j in range(steps)]
    v, old = np.ones(n), np.inf
    for _ in range(400):
        total = 0.0
        for K in maps:
            v = K @ v
            c = v.max()
            v, total = v / c, total + np.log(c)
        if abs(total - old) < 1e-7 * (1 + abs(total)):
            break
        old = total
    return -total / period


def string_case(case):
    a, nu = case
    fine, coarse = positive_rate(a, nu, 200), positive_rate(a, nu, 140)
    return a, nu, fine - np.pi**2, abs(fine - coarse), taut(a, 0.5) * nu**2


def string():
    cases = [(a, nu) for a in (0.3, 0.5, 0.55, 0.7, 1.0, 2.0) for nu in (5.0, 30.0, 100.0, 300.0)]
    with ProcessPoolExecutor(6) as pool:
        rows = list(pool.map(string_case, cases))
    g = 3 * np.pi**2
    for a, nu, cost, change, tight in rows:
        rest = min(a, 0.5)
        oscillator = (rest * nu)**2 / 8 * g**2 / (g**2 + nu**2)
        assert cost + 5 * change > max(tight, (a * nu)**2 / 8 * g**2 / (g**2 + nu**2)), (a, nu, cost, change, tight)
        assert a > 0.5 or cost + 5 * change > oscillator
        # in one dimension b - h is not a pure sine, so string + oscillator is tested only on the disk
    return rows


def isoperimetric():
    data, R = disk(), 1 / np.sqrt(np.pi)
    least = (np.inf,)
    for nu in (3.0, 10.0, 30.0, 80.0, 200.0):
        for a in (0.02, 0.1, 0.3, 1.0, 3.0):
            q = a * nu**2 / 2
            if q * R**3 > 400:
                continue
            round_ = disk_saving(data, nu * R**2, a / R) / R**2
            for ratio in (1.0, 1.3, 2.0, 4.0):
                L = np.sqrt(ratio)
                box = interval_saving(L, nu, a) + interval_saving(1 / L, nu, a)
                least = min(least, (box / round_, nu, a, ratio))
    return least


if __name__ == "__main__":
    print("force condition on an interval: largest ratio {:.4f} at force {}, time {:.2f}".format(*force()))
    print("disk on a circle: nu, radius, cost / free action, gap to the Airy bound, sqrt(q/2R)")
    for row in circle():
        print("  {:g} {:5g}  {:.4f}  {:8.3f}  {:7.3f}".format(*row))
    print("interval shaken by a sin(nu s): a, nu, cost / nu^2, mesh change / nu^2, string / nu^2")
    for a, nu, cost, change, tight in string():
        print(f"  {a:g} {nu:4g}  {cost / nu**2:.5f}  {change / nu**2:.5f}  {tight / nu**2:.5f}")
    print("rectangle saving / disk saving at equal area: smallest {:.4f} at nu {}, a {}, aspect {}".format(
        *isoperimetric()))
    print("PASS")
