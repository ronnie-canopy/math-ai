"""Leading constant of the Dyson law in orders three, five and seven (notes/dyson-peaks.md, #237).

Setting: Q constant on unit cells, Q = -pi^2/4 (probability P, transfer with eigenvalues e^{+-kappa}, kappa = pi/2) or
Q = pi^2/4 (rotation by a right angle, exchanges the two eigenlines). H = i L_{m+1}, whose zero solutions are the
products of m solutions of y'' + Q y = 0, m even.

Use continuous tensor coordinates across jumps, a model for the smooth cells. For k=m/2 and sign=(-1)^(k+1),
at energy i sign h the solutions of L_{m+1} g = sign h g are followed on the tensor (y^m, y^{m-1}y', ..., y'^m):
the source is in the last entry only. Exactly k roots of r^(2k+1) = sign have positive real part.
The sum G of the positive exponents is the growth rate of the exterior power of degree m/2,
    and the logarithmic (Thouless) formula gives, with N(t) = nu((-t,t)), G(h) = int_0^oo h^2/(t^2+h^2) N(t) dt/t.
So N(h) ~ C v/log^2(1/h) implies G(h) ~ C v/log(1/h), with v = kappa^2 P/(1-P).
Codex's theorem: C = m(m+1)(m+2)/6 = 4, 20, 56. The square of the order of the power alone would be 4, 16, 36.

The cell matrices are computed with 500 digits in the common eigenbasis and are split as exact zeros plus small
entries, so that h down to 1e-100 can be used in floating point. The slope of 1/G in log(1/h) is compared with 1/(C v).
"""

from itertools import combinations
from math import comb

import mpmath as mp
import numpy as np

mp.mp.dps = 500
CUT = mp.mpf(10) ** (-380)


def sym_power(M, m):
    """Matrix of M (2x2) on (y^m, y^{m-1}y', ...): y -> M11 y + M12 y', y' -> M21 y + M22 y'."""
    out = mp.matrix(m + 1, m + 1)
    for k in range(m + 1):  # (M11 y + M12 z)^(m-k) (M21 y + M22 z)^k
        for i in range(m - k + 1):
            for j in range(k + 1):
                c = comb(m - k, i) * comb(k, j)
                out[k, i + j] += c * M[0, 0] ** (m - k - i) * M[0, 1] ** i * M[1, 0] ** (k - j) * M[1, 1] ** j
    return out


def cell(Q, m, h):
    """Transfer of the tensor over a unit cell, w_k' = (m-k) w_{k+1} - k Q w_{k-1},
    source sign h w_0/m! in the last entry."""
    A = mp.matrix(m + 1, m + 1)
    for k in range(m + 1):
        if k < m:
            A[k, k + 1] = m - k
        if k:
            A[k, k - 1] = -k * Q
    sign = (-1) ** (m // 2 + 1)
    A[m, 0] += sign * h / mp.factorial(m)
    out, term = mp.eye(m + 1), mp.eye(m + 1)
    for n in range(1, 420):
        term = term * A / n
        out += term
    return out


def exterior(M, r):
    n = M.rows
    idx = list(combinations(range(n), r))
    out = np.zeros((len(idx), len(idx)))
    for a, I in enumerate(idx):
        for b, J in enumerate(idx):
            sub = mp.matrix(r, r)
            for i in range(r):
                for j in range(r):
                    sub[i, j] = M[I[i], J[j]]
            d = mp.det(sub) if r > 1 else sub[0, 0]
            out[a, b] = float(d) if abs(d) > CUT else 0.0
    return out


def matrices(m, h):
    k = mp.pi / 2
    e1 = (1 / mp.sqrt(2 * k), k / mp.sqrt(2 * k))
    e2 = (1 / mp.sqrt(2 * k), -k / mp.sqrt(2 * k))
    base = mp.matrix([[e1[0], e2[0]], [e1[1], e2[1]]])
    S = sym_power(base, m)
    Si = sym_power(base**-1, m)
    res = []
    for Q in (-(k**2), k**2):
        M0 = Si * cell(Q, m, mp.mpf(0)) * S
        assert sum(abs(M0[i, j]) > CUT for i in range(m + 1) for j in range(m + 1)) == m + 1  # monomial
        res.append(exterior(Si * cell(Q, m, h) * S, m // 2))
    return res


def rate(m, digits, P, steps, copies, rng):
    A, B = matrices(m, mp.mpf(10) ** (-digits))
    x = np.ones((copies, A.shape[0]))
    burn = steps // 5
    total = np.zeros(copies)
    for t in range(steps):
        pick = rng.random(copies) < P
        x = np.where(pick[:, None], x @ A.T, x @ B.T)
        nrm = np.abs(x).max(axis=1)
        x /= nrm[:, None]
        if t >= burn:
            total += np.log(nrm)
    g = total / (steps - burn)
    return g.mean(), g.std(ddof=1) / np.sqrt(copies)


def main():
    rng = np.random.default_rng(5)
    P, kappa = 0.5, np.pi / 2
    v = kappa**2 * P / (1 - P)
    ok = True
    estimates = []
    for m, digs in ((2, (30, 60, 100)), (4, (30, 60, 100)), (6, (30, 60, 90))):
        # Free characteristic equation fixes the expanding dimension off the real axis.
        angle = np.pi * ((m // 2 + 1) % 2 + 2 * np.arange(m + 1)) / (m + 1)
        assert np.count_nonzero(np.cos(angle) > 0) == m // 2
        C, naive = m * (m + 1) * (m + 2) / 6, m**2
        lam, inv = [], []
        for d in digs:
            g, se = rate(m, d, P, 60000, 300, rng)
            lam.append(d * np.log(10))
            inv.append(1 / g)
            print(f"order {m + 1}  h = 1e-{d}: log(1/h) G / v = {lam[-1] * g / v:7.3f} (rel. error {se / g:.3f})")
        slope = np.polyfit(lam, inv, 1)[0]
        est = 1 / (slope * v)
        good = abs(est / C - 1) < 0.06
        estimates.append(f"{est:.3f}")
        ok &= good
        print(f"order {m + 1}: constant from the slope {est:7.3f}, predicted {C:.0f}, square of the power {naive}  {'ok' if good else 'FAIL'}")
    print(", ".join(estimates), "ALL PASS" if ok else "FAIL")
    raise SystemExit(0 if ok else 1)


if __name__ == "__main__":
    main()
