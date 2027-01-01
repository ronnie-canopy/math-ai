"""Checks for tex/christoffel_1_oscillation.tex (normalized Christoffel functions that do not converge).

1. The constants of Sections 2 and 4 for several distances c and epsilon:
   the factor D_y is at most one on [-1,1] and at most G on [-2,2], the degree loss,
   the growth 2^(3N) and the gain on the short intervals. Exact rationals or Arb where a bound is used;
   a grid test of |D_y| <= 1 as a control.
2. The constants of Section 3: Markov's inequality on [-2,2], the mesh m = H^2 and the cutoff.
The constants of Section 5.
3. A two-stage example with point masses in place of the short intervals,
   by the three-term recurrence in high precision. This does not use the low-rank kernel formula of
   check_christoffel_switch.py and is compared with its values.
4. Proposition 4.2: the constants of its proof, and n lambda_n(x) for the arcsine law plus finitely many short intervals
   against the ratio of the two equilibrium densities, with two very different outer masses. Also the share of the
   zeros in [-1,1] against the equilibrium measure. Double precision, as a control.
5. The gaps between zeros next to 0 for the same example, from the Jacobi matrix in double precision.

The scales of the example are its own. It illustrates the mechanism and proves nothing about the limits.
Traps: in the recurrence for the probes the old coefficient a_n goes with p_(n-1); the new one gives n/K_n constant.
The recurrence loses about 4n bits. With 4000 bits it gives 1.13 instead of 1.02 at n = 1024, without any warning, since
midpoints are kept. The precision is therefore 6n + 400 bits, and one run is repeated up to n = 512 with 9n bits.
With --figure the script writes tex/fig_christoffel.png.
"""

import sys
from concurrent.futures import ProcessPoolExecutor
from fractions import Fraction as Q
from itertools import pairwise
from math import ceil, log, log1p, log2, pi, sqrt
from pathlib import Path

import numpy as np
from flint import arb, ctx
from scipy.linalg import eigvalsh_tridiagonal

STAGES = [(8, 6), (150, 150)]  # (points on each side, -log2 of the total mass)
NMAX = 1200
PROBES = (Q(0), Q(1, 2), Q(1))


def constants() -> None:
    # c is the distance from a centre to [-1,1]. The last value is c_1 = 1/(2 m_1) for e_1 = 32.
    for c in (Q(1), Q(1, 2), Q(1, 10), Q(1, 40), Q(1, 2 * 32**6)):
        c2 = c * c
        s = ceil(8 / float(c2) * log(4 / float(c2))) + 1
        assert s * log1p(-float(c2) / 8) + log(4 / float(c2)) <= 1e-9  # 4/c^2 (1-c^2/8)^s <= 1
        big = 10 / c2
        assert max(1 + 9 / c2, 6 / c2, Q(10)) <= big
        for eps in (Q(1, 100), Q(1, 2), Q(99, 100)):
            etas = [min(eps / (4 * (1 + s)), Q(1, 2 * ceil(log2(float(big))))) / 2**j for j in range(1, 30)]
            assert sum(2 * eta * (1 + s) for eta in etas) <= eps / 2
            assert float(sum(etas)) * log2(float(big)) <= 0.5  # product of the G_i^eta_i <= 2^(1/2)
            assert 1 / (1 - eps / 2) <= 1 + eps
        # grid control for |D_y| <= 1 on [-1,1] and |D_y| <= G on [-2,2]
        t = np.linspace(-2, 2, 4001)
        inner = np.abs(t) <= 1
        if c < Q(1, 40):
            continue  # the grid would be too coarse
        for x in (-0.999, -0.9, -0.4, 0.0, 0.3, 0.97, 0.9999):
            for y in {1 + float(c), 1 + float(c) / 2 + 0.5, 2.0, -1 - float(c), -2.0}:
                if abs(y) < 1 + float(c):
                    continue
                d = (1 - (t - x) ** 2 / (y - x) ** 2) * (1 - (t - x) ** 2 / 16) ** s
                assert np.abs(d[inner]).max() <= 1 + 1e-12
                assert np.abs(d).max() <= float(big)
    # Dirichlet sum: |sum_(0<i<n) cos(2 i theta)| <= (1 + 1/sin(theta))/2
    theta = np.linspace(0.05, pi / 2, 300)
    for n in (2, 7, 50, 333):
        total = np.cos(2 * np.outer(theta, np.arange(1, n))).sum(axis=1)
        assert (np.abs(total) <= (1 + 1 / np.sin(theta)) / 2 + 1e-9).all()
    # Chebyshev polynomials on [-2,2]: 1 + 2 sum_(0<i<l) 4^i <= 4^l
    assert all(1 + 2 * sum(4**i for i in range(1, k)) <= 4**k for k in range(1, 40))
    # Section 3. Markov on an interval of length 4, distance at most 3/(4m) with m = H^2
    assert Q(3, 4) * Q(1, 2) == Q(3, 8) < Q(1, 2)
    for e in (32, 64, 320):
        assert 2 * e**3 <= 8 * e**6 * 2**e
    errors = [log(8) + 6 * log(e) + e * (log(2) - 2) for e in (32, 64, 128, 256)]  # log of 8 m 2^e exp(-2e)
    assert errors[1] < 0 and all(x > y for x, y in pairwise(errors))
    print("constants of Sections 2 to 4: pass")


