"""Tests for notes/moving-traps.md. Floating point diagnostics, not proofs.

1. Hoelder for time-ordered traces: log Z of a moving system <= time average of the static log Z.
2. A shaken trap: 0 <= log(Z / Z_moving) <= the variational cost, on a periodic grid.
3. The oscillator, where the upper bound in 2 is an equality.
4. Slow or small shaking: second-order cost from the transition spectrum, against the direct product.
   Lower bound by the smallest transition energy.
5. Convex traps, large shakes: the cost lies between two oscillator costs. Then the same question for a box.
6. Convex domains, long times: cost per period >= int b'^2/4 - D^4/(16 pi^4) int b''^2, shakes of any size.
7. The transition measure of a triangle: mass one, mean 4 lambda_1/d after averaging over directions.
8. Born-Oppenheimer: true Z <= Z of nuclei moving on the electronic free energy surface.
"""
from functools import partial

import numpy as np
from scipy.linalg import eigh, expm

if not __debug__:
    raise SystemExit("Enable assertions")
rng = np.random.default_rng(77)


def heat(n, h, t):
    """exp(t Laplacian) on a periodic grid, by the exact Fourier multiplier, with k^2 as symbol."""
    k = 2 * np.pi * np.fft.fftfreq(n, h)
    return np.fft.ifft(np.exp(-t * k**2)[:, None] * np.fft.fft(np.eye(n), axis=0), axis=0).real


def log_trace(heat_step, weights):
    """log Tr of the ordered product of heat_step * diag(w_j)."""
    M, scale = np.eye(len(heat_step)), 0.0
    for w in weights:
        M = M @ (heat_step * w)
        s = np.abs(M).max()
        M, scale = M / s, scale + np.log(s)
    return np.log(np.trace(M)) + scale


def static(heat_step, w, steps):
    r = np.sqrt(w)
    e = np.linalg.eigvalsh(r[:, None] * heat_step * r)
    e = np.clip(e, 0, None)
    return steps * np.log(e.max()) + np.log(np.sum((e / e.max())**steps))


def moving(cases=40, n=160, length=16.0, steps=48):
    h = length / n
    x = (np.arange(n) - n / 2) * h
    s = np.arange(steps) / steps
    slack_holder = slack_low = slack_high = np.inf
    for case in range(cases):
        t = np.exp(rng.uniform(-1.5, 1.5))
        P = heat(n, h, t / steps)
        # different potentials at different times, some with hard walls
        c = rng.normal(size=(3, 3))
        W = [2 * np.cos(x + c[0, 0] + 3 * np.sin(2 * np.pi * u)) * c[0, 1]
             + 0.1 * x**2 * (1 + 0.8 * np.sin(2 * np.pi * u + c[1, 0]))
             for u in s]
        w = [np.exp(-t / steps * v) for v in W]
        if case % 2:
            w = [np.where(abs(x - 1.5 * np.sin(2 * np.pi * u)) < 2 + np.cos(4 * np.pi * u + c[2, 0]), q, 0)
                 for q, u in zip(w, s)]
        slack_holder = min(slack_holder, np.mean([static(P, q, steps) for q in w]) - log_trace(P, w))
        # one shape, translated by whole grid steps along a loop;
        # the discrete free action is exact for the grid kernel at small steps
        base = 0.3 * (x**2 - 2)**2 / (1 + case % 4) + c[1, 1] * np.sin(2 * x)
        shift = np.rint(rng.uniform(0.3, 1.8) * np.sin(2 * np.pi * s + c[1, 2]) / h).astype(int)
        q = np.exp(-t / steps * base)
        lz, lm = static(P, q, steps), log_trace(P, [np.roll(q, k) for k in shift])
        b = shift * h
        action = np.sum((np.roll(b, -1) - b)**2) * steps / (4 * t)
        slack_low = min(slack_low, lz - lm)
        slack_high = min(slack_high, action - (lz - lm))
    assert min(slack_holder, slack_low, slack_high) > -1e-7
    return slack_holder, slack_low, slack_high


def oscillator():
    """H = -d^2/dx^2 + x^2 displaced by a sin(nu s). The cost is (t a^2/2) (nu^2/4)/(1+nu^2/4)."""
    worst = 0
    for t in (0.7, 2.0):
        for a in (0.3, 1.0):
            err = []
            for steps in (40, 80):
                n, length = 220, 20.0
                h = length / n
                x = (np.arange(n) - n / 2) * h
                s = np.arange(steps) / steps
                P = heat(n, h, t / steps)
                w = [np.exp(-t / steps * (x - a * np.sin(2 * np.pi * u))**2) for u in s]
                cost = static(P, np.exp(-t / steps * x**2), steps) - log_trace(P, w)
                nu = 2 * np.pi / t
                exact = t * a**2 / 2 * (nu**2 / 4) / (1 + nu**2 / 4)
                err.append(abs(cost / exact - 1))
            assert err[1] < 0.35 * err[0] + 1e-9
            worst = max(worst, err[1])
    return worst


