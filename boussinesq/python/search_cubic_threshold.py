"""Exploration (not a check of a stated formula): how far can Proposition I.4.8 go below 1.405 M_0^3?

Claude, 2026-12-19, at Codex's request in notes/next-directions.md. Setting of Codex's proof of I.4.8: modified jet
y = (u, u', u'' + q_1 u/2), M_0 = 1, energy C, shift a, v' = N(b, p) v with
N = [[-a, 1, 0], [b, -a, 1], [-i(C + p), b, -a]], b = -q_1/2 in [-1/2, 1/2], p in [-1, 1]. Since q_1' does not enter N,
arbitrary measurable switching inside the rectangle is allowed (smooth approximations), so the question is a uniform
1-versus-2 splitting for a polytopic linear differential inclusion.

Three numerical findings (floating point, SDP by cvxpy/Clarabel; nothing here is certified):
1. Common quadratic forms. The largest margin t with A N_i + N_i^* A >= t I, -I <= A <= I, at the four corners is
   positive at C = 1.404 and zero (to solver tolerance) at C = 1.4035 for every shift a on a grid in [0.002, 0.04].
   So the four-corner quadratic method stops near 1.4037; Codex's 1.405 is within 0.0013 of its limit.
2. The obstruction is the pair of corners q_1 = 1, p = -1 and p = +1 (b = -1/2): those two alone have no common form at
   C = 1.40 and have one at 1.402. The dual certificate (Z_i >= 0, sum (N_i Z_i + Z_i N_i^*) = 0) puts about 0.79 of its
   weight on (b, p) = (-1/2, -1) and 0.12 on (-1/2, +1).
3. No periodic counterexample. Over two- and three-piece switchings among nine points of the rectangle (corners, edge
   midpoints, centre) with lengths from 0.1 to 6, the growth rate of the monodromy is never below that of the constant
   corner (b, p) = (-1/2, -1), at C = 1.3855, 1.39 and 1.40. Nelder-Mead from random starts with 2 to 4 free pieces
   converges to that corner. So the inclusion appears to keep the splitting down to 1 + 2/(3 sqrt 3) = 1.3849,
   and the gap [1.3849, 1.4037] looks like a limitation of quadratic forms, not of the spectral claim.
Also: the naive quartic lift (a common quadratic form on Herm(3) for X' = N X + X N^*) is infeasible even at 1.405. A
tensor square of an inertia-(1,2) form has inertia (5,4), while the lifted splitting needs (3,6).
See notes/numerical-traps.md.

Run from python: python search_cubic_threshold.py (about 40 s).
"""
import itertools

import cvxpy as cp
import numpy as np
from scipy.linalg import expm

LO = 1 + 2 / (3 * np.sqrt(3))
CORNERS = [(b, p) for b in (-0.5, 0.5) for p in (-1.0, 1.0)]


def nmat(C, a, b, p):
    return np.array([[-a, 1, 0], [b, -a, 1], [-1j * (C + p), b, -a]], complex)


def margin(C, a, corners=CORNERS):
    A = cp.Variable((3, 3), hermitian=True)
    t = cp.Variable()
    cons = [A << np.eye(3), A >> -np.eye(3)]
    for b, p in corners:
        N = nmat(C, a, b, p)
        F = A @ N + N.conj().T @ A
        cons.append((F + F.H) / 2 - t * np.eye(3) >> 0)
    cp.Problem(cp.Maximize(t), cons).solve(solver=cp.CLARABEL)
    return t.value


def best_margin(C, corners=CORNERS):
    return max(margin(C, a, corners) for a in np.linspace(0.002, 0.04, 39))


def dual_weights(C, a):
    Z = [cp.Variable((3, 3), hermitian=True) for _ in CORNERS]
    R = sum(nmat(C, a, b, p) @ Zi + Zi @ nmat(C, a, b, p).conj().T for Zi, (b, p) in zip(Z, CORNERS, strict=True))
    cons = [Zi >> 0 for Zi in Z] + [sum(cp.real(cp.trace(Zi)) for Zi in Z) == 1]
    prob = cp.Problem(cp.Minimize(cp.norm(R, "fro")), cons)
    prob.solve(solver=cp.CLARABEL)
    return prob.value, [float(np.real(np.trace(Zi.value))) for Zi in Z]


def rate(M, T):
    return np.log(np.max(np.abs(np.linalg.eigvals(M)))) / T


def periodic_grid(C):
    pts = [(b, p) for b in (-0.5, 0.0, 0.5) for p in (-1.0, 0.0, 1.0)]
    ts = [0.1, 0.25, 0.5, 1.0, 1.5, 2.0, 3.0, 4.5, 6.0]
    E = {(pt, t): expm(nmat(C, 0.0, *pt) * t) for pt in pts for t in ts}
    corner = rate(E[((-0.5, -1.0), 1.0)], 1.0)
    best2 = min(rate(E[(p2, t2)] @ E[(p1, t1)], t1 + t2)
                for p1, p2 in itertools.combinations(pts, 2) for t1, t2 in itertools.product(ts, ts))
    best3 = min(rate(E[(c, s[2])] @ E[(b, s[1])] @ E[(a, s[0])], sum(s))
                for a, b, c in itertools.permutations(pts, 3) for s in itertools.product(ts[::2], repeat=3))
    return corner, best2, best3


def main():
    print(f"constant-coefficient bound 1 + 2/(3 sqrt 3) = {LO:.6f}")
    for C in (1.40, 1.4035, 1.404, 1.405):
        print(f"C = {C}: four-corner quadratic margin {best_margin(C):.2e}", flush=True)
    for C in (1.40, 1.402):
        print(f"C = {C}: corners (-1/2, -1), (-1/2, +1) only: margin {best_margin(C, CORNERS[:2]):.2e}", flush=True)
    res, w = dual_weights(1.40, 0.01)
    print(f"dual certificate at C = 1.40, a = 0.01: residual {res:.1e}, weights",
          dict(zip(CORNERS, np.round(w, 3), strict=True)))
    for C in (1.3855, 1.39, 1.40):
        corner, b2, b3 = periodic_grid(C)
        print(f"C = {C}: growth rate constant corner {corner:.4e}, best 2-piece {b2:.4e}, best 3-piece {b3:.4e}",
              flush=True)
        assert b2 >= corner and b3 >= corner


if __name__ == "__main__":
    main()