def endpoint() -> None:
    """Section 5, the proof of the lower bound for lambda_H(1)."""
    for e in (32, 33, 64, 320, 10**4):
        h = Q(1, 2 * e * e)
        assert 2 * (4 * e**3) ** 2 == 2 * 16 * e**6 == 4 * (8 * e**6)  # M^2 = 16 e^6 2^e = 8 m 2^e * 2
        assert log(8) + 6 * log(e) + e * (log(2) / 2 + 1) - 8 * e * log(2) <= -e  # Taylor error
        assert 4 - (1 + 2 * h) ** 2 >= 1  # |4 - z^2| >= 1 for |z - 1| <= r = 2h
        assert 2 / h == (2 * e) ** 2
        assert e**3 * (1 / (4 * e * (16 * e + 3)) - float(np.exp(-2 * e))) >= e / 68
        # the weight ((t-1+h)/h)^2 dsigma/domega_1, from the two arcsine densities
        t = 1 - float(h) * np.linspace(0.001, 0.999, 500)
        a, k = t - 1 + float(h), float(h)
        weight = (a / k) ** 2 * np.sqrt((1 - t) * (1 + t)) / np.sqrt(a * (1 - t))
        assert np.allclose(weight, a**1.5 * np.sqrt(1 + t) / k**2, rtol=1e-6)
        assert weight.max() <= 2 * e
    print("constants of Section 5: pass")


