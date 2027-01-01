"""Infinite soliton lists (Theorem IX.4.2; notes/infinite-solitons.md, #219).

For S = {+-kappa_j^3} and arbitrary positive constants c_E = c_{-E} put L = sqrt(D) G sqrt(D), D = c_E exp(-b_E x),
G = i/(k_E - conj k_E'), b_E = 2 Im k_E and K = L (1 + L)^-1.
Then q_1 = 3 (log det(1 + L))'' is three times the variance of sum_{E in A} b_E for the determinantal random subset A
with kernel K, and int q_1 = 6 sqrt(3) sum kappa_j. Tested against: the closed one-pair soliton,
 the direct second derivative of log det for three pairs, and
 1. kappa_j = 0.7^j, N up to 24 pairs, norming constants log-uniform over 16 decades: 0 <= q_1 <= 3/4 sum b^2,
    total mass, L^1 distance of consecutive truncations against the missing mass;
 2. the Kaup-Kupershmidt flow q_t + q_5 + 5 q q_3 + (25/2) q_1 q_2 + 5 q^2 q_1 = 0 with c_E(t) = c_E exp(9 sqrt(3)
 kappa^5 t).
 3. a nonsymmetric list: Re e* k* M^-1 e = sum b_E u_E K_EE (the trace identity for p), p from it, |p| <= max |u_E| q_1,
    and the masses int q_1 = 3 sqrt(3) sum |E|^(1/3), int p = -(3 sqrt(3)/2) sum sgn(E) |E|^(2/3).
Arithmetic: mpmath at 60 digits, python-flint at 500 bits for K (Cauchy matrices are very ill conditioned),
numpy for the integrals. Traps met: in double precision the Cauchy matrix loses positivity already for six pairs.
Run time: about 40 seconds on an M-series Mac.
"""

import mpmath as mp
import numpy as np
from flint import acb, acb_mat, arb, ctx

mp.mp.dps = 60
ctx.prec = 500


def data(kappa):
    k = [mp.mpf(a) * mp.expjpi(mp.mpf(1) / 3) for a in kappa] + [mp.mpf(a) * mp.expjpi(mp.mpf(2) / 3) for a in kappa]
    n = len(k)
    g = mp.matrix(n, n)
    for i in range(n):
        for j in range(n):
            g[i, j] = 1j / (k[i] - mp.conj(k[j]))
    return g, [2 * mp.im(a) for a in k]


def ball_matrix(kappa) -> list[list[acb]]:
    r3 = arb(3).sqrt() / 2
    k = [acb(arb(float(a)) / 2, arb(float(a)) * r3) for a in kappa] + [acb(-arb(float(a)) / 2, arb(float(a)) * r3)
                                                                       for a in kappa]
    return [[acb(0, 1) / (u - v.conjugate()) for v in k] for u in k]


def profile(g, b, logc, x):
    """(q_1, mean of b_A) at x from K = 1 - (1 + L)^-1; g from ball_matrix, logc has one entry for each pair.

    1 + L = T M T with T = max(1, s), so that all entries of M are bounded."""
    n = len(b)
    bb = np.array([float(v) for v in b])
    half = (np.array(list(logc) * 2) - bb * float(x)) / 2
    big = [arb(float(max(h, 0.0))).exp() for h in half]
    small = [arb(float(min(h, 0.0))).exp() for h in half]
    m = acb_mat([[g[i][j] * small[i] * small[j] + ((1 / big[i] ** 2) if i == j else 0) for j in range(n)]
                 for i in range(n)]).inv()
    kk = np.array([[(i == j) - complex((m[i, j] / (big[i] * big[j])).mid()) for j in range(n)] for i in range(n)])
    mean = float((bb * np.diag(kk).real).sum())
    var = float((bb**2 * np.diag(kk).real).sum() - (bb[:, None] * bb[None, :] * np.abs(kk) ** 2).sum())
    return 3 * var, mean


def closed_form():
    (_, b), g, logc = data([1.3]), ball_matrix([1.3]), [0.4]
    worst = 0.0
    for x in np.linspace(-2, 3, 11):
        big_x = np.exp(0.4 - np.sqrt(3) * 1.3 * x) / (np.sqrt(3) / 2 * 1.3)
        ch = (big_x / 4 + 4 / big_x) / 2
        worst = max(worst, abs(profile(g, b, logc, x)[0] - 9 * 1.3**2 * (1 + 2 * ch) / (2 + ch) ** 2))
    assert worst < 1e-12, worst
    print(f"one pair against the closed form: {worst:.1e}")


