"""Exploratory search (Claude, 2026-12-19): periodic multiplicity one and the commutator i[H, x] = 3P^2 - q1.

H = i(d^3 + q1 d + q1'/2) - p with period one. Let m be the bottom of the spectrum of -3 d^2 - q1 on L^2(R)
(minimum over Bloch momenta of the periodic Fourier matrix). Heuristic proof: for a Bloch wave at real energy,
B(psi, psi) = -E'(k) ||psi||^2 (Lagrange identity), E'(k) = <psi, (3(P+k)^2 - q1) psi> (Hellmann-Feynman),
waves with distinct unimodular multipliers are B-orthogonal, and B has signature (1, 2). So m >= 0 forbids
multiplicity three. This script tests that direction on random trigonometric coefficients and asks whether the
converse holds: m < 0 should produce some energy of multiplicity three.

Detector: g(lambda) = max_j |log|rho_j||, rho_j the Floquet multipliers; multiplicity three iff g = 0.
g is minimized over an energy grid covering |lambda| <= d + max|p| (Theorem I.4.9 bounds the multiplicity-three
set), then refined by bounded scalar minimization around the best grid points.

Usage: python search_commutator_mult.py N_INSTANCES SEED [WORKERS] [near]. With "near", the constant term of q1 is set
so that 0 <= m_* <= 0.05 (m_* shifts exactly with the constant), and the energy grid is three times finer: the hardest
cases for the sufficient direction. Output: JSON lines on stdout, summary at end.
"""
import json
import sys
import time
from multiprocessing import Pool

import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import minimize_scalar


def make(a, phase, b, bphase, c0, p0):
    K = len(a)

    def q1(x):
        return c0 + sum(a[j] * np.cos(2 * np.pi * (j + 1) * x + phase[j]) for j in range(K))

    def q1x(x):
        return sum(-a[j] * 2 * np.pi * (j + 1) * np.sin(2 * np.pi * (j + 1) * x + phase[j]) for j in range(K))

    def p(x):
        return p0 + sum(b[j] * np.cos(2 * np.pi * (j + 1) * x + bphase[j]) for j in range(len(b)))
    return q1, q1x, p


def monodromy(lam, q1, q1x, p):
    def f(x, Y):
        Y = Y.reshape(3, 3)
        A = np.array([[0, 1, 0], [0, 0, 1], [-q1x(x) / 2 - 1j * (lam + p(x)), -q1(x), 0]])
        return (A @ Y).ravel()
    sol = solve_ivp(f, (0, 1), np.eye(3, dtype=complex).ravel(), rtol=1e-10, atol=1e-12, method="DOP853")
    return sol.y[:, -1].reshape(3, 3)


def g(lam, co):
    rho = np.linalg.eigvals(monodromy(lam, *co))
    return float(np.max(np.abs(np.log(np.abs(rho)))))


def bottom(a, phase, c0, N=30, nk=33):
    # -3 d^2 - q1 on Bloch functions e^{i(2 pi n + k) x}; q1 Fourier coefficients a_j e^{i phase_j}/2 at +-(j+1)
    n = np.arange(-N, N + 1)
    best = np.inf
    for k in np.linspace(0, 2 * np.pi, nk):
        M = np.diag(3 * (2 * np.pi * n + k) ** 2 - c0).astype(complex)
        for j, (aj, ph) in enumerate(zip(a, phase)):
            off = -aj * np.exp(1j * ph) / 2
            M += np.diag(np.full(2 * N + 1 - (j + 1), off), -(j + 1))
            M += np.diag(np.full(2 * N + 1 - (j + 1), np.conj(off)), j + 1)
        best = min(best, np.linalg.eigvalsh(M)[0])
    return float(best)


GRID = 301


def instance(args):
    idx, seed = args[:2]
    near = args[2] if len(args) > 2 else False
    rng = np.random.default_rng([seed, idx])
    K = int(rng.integers(1, 4))
    scale = float(rng.choice([0.5, 2.0, 5.0, 15.0]))
    a = rng.normal(size=K) * scale / np.arange(1, K + 1)
    phase = rng.uniform(0, 2 * np.pi, K)
    # c0 placed so the bottom m straddles zero: mixture of clearly positive, near zero and negative
    c0 = float(-np.sum(np.abs(a)) * rng.uniform(-0.6, 1.2))
    Kp = int(rng.integers(0, 3))
    b = rng.normal(size=Kp) * float(rng.choice([0.5, 3.0, 10.0]))
    bphase = rng.uniform(0, 2 * np.pi, Kp)
    p0 = float(rng.normal() * 2)
    if near:
        c0 = bottom(a, phase, 0.0) - float(rng.uniform(0, 0.05))
    m = bottom(a, phase, c0)
    co = make(a, phase, b, bphase, c0, p0)
    xs = np.linspace(0, 1, 801)
    qmax = float(np.max(co[0](xs)))
    pmax = float(np.max(np.abs(co[2](xs))))
    d = 2 * (max(qmax, 0) / 3) ** 1.5
    L = d + pmax + 1.0
    grid = np.linspace(-L, L, 901 if near else GRID)
    vals = np.array([g(lam, co) for lam in grid])
    best = float(vals.min())
    lam_best = float(grid[vals.argmin()])
    for i in np.argsort(vals)[:4]:
        lo, hi = grid[max(i - 1, 0)], grid[min(i + 1, len(grid) - 1)]
        r = minimize_scalar(lambda t: g(t, co), bounds=(lo, hi), method="bounded", options={"xatol": 1e-9})
        if r.fun < best:
            best, lam_best = float(r.fun), float(r.x)
    mult3 = best < 1e-6
    return {"idx": idx, "K": K, "a": a.tolist(), "phase": phase.tolist(), "c0": c0, "b": b.tolist(),
            "bphase": bphase.tolist(), "p0": p0, "qmax": qmax, "m": m, "gmin": best, "lam": lam_best,
            "mult3": bool(mult3)}


def main():
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 8
    seed = int(sys.argv[2]) if len(sys.argv) > 2 else 0
    workers = int(sys.argv[3]) if len(sys.argv) > 3 else 1
    near = len(sys.argv) > 4 and sys.argv[4] == "near"
    t0 = time.time()
    viol, conv_fail, pos, neg, posq = 0, 0, 0, 0, 0
    with Pool(workers) as pool:
        for r in pool.imap_unordered(instance, [(i, seed, near) for i in range(n)]):
            print(json.dumps(r), flush=True)
            if r["m"] >= 1e-9:
                pos += 1
                posq += r["qmax"] > 0
                viol += r["mult3"]
            elif r["m"] < -1e-3:
                neg += 1
                conv_fail += not r["mult3"]
    print(f"SUMMARY seed {seed}: {n} instances, {pos} with m >= 0 ({posq} of them with max q1 > 0), "
          f"multiplicity three among them: {viol}; {neg} with m < -1e-3, of which without multiplicity three "
          f"found: {conv_fail}; {time.time() - t0:.0f} s", flush=True)
    print("VERDICT:", "PASS" if viol == 0 else "FAIL (multiplicity three with m >= 0)")


if __name__ == "__main__":
    main()
