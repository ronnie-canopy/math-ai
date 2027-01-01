"""One multiplicity theorem for i J y' = (lambda W + R) y, W >= 0 of any rank, J of signature (p, q).

A. Reduction of the scalar operator of odd order: with B = B_0 + E of Lemma VII.2.1,
   S = (B_0^{-1} B)^{1/2} is a polynomial in a nilpotent matrix and S* B_0 S = B, exactly, for n = 3, 5, 7.
B. Periodic systems: rank K(E + i0) = n - 2r for weights W of rank one and two, and for the matrix Schroedinger operator
   on the strip (W = diag(1, 0), J = i(0, -1; 1, 0)).
C. Random cells of widely varying size (Pareto law cut at 3, so that rounding stays small):
   p exponents are positive and q negative at nonreal energy although W has rank one;
   forward flux log determinants give T_p on V and T_n - T_p on N. Quadrature also tests the partial sum bounds.
D. Theorem VII.4.12 at the boundary, for periodic systems with weights of rank one to three:
   the signs of the slopes of the vanishing exponents, and 2 pi nu' = sum of their absolute slopes + sigma_r,
   with nu' = (1/pi) mean of tr(W K(E + i0)).
"""

import sys
from multiprocessing import Pool

import numpy as np
import sympy as sp
from check_ergodic_systems import adj, frame, hermitian, random_form, spectral_matrix

GX, GW = np.polynomial.legendre.leggauss(12)


def flow(J, W, R, lam, t):
    w, v = np.linalg.eig(-1j * np.linalg.solve(J, R + lam * W))
    return (v * np.exp(t * w)[..., None, :]) @ np.linalg.inv(v)


def part_a(_):
    ok = True
    for n in (3, 5, 7):
        B0 = sp.zeros(n)
        for b in range(n):
            B0[b, n - 1 - b] = (-1) ** b
        # Hermitian (B0 has (-1)^b at (b, a), a + b = n - 1 even), E vanishes for a + b >= n - 2
        ok &= B0.T == B0
        E = sp.zeros(n)
        c = 0
        for a in range(n):
            for b in range(a, n):
                if a + b < n - 2:
                    c += 1
                    z = sp.Rational(c, 3) + (sp.I * sp.Rational(2 * c + 1, 5) if a != b else 0)
                    E[a, b], E[b, a] = z, sp.conjugate(z)
        X = (B0.inv() * E).applyfunc(sp.expand)
        S, term = sp.eye(n), sp.eye(n)
        for k in range(1, n):
            term = (term * X).applyfunc(sp.expand)
            S += sp.binomial(sp.Rational(1, 2), k) * term
        ok &= (term * X).applyfunc(sp.expand) == sp.zeros(n)
        ok &= (S.H * B0 * S - B0 - E).applyfunc(sp.expand) == sp.zeros(n)
        # the energy enters through e_1 e_1^T: B e_n = e_1
        ok &= (B0 + E)[:, n - 1] == sp.eye(n)[:, 0]
    return "A", bool(ok), "S* B_0 S = B with S polynomial, B e_n = e_1, orders 3, 5, 7"


def weight(rng, n, rank):
    a = rng.normal(size=(n, rank)) + 1j * rng.normal(size=(n, rank))
    return a @ a.conj().T / n