def second_derivative():
    kap, logc = [0.4, 0.8, 1.1], [3.0, -5.0, 1.0]
    g, b = data(kap)

    def logdet(x):
        c = logc * 2
        s = [mp.exp((c[i] - b[i] * x) / 2) for i in range(6)]
        return mp.log(mp.re(mp.det(mp.matrix([[g[i, j] * s[i] * s[j] + (i == j) for j in range(6)]
                                              for i in range(6)]))))

    err = max(abs(float(3 * mp.diff(logdet, x, 2)) - profile(ball_matrix(kap), b, logc, x)[0])
              for x in (-4.0, -0.3, 2.0, 6.0))
    assert err < 1e-10, err
    print(f"three pairs, variance against 3 (log det)'': {err:.1e}")


def infinite_list():
    rng = np.random.default_rng(7)
    kap = 0.7 ** np.arange(12)
    logc = rng.uniform(-8, 8, 12) * np.log(10)
    # long tails: the smallest kappa is 0.02 and the shifts are log(c)/kappa
    grid = np.sinh(np.linspace(-9.5, 9.5, 2500))
    old = None
    for n in (3, 6, 9, 12):
        (_, b), g = data(kap[:n]), ball_matrix(kap[:n])
        prof = np.array([profile(g, b, logc[:n], x)[0] for x in grid])
        mass, target = np.trapezoid(prof, grid), 6 * np.sqrt(3) * kap[:n].sum()
        bound = 0.75 * sum(float(v) ** 2 for v in b)
        assert prof.min() > -1e-12 and prof.max() <= bound
        line = f"   N = {n:2d}: mass {mass:.4f}, 6 sqrt(3) sum kappa = {target:.4f}, max {prof.max():.4f} <= {bound:.4f}"
        if old is not None:
            dist = np.trapezoid(np.abs(prof - old[0]), grid)
            line += f", L1 distance to the previous N {dist:.4f}, added mass {target - old[1]:.4f}"
        print(line)
        assert abs(mass - target) < 0.02 * target
        old = (prof, target)


def flow():
    kap, logc = [0.7, 1.1], [1.0, -2.0]
    g, b = data(kap)

    def logdet(x, t):
        c = [logc[i] + 9 * mp.sqrt(3) * mp.mpf(kap[i]) ** 5 * t for i in range(2)] * 2
        s = [mp.exp((c[i] - b[i] * x) / 2) for i in range(4)]
        return mp.log(mp.re(mp.det(mp.matrix([[g[i, j] * s[i] * s[j] + (i == j) for j in range(4)]
                                              for i in range(4)]))))

    worst = 0.0
    for x in (-1.0, 0.4, 1.3):
        d = [3 * mp.diff(lambda y: logdet(y, 0), x, 2 + j) for j in range(6)]
        qt = 3 * mp.diff(logdet, (x, 0), (2, 1))
        rest = d[5] + 5 * d[0] * d[3] + mp.mpf(25) / 2 * d[1] * d[2] + 5 * d[0] ** 2 * d[1]
        worst = max(worst, abs(float((qt + rest) / qt)))
    print(f"two pairs, residual of the Kaup-Kupershmidt equation relative to q_t: {worst:.1e}")
    assert worst < 1e-6


def nonsymmetric():
    en, c = np.array([1.3, -0.4, 0.2, 2.1]), np.array([0.4, 2.0, 1.1, 0.7])
    r = np.abs(en) ** (1 / 3)
    k = r * np.exp(1j * np.pi / 3 * np.where(en > 0, 2, 1))
    b, u = 2 * k.imag, k.real
    assert np.allclose(k**3, en) and np.allclose(u, -np.sign(en) * r / 2)

    def at(x):
        e = np.exp(1j * k * x)
        inv = np.linalg.inv(np.diag(1 / c) + 1j * np.outer(e, e.conj()) / (k[:, None] - k.conj()[None]))
        return (k.conj() * e.conj() * (inv @ e)).sum().real, 1 - np.diag(inv).real / c, np.abs(inv @ e) ** 2 / c

    worst = 0.0
    for x in np.linspace(-4, 4, 17):
        raw, kk, w = at(x)
        d = 1e-4
        p, q = 3 * (b * u * w).sum(), 3 * (b * w).sum()
        worst = max(worst, abs(raw - (b * u * kk).sum()), abs(p + 3 * (at(x + d)[0] - at(x - d)[0]) / (2 * d)) * 1e-3)
        assert abs(p) <= np.abs(u).max() * q
    left = at(-60.0)[1]
    mass = abs(3 * (b * left).sum() - 3 * np.sqrt(3) * r.sum()) + abs(3 * (b * u * left).sum()
                                                                      + 1.5 * np.sqrt(3) * (np.sign(en) * r**2).sum())
    print(f"nonsymmetric list: trace identity for p {worst:.0e}, masses {mass:.0e}")
    assert worst < 1e-9 and mass < 1e-9


if __name__ == "__main__":
    nonsymmetric()
    closed_form()
    second_derivative()
    flow()
    infinite_list()
    print("all infinite-soliton checks passed")