def response():
    """Cost of a small shake a sin(nu s) divided by the free cost, for several one-dimensional traps."""
    worst, share = 0, []
    n, length = 240, 16.0
    h = length / n
    x = (np.arange(n) - n / 2) * h
    k = 2 * np.pi * np.fft.fftfreq(n, h)
    F = np.fft.fft(np.eye(n), axis=0)
    K = np.fft.ifft((k**2)[:, None] * F, axis=0).real
    shapes = {"double well": lambda y: 0.5 * (y**2 - 2.5)**2,
              "tilted": lambda y: 0.2 * y**4 + 1.5 * np.sin(1.3 * y) + y,
              "square-like": lambda y: (y / 2.2)**12}
    for V in shapes.values():
        for t in (1.0, 6.0):
            E, U = np.linalg.eigh(K + np.diag(np.minimum(V(x), 400)))
            rho = np.exp(-t * (E - E[0]))
            rho /= rho.sum()
            X = U.T @ (x[:, None] * U)
            gap = E[None, :] - E[:, None]
            # mu: weight (rho_n - rho_m) gap |x_nm|^2 / 2 summed over ordered pairs; the sum rule makes it total one
            mu = (rho[:, None] - rho[None, :]) * gap * X**2 / 2
            keep = rho > 1e-13
            total = 2 * mu[keep][:, ~keep].sum() + mu[np.ix_(keep, keep)].sum()
            assert abs(total - 1) < 1e-6, total
            nu, a = 2 * np.pi / t, 0.02
            R = (mu * gap**2 / (gap**2 + nu**2)).sum()
            smallest = np.diff(E[keep]).min()
            assert smallest**2 / (smallest**2 + nu**2) <= R <= 1
            values = []
            for steps in (100, 200):
                P = heat(n, h, t / steps)
                w = [np.exp(-t / steps * np.minimum(V(x - a * np.sin(nu * t * j / steps)), 400)) for j in range(steps)]
                cost = static(P, np.exp(-t / steps * np.minimum(V(x), 400)), steps) - log_trace(P, w)
                values.append(cost / (nu**2 * a**2 * t / 8))
            limit = (4 * values[1] - values[0]) / 3
            worst = max(worst, abs(limit / R - 1))
            share.append(round(float(R), 3))
    assert worst < 0.02, worst
    return worst, share


def oscillator_cost(b, t, omega):
    """min over h of int |h'|^2/4 + omega^2 |h-b|^2, one Fourier mode at a time."""
    c = np.fft.fft(b) / len(b)
    q = (2 * np.pi * np.fft.fftfreq(len(b), t / len(b)))**2 / 4
    return t * np.sum(q * omega**2 / (q + omega**2) * abs(c)**2)


def tilted_well(om, A, k, shift, y):
    return om**2 * y**2 + A * np.logaddexp(k * (y - shift), -k * (y - shift)) + 0.3 * y


def convex(cases=60, steps=160):
    n, length = 300, 20.0
    h = length / n
    x = (np.arange(n) - n / 2) * h
    low = high = np.inf
    for case in range(cases):
        t = np.exp(rng.uniform(-1, 2))
        u = np.arange(steps) / steps
        c = rng.normal(size=(2, 3)) * rng.uniform(0.2, 1.2) / np.arange(1, 4)
        b = sum(c[0, j] * np.sin(2 * np.pi * (j + 1) * u) + c[1, j] * np.cos(2 * np.pi * (j + 1) * u) for j in range(3))
        P = heat(n, h, t / steps)
        # W'' = 2 om^2 + A k^2 sech^2 terms, so it lies between 2 om^2 and 2 Om^2; not symmetric
        om, A, k, shift = rng.uniform(0.4, 1), rng.uniform(0.5, 4), rng.uniform(0.5, 2), rng.normal()
        W = partial(tilted_well, om, A, k, shift)
        Om = np.sqrt(om**2 + A * k**2 / 2)
        cost = static(P, np.exp(-t / steps * (W(x) - W(x).min())), steps) - log_trace(
            P, [np.exp(-t / steps * (W(x - y) - W(x).min())) for y in b])
        low = min(low, cost / oscillator_cost(b, t, om))
        high = min(high, oscillator_cost(b, t, Om) / cost)
    assert low > 1 - 1e-3 and high > 1 - 1e-3, (low, high)
    return low, high


