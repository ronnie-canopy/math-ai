"""Quantitative test of Part III, Theorem 2.11, (eq:plateau), on the random plateau family itself.

Label law sigma = delta_0 and E = 0, so the plateaux have p = 0 and the transitions vanish: a block of index n
is a free gap of length 2^n + 2 followed by a fixed bump p = sin^2(pi s) on [0, 1] (64 constant steps).
Block probabilities 2^{-n}/(A n(n+1)), A = 1 - log 2, stationary (length-biased) suspension.

    nu(I_h(0)) = sum_n 2^{-n}/((1+3A) n(n+1)) * E_env[ int_block dx int_{-h}^{h} D_x(t) dt ],

D_x(t) = Re(1/b)/pi with the normalized real-energy pairing b = a_L + conj(a_R) - r_L conj(r_R) (q1 = 0).
The left and right lines at real energy are obtained from walls with p = 1 placed beyond a random environment of
at least MIN_LEN units (memory is lost exponentially through the bumps since gamma(0) > 0), and propagated
exactly: constant-coefficient pieces through the eigenbasis with log scaling, in jets scaled by (1, k, k^2) on the
gaps so that the Vandermonde matrix stays well conditioned at small k = |t|^{1/3}.
For n > m + TAIL the free mass h^{1/3}/pi times the tail weight 1/((1+3A)(N+1)) is added (ends negligible).

Prints Q(h) = log(1/h) nu(I_h(0)) / h^{1/3}, to be compared with 3 log 2/(pi(1 + 3A)) = 0.34464 as h -> 0;
the approach is at relative rate O(log m / m), m = floor(log2 h^{-1/3}), so only a trend is expected.
Usage: python test_plateau_ergodic.py H1,H2,... [ENV_SAMPLES] [SEED]; environment MIN_LEN, YNODES for convergence runs.
"""
import math
import os
import sys

import numpy as np
from scipy.linalg import expm

A = 1 - np.log(2)
LIMIT = 3 * np.log(2) / (np.pi * (1 + 3 * A))
NSTEP = 64
MIN_LEN = float(os.environ.get('MIN_LEN', '300'))
YNODES = int(os.environ.get('YNODES', '96'))
TAIL = 25


def gen(t, p):
    return np.array([[0, 1, 0], [0, 0, 1], [-1j * (t + p), 0, 0]], dtype=complex)


def wall_root(t, sign):
    r = np.roots([1, 0, 0, 1j * (t + 1.0)])
    return r[np.argmax(sign * r.real)]


class Energy:
    """All energy-dependent pieces at one real t != 0."""

    def __init__(self, t):
        self.t = t
        self.k = abs(t) ** (1 / 3)
        mu = np.roots([1, 0, 0, 1j * t])
        self.rho = mu / self.k                      # unit-modulus nodes
        self.V = np.vander(self.rho, 3, increasing=True).T   # columns (1, rho, rho^2)
        self.Vi = np.linalg.inv(self.V)
        s = (np.arange(NSTEP) + 0.5) / NSTEP
        steps = [expm(gen(t, np.sin(np.pi * x) ** 2) / NSTEP) for x in s]
        self.steps = steps
        self.stepsinv = [np.linalg.inv(S) for S in steps]
        self.bump = np.linalg.multi_dot(steps[::-1])
        self.bumpinv = np.linalg.inv(self.bump)
        muL, muR = wall_root(t, 1), wall_root(t, -1)
        self.wallL = np.array([1, muL, muL ** 2])
        self.wallR = np.array([1, muR, muR ** 2])

    def gap(self, v, ell, forward=True):
        """Propagate a line v (raw jets) over a free gap of length ell.

        exp(xN), N^3 = -it, entry by entry: for |k x| <= 2 by the series f_j(x) = sum_m (-it)^m x^(3m+j)/(3m+j)!,
        exp(xN) = f_0 + f_1 N + f_2 N^2 (no cancellation); otherwise (1/3) sum_l mu_l^(a-b) exp(mu_l x), scaled by the
        largest modulus. (Jets scaled by (1, k, k^2) lose all digits for k < 1e-8: h = 1e-18 gave nan.)
        """
        k, t = self.k, self.t
        x = ell if forward else -ell
        if abs(k * x) <= 2:
            f = []
            for j in range(3):
                term = x ** j / math.factorial(j)
                tot = term
                m = 0
                while abs(term) > 1e-18 * abs(tot):
                    m += 1
                    term = term * (-1j * t) * x ** 3 / ((3 * m + j) * (3 * m + j - 1) * (3 * m + j - 2))
                    tot = tot + term
                f.append(tot)
            n0 = gen(t, 0.0)
            mat = f[0] * np.eye(3) + f[1] * n0 + f[2] * (n0 @ n0)
        else:
            mu = self.rho * k
            ex = mu * x
            sc = np.exp(ex - ex.real.max())
            a_b = np.subtract.outer(np.arange(3), np.arange(3))
            mat = sum(mu[l] ** a_b * sc[l] for l in range(3)) / 3
        v = mat @ v
        return v / np.linalg.norm(v)


def norm(v):
    return v / np.linalg.norm(v)


def sample_n(rng, size):
    n = np.arange(1, 61)
    p = 2.0 ** -n / (A * n * (n + 1))
    return rng.choice(n, size=size, p=p / p.sum())


def environment(rng):
    out, tot = [], 0.0
    while tot < MIN_LEN or len(out) < 4:
        n = int(sample_n(rng, 1)[0])
        out.append(n)
        tot += 2.0 ** n + 3
    return out


def left_line(en, env):
    """Line just after the bump of the block preceding the current one (current gap start)."""
    v = norm(en.wallL)
    for n in env[::-1]:                  # farthest first
        v = en.gap(v, 2.0 ** n + 2)
        v = norm(en.bump @ v)
    return v


