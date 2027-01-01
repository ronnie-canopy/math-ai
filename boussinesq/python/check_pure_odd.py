"""X.4.1. Removing singular spectrum by a local perturbation in every odd order, and for systems of signature (p, q).

A. One energy, order n = 3, 5, 7: the first variations of the transfer matrix in the n - 1 real coefficients span the
   whole
   Lie algebra (dimension n^2 - 1).  The conditions D_j(M) = 0, M' = A M + M A*, and their derivatives at one point have
   rank n^2 - 1 on matrices M(0), for random Taylor coefficients.  Exact: the rank modulo a prime is a lower bound.
B. The step of the proof at a singular pair (X, Y) of contractions with ker(1 - Y* X) of dimension mu: the derivative of
   (Im <a, Ma>, <a', Ma>, <X a~, e_i>) in the group directions has the rank 2 mu - 1 + 2 |p - q|.  Numerical.
C. P(smallest singular value of 1 - Y* X < h) is of the order h^(1 + |p - q|) for X uniform on the isometries C^p ->
   C^q,
   also if Y is not an isometry (then smaller).  Monte Carlo.
The spectral conclusion is not tested.
"""
import sys
from math import comb

import numpy as np

FAIL = []


def report(name, ok, note=''):
    print(('PASS ' if ok else 'FAIL ') + name + (': ' + note if note else ''))
    if not ok:
        FAIL.append(name)


