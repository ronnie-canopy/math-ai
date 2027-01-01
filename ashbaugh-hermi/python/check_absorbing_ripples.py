"""Checks for notes/absorbing-ripples.md. Second variation of position memory at the absorbing disk.

Deform the unit disk by z + eps z^k and rescale to a fixed first eigenvalue. The closed form is
inverted numerically, compared with an independent Galerkin code and with the fine-ripple limit.
Only the constants in the last step of the proof are certified, by ball arithmetic.
"""
from concurrent.futures import ProcessPoolExecutor
from itertools import pairwise

import mpmath as mp
import numpy as np
from check_reflected_diffusion import disk_modes
from flint import arb, ctx

if not __debug__:
    raise SystemExit("Enable assertions")

mp.mp.dps = 34
ROOT = mp.besseljzero(0, 1)
LAM = ROOT**2
GAP = mp.besseljzero(1, 1)**2 - LAM
TIMES = [mp.mpf(10)**(mp.mpf(i) / 4 - 4) for i in range(17)]


def slope(m, s):
    """r u'/u at the wall for (Laplacian + lambda - s) u = 0 in angular degree m."""
    x = mp.sqrt(s - LAM)
    return m + x * mp.besseli(m + 1, x) / mp.besseli(m, x)


def shift(s):
    return slope(1, s) + 1


def second(s, k):
    """Transform of the second variation of c'' (coefficient of eps^2)."""
    j, e = k - 1, shift(s)
    p = ROOT * mp.besselj(j, ROOT, derivative=1) / mp.besselj(j, ROOT)
    up, down = (p - j) / 2, (p + j) / 2
    s1 = j * j - p - LAM
    s2 = (-2 * p * LAM + 4 * j * j * p - 2 * (j * j + p * p)) / 4
    total = (slope(j + 1, s) * (up + e / 2)**2 + slope(j - 1, s) * (down + e / 2)**2 - s2 - e * s1
             - p * e * e / 2 - e * s / 2 - p * s / 2 - e * (LAM + p * p - j * j) / 2)
    return -8 * LAM * total / s**2


def invert(f, t):
    return mp.re(mp.invertlaplace(f, t, method="talbot", degree=26))


def disk(s):
    """Transform of c for the disk."""
    q = 4 * LAM / s - 8 * LAM * shift(s) / s**2
    return (q + s * (1 - 2 / LAM) / 3 - 2) / s**2


def tail(s):
    """Transform of P(X_1 + X_2 > t), where P(X > t) = c''(t)/(4 lambda)."""
    return (1 - (2 * shift(s) / s)**2) / s


def start(k):
    """delta c(0) = -(d/ds) of the transform of delta c'' at s = 0, by a Cauchy integral."""
    n, r = 32, mp.mpf(1)
    nodes = [r * mp.expjpi(2 * (mp.mpf(i) + 0.5) / n) for i in range(n)]
    values = [second(s, k) for s in nodes]
    assert abs(sum(values) / n) < 1e-14   # delta c'(0) = 0
    return -mp.re(sum(v / s for v, s in zip(values, nodes)) / n)


def variation(k):
    c0 = start(k)
    return k, [invert(lambda s: second(s, k) / s**2 + c0 / s, t) / invert(disk, t) for t in TIMES]


def limit(t):
    c = invert(disk, t)
    return LAM / 2 * (invert(tail, t) / c - 1)


def certify():
    """2 theta - 1 > 4/G and lambda_2 > 2 lambda, from certified brackets for the two Bessel zeros."""
    ctx.prec = 80

    def bracket(n, x):
        lo, hi = arb(str(x)) - arb("1e-10"), arb(str(x)) + arb("1e-10")
        values = [(arb(y).bessel_j(arb(n))) for y in (lo, hi)]
        assert (values[0] * values[1]) < 0
        return lo.union(hi)

    lam, mu = bracket(0, mp.nstr(ROOT, 25))**2, bracket(1, mp.nstr(mp.besseljzero(1, 1), 25))**2
    gap = mu - lam
    margin = 8 * mu / gap**2 - 1 - 4 / gap
    assert margin > 0 and mu > 2 * lam
    return margin


if __name__ == "__main__":
    print("certified margin 2 theta - 1 - 4/G =", certify())
    with ProcessPoolExecutor(6) as pool:
        jobs = pool.map(variation, (200, 60, 20, 10, 7, 5, 4, 3, 2))
        lim = list(pool.map(limit, TIMES))
        table = dict(jobs)
    print("t =     ", *(mp.nstr(t, 3) for t in TIMES[::3]))
    for k in sorted(table):
        h = table[k]
        print(f"k h_k, k={k:3d}", *(mp.nstr(k * v, 6) for v in h[::3]))
        assert max(map(abs, h)) < 1e-12 if k == 2 else all(b > a > 0 for a, b in pairwise(h))
    print("limit       ", *(mp.nstr(v, 6) for v in lim[::3]))
    assert all(b > a > 0 for a, b in pairwise(lim))
    late = [i for i, t in enumerate(TIMES) if t > 0.02]
    assert max(abs(200 * table[200][i] / lim[i] - 1) for i in late) < 0.05
    disks = {wall: disk_modes((), wall) for wall in "DN"}
    units = {"D": float(GAP) / disks["D"][0][0], "N": 1 / np.pi}    # time units of the Galerkin code

    def direct(coefficients, wall, eps=0.02):
        """Second difference of c/c_disk along z + eps sum a_k z^k, averaged over the sign of eps."""
        t = np.array([float(v) for v in TIMES]) * units[wall]
        sums = [np.exp(-np.outer(t, gaps)) @ squares for gaps, squares in
                [disk_modes(tuple((k, s * eps * a) for k, a in coefficients), wall) for s in (1, -1)] + [disks[wall]]]
        return (sums[0] / sums[2] + sums[1] / sums[2] - 2) / (2 * eps**2)

    single = {(k, w): direct(((k, 1),), w) for k in (3, 5) for w in "DN"}
    for k in (3, 5):
        print(f"Galerkin, k={k}:", *(f"{v:.5f}" for v in single[k, "D"][::3]))
        print("  closed form :", *(mp.nstr(v, 5) for v in table[k][::3]))
        assert max(abs(single[k, "D"] / np.array([float(v) for v in table[k]]) - 1)) < 0.03
    for wall in "DN":
        mixed = direct(((3, 1), (5, -0.7)), wall)
        gap = max(abs(mixed / (single[3, wall] + 0.49 * single[5, wall]) - 1))
        print(f"ripples 3 and 5 together, wall {wall}: largest relative departure from the sum {gap:.4f}")
        assert gap < 0.03
    slopes = [invert(lambda s, k=k: (s + GAP) * (second(s, k) / s**2 + start(k) / s) - start(k), mp.mpf(10)**(-n))
              for k in (3, 6, 30)
              for n in (1, 2, 3, 4)]
    print("least exp(-G t) d/dt [exp(G t) delta c] sampled:", mp.nstr(min(slopes), 5))
    assert min(slopes) > 0
    print("PASS")
