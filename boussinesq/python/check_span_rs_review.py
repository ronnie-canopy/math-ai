"""Referee check for a span [-r, s] extension of discrete_1 (Gemini draft, pasted by RD on 25 December 2026).

Claude, 25 December 2026. Monic N-periodic operators psi_{n+s} + sum_{k=-r}^{s-1} a_{n,k} psi_{n+k}.
 (a) Geometric genus of the Bloch curve by branch-point monodromy (finite branch points and the circle at
     infinity), against the draft's g = (d(N-1) - gcd(N,r) - gcd(N,s) + 2)/2, which is also the number of
     interior lattice points of the Newton triangle (0,0), (d,0), (r,N) by Pick. Also records deg Disc_w F
     and the number of points at infinity, which contradict the draft's Lemma 2.1 and N(d-1) when gcd(N,s) > 1.
 (b) G_0 from a finite section against spectral projector entries (s+1, 1) of the monodromy at site 1:
     G_0 is minus the SUM over the s large sheets (equivalently plus the sum over the r small sheets), and we test
     individual signed projector entries in both groups. These examples do not prove a generic degree.
"""

import random
from math import gcd

import mpmath as mp
import numpy as np
import sympy as sp

z, w = sp.symbols("z w")


def bloch(r, s, N, seed):
    rnd = random.Random(seed)
    d = r + s
    M = sp.eye(d)
    for n in range(N):
        a = {k: sp.Rational(rnd.randint(-9, 9), rnd.randint(1, 5)) for k in range(-r, s)}
        if a[-r] == 0:
            a[-r] = 1
        T = sp.zeros(d, d)
        # Psi_n = (psi_{n+s-1}, ..., psi_{n-r}); psi_{n+s} = z psi_n - sum a_k psi_{n+k}
        for col in range(d):
            k = s - 1 - col
            T[0, col] = -a[k] + (z if k == 0 else 0)
        for i in range(1, d):
            T[i, i - 1] = 1
        M = T * M
    F = sp.expand((M - w * sp.eye(d)).det() * (-1) ** d)
    return sp.Poly(F, w)


def roots_w(Fp, zv):
    cs = [complex(sp.N(c.subs(z, zv))) if c.free_symbols else complex(c) for c in Fp.all_coeffs()]
    return mp.polyroots(cs, maxsteps=200, extraprec=200)


def perm_around(Fp, center, rad, steps=400):
    start = [complex(x) for x in roots_w(Fp, center + rad)]
    cur = list(start)
    for j in range(1, steps + 1):
        zv = center + rad * mp.exp(2j * mp.pi * j / steps)
        new = [complex(x) for x in roots_w(Fp, zv)]
        cur = [min(new, key=lambda y, c=c: abs(y - c)) for c in cur]
    perm = [min(range(len(start)), key=lambda i, c=c: abs(start[i] - c)) for c in cur]
    return perm


def cycles(perm):
    if sorted(perm) != list(range(len(perm))):
        raise ValueError(f"Root tracking failed to produce a permutation: {perm}")
    seen, cnt = set(), 0
    for i in range(len(perm)):
        if i not in seen:
            cnt += 1
            j = i
            while j not in seen:
                seen.add(j)
                j = perm[j]
    return cnt


def genus(r, s, N, seed=1):
    mp.mp.dps = 30
    Fp = bloch(r, s, N, seed)
    d = r + s
    disc = sp.Poly(sp.discriminant(Fp.as_expr(), w), z)
    bps = [complex(x) for x in mp.polyroots([complex(c) for c in disc.all_coeffs()], maxsteps=400, extraprec=400)]
    # cluster close roots (multiple roots of disc)
    pts = []
    for b in bps:
        if all(abs(b - p) > 1e-6 for p in pts):
            pts.append(b)
    R = 0
    for p in pts:
        rad = min([abs(p - q) for q in pts if q != p] + [1.0]) / 3
        R += d - cycles(perm_around(Fp, p, rad))
    big = 3 * max(abs(p) for p in pts) + 10
    perm_inf = perm_around(Fp, 0, big, steps=2000)
    Rinf = d - cycles(perm_inf)
    g = 1 - d + (R + Rinf) / 2
    gem = ((r + s) * (N - 1) - gcd(N, r) - gcd(N, s) + 2) / 2
    return g, gem, disc.degree(), len(pts), cycles(perm_inf)



