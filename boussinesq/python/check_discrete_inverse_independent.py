"""Claude's independent check of the period-three inverse in discrete_1_trigonal_green.tex (review #88).

The note (Codex) proves that a generic diagonal germ G_0 of a monic period-three operator
(L psi)(n) = psi(n+1) + b_n psi(n) + c_n psi(n-1) + d_n psi(n-2) has exactly 20 preimages, by an explicit factorization
of a sextic.  This script does not use that factorization.

 A. Exhaustion by elimination.  The germ determines the Bloch curve F(z, w) = -w^2 det(z - L(w)) and the site-zero
    minor A = w det((z - L(w))_{11..}) (field argument of the note, checked by hand).  The nine coefficient equations
    "same F, same A" are solved by a Groebner basis over Q for the example b = (-4,-3,2), c = (5,5,4), d = (1,3,2):
    20 solutions with multiplicity, the eliminant in b_1 has degree 20 and is square-free, all 20 are real and exactly
    12 have positive off-diagonal entries.  The 20 operators have equal return moments (L^j)_{00}, j <= 18, computed
    by matrix powers, and pairwise distinct b_1; the reflected transpose R L^t R pairs them (ten pairs).
 B. Validation on a known case (two sheets).  For monic period-N operators of span [-1, 1] (Jacobi matrices in monic
    gauge) the same elimination gives 2^(N-1) = 2^g preimages, N = 2, 3, 4: the classical left/right choice for each
    of the g Dirichlet zeros.  With three sheets, the 2g zeros are split g + g: C(2g, g).
 C. Walks (Theorem 4.1 of the note).  lambda = rho(1), the second positive root m_* of F(lambda, w), Perron property
    of lambda for L(m_*) for all twelve positive operators, the ground-state generators Q (zero row sums, positive
    rates), equal return probabilities of the 24 walks computed from the generators themselves on a ring of 90 sites at
    short times, the forward-rate product m (third derivative of P_0(X_t = 3)), and the drift signs.

Run from python.  About 20 s.
"""

from __future__ import annotations

import random

import numpy as np
import sympy as sp
from scipy.linalg import expm

z, w = sp.symbols("z w")


