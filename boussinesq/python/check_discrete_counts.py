"""How many monic period-N operators of span [-2, 1] share one diagonal Green function?  (notes/discrete-analogue.md,
§5)

L psi(n) = psi(n+1) + b_n psi(n) + c_n psi(n-1) + d_n psi(n-2).  The germ of G_0 at infinity determines the Bloch curve
F(z, w) = -w^2 det(z - L(w)) and the site-zero minor A (discrete_1_trigonal_green.tex, proof of Theorem 1.1; the field
argument uses only that the cover has degree three and the divisor of w).  We count the solutions of "same F, same A".

Conjecture tested: the count is C(2g, g), g = floor(3(N-1)/2) the genus (the 2g zeros of A on the curve are split
g + g between the right divisor D and the left divisor E).  For two sheets (Jacobi) the count is 2^g, g = N - 1
(check_discrete_inverse_independent.py, part B).

 N = 2: Groebner basis over Q, genus 1, count 2 = C(2,1).
 N = 3: 20 = C(6,3) (check_discrete_inverse_independent.py, part A, and the note's Theorem 1.1).
 N = 4: monodromy, genus 4, count 70 = C(8,4) (about 2 min).
 N = 4 (option --wolfram, about a minute, needs a local Wolfram Engine): an exact Groebner basis over Q, count 70.
 N = 5 (option --period5, about 40 min): genus 6, count 924 = C(12,6).  Run of 20 December 2026: 924 after 16
        loops, no new solution in the 17th; all 924 genuine (min abs(d) 3e-5, product of d fixed), return moments
        j <= 30 equal to 1e-9 relative, 196 real.

Monodromy: loops y0 -> y1 -> y2 -> y_end in the space of generating operators, y_end a known solution, so the
(possibly overdetermined) system stays consistent and the generated group is transitive.  Trap: closed loops
y0 -> y1 -> y2 -> y0 only generate the stabilizer of y0's sheet (7 of 70 found for N = 4).  Monodromy finds a lower
bound for the count; agreement with C(2g, g) and stalling of further loops is evidence, not proof. The exact count for
N = 4 is also an upper bound, so the 70 solutions found are all of them, and each is simple.
"""

from __future__ import annotations

import sys
import time
from functools import lru_cache
from math import comb

import numpy as np
import sympy as sp

z, w = sp.symbols("z w")