rng = np.random.default_rng(3)


def projector_test(r, s, N, zv, size=300):
    d = r + s
    a = {(n, k): rng.uniform(-1, 1) + 1j * rng.uniform(-1, 1) for n in range(N) for k in range(-r, s)}
    # finite section of L - z on sites -size..size
    idx = range(-size, size + 1)
    Lm = np.zeros((len(idx), len(idx)), complex)
    for i, n in enumerate(idx):
        for k in range(-r, s + 1):
            j = i + k
            if 0 <= j < len(idx):
                Lm[i, j] += 1.0 if k == s else a[(n % N, k)]
        Lm[i, i] -= zv
    e0 = np.zeros(len(idx))
    e0[size] = 1
    G0 = np.linalg.solve(Lm, e0)[size]

    def T(n):
        Tm = np.zeros((d, d), complex)
        for col in range(d):
            k = s - 1 - col
            Tm[0, col] = -a[(n % N, k)] + (zv if k == 0 else 0)
        for i in range(1, d):
            Tm[i, i - 1] = 1
        return Tm

    M = np.eye(d, dtype=complex)
    for n in range(1, N + 1):  # monodromy at site 1: Psi_{1+N} = M Psi_1
        M = T(n) @ M
    ev, V = np.linalg.eig(M)
    U = np.linalg.inv(V)  # rows are left eigenvectors with U V = I
    order = np.argsort(-abs(ev))
    P = [np.outer(V[:, i], U[i, :]) for i in order]  # projectors, large first
    ent = [p[s, 0] for p in P]  # entry (s+1, 1), 1-based
    tot = -sum(ent[:s])
    single = min([abs(G0 + x) for x in ent[:s]] + [abs(G0 - x) for x in ent[s:]])
    print(f"(b) (r,s,N)=({r},{s},{N}), z={zv}: G0 = {G0:.8f}; |G0 + sum_large| = {abs(G0 - tot):.2e}; "
          f"|G0 - sum_small| = {abs(G0 - sum(ent[s:])):.2e}; best single sheet off by {single:.2e}")
    split = abs(ev[order[s]]) < 1 < abs(ev[order[s - 1]])
    return split and max(abs(G0 - tot), abs(G0 - sum(ent[s:]))) < 1e-10, single


def main():
    ok = True
    for r, s, N in [(2, 1, 2), (2, 1, 3), (1, 2, 2), (1, 2, 4), (1, 3, 3), (2, 3, 2), (3, 2, 2)]:
        gg, gem, dd, _nb, cinf = genus(r, s, N)
        print(f"(a) (r,s,N)=({r},{s},{N}): monodromy genus {gg:g}, draft formula {gem:g}, deg Disc {dd} "
              f"(draft N(d-1) = {N * (r + s - 1)}), points at infinity {cinf} (draft {gcd(N, r) + gcd(N, s)})", flush=True)
        ok &= gg == gem
    for args in [(2, 1, 3, 25.0), (2, 3, 2, 25.0), (3, 2, 3, 25.0), (1, 2, 3, 25.0)]:
        good, single = projector_test(*args)
        ok &= good
        if min(args[0], args[1]) >= 2:
            ok &= single > 1e-6  # well above the 1e-10 agreement tolerance
        else:
            ok &= single < 1e-10
    print("ALL PASS" if ok else "FAIL")
    return ok


if __name__ == "__main__":
    raise SystemExit(0 if main() else 1)