def bloch(N: int, coef: dict[int, list]) -> sp.Matrix:
    M = sp.zeros(N, N)
    for n in range(N):
        for j, cj in coef.items():
            m = n + j
            M[n, m % N] += cj[n] * w ** (m // N)
    return M


def same_germ_equations(N: int, coef: dict[int, list], values: list, wpow: int):
    syms = [s for v in coef.values() for s in v if isinstance(s, sp.Symbol)]
    M = z * sp.eye(N) - bloch(N, coef)
    F = sp.expand(sp.cancel(-(w ** wpow) * M.det()))
    num, _ = sp.fraction(sp.together(sp.cancel(M[1:, 1:].det())))
    A = sp.expand(num)
    sub = dict(zip(syms, values))
    eqs = set()
    for e in (F, A):
        for co in sp.Poly(sp.expand(e - e.subs(sub)), z, w).coeffs():
            if co != 0:
                eqs.add(sp.expand(co))
    return syms, sorted(eqs, key=str)


def count_solutions(eqs: list, syms: list) -> int:
    G = sp.groebner(eqs, *syms, order="grevlex")
    assert G.is_zero_dimensional
    lead = [sp.Poly(g, *syms).monoms(order="grevlex")[0] for g in G.exprs]
    nv = len(syms)
    stack, seen, cnt = [(0,) * nv], {(0,) * nv}, 0
    while stack:
        m = stack.pop()
        if any(all(m[i] >= ld[i] for i in range(nv)) for ld in lead):
            continue
        cnt += 1
        for i in range(nv):
            mm = tuple(m[k] + (k == i) for k in range(nv))
            if mm not in seen:
                seen.add(mm)
                stack.append(mm)
    return cnt


def moments(x: np.ndarray, K: int) -> np.ndarray:
    b, c, d = x[:3], x[3:6], x[6:]
    size = 3 * (2 * K + 4)
    o = size // 2 - (size // 2) % 3
    L = np.zeros((size, size))
    for n in range(size):
        r = (n - o) % 3
        if n + 1 < size:
            L[n, n + 1] = 1
        L[n, n] = b[r]
        if n >= 1:
            L[n, n - 1] = c[r]
        if n >= 2:
            L[n, n - 2] = d[r]
    v = np.zeros(size)
    v[o] = 1
    out = []
    for _ in range(K):
        v = L @ v
        out.append(v[o])
    return np.array(out)


def part_A() -> list[np.ndarray]:
    B, C, D = sp.symbols("b0:3"), sp.symbols("c0:3"), sp.symbols("d0:3")
    example = [-4, -3, 2, 5, 5, 4, 1, 3, 2]
    syms, eqs = same_germ_equations(3, {1: [1] * 3, 0: list(B), -1: list(C), -2: list(D)}, example, 2)
    assert len(eqs) == 9
    assert count_solutions(eqs, syms) == 20
    order = [B[0], B[2], *C, *D, B[1]]
    GL = sp.groebner(eqs, *order, order="lex")
    elim = sp.Poly(next(g for g in GL.exprs if g.free_symbols <= {B[1]}), B[1])
    assert elim.degree() == 20 and sp.gcd(elim, elim.diff()).degree() == 0
    # each b_1 root, then the other eight by Newton on the full system from the forced values
    f = sp.lambdify([syms], eqs, "numpy")
    Jf = sp.lambdify([syms], sp.Matrix(eqs).jacobian(syms), "numpy")
    rng = np.random.default_rng(0)
    sols = []
    for r in elim.nroots(n=30):
        b1 = complex(r)
        b2 = -1 - b1
        c2 = b1 * b2 + 10
        for _ in range(500):
            x = np.array([-5 - b1 - b2, b1, b2, *(3 * rng.normal(size=2)), c2,
                          3 * rng.normal(), 12 / c2, 3 * rng.normal()], dtype=complex)
            for _ in range(60):
                F_ = np.array(f(x), dtype=complex)
                if np.linalg.norm(F_) < 1e-12:
                    break
                x = x - np.linalg.lstsq(np.array(Jf(x), dtype=complex), F_, rcond=None)[0]
            if np.linalg.norm(np.array(f(x), dtype=complex)) < 1e-10 and abs(x[1] - b1) < 1e-8:
                sols.append(x)
                break
        else:
            raise AssertionError(f"no solution found over b1 = {b1}")
    assert all(np.abs(s.imag).max() < 1e-8 for s in sols)
    sols = [s.real for s in sols]
    positive = [s for s in sols if s[3:].min() > 0]
    assert len(positive) == 12
    m0 = moments(np.array(example, dtype=float), 18)
    worst = max(np.abs((moments(s, 18) - m0) / (1 + np.abs(m0))).max() for s in sols)
    assert worst < 1e-9, worst
    b1s = sorted(s[1] for s in sols)
    assert min(np.diff(b1s)) > 1e-6
    # reflected transpose R L^t R (b_n -> b_{-n}, c_n -> c_{1-n}, d_n -> d_{2-n}) permutes the 20 without fixed points
    perm = [0, 2, 1, 4, 3, 5, 8, 7, 6]
    for s in sols:
        t = s[perm]
        assert any(np.abs(t - u).max() < 1e-8 for u in sols) and np.abs(t - s).max() > 1e-6
    print(f"A  period 3: Groebner count 20, eliminant degree 20 square-free, 20 real, 12 positive, reflected "
          f"transpose pairs them; moments j <= 18 agree to {worst:.1e}")
    return positive


def part_B() -> None:
    random.seed(3)
    for N in (2, 3, 4):
        B, C = list(sp.symbols(f"b0:{N}")), list(sp.symbols(f"c0:{N}"))
        vals = [random.randint(-5, 5) for _ in B] + [random.randint(1, 6) for _ in C]
        syms, eqs = same_germ_equations(N, {1: [1] * N, 0: B, -1: C}, vals, 1)
        cnt = count_solutions(eqs, syms)
        assert cnt == 2 ** (N - 1), (N, cnt)
    print("B  two sheets (monic span [-1,1]), periods 2, 3, 4: 2, 4, 8 preimages = 2^g")


def bloch_num(x: np.ndarray, wv: float) -> np.ndarray:
    b, c, d = x[:3], x[3:6], x[6:]
    return np.array([[b[0], 1 + d[0] / wv, c[0] / wv],
                     [c[1], b[1], 1 + d[1] / wv],
                     [wv + d[2], c[2], b[2]]])


def perron(M: np.ndarray) -> tuple[float, np.ndarray]:
    ev, V = np.linalg.eig(M)
    k = np.argmax(ev.real)
    v = V[:, k].real
    v = v / v[np.argmax(np.abs(v))]
    return ev[k].real, v


def generator(x: np.ndarray, lam: float, m: float, h3: np.ndarray, sites: int) -> np.ndarray:
    """Ground-state generator Q_ij = L_ij h_j/h_i - lam delta_ij on a ring of `sites` sites (rates periodic)."""
    b, c, d = x[:3], x[3:6], x[6:]

    def h(n):
        return h3[n % 3] * m ** (n // 3)
    Q = np.zeros((sites, sites))
    for n in range(sites):
        r = n % 3
        Q[n, (n + 1) % sites] += h(n + 1) / h(n)
        Q[n, (n - 1) % sites] += c[r] * h(n - 1) / h(n)
        Q[n, (n - 2) % sites] += d[r] * h(n - 2) / h(n)
        Q[n, n] += b[r] - lam
    return Q


def part_C(positive: list[np.ndarray]) -> None:
    lam, _ = perron(bloch_num(positive[0], 1.0))
    roots = np.roots([1, -(27 * lam + 185), -6])
    m_star = roots.real.max()
    assert m_star > 1 and roots.real.min() < 0
    returns, drifts, exit_rates = {}, {1.0: [], m_star: []}, {1.0: [], m_star: []}
    ts = (0.01, 0.03, 0.06)
    for x in positive:
        for m in (1.0, m_star):
            rho, h3 = perron(bloch_num(x, m))
            assert abs(rho - lam) < 1e-9 * lam and h3.min() > 0
            Q = generator(x, lam, m, h3, 90)
            assert np.abs(Q.sum(axis=1)).max() < 1e-9 and (Q - np.diag(np.diag(Q))).min() >= 0
            o = 45
            returns.setdefault("all", []).append([expm(t * Q)[o, o] for t in ts])
            # forward-rate product = m
            assert abs(Q[o, o + 1] * Q[o + 1, o + 2] * Q[o + 2, o + 3] - m) < 1e-9 * m
            exit_rates[m].append(-Q[o + 1, o + 1])
            # drift = 3 m rho'(m), by a central difference of the Perron root
            eps = 1e-6 * m
            drifts[m].append(3 * m * (perron(bloch_num(x, m + eps))[0] - perron(bloch_num(x, m - eps))[0]) / (2 * eps))
    R = np.array(returns["all"])
    spread = np.abs(R - R[0]).max()
    assert spread < 1e-12, spread
    for m in (1.0, m_star):
        assert np.ptp(drifts[m]) < 1e-5 and min(np.diff(sorted(exit_rates[m]))) > 1e-6
    assert np.mean(drifts[1.0]) < 0 < np.mean(drifts[m_star])
    print(f"C  24 walks: lambda = {lam:.6f}, m_* = {m_star:.5f}; returns agree to {spread:.1e}; "
          f"drifts {np.mean(drifts[1.0]):.5f} and {np.mean(drifts[m_star]):.5f}; exit rates at site 1 distinct")


def main() -> None:
    positive = part_A()
    part_B()
    part_C(positive)
    print("ALL PASS")


if __name__ == "__main__":
    main()
