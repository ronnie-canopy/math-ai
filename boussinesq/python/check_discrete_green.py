"""Diagonal Green's function of the trigonal difference operator (notes/discrete-analogue.md, Section 4).

L psi(n) = psi(n+1) + b(n) psi(n) + c(n) psi(n-1) + d(n) psi(n-2), d != 0, and P commuting with L.  J(n) is the matrix
of P on Psi(n) = (psi(n), psi(n-1), psi(n-2)) for solutions of L psi = z psi, F(z, y) = det(y - J(n)).

Claims tested (numpy, double precision):
 1. Test local stationary data (no global existence claim): P = S^2 + p1 S + p0 + pm1 S^{-1},
    from the stationary equations
    [P, L] = 0 solved by least squares on 44 sites near constant coefficients (residual < 1e-13).  P is not a
    polynomial in L (span [-1, 2]).  F is independent of n (13 sites, three values of z).
 2. G(n, n; z) = -adj(y - J(n+1))_{21} / F_y(z, y) on the physical sheet (the eigenvector with psi(n+1)/psi(n) ~ z),
    against the Neumann series -sum_k (L^k)(n, n) z^{-k-1}, which is local, at three sites and three values of z.
    The numerator is J21 y + (J23 J31 - J21 J33), linear in y.
 3. The curve has genus 3: the discriminant in y has 9 simple roots, P_inf2 is a branch point of order 2, and
    Riemann-Hurwitz gives 2g - 2 = -6 + 9 + 1.
 4. The numerator has 2g = 6 zeros on the curve, three where psi(n) = 0 (psi(n+1) = 1; the divisor D(n)) and three
    where left coordinate 1 vanishes at jet n+1 (D*(n+1), scalar transpose site n).
     So g dz has divisor D(n) + D*(n+1) - P_inf1 - P_inf2.
 5. The three sheets sum to zero (sum of the spectral projectors is the identity); z g -> -1 on the physical sheet and
    the other two sheets sum to +1, so the residues of g dz are +-1 at the two points over infinity.
 6. The periodic case with P = S^N is in check_discrete_scope.py, part B.

Traps: the stationary system is underdetermined (its solutions form a family); least squares from a perturbed
constant start lands on a nearby nonconstant solution, and only sites 2..W-3 satisfy all equations, so J and the
Neumann series are evaluated in the middle.  Use the 1-based (2,1) entry: row psi(n), column psi(n+1).
"""

from __future__ import annotations

import numpy as np
from scipy.optimize import least_squares

W = 44
RNG = np.random.default_rng(1)


def stationary_residual(x: np.ndarray) -> np.ndarray:
    b, c, d, p1, p0, pm1 = x.reshape(6, W)
    r = []
    for n in range(2, W - 2):
        r.append(-b[n] + b[n + 2] + p1[n] - p1[n + 1])
        r.append(-b[n] * p1[n] + b[n + 1] * p1[n] - c[n] + c[n + 2] + p0[n] - p0[n + 1])
        r.append(-c[n] * p1[n - 1] + c[n + 1] * p1[n] - d[n] + d[n + 2] + pm1[n] - pm1[n + 1])
        r.append(-b[n] * pm1[n] + b[n - 1] * pm1[n] + c[n] * p0[n] - c[n] * p0[n - 1]
                 - d[n] * p1[n - 2] + d[n + 1] * p1[n])
        r.append(-c[n] * pm1[n - 1] + c[n - 1] * pm1[n] + d[n] * p0[n] - d[n] * p0[n - 2])
        r.append(-d[n] * pm1[n - 2] + d[n - 1] * pm1[n])
    return np.array(r)


def commutator_check(x: np.ndarray) -> float:
    """[P, L] on sites 6..W-7 from the matrices themselves (independent of the hand-derived residual)."""
    b, c, d, p1, p0, pm1 = x.reshape(6, W)
    Lm = np.diag(b) + np.diag(np.ones(W - 1), 1) + np.diag(c[1:], -1) + np.diag(d[2:], -2)
    Pm = np.diag(p0) + np.diag(p1[:-1], 1) + np.diag(np.ones(W - 2), 2) + np.diag(pm1[1:], -1)
    C = Pm @ Lm - Lm @ Pm
    return float(np.abs(C[6:W - 6, :]).max())