def part_b(_):
    rng = np.random.default_rng(1)
    bad, total, near, counts = 0, 0, 0.0, {}
    cases = [("weight", p, q, k) for p, q in [(1, 1), (2, 1), (1, 2), (3, 1), (2, 2), (3, 2)] for k in (1, 2)]
    cases += [("strip", 2, 2, 2), ("strip", 3, 3, 3)]
    for kind, p, q, k in cases:
        n = p + q
        for _ in range(8):
            if kind == "strip":
                one, zero = np.eye(p), np.zeros((p, p))
                # y = (u, -u'), -u'' + Q u = lambda u
                J = np.block([[zero, -1j * one], [1j * one, zero]])
                W = np.block([[one, zero], [zero, zero]]).astype(complex)
                R = np.array([np.block([[-h, zero], [zero, one]]) for h in hermitian(rng, (4,), p, 3.0)])
                energies = rng.uniform(0, 25, size=6)
            else:
                J, W = random_form(rng, p, q), weight(rng, n, k)
                R = hermitian(rng, (4,), n, 2.0)
                energies = rng.uniform(-4, 4, size=6)

            def monodromy(lam, J=J, W=W, R=R, n=n):
                m = np.eye(n)
                for f in flow(J, W, R, lam, 0.5):
                    m = f @ m
                return m

            for E in energies:
                logs = np.abs(np.log(np.abs(np.linalg.eigvals(monodromy(E)))))
                if np.any((logs > 1e-6) & (logs < 3e-2)):
                    continue
                zero_exponents = int(np.sum(logs <= 1e-6))
                sv = []
                for eps in (1e-6, 1e-8):
                    w, v = np.linalg.eig(monodromy(E + 1j * eps))
                    grow = np.abs(w) > 1
                    if grow.sum() != p:
                        break
                    sv.append(np.linalg.svd(spectral_matrix(J, v[:, grow], v[:, ~grow])[1], compute_uv=False))
                total += 1
                if len(sv) < 2:
                    bad += 1
                    continue
                change = sv[1] / sv[0]
                near = max(near, np.max(np.minimum(change, np.abs(change - 1))))
                bad += int(np.sum(change > 0.5)) != zero_exponents or zero_exponents < abs(p - q)
                key = (kind, p, q, zero_exponents)
                counts[key] = counts.get(key, 0) + 1
    return "B", bad == 0 and total > 250, (f"{total} cases, {bad} exceptions, ratios within {near:.1e} of 0 or 1; "
                                           f"{len(counts)} kinds: {counts}")


def part_c(args):
    p, q, seed = args
    rng = np.random.default_rng(seed)
    n, eps, samples, length, burn = p + q, 0.6, 200, 300, 70
    lam = 0.3 + 1j * eps
    J, W = random_form(rng, p, q), weight(rng, n, 1)
    size = np.minimum(rng.pareto(1.6, size=(length, samples)), 3.0)
    R = 0.6 * size[..., None, None] * hermitian(rng, (length, samples), n, 1.0)
    F = flow(J, W, R, lam, 1.0)
    Q = np.linalg.qr(rng.normal(size=(samples, n, n)) + 0j)[0]
    d, u = np.linalg.eigh(J)
    V = np.broadcast_to(u[:, d > 0], (samples, n, p)).copy()
    N = np.broadcast_to(u[:, d < 0], (samples, n, q)).copy()
    right = [None] * length
    for j in range(length - 1, -1, -1):
        N = np.linalg.qr(np.linalg.solve(F[j], N))[0]
        right[j] = N
    logs = np.zeros(n)
    up, down = np.zeros(p), np.zeros(q)
    steps = 0
    for j in range(length - burn):
        Q, r = np.linalg.qr(F[j] @ Q)
        if j >= burn:
            steps += 1
            logs += np.log(np.abs(np.diagonal(r, axis1=-2, axis2=-1))).mean(0)
            WV, WN = frame(J, V, 1), frame(J, right[j], -1)
            OV, ON = 0.0, 0.0
            for x, w in zip(GX, GW, strict=True):
                f = flow(J, W, R[j], lam, (x + 1) / 2)
                OV = OV + w / 2 * adj(f @ WV) @ W @ (f @ WV)
                ON = ON + w / 2 * adj(f @ WN) @ W @ (f @ WN)
            up += np.log1p(2 * eps * np.linalg.eigvalsh(OV)).mean(0)
            down += np.log(np.maximum(1 - 2 * eps * np.linalg.eigvalsh(ON), 1e-300)).mean(0)
        V = np.linalg.qr(F[j] @ V)[0]
    g, up, down = logs / steps, up / steps / 2, down / steps / 2
    Tp = g[:p].sum()
    err, errn = abs(up.sum() - Tp) / Tp, abs(down.sum() - (g.sum() - Tp)) / Tp
    slack = min([g[p - k:p].sum() - up[:k].sum() for k in range(1, p + 1)]
                + [down[:k].sum() - g[p:p + k].sum() for k in range(1, q + 1)])
    ok = err < 0.02 and errn < 0.02 and slack > -0.02 * Tp and g[p - 1] > 0 > g[p]
    return f"C ({p},{q})", ok, (f"exponents {np.round(g, 4)}, T_p against the left Gramian {err:.1e}, right {errn:.1e}, "
                                f"least slack {slack:.1e}")