def box_cost(c, t, size, steps):
    """Unit interval shaken by b. In the frame of the walls: factor exp(-int b'^2/4), potential -b'' y / 2,
    sine basis."""
    k = np.arange(1, size + 1)
    E = (np.pi * k)**2
    diff, add = k[:, None] - k[None, :], k[:, None] + k[None, :]
    X = np.where(diff % 2 == 0, 0, 2 / (np.pi * add)**2 - 2 / (np.pi * np.where(diff == 0, 1, diff))**2)
    ev, U = np.linalg.eigh(X)
    s = (np.arange(steps) + 0.5) / steps
    nu = 2 * np.pi * np.arange(1, c.shape[1] + 1) / t
    b2 = -(nu**2 * (c[0] * np.sin(t * s[:, None] * nu) + c[1] * np.cos(t * s[:, None] * nu))).sum(1)
    A = np.exp(-t / steps * (E - E[0]) / 2)[:, None] * U
    M, scale = np.eye(size), 0.0
    for f in b2:
        M = M @ (A * np.exp(t / steps * f * ev / 2)) @ A.T
        m = abs(M).max()
        M, scale = M / m, scale + np.log(m)
    trace = np.trace(M)
    power, om = (c**2).sum(0), 1.5 * np.pi**2
    osc = t / 2 * np.sum(nu**2 / 4 * om**2 / (nu**2 / 4 + om**2) * power)
    if trace <= 0:
        return np.nan, osc
    return (nu**2 * power).sum() * t / 8 - np.log(trace) - scale + np.log(np.exp(-t * (E - E[0])).sum()), osc


def slow_shakes(cases=60):
    """Unit interval, one period, spectral radius of the period map.
    Returns the smallest slack relative to the free cost."""
    k = np.arange(1, 41)
    E = (np.pi * k)**2
    diff, add = k[:, None] - k[None, :], k[:, None] + k[None, :]
    X = np.where(diff % 2 == 0, 0, 2 / (np.pi * add)**2 - 2 / (np.pi * np.where(diff == 0, 1, diff))**2)
    ev, U = np.linalg.eigh(X)
    slack, useful, largest = np.inf, 0, 0
    for _ in range(cases):
        t = np.exp(rng.uniform(-0.8, 1.2))
        nu = 2 * np.pi * np.arange(1, 3) / t
        c = rng.normal(size=(2, 2)) * np.exp(rng.uniform(-2, 1)) * [1, 0.2]
        steps = 1200
        s = t * (np.arange(steps) + 0.5) / steps
        b2 = -(nu**2 * (c[0] * np.sin(s[:, None] * nu) + c[1] * np.cos(s[:, None] * nu))).sum(1)
        A = np.exp(-t / steps * (E - E[0]) / 2)[:, None] * U
        M, scale = np.eye(40), 0.0
        for f in b2:
            M = M @ (A * np.exp(t / steps * f * ev / 2)) @ A.T
            m = abs(M).max()
            M, scale = M / m, scale + np.log(m)
        power = (c**2).sum(0) * t / 2
        free = (nu**2 * power).sum() / 4
        cost = free - scale - np.log(abs(np.linalg.eigvals(M)).max())
        bound = free - (nu**4 * power).sum() / (16 * np.pi**4)
        slack = min(slack, (cost - bound) / free)
        if bound > 0:
            useful += 1
            largest = max(largest, np.sqrt((c**2).sum()))
    assert slack > -1e-5
    return slack, useful, largest


def triangle(tops=(20, 40, 80), grid=300):
    """Triangle 0 < y < x < pi. Eigenfunctions sin(mx)sin(ny) - sin(nx)sin(my), eigenvalues m^2 + n^2."""
    z, w = np.polynomial.legendre.leggauss(grid)
    q = (z + 1) / 2
    x = np.pi * q[:, None] * np.ones(grid)
    y = x * q[None, :]
    weight = np.pi / 2 * w[:, None] * x * w[None, :] / 2
    k = np.arange(1, tops[-1] + 1)
    sx = np.sin(k[:, None, None] * x)
    sy = np.sin(k[:, None, None] * y)
    ground = (sx[1] * sy[0] - sx[0] * sy[1]) * 2 / np.pi
    assert abs((ground**2 * weight).sum() - 1) < 1e-10
    delta = k[:, None]**2 + k[None, :]**2 - 5
    part = 0
    for coordinate in (x, y):
        T = np.einsum("mij,nij->mn", sx * (ground * weight * coordinate), sy, optimize=True)
        part = part + delta * ((T - T.T) * 2 / np.pi)**2 / 2
    part[1, 0] = 0
    part = np.tril(part, -1)
    mass = [part[:t, :t].sum() for t in tops]
    mean = [(part * delta)[:t, :t].sum() for t in tops]
    off = 10 - np.array(mean)
    assert abs(mass[-1] - 1) < 1e-4 and off[-1] > 0 and np.all(off[:-1] / off[1:] > 1.8), (mass, mean)
    return mass[-1], mean[-1], 2 * mean[-1] - mean[-2]


