"""X.4.1 with q_1 alone, and one coefficient g_j in odd order (#274, notes/first-coefficient-removal.md).

A. Order three, only q_1 varies.  Columns D^j N^T, j = 0..7, D V = V' + V A - A V, A = N - q/2 N^T - P Y, P = p + E.
   Check the q-weight five part with constant P and a rank-three example with P identically zero.
B. Odd order n, only g_j varies, all other coefficients zero, random jets of g_j:
   rank of the variations at E != 0 and at E = 0. Exact lower bounds, modulo a prime.
C. The exponents zeta_a + conj(zeta_b) of products of free solutions, i zeta^n = E, are different for a != b*,
   and the weights of D_j do not vanish (n = 3, ..., 21, numerical).
D. Order five: for u > 0 with u = 1 on [0, 1] and u = exp(-|x|) far away, g_1 = -u^-2 int u u^(5) is bounded,
   zero on [0, 1], and H u = 0 for H = i d^5 + i (g_1 d + d g_1), so changes of g_2 or g_3 on [0,
   1] keep the eigenvalue zero (exact identity).
"""
import sys

import numpy as np
import sympy as sp
from check_pure_odd import coefficients, prime_with_i

FAIL = []


def report(name, ok, note=''):
    print(('PASS ' if ok else 'FAIL ') + name + (': ' + note if note else ''))
    if not ok:
        FAIL.append(name)


def columns(q, p, count=8):
    """q, p: lists of derivatives at 0."""
    t = sp.Symbol('t')
    n = sp.Matrix([[0, 1, 0], [0, 0, 1], [0, 0, 0]])
    f, g = (sum(v * t ** i / sp.factorial(i) for i, v in enumerate(w)) for w in (q, p))
    a = n - f / 2 * n.T - g * sp.I * n.T ** 2
    v, cols = n.T, []
    for k in range(count):
        cols.append(v.subs(t, 0).reshape(9, 1))
        v = (v.diff(t) + v * a - a * v).applyfunc(lambda e, k=k: sp.Poly(e, t).slice(0, count - k).as_expr())
    return sp.Matrix.hstack(*cols)[:8, :]


def part_a():
    q0, q1, _q2, q3, p0 = sp.symbols('q0 q1 q2 q3 P')
    # the five factors have weight at least 15, so in the part of q-weight five only P itself occurs,
    # with q q' and q''' alone
    first = sp.expand(columns([q0, q1], [p0]).det(method='berkowitz'))
    third = sp.expand(columns([0, 0, 0, q3], [p0]).det(method='berkowitz'))
    c = first.coeff(q0, 1).coeff(q1, 1)
    report('A determinant for q_1 alone', sp.expand(first - c * q0 * q1) == 0 and c == -139968 * sp.I * p0 ** 5
           and third == -34992 * sp.I * p0 ** 5 * q3,
           f'jets (q, q\', P): {sp.factor(first)};  jets (q\'\'\', P): {sp.factor(third)}')
    r = columns([sp.Integer(3), sp.Integer(5), sp.Integer(-2), sp.Integer(7)], [sp.Integer(0)]).rank()
    report('A at P = 0 the span has dimension three', r == 3)


def rank_single(n, j, energy, rng, p, unit):
    """Rank of the functionals d^t D_j(M) at 0 on M(0), M' = A M + M A^*, for random jets of g_j, all others zero."""
    order, size = n * n + 8, n * n
    g = [[0] * (order + n) for _ in range(n - 1)]
    g[j] = [int(v) for v in rng.integers(1, p, order + n)]
    last = []
    for im in (unit, p - unit):
        h, inv = coefficients(im, n, g, order, p), pow(im, p - 2, p)
        last.append(np.array([[inv * ((energy if (r == 0 and t == 0) else 0) - h[r][t]) % p for t in range(order)]
                              for r in range(n)],
                             dtype=np.int64))
    m = np.zeros((order, n, n, size), dtype=np.int64)
    m[0] = np.eye(size, dtype=np.int64).reshape(n, n, size)
    for t in range(order - 1):
        new = np.zeros((n, n, size), dtype=np.int64)
        new[:-1] += m[t, 1:]
        new[:, :-1] += m[t, :, 1:]
        for r in range(n):
            for s in range(t + 1):
                if last[0][r, s]:
                    new[-1] = (new[-1] + last[0][r, s] * m[t - s, r]) % p
                if last[1][r, s]:
                    new[:, -1] = (new[:, -1] + last[1][r, s] * m[t - s, :, r]) % p
        m[t + 1] = new % p * pow(t + 1, p - 2, p) % p
    k = j // 2
    rows = m[:, k, k] if j % 2 == 0 else (m[:, k + 1, k] - m[:, k, k + 1]) % p
    rows, rank = rows.copy(), 0
    for c in range(size):
        nz = np.nonzero(rows[rank:, c])[0]
        if not len(nz):
            continue
        i = rank + nz[0]
        rows[[rank, i]] = rows[[i, rank]]
        rows[rank] = rows[rank] * pow(int(rows[rank, c]), p - 2, p) % p
        rows[rank + 1:] = (rows[rank + 1:] - rows[rank + 1:, c][:, None] * rows[rank]) % p
        rank += 1
        if rank == len(rows):
            break
    return rank


def part_b():
    p, unit = prime_with_i()
    rng, ok = np.random.default_rng(274), True
    for n in (3, 5, 7):
        full = [rank_single(n, j, 12345, rng, p, unit) for j in range(n - 1)]
        zero = [rank_single(n, j, 0, rng, p, unit) for j in range(n - 1)]
        ok &= all(r == n * n - 1 for r in full)
        print(f'   n = {n}: rank for g_0, ..., g_{n - 2} alone: E != 0 {full}, E = 0 {zero}')
    report('B one coefficient gives everything at E != 0', ok)


def part_c():
    gap = weight = np.inf
    for n in range(3, 22, 2):
        z = (-1j + 0j) ** (1 / n) * np.exp(2j * np.pi * np.arange(n) / n)        # E = 1
        a, b = np.meshgrid(z, z, indexing='ij')
        s = (a + b.conj()).ravel()
        s = s[abs(s) > 1e-9]
        assert len(s) == n * n - n
        d = abs(s[:, None] - s[None, :]) + 9 * np.eye(len(s))
        gap, weight = min(gap, d.min()), min(weight, abs(a - b.conj()).min())
    report('C different exponents, nonzero weights',
           gap > 1e-3 and weight > 1e-3, f'least distance {gap:.1e}, least weight {weight:.1e}')


def part_d():
    x = sp.Symbol('x')
    u = sp.Function('u')(x)
    prim = u * u.diff(x, 4) - u.diff(x) * u.diff(x, 3) + u.diff(x, 2) ** 2 / 2
    ok = sp.expand(prim.diff(x) - u * u.diff(x, 5)) == 0
    g = -prim / u ** 2                                               # i (d g d^0 + g d) u = i (2 g u' + g' u)
    ok &= sp.simplify(u.diff(x, 5) + 2 * g * u.diff(x) + g.diff(x) * u) == 0
    tail = sp.simplify(g.subs(u, sp.exp(-x)).doit())
    report('D eigenvalue zero that g_2 and g_3 cannot remove',
           ok and tail == -sp.Rational(1, 2), f'g_1 at the ends {tail}, zero where u is constant')


if __name__ == '__main__':
    part_a()
    part_b()
    part_c()
    part_d()
    print('ALL PASS' if not FAIL else 'FAILED: ' + ', '.join(FAIL))
    sys.exit(bool(FAIL))
