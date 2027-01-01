"""First correction to the critical fast-motion rate. Floating point diagnostics, not proofs.

Interval of length L with center (L/2) cos(nu t). Put Lam = L sqrt(nu) and eps = Lam**(-1/3).
Limit (Codex): mu/nu -> -log(norm K_0)/pi with K_0(x, y) = exp(-(x+y)^2/(4 pi))/(2 pi) on x, y > 0.
Next term: phi(0)^2/pi * ell * eps, phi the unit top eigenfunction of K_0 and ell = E max(sqrt(2) W(s) - s^2/4)
over all real s, which is twice E max(W(t) - t^2/2) by Brownian scaling.
"""
from concurrent.futures import ProcessPoolExecutor

import numpy as np
from scipy.linalg import solve_banded

if not __debug__:
    raise SystemExit("Enable assertions")


def hankel(c=0.0, n=120, top=16.0):
    x, w = np.polynomial.legendre.leggauss(n)
    x, w = top * (x + 1) / 2, top * w / 2
    root = np.sqrt(w)
    K = np.exp(-(x[:, None] + x + 2 * c)**2 / (4 * np.pi)) / (2 * np.pi)
    value, vector = np.linalg.eigh(root[:, None] * K * root)
    norm = value[-1]
    at_zero = (np.exp(-(x + 2 * c)**2 / (4 * np.pi)) / (2 * np.pi)) @ (root * vector[:, -1]) / norm
    return norm, at_zero**2


def steps(end, n):
    t = end * (np.arange(n + 1) / n)**2
    return np.diff(t), (t[1:] + t[:-1]) / 2


def push(u, h, end, n, speed, backward=False, far=0.0):
    """Killed heat flow behind a wall that recedes at the given speed, in the frame of the wall.

    Forward solves u' = u_yy - speed u_y. Backward solves the adjoint from the end to time zero.
    Both have u = 0 at the wall. The first four steps are implicit Euler, then Crank-Nicolson.
    """
    todo = list(zip(*steps(end, n)))
    for i, (dt, mid) in enumerate(reversed(todo) if backward else todo):
        drift = speed(mid) if backward else -speed(mid)
        a, b = 1 / h**2, drift / (2 * h)
        new = 1.0 if i < 4 else 0.5
        old = 1 - new
        right = (1 - 2 * a * dt * old) * u
        right[1:] += dt * old * (a - b) * u[:-1]
        right[:-1] += dt * old * (a + b) * u[1:]
        right[-1] += dt * (a + b) * far
        left = np.empty((3, len(u)))
        left[0], left[1], left[2] = -dt * new * (a + b), 1 + 2 * a * dt * new, -dt * new * (a - b)
        u = solve_banded((1, 1), left, right)
    return u


def expected_max(n, h):
    """E max(sqrt(2) W(s) - s^2/4) over s > 0 and over all real s, from the chance of never being caught."""
    y = h * np.arange(1, int(25 / h))
    survive = push(np.ones_like(y), h, 14.0, n, lambda s: s / 2, backward=True, far=1.0)
    return np.array([h * (0.5 + (1 - survive**power).sum()) for power in (1, 2)])


def rate(job):
    """mu/nu from both wall layers, joined by the free kernel. The far walls are Lam away and are ignored."""
    lam, h_scaled, n = job
    eps = lam**(-1 / 3)
    end = 12 * eps**2

    def speed(t):
        return lam / 2 * np.sin(t)
    wall = -lam / 2 * (1 - np.cos(end))
    h = h_scaled * eps
    y = h * np.arange(1, int((9 - wall) / h))
    x = y + wall
    free = np.pi - 2 * end
    pick = np.linspace(0, len(x) - 1, min(len(x), 1500)).astype(int)
    grid = x[pick]
    weight = np.gradient(grid)
    G = np.exp(-(grid[:, None] + grid)**2 / (4 * free)) / np.sqrt(4 * np.pi * free)
    u, value = np.exp(-y**2 / (4 * np.pi)), 0
    for _ in range(12):
        u /= np.sqrt(h * u @ u)
        a = push(u, h, end, n, speed)
        smooth = np.interp(x, grid, G @ (weight * a[pick]))
        new = push(smooth, h, end, n, speed, backward=True)
        value = h * u @ new
        u = new
    return lam, h_scaled, -np.log(value) / np.pi


if __name__ == "__main__":
    norm, edge = hankel()
    assert abs(norm - hankel(n=200, top=20)[0]) < 1e-12
    d = 1e-4
    slope = -(np.log(hankel(d)[0]) - np.log(hankel(-d)[0])) / (2 * d) / np.pi
    assert abs(slope - edge / np.pi) < 1e-7
    limit = -np.log(norm) / np.pi
    big, small = expected_max(1500, 0.04), expected_max(3000, 0.02)
    one, two = (small + (small - big) / 3) / 2
    slope *= 2 * two
    print(f"norm {norm:.10f}  limit {limit:.10f}")
    print(f"E max(W - t^2/2): t > 0 {one:.6f}, all t {two:.6f}; slope {slope:.6f}")
    assert abs(one - 0.695528) < 2e-5 and abs(two - 0.996193) < 2e-5
    sizes = (1e2, np.sqrt(19200), 1e3, 1e4, 1e5, 1e6)
    jobs = [(lam, h, n) for lam in sizes for h, n in ((0.1, 300), (0.05, 600))]
    with ProcessPoolExecutor(5) as pool:
        out = {(a, b): c for a, b, c in pool.map(rate, jobs)}
    print("Lam, mu/nu on two meshes, two-term formula, remainder / eps^2")
    for lam in sizes:
        a, b, eps = out[lam, 0.1], out[lam, 0.05], lam**(-1 / 3)
        left = (b - limit - slope * eps) / eps**2
        print(f"  {lam:10.1f} {a:.6f} {b:.6f}  {limit + slope * eps:.6f}  {left:.4f}")
        assert abs(a - b) < 1e-3 and 0.2 < left < 0.45
    print("PASS")