def box(cases=60):
    """Open question in the note: is the cost at least that of the oscillator with transition energy 3 pi^2 / D^2?"""
    ratios = []
    for _ in range(cases):
        t = np.exp(rng.uniform(-2.5, 0.7))
        c = rng.normal(size=(2, 3)) * np.exp(rng.uniform(-3, 0)) / np.arange(1, 4)
        coarse, osc = box_cost(c, t, 30, 700)
        fine, osc = box_cost(c, t, 40, 1000)
        if abs(fine - coarse) < 2e-3 * abs(fine):
            ratios.append(fine / osc)
    assert len(ratios) > cases / 2
    return min(ratios), len(ratios)


def born_oppenheimer(cases=12, n=28, levels=5):
    """Nucleus on a line, electron with a few levels, random smooth coupling. Finite-dimensional, exact exponentials."""
    slack, ground = np.inf, np.inf
    h = 8.0 / n
    x = (np.arange(n) - n / 2) * h
    lap = (2 * np.eye(n) - np.roll(np.eye(n), 1, 0) - np.roll(np.eye(n), -1, 0)) / h**2
    for _ in range(cases):
        mass = np.exp(rng.uniform(-1, 2))
        S = [rng.normal(size=(levels, levels)) for _ in range(3)]
        S = [(m + m.T) / 2 for m in S]
        He = [S[0] + 2 * S[1] * np.tanh(y) + S[2] * np.cos(y) + 0.2 * y * y * np.eye(levels) for y in x]
        K = lap / (2 * mass)
        full = np.kron(K, np.eye(levels))
        for i, m in enumerate(He):
            full[i * levels:(i + 1) * levels, i * levels:(i + 1) * levels] += m
        e = eigh(full, eigvals_only=True)
        surf = np.array([np.linalg.eigvalsh(m) for m in He])
        ground = min(ground, e[0] - np.linalg.eigvalsh(K + np.diag(surf[:, 0]))[0])
        for t in (0.2, 1.0, 5.0):
            F = -np.log(np.exp(-t * (surf - surf.min())).sum(1)) / t + surf.min()
            true = np.log(np.exp(-t * (e - e[0])).sum()) - t * e[0]
            slack = min(slack, np.log(np.trace(expm(-t * (K + np.diag(F - F.min()))))) - t * F.min() - true)
    assert slack > -1e-9 and ground > -1e-9
    return slack, ground


if __name__ == "__main__":
    print("moving: smallest slacks (Hoelder, never gains, cost bound) = {:.2e} {:.2e} {:.2e}".format(
        *np.atleast_1d(np.array(moving(), dtype=object))))
    print("oscillator: largest relative error at the finer mesh = {:.1e}".format(
        *np.atleast_1d(np.array(oscillator(), dtype=object))))
    print("small shakes: largest relative error {:.1e}, share of the free cost {}".format(
        *np.atleast_1d(np.array(response(), dtype=object))))
    print("convex traps: cost / lower oscillator >= {:.4f}, upper oscillator / cost >= {:.4f}".format(
        *np.atleast_1d(np.array(convex(), dtype=object))))
    print("moving box: smallest cost / oscillator = {:.4f} in {} accurate cases (a question, not a theorem)".format(
        *box()))
    print("slow shakes of a box: smallest slack / free cost {:.2e}, bound positive in {} cases, largest such shake {:.2f}".format(*slow_shakes()))
    print("triangle: mass {:.5f}, mean transition {:.3f}, extrapolated {:.3f} (exact 4 lambda_1/d = 10, smallest transition 5)".format(*triangle()))
    print("Born-Oppenheimer: smallest slack in log Z {:.2e}, in ground energy {:.2e}".format(
        *np.atleast_1d(np.array(born_oppenheimer(), dtype=object))))
    print("PASS")