def right_line(en, env):
    """Line at the start of the next block (just after the current bump), coming from the right."""
    v = norm(en.wallR)
    for n in env[::-1]:
        v = norm(en.bumpinv @ v)
        v = en.gap(v, 2.0 ** n + 2, forward=False)
    return v


def density(vL, vR):
    rL, aL = vL[1] / vL[0], vL[2] / vL[0]
    rR, aR = vR[1] / vR[0], vR[2] / vR[0]
    b = aL + np.conj(aR) - rL * np.conj(rR)
    return (1 / b).real / np.pi


def block_mass(en, n, envL, envR, ynodes, ywts):
    """int over the block of D_x(t) dx for one environment."""
    ell = 2.0 ** n + 2
    vL0 = left_line(en, envL)
    vRend = right_line(en, envR)             # after the current bump
    vR0 = norm(en.bumpinv @ vRend)           # at the end of the current gap
    total = 0.0
    # gap: distances d from each end, d = exp(y), plus [0, 1e-3] by the endpoint value
    half = ell / 2
    ylo, yhi = np.log(1e-3), np.log(half)
    for side in (0, 1):
        ys = 0.5 * (yhi - ylo) * ynodes + 0.5 * (yhi + ylo)
        ws = 0.5 * (yhi - ylo) * ywts
        for y, w in zip(ys, ws):
            d = np.exp(y)
            x = d if side == 0 else ell - d
            vL = en.gap(vL0, x)
            vR = en.gap(vR0, ell - x, forward=False)
            total += w * d * density(vL, vR)
        x = 0.0 if side == 0 else ell
        vL = vL0 if side == 0 else en.gap(vL0, ell)
        vR = en.gap(vR0, ell, forward=False) if side == 0 else vR0
        total += 1e-3 * density(vL, vR)
    # bump: lines at the step boundaries, midpoint rule
    vL = en.gap(vL0, ell)
    bl = [vL]
    for S in en.steps:
        bl.append(norm(S @ bl[-1]))
    br = [vRend]
    for Si in en.stepsinv[::-1]:
        br.append(norm(Si @ br[-1]))
    br = br[::-1]
    for j in range(NSTEP):
        total += density(bl[j], br[j]) / NSTEP * 0.5 + density(bl[j + 1], br[j + 1]) / NSTEP * 0.5
    return total


def nu(h, env_samples, rng, verbose=False):
    m = int(np.floor(np.log2(h ** (-1 / 3))))
    N = m + TAIL
    snodes, swts = np.polynomial.legendre.leggauss(16)
    snodes, swts = 0.5 * (snodes + 1), 0.5 * swts
    ynodes, ywts = np.polynomial.legendre.leggauss(YNODES)
    energies = []
    for sgn in (1, -1):
        for s, w in zip(snodes, swts):
            t = sgn * h * s ** 3
            energies.append((Energy(t), w * 3 * h * s ** 2))
    total = 0.0
    for n in range(1, N + 1):
        weight = 2.0 ** -n / ((1 + 3 * A) * n * (n + 1))
        acc = 0.0
        for _ in range(env_samples):
            envL, envR = environment(rng), environment(rng)
            for en, w in energies:
                acc += w * block_mass(en, n, envL, envR, ynodes, ywts)
        total += weight * acc / env_samples
        if verbose:
            print(f"  n={n}: running Q = {np.log(1 / h) * total / h ** (1 / 3):.5f}", flush=True)
    tail = h ** (1 / 3) / np.pi / ((1 + 3 * A) * (N + 1))
    return total + tail, m


def free_check():
    t = 0.37
    r = np.roots([1, 0, 0, 1j * t])
    rl, rr = r[np.argmax(r.real)], r[np.argmin(r.real)]
    vl, vr = np.array([1, rl, rl ** 2]), np.array([1, rr, rr ** 2])
    exact = 1 / (6 * np.pi * t ** (2 / 3))
    assert abs(density(vl, vr) - exact) < 1e-12 * exact
    w = Energy(t).gap(norm(vl), 1234.5)
    assert abs(w[1] / w[0] - rl) < 1e-10
    for tt, xs in ((0.37, (0.5, 2.5, -2.5, 4.0)), (-0.05, (3.0, 9.0))):
        en, v0 = Energy(tt), norm(np.array([1.0, 0.3 - 0.2j, 0.1 + 0.4j]))
        for x in xs:
            ref = norm(expm(gen(tt, 0.0) * x) @ v0)
            got = en.gap(v0, abs(x), forward=x > 0)
            assert abs(abs(np.vdot(ref, got)) - 1) < 1e-11, (tt, x)
    en = Energy(1e-25)
    got = en.gap(v0, 1e6)
    poly = norm(np.array([v0[0] + 1e6 * v0[1] + 5e11 * v0[2], v0[1] + 1e6 * v0[2], v0[2]]))
    assert abs(abs(np.vdot(poly, got)) - 1) < 1e-12
    print("free density and gap propagation OK")


def main():
    hs = [float(x) for x in sys.argv[1].split(",")] if len(sys.argv) > 1 else [1e-3]
    env_samples = int(sys.argv[2]) if len(sys.argv) > 2 else 4
    seed = int(sys.argv[3]) if len(sys.argv) > 3 else 1
    free_check()
    rng = np.random.default_rng(seed)
    for h in hs:
        val, m = nu(h, env_samples, rng)
        q = np.log(1 / h) * val / h ** (1 / 3)
        print(f"h={h:.1e} m={m} nu={val:.6e} Q={q:.5f} limit={LIMIT:.5f} ratio={q / LIMIT:.4f}", flush=True)


if __name__ == "__main__":
    main()