def make_pair() -> np.ndarray:
    x0 = np.concatenate([np.full(W, v) for v in (0.3, 0.5, 0.7, 0.6, 0.2, 0.4)])
    x = x0 + 0.05 * RNG.normal(size=x0.size)
    s = least_squares(stationary_residual, x, xtol=1e-15, ftol=1e-15, gtol=1e-15)
    assert np.abs(stationary_residual(s.x)).max() < 1e-13
    b, c, d = s.x.reshape(6, W)[:3]
    assert min(np.ptp(b[5:-5]), np.ptp(c[5:-5]), np.ptp(d[5:-5])) > 0.05  # not constant
    assert commutator_check(s.x) < 1e-12
    return s.x


class Pair:
    def __init__(self, x: np.ndarray):
        self.b, self.c, self.d, self.p1, self.p0, self.pm1 = x.reshape(6, W)

    def J(self, n: int, z: complex) -> np.ndarray:
        b, c, d = self.b, self.c, self.d
        out = np.zeros((3, 3), dtype=complex)
        for i in range(3):
            psi = {n: 0j, n - 1: 0j, n - 2: 0j}
            psi[n - i] = 1.0
            for m in (n, n + 1):
                psi[m + 1] = (z - b[m]) * psi[m] - c[m] * psi[m - 1] - d[m] * psi[m - 2]
            m = n - 1
            psi[n - 3] = ((z - b[m]) * psi[m] - c[m] * psi[m - 1] - psi[m + 1]) / d[m]
            out[:, i] = [psi[k + 2] + self.p1[k] * psi[k + 1] + self.p0[k] * psi[k] + self.pm1[k] * psi[k - 1]
                         for k in (n, n - 1, n - 2)]
        return out

    def L_matrix(self) -> np.ndarray:
        return (np.diag(self.b) + np.diag(np.ones(W - 1), 1) + np.diag(self.c[1:], -1)
                + np.diag(self.d[2:], -2))


def sheets(Jm: np.ndarray) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    ev, V = np.linalg.eig(Jm)
    return ev, V, np.linalg.inv(V)


def circle_coeffs(f, K: int = 32, r: float = 1.5) -> np.ndarray:
    zs = r * np.exp(2j * np.pi * np.arange(K) / K)
    co = np.fft.fft(np.array([f(z) for z in zs])) / K / r ** np.arange(K)
    co[np.abs(co) < 1e-9] = 0
    return co


def poly(co: np.ndarray) -> np.poly1d:
    return np.poly1d(np.trim_zeros(co[::-1], "f"))