def recurrence(stages: list, nmax: int, probes: tuple, bits: int = 6) -> tuple[np.ndarray, np.ndarray]:
    """n/K_n(x,x) at the probes and the off-diagonal Jacobi coefficients,
    for arcsine law on [-1,1] plus point masses."""
    ctx.prec = bits * nmax + 400
    size = nmax + 2 + nmax % 2  # Gauss-Chebyshev nodes: exact for all products that occur
    t = [(arb.pi() * (2 * i + 1) / (2 * size)).cos() for i in range(size // 2)]
    w = [arb(2) / size] * (size // 2)
    for m, e in stages:
        t += [1 + arb(2 * i + 1) / (2 * m) for i in range(m)]
        w += [arb(2) ** (-e) / m] * m
    t, w, x = (np.array(v, dtype=object) for v in (t, w, [arb(p.numerator) / p.denominator for p in probes]))
    mid = np.frompyfunc(lambda z: z.mid(), 1, 1)
    start = 1 / w.sum().sqrt()
    p, q = np.array([start] * len(t), dtype=object), t * 0
    px, qx, kernel, a = np.array([start] * len(x), dtype=object), x * 0, x * 0, arb(0)
    values, jacobi = [], []
    for n in range(1, nmax + 1):
        kernel = kernel + px * px
        values.append([float(n / k) for k in kernel])
        r, rx = mid(t * p - a * q), x * px - a * qx
        a = (w * r * r).sum().sqrt().mid()
        jacobi.append(float(a))
        p, q, px, qx = mid(r / a), p, mid(rx / a), px
    return np.array(values), np.array(jacobi)


def equilibrium_density(intervals: list, x: np.ndarray) -> np.ndarray:
    """Density of the equilibrium measure of finitely many disjoint intervals at points of their interior:
    |q| / (pi sqrt|R|), where R has the ends as zeros and the monic q has mean zero in each gap for dt/sqrt|R|."""
    ends = np.array(sorted(intervals)).ravel()
    gaps = len(intervals) - 1
    nodes = np.cos((2 * np.arange(400) + 1) * pi / 800)
    rows = []
    for k in range(gaps):
        lo, hi = ends[2 * k + 1], ends[2 * k + 2]
        t = (lo + hi) / 2 + (hi - lo) / 2 * nodes
        rest = np.delete(ends, [2 * k + 1, 2 * k + 2])
        weight = 1 / np.sqrt(np.abs(np.prod(np.subtract.outer(t, rest), axis=1)))
        rows.append([(weight * t**i).mean() for i in range(gaps + 1)])
    rows = np.array(rows).reshape(gaps, gaps + 1)
    q = np.append(np.linalg.solve(rows[:, :gaps], -rows[:, gaps]), 1)
    return np.abs(np.polyval(q[::-1], x)) / pi / np.sqrt(np.abs(np.prod(np.subtract.outer(x, ends), axis=1)))


def fixed_stage(outer: list, mass: float, nmax: int, x: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """n lambda_n(x) for n <= nmax and the zeros of p_nmax, for the arcsine law of [-1,1] plus the given mass spread
    evenly over the outer intervals (symmetric about 0). Lanczos with full reorthogonalization on Gauss nodes."""
    t = [np.cos((2 * np.arange(nmax + 1) + 1) * pi / (2 * nmax + 2))]
    w = [np.full(nmax + 1, 1 / (nmax + 1))]
    nodes, weights = np.polynomial.legendre.leggauss(nmax + 1)
    for a, b in outer:
        t.append((a + b) / 2 + (b - a) / 2 * nodes)
        w.append(mass / len(outer) * weights / 2)
    t, root = np.concatenate(t), np.sqrt(np.concatenate(w))
    norm = np.linalg.norm(root)
    basis, px, jacobi = [root / norm], [np.full(len(x), 1 / norm)], []
    for k in range(nmax - 1):
        r, done = t * basis[-1], np.array(basis)
        for _ in range(2):
            r = r - done.T @ (done @ r)
        jacobi.append(np.linalg.norm(r))
        basis.append(r / jacobi[-1])
        px.append((x * px[-1] - (jacobi[-2] * px[-2] if k else 0)) / jacobi[-1])
    values = np.arange(1, nmax + 1)[:, None] / np.cumsum(np.square(px), axis=0)
    return values, eigvalsh_tridiagonal(np.zeros(nmax), np.array(jacobi))


def lower_end() -> None:
    """Proposition 4.2."""
    assert all(1 + 2 * sum(16**i for i in range(1, n)) <= 16**n for n in range(1, 40))
    rates = [(log(64) + 6 * log(e) + e * log(2)) / (2 * (e**3 - 1)) for e in (32, 320, 3200)]  # log max|P| / deg P
    assert rates[0] < 1e-3 and rates[1] < rates[0] / 50 and rates[2] < rates[1] / 50
    x = np.array([0, 0.3, 0.7])
    arcsine = equilibrium_density([(-1, 1)], x)
    assert np.allclose(arcsine, 1 / pi / np.sqrt(1 - x * x), rtol=1e-12)
    nmax, theta = 310, (2 * np.arange(2000) + 1) * pi / 4000
    previous = np.ones(3)
    upper = np.sqrt((4 - x * x) / (1 - x * x))
    # The second set contains the first, and the third contains the second.
    stages = ([1.5], 0.01), ([1.25, 1.5, 1.75], 0.01), ([1.125, 1.25, 1.375, 1.5, 1.625, 1.75, 1.875], 0.01)
    for centres, d in stages:
        outer = [(s * y - d, s * y + d) for y in centres for s in (1, -1)]
        a = arcsine / equilibrium_density([(-1, 1), *outer], x)
        assert (previous < a).all() and (a < upper).all()  # a_j increases and stays below the upper end
        previous = a
        inside = (equilibrium_density([(-1, 1), *outer], np.cos(theta)) * np.sin(theta)).mean() * pi
        for mass in (1e-2, 1e-5):
            u, zeros = fixed_stage(outer, mass, nmax, x)
            # the error is about c/n, so the combination 2u(2n) - u(n) removes the main part
            limit = 2 * u[289:310].mean(axis=0) - u[144:155].mean(axis=0)
            share = (np.abs(zeros) < 1).mean()
            print(f"{len(outer):2d} intervals, mass {mass:.0e}: limit {np.round(limit, 4)}, densities {np.round(a, 4)}; "
                  f"zeros in [-1,1] {share:.3f}, equilibrium {inside:.3f}")
            assert np.abs(limit / a - 1).max() < 0.006
            assert abs(share - inside) < 0.02
    print("Proposition 4.2: pass")


def envelope(x: Q) -> float:
    return sqrt((4 - x * x) / (1 - x * x))


def example(values: np.ndarray, jacobi: np.ndarray) -> None:
    ranges = {"up 1": (8, 20), "down 1": (40, 90), "up 2": (250, 500), "down 2": (1100, 1200)}
    u = values[:, 2]  # x = 1: between n/(2n-1) and an upper limit that is infinite
    print(f"n lambda_n at x = 1: up 1 {u[7:20].max():.3f}, down 1 {u[40:90].min():.3f}, "
          f"up 2 {u[250:500].max():.3f}, down 2 {u[1100:].min():.3f}")
    assert (u >= np.arange(1, NMAX + 1) / (2 * np.arange(1, NMAX + 1) - 1) * (1 - 1e-12)).all()
    # The peaks do not grow at these scales. Growth is tested in main() with a stage that stays visible.
    assert min(u[7:20].max(), u[250:500].max()) > 1.6 and max(u[40:90].min(), u[1100:].min()) < 0.9
    for i, x in enumerate(PROBES[:2]):
        u = values[:, i]
        line = {k: (u[a:b].max() if k.startswith("up") else u[a:b].min()) for k, (a, b) in ranges.items()}
        print(f"n lambda_n at x = {float(x)}: " + ", ".join(f"{k} {v:.3f}" for k, v in line.items())
              + f"; upper envelope {envelope(x):.3f}")
        assert min(line["up 1"], line["up 2"]) > 1.6
        assert max(line["down 1"], line["down 2"]) < 1.3
        n = np.arange(1, NMAX)
        assert (u[1:] <= (1 + 1 / n) * u[:-1] * (1 + 1e-12)).all()
        assert (n * 0 + u[1:] > 1 - 2 / n).all()
    for n in (12, 65, 400, 800, 1200):
        zeros = eigvalsh_tridiagonal(np.zeros(n), jacobi[: n - 1])
        j = np.searchsorted(zeros, 1e-9)
        gap = zeros[j] - zeros[j - 1]
        ratio = n * gap / pi / values[n - 1, 0]
        print(f"n = {n:4d}: n * gap / pi = {n * gap / pi:.3f}, n lambda_n(0) = {values[n - 1, 0]:.3f}, ratio {ratio:.3f}")
        assert n < 50 or abs(ratio - 1) < 0.05


def comparison(u: np.ndarray, again: np.ndarray) -> None:
    # total mass 1/1000 on 32 points, as in check_christoffel_switch.py, whose kernel formula gives these enclosures
    assert np.abs(u[: len(again)] - again).max() < 1e-12
    print(f"comparison with the kernel formula: n = 32: {u[31]:.4f}, n = 1024: {u[1023]:.4f}")
    assert 1.75 < u[31] < 1.80 and 1.022 < u[1023] < 1.024


def one_stage(mass: Q, m: int, nmax: int, bits: int = 6) -> np.ndarray:
    ctx.prec = 10000
    exponent = arb(mass.denominator).log() / arb(2).log() - arb(mass.numerator).log() / arb(2).log()
    return recurrence([(m, exponent)], nmax, (Q(0),), bits)[0][:, 0]


def figure(u: np.ndarray) -> None:
    import matplotlib as mpl

    mpl.use("Agg")
    import matplotlib.pyplot as plt

    ink, muted, blue = "#191919", "#666666", "#257de0"
    mpl.rcParams.update({"font.family": "serif", "font.size": 9, "mathtext.fontset": "cm", "axes.edgecolor": muted,
                         "axes.labelcolor": ink, "xtick.color": muted, "ytick.color": muted, "text.color": ink,
                         "axes.linewidth": 0.6, "axes.spines.top": False, "axes.spines.right": False})
    fig, ax = plt.subplots(figsize=(5.6, 2.7), layout="constrained")
    n = np.arange(1, len(u) + 1)
    # means of two neighbours: for a symmetric measure u_n at 0 has a parity effect of size 1/n
    ax.plot(n[7:-1], (u[7:-1] + u[8:]) / 2, color=blue, lw=2, solid_capstyle="round")
    for level, text in ((2, "limit for a regular measure on $[-2,2]$ with the same density on $(-1,1)$"),
                        (1, "limit without the outer masses")):
        ax.axhline(level, color=muted, lw=0.8, zorder=0)
        ax.text(8, level + 0.025, text, fontsize=8, color=muted, va="bottom")
    ax.set(xscale="log", xlim=(7.5, 1300), ylim=(0.93, 2.15), xlabel="$n$", ylabel=r"$n\lambda_n(0)$",
           yticks=[1, 1.5, 2])
    ax.set_xticks([10, 30, 100, 300, 1000], ["10", "30", "100", "300", "1000"])
    ax.minorticks_off()
    fig.savefig(Path(__file__).resolve().parent.parent / "tex" / "fig_christoffel.png", dpi=300)
    print("wrote tex/fig_christoffel.png")


def main() -> None:
    constants()
    endpoint()
    lower_end()
    with ProcessPoolExecutor(3) as pool:
        long = pool.submit(recurrence, STAGES, NMAX, PROBES)
        short = [pool.submit(one_stage, Q(1, 1000), 16, *job) for job in ((1024, 6), (512, 9))]
        visible = pool.submit(recurrence, [(400, 4)], 260, (Q(1),))
        comparison(*(job.result() for job in short))
        u = visible.result()[0][[9, 39, 259], 0]  # mass 2^-4 on 800 points: growth a little slower than sqrt(n)
        print(f"n lambda_n(1) while the stage is visible: n = 10: {u[0]:.3f}, 40: {u[1]:.3f}, 260: {u[2]:.3f}")
        assert u[1] > 1.6 * u[0] and u[2] > 2 * u[1]
        values, jacobi = long.result()
    example(values, jacobi)
    if "--figure" in sys.argv:
        figure(values[:, 0])
    print("ALL PASS")


if __name__ == "__main__":
    main()