def prime_with_i():
    p = 998244353                                                     # 1 mod 4, 3 is a primitive root
    i = pow(3, (p - 1) // 4, p)
    assert i * i % p == p - 1
    return p, i


def rank_mod(rows, p):
    rows, r = [list(v) for v in rows], 0
    for c in range(len(rows[0])):
        k = next((j for j in range(r, len(rows)) if rows[j][c]), None)
        if k is None:
            continue
        rows[r], rows[k] = rows[k], rows[r]
        inv = pow(rows[r][c], p - 2, p)
        rows[r] = [x * inv % p for x in rows[r]]
        for j in range(r + 1, len(rows)):
            f = rows[j][c]
            if f:
                rows[j] = [(x - f * y) % p for x, y in zip(rows[j], rows[r])]
        r += 1
    return r


def coefficients(im, n, g, order, p):
    """Taylor lists mod p of h_l in H = i d^n + sum_l h_l d^l from the real functions g_j;
    im = +-i gives the conjugate."""
    h = [[0] * order for _ in range(n)]

    def add(row, func, der, c):                                       # h_row += c * func^(der)
        for t in range(order):
            fac = 1
            for s in range(der):
                fac = fac * (t + der - s) % p
            if t + der < len(func):
                h[row][t] = (h[row][t] + c * fac * func[t + der]) % p
    for j in range(n - 1):
        m, sg = j // 2, (-1) ** (j // 2)
        if j % 2 == 0:                                                # (-1)^m d^m g d^m
            for s in range(m + 1):
                add(2 * m - s, g[j], s, sg * comb(m, s))
        else:                                                         # i (-1)^m (d^m g d^(m+1) + d^(m+1) g d^m)
            for s in range(m + 1):
                add(2 * m + 1 - s, g[j], s, im * sg * comb(m, s))
            for s in range(m + 2):
                add(2 * m + 1 - s, g[j], s, im * sg * comb(m + 1, s))
    return h


def part_a(rng):
    p, I = prime_with_i()
    ok, out = True, []
    for n in (3, 5, 7):
        order = 2 * n + 4                                             # Taylor coefficients kept
        g = [[int(t) for t in rng.integers(1, 10 ** 6, order + n)] for _ in range(n - 1)]    # real functions g_j
        lam = int(rng.integers(1, 10 ** 6))
        last = []
        for im in (I, p - I):                                         # u^(n) = (lam u - sum h_l u^(l)) / (+- i)
            h, inv = coefficients(im, n, g, order, p), pow(im, p - 2, p)
            last.append([[(inv * ((lam if (l == 0 and t == 0) else 0) - h[l][t])) % p for t in range(order)]
                         for l in range(n)])
        # M_{ab}(x) = sum of u^(a) conj(v)^(b): Taylor coefficients as linear forms in M(0)
        size = n * n
        M = [[[[0] * size for _ in range(n)] for _ in range(n)]]
        for a in range(n):
            for b in range(n):
                M[0][a][b][a * n + b] = 1
        for t in range(order - 1):
            new = [[None] * n for _ in range(n)]
            inv = pow(t + 1, p - 2, p)
            for a in range(n):
                for b in range(n):
                    v = np.zeros(size, dtype=object)
                    if a < n - 1:
                        v = v + np.array(M[t][a + 1][b], dtype=object)
                    else:
                        for l in range(n - 1):
                            for s in range(t + 1):
                                v = v + last[0][l][s] * np.array(M[t - s][l][b], dtype=object)
                    if b < n - 1:
                        v = v + np.array(M[t][a][b + 1], dtype=object)
                    else:
                        for l in range(n - 1):
                            for s in range(t + 1):
                                v = v + last[1][l][s] * np.array(M[t - s][a][l], dtype=object)
                    new[a][b] = [int(x) * inv % p for x in v]
            M.append(new)
        rows = []
        for t in range(order):
            for j in range(n - 1):
                m = j // 2
                if j % 2 == 0:
                    rows.append(M[t][m][m])
                else:
                    rows.append([(x - y) % p for x, y in zip(M[t][m + 1][m], M[t][m][m + 1])])
        r = rank_mod(rows, p)
        ok &= r == n * n - 1
        out.append(f'n = {n}: {r}')
    report('A rank n^2 - 1 of the first variations', ok, ', '.join(out))


def unitary(rng, q, size=None):
    s = (q, q) if size is None else (size, q, q)
    z = rng.normal(size=s) + 1j * rng.normal(size=s)
    a, r = np.linalg.qr(z)
    d = np.diagonal(r, axis1=-2, axis2=-1)
    return a * (d / abs(d))[..., None, :]


def coordinates(X, Y, E, mu):
    """Im <a, Ma>, <a', Ma>, <X a~, e_i> for a = first unit vector, with K spanned by the first mu unit vectors."""
    p = X.shape[1]
    S = np.eye(p) - Y.conj().T @ X
    a = np.zeros(p, complex)
    a[0] = 1
    if p > mu:
        a[mu:] = -np.linalg.solve(S[mu:, mu:], S[mu:, 0])
    w, z = S @ a, E.conj().T @ (X @ a)
    return np.r_[w[0].imag, w[1:mu].real, w[1:mu].imag, z.real, z.imag]


def part_b(rng):
    ok, count = True, 0
    for p, q in ((1, 2), (2, 3), (3, 4), (2, 4), (3, 5), (2, 2), (3, 3)):
        for mu in range(1, p + 1):
            for full in (0, 1):                                       # contractions with or without isometric rest

                rest = p - mu
                Yr, Xr = np.zeros((q - mu, rest), complex), np.zeros((q - mu, rest), complex)
                if rest:
                    f = (np.ones(rest), np.ones(rest)) if full else (rng.uniform(0, 0.9, rest), rng.uniform(0, 1, rest))
                    Yr = unitary(rng, q - mu)[:, :rest] * f[0] @ unitary(rng, rest)
                    Xr = unitary(rng, q - mu)[:, :rest] * f[1] @ unitary(rng, rest)
                    if full and q == p:
                        Xr = -Yr                                      # keep 1 - Y* X invertible on the rest
                X0, Y = np.eye(q, p, dtype=complex), np.eye(q, p, dtype=complex)
                X0[mu:, mu:], Y[mu:, mu:] = Xr, Yr
                # a = first basis vector of K = span(e_1..e_mu); d unit vectors orthogonal to ran Y
                u = np.linalg.svd(Y)[0]
                E = u[:, p:]

                J, eps = [], 1e-6
                for i in range(q):
                    for j in range(i + 1):
                        for c in ((1,) if i == j else (1, 1j)):
                            h = np.zeros((q, q), complex)
                            h[i, j], h[j, i] = c, np.conj(c)
                            w, U = np.linalg.eigh(h)
                            rot = [U * np.exp(1j * s * eps * w) @ U.conj().T for s in (1, -1)]
                            J.append((coordinates(rot[0] @ X0, Y, E, mu)
                                      - coordinates(rot[1] @ X0, Y, E, mu)) / (2 * eps))
                sv = np.linalg.svd(np.array(J), compute_uv=False)
                want = 2 * mu - 1 + 2 * (q - p)
                ok &= len(sv) == want and sv[-1] > 1e-3
                count += 1
    report('B derivative onto at singular pairs', ok, f'{count} pairs with p <= 3, q <= 5')


def part_c(rng):
    ok = True
    for p, q, s in ((1, 2, None), (2, 3, None), (3, 4, None), (1, 3, None), (2, 4, None), (2, 2, None), (2, 3, 0.3),
                    (2, 3, 0.95)):
        Y = np.eye(q, p, dtype=complex)
        if s is not None:
            Y[p - 1, p - 1] = s
        d, low = q - p, []
        for _ in range(1 if d < 2 else 4):
            X = unitary(rng, q, 400000)[:, :, :p]
            S = np.eye(p) - Y.conj().T @ X
            low.append(np.linalg.svd(S, compute_uv=False)[:, -1] if p > 1 else abs(S[:, 0, 0]))
        low = np.concatenate(low)
        hs = np.array([0.05, 0.1, 0.2]) if d < 2 else np.array([0.05, 0.1, 0.15])
        P = np.array([np.mean(low < h) for h in hs])
        slope = np.log(P[-1] / P[0]) / np.log(hs[-1] / hs[0])
        good = slope > d + 1 - 0.2 and (s is not None or slope < d + 1 + 0.35)
        ok &= good
        extra = f', P/h^2 at 0.1 is {P[1] / 0.01:.3f} (1/2 in the limit)' if (p, q) == (1, 2) else ''
        print(f'   (p, q) = ({p}, {q}), smallest singular value of Y {1 if s is None else s}: P/h^{d + 1} = {np.round(P / hs ** (d + 1), 3)}, slope {slope:.2f}{extra}')
    report('C exponent 1 + |p - q|', ok)


if __name__ == '__main__':
    gen = np.random.default_rng(271)
    part_a(gen)
    part_b(gen)
    part_c(gen)
    print('ALL PASS' if not FAIL else 'FAILED: ' + ', '.join(FAIL))
    sys.exit(bool(FAIL))