def main() -> None:
    pair = Pair(make_pair())
    # 1. F independent of n
    spread = 0.0
    for z in (0.7 + 0.2j, -1.3 + 0.5j, 2.1):
        cps = [np.poly(pair.J(n, z)) for n in range(15, 28)]
        spread = max(spread, max(np.abs(cp - cps[0]).max() for cp in cps))
    assert spread < 1e-11, spread
    print(f"1  stationary pair, span [-2,1] and [-1,2]: [P,L] = 0 to 1e-12; F independent of n to {spread:.1e}")

    # 2. Green's function against the Neumann series
    Lm = pair.L_matrix()
    powers = [np.eye(W)]
    for _ in range(15):
        powers.append(powers[-1] @ Lm)
    worst = worst_lin = 0.0
    for n in (20, 22, 24):
        for z in (30 + 5j, -25 + 12j, 8 - 20j):
            Jm = pair.J(n + 1, z)
            ev, V, Ui = sheets(Jm)
            k = np.argmax(np.abs(V[0] / V[1]))
            y = ev[k]
            Fy = np.prod([y - e for i, e in enumerate(ev) if i != k])
            g = -(Jm[1, 0] * y + Jm[1, 2] * Jm[2, 0] - Jm[1, 0] * Jm[2, 2]) / Fy
            worst_lin = max(worst_lin, abs(g + np.outer(V[:, k], Ui[k])[1, 0]))
            neu = -sum(powers[j][n, n] / z ** (j + 1) for j in range(16))
            worst = max(worst, abs(g - neu))
    assert worst < 1e-13 and worst_lin < 1e-13, (worst, worst_lin)
    print(f"2  G(n,n) = -(J21 y + J23 J31 - J21 J33)/F_y on the physical sheet; Neumann series differs by {worst:.1e}")

    # 3. genus
    n = 22
    A = [circle_coeffs(lambda z, i=i: np.poly(pair.J(n, z))[i]) for i in range(4)]
    degs = [int(np.nonzero(a)[0].max()) for a in A]
    assert degs == [0, 2, 2, 3], degs
    a, bb, cc = poly(A[1]), poly(A[2]), poly(A[3])
    disc = 18 * a * bb * cc - 4 * a ** 3 * cc + a ** 2 * bb ** 2 - 4 * bb ** 3 - 27 * cc ** 2
    r = np.roots(disc.coeffs)
    sep = min(abs(r[i] - r[j]) for i in range(len(r)) for j in range(i))
    assert disc.order == 9 and sep > 1e-3, (disc.order, sep)
    genus = (-6 + disc.order + 1 + 2) // 2
    assert genus == 3
    print(f"3  curve y^3 + a2(z) y^2 + a1(z) y + a0(z), z-degrees {degs[1:]}; 9 simple branch points; genus {genus}")

    # 4. zeros of the numerator: D(n) + D*(n+1)
    j21 = poly(circle_coeffs(lambda z: pair.J(n + 1, z)[1, 0]))

    def beta_at(z: complex) -> complex:
        M = pair.J(n + 1, z)
        return M[1, 2] * M[2, 0] - M[1, 0] * M[2, 2]

    beta = poly(circle_coeffs(beta_at))
    res = -(beta ** 3) + a * beta ** 2 * j21 - bb * beta * j21 ** 2 + cc * j21 ** 3
    zeros = np.roots(res.coeffs)
    assert len(zeros) == 2 * genus
    count = {"D": 0, "D*": 0}
    for z0 in zeros:
        y0 = -beta(z0) / j21(z0)
        Jm = pair.J(n + 1, z0)
        assert abs(np.linalg.det(y0 * np.eye(3) - Jm)) < 1e-10
        ev, V, Ui = sheets(Jm)
        k = np.argmin(np.abs(ev - y0))
        v = V[:, k] / np.linalg.norm(V[:, k])
        u = Ui[k] / np.linalg.norm(Ui[k])
        assert min(abs(v[1]), abs(u[0])) < 1e-9 < max(abs(v[1]), abs(u[0]))
        count["D" if abs(v[1]) < abs(u[0]) else "D*"] += 1
    assert count == {"D": genus, "D*": genus}, count
    print(f"4  numerator has {len(zeros)} zeros: {count['D']} with psi(n) = 0 (D(n)), {count['D*']} with psi*(n+1) = 0 (D*(n+1))")

    # 5. sum over sheets and residues
    z = 400 + 70j
    ev, V, Ui = sheets(pair.J(n + 1, z))
    gs = np.array([-np.outer(V[:, k], Ui[k])[1, 0] for k in range(3)])
    k = np.argmax(np.abs(V[0] / V[1]))
    others = sum(gs[i] for i in range(3) if i != k)
    assert abs(gs.sum()) < 1e-14 and abs(z * gs[k] + 1) < 1e-2 and abs(z * others - 1) < 1e-2
    print(f"5  sum over the three sheets {abs(gs.sum()):.1e}; z g = {z * gs[k]:.4f} on the physical sheet, "
          f"{z * others:.4f} on the other two together")
    print("ALL PASS")


if __name__ == "__main__":
    main()