def part_d(_):
    rng = np.random.default_rng(12)
    worst, signs, total, drift, sig, counts = 0.0, True, 0, 0.0, 0.0, {}
    for p, q in [(2, 1), (1, 2), (2, 2), (3, 1), (3, 2)]:
        n = p + q
        for trial in range(9):
            J, W = random_form(rng, p, q), weight(rng, n, 1 + trial % 3)
            R = hermitian(rng, (3,), n, 2.0)
            h = 1 / len(R)
            tau = np.trace(np.linalg.solve(J, W)).real

            def monodromy(lam, J=J, W=W, R=R, h=h, n=n):
                m = np.eye(n)
                for f in flow(J, W, R, lam, h):
                    m = f @ m
                return m

            def sums(lam, monodromy=monodromy):
                return np.concatenate(
                    [[0], np.cumsum(np.sort(np.log(np.abs(np.linalg.eigvals(monodromy(lam)))))[::-1])])

            for E in rng.uniform(-4, 4, size=4):
                T0 = sums(E)
                g = np.diff(T0)
                r = int(np.sum(g > 1e-7))
                # skip energies close to a band edge, and those without a vanishing exponent
                if np.any((np.abs(g) > 1e-7) & (np.abs(g) < 0.15)) or 2 * r == n:
                    continue

                # one-sided derivatives by Richardson extrapolation
                def slope(sign, T0=T0, E=E, sums=sums):
                    d = [(sums(E + sign * 1j * e) - T0) / e for e in (2e-5, 1e-5)]
                    return 2 * d[1] - d[0]

                up, down = slope(1), slope(-1)
                d = np.diff(up)
                # the slopes are large near a band edge, where the difference quotients are inaccurate
                if np.max(np.abs(d)) > 60:
                    continue
                w, v = np.linalg.eig(monodromy(E + 1e-7j))
                V, N = v[:, np.abs(w) > 1], v[:, np.abs(w) <= 1]
                density, m = 0.0, np.eye(n)
                for k in range(len(R)):
                    for x, wt in zip(GX, GW, strict=True):
                        f = flow(J, W, R[k], E + 1e-7j, h * (x + 1) / 2) @ m
                        density += h * wt / 2 * np.trace(W @ spectral_matrix(J, f @ V, f @ N)[1]).real
                    m = flow(J, W, R[k], E + 1e-7j, h) @ m
                sigma = up[r] + down[r]
                rhs = np.sum(np.abs(d[r: n - r])) + sigma
                total += 1
                signs &= bool(np.all(d[r:p] > 0) and np.all(d[p: n - r] < 0))
                worst = max(worst, abs(2 * density - rhs) / (1 + abs(rhs)))
                drift, sig = max(drift, abs(tau)), max(sig, abs(sigma))
                counts[(p, q, r)] = counts.get((p, q, r), 0) + 1
    return "D", total > 60 and signs and worst < 1e-3, (f"{total} cases {counts}, relative error {worst:.1e}, signs as stated: {signs}, "
                                                          f"largest |tau| {drift:.2f}, largest |sigma_r| {sig:.1e}")


def run(job):
    f, a = job
    return f(a)


if __name__ == "__main__":
    jobs = [(part_a, None), (part_b, None),
            (part_d, None)] + [(part_c, (p, q, 7 * p + q)) for p, q in [(2, 1), (1, 2), (2, 2), (3, 1)]]
    failed = 0
    with Pool(3) as pool:
        for name, ok, text in pool.imap(run, jobs):
            print(f"{'PASS' if ok else 'FAIL'}  {name}: {text}")
            failed += not ok
    print("ALL PASS" if not failed else f"{failed} FAILED")
    sys.exit(bool(failed))