@lru_cache(maxsize=3)
def data_polys(N: int):
    B, C, D = list(sp.symbols(f"b0:{N}")), list(sp.symbols(f"c0:{N}")), list(sp.symbols(f"d0:{N}"))
    M = sp.zeros(N, N)
    for n in range(N):
        for j, cj in {1: [1] * N, 0: B, -1: C, -2: D}.items():
            m = n + j
            M[n, m % N] += cj[n] * w ** (m // N)
    Mz = z * sp.eye(N) - M
    F = sp.expand(sp.cancel(-(w ** 2) * Mz.det()))
    A = sp.expand(sp.fraction(sp.together(sp.cancel(Mz[1:, 1:].det())))[0])
    polys = [c for e in (F, A) for c in sp.Poly(e, z, w).coeffs() if sp.expand(c).free_symbols]
    return tuple(B + C + D), tuple(polys), F, A


def genus(F_num) -> int:
    disc = sp.discriminant(F_num, w)
    assert sp.degree(sp.gcd(disc, disc.diff(z)), z) == 0
    N_ram = 1 if sp.degree(sp.Poly(F_num, w).coeffs()[1], z) % 2 else 0  # odd N: P_- ramified
    return (-6 + sp.degree(disc, z) + N_ram + 2) // 2


def groebner_count(eqs, syms) -> int:
    G = sp.groebner(eqs, *syms, order="grevlex")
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


def monodromy_count(N: int, y0: np.ndarray, seed: int = 5, stale_loops: int = 3) -> list[np.ndarray]:
    syms, polys, _, _ = data_polys(N)
    Ef = sp.lambdify([syms], polys, "numpy")
    Jf = sp.lambdify([syms], sp.Matrix(polys).jacobian(syms), "numpy")

    def E(x):
        return np.array(Ef(x), dtype=complex)

    def J(x):
        return np.asarray(Jf(x), dtype=complex)
    assert np.linalg.matrix_rank(J(y0)) == 3 * N
    rng = np.random.default_rng(seed)

    def newton(x, p, iters):
        for _ in range(iters):
            dx = np.linalg.lstsq(J(x), p - E(x), rcond=None)[0]
            x = x + dx
            if np.linalg.norm(dx) < 1e-12 * (1 + np.linalg.norm(x)):
                return x, True
        return x, np.linalg.norm(E(x) - p) < 1e-9 * (1 + np.linalg.norm(p))

    def track(x, ya, yb):
        s, h = 0.0, 0.02
        while s < 1:
            h = min(h, 1 - s)
            try:
                xn, ok = newton(x, E(ya + (s + h) * (yb - ya)), 4)
            except np.linalg.LinAlgError:
                ok = False
            if ok and np.linalg.norm(xn - x) < 0.1 * (1 + np.linalg.norm(x)):
                x, s, h = xn, s + h, min(2 * h, 0.05)
            else:
                h /= 2
                if h < 1e-10:
                    return None
        return x

    def known(y, pool):
        return any(np.abs(y - s).max() < 1e-6 * (1 + np.abs(s).max()) for s in pool)

    sols, p0, stale, t0 = [y0.astype(complex)], E(y0), 0, time.time()
    while stale < stale_loops:
        y1 = y0 + 2 * (rng.normal(size=3 * N) + 1j * rng.normal(size=3 * N))
        y2 = y0 + 2 * (rng.normal(size=3 * N) + 1j * rng.normal(size=3 * N))
        yend = sols[rng.integers(len(sols))]
        new = []
        for x in sols:
            y = x
            for a, b in ((y0, y1), (y1, y2), (y2, yend)):
                y = track(y, a, b)
                if y is None:
                    break
            if y is None:
                continue
            y, ok = newton(y, p0, 10)
            if ok and not known(y, sols) and not known(y, new):
                new.append(y)
        sols += new
        stale = stale + 1 if not new else 0
        print(f"   N={N}: {len(sols)} solutions ({time.time() - t0:.0f} s)", flush=True)
    return sols


def main() -> None:
    # N = 2 by Groebner basis
    vals2 = [1, -2, 3, 2, 1, 3]
    syms, polys, F, _ = data_polys(2)
    sub = dict(zip(syms, vals2))
    eqs = [sp.expand(p - p.subs(sub)) for p in polys]
    g2 = genus(sp.expand(F.subs(sub)))
    n2 = groebner_count(eqs, syms)
    assert (g2, n2) == (1, comb(2, 1)), (g2, n2)
    print(f"N=2: genus {g2}, Groebner count {n2} = C(2,1)")
    vals4 = [-2, 1, 3, -1, 3, 1, 2, 4, 1, 2, 3, 2]
    if "--wolfram" in sys.argv:
        from groebner_count import count
        syms, polys, _, _ = data_polys(4)
        sub = dict(zip(syms, vals4))
        n4 = count([p - p.subs(sub) for p in polys], syms)
        assert n4 == comb(8, 4), n4
        print(f"N=4: exact Groebner count over Q {n4} = C(8,4), by the Wolfram Engine")
    runs = [(4, vals4)]
    if "--period5" in sys.argv:
        runs.append((5, [-2, 1, 3, -1, 2, 3, 1, 2, 4, 2, 1, 2, 3, 1, 2]))
    for N, vals in runs:
        syms, polys, F, _ = data_polys(N)
        g = genus(sp.expand(F.subs(dict(zip(syms, vals)))))
        sols = monodromy_count(N, np.array(vals, dtype=complex))
        assert len(sols) == comb(2 * g, g), (N, g, len(sols))
        assert min(np.abs(np.array(sols)[:, 2 * N:]).min(axis=1)) > 0
        print(f"N={N}: genus {g}, monodromy count {len(sols)} = C({2 * g},{g})")
    print("ALL PASS")


if __name__ == "__main__":
    main()
