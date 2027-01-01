"""Contact six in genus two without symmetry (#390, notes/contact-six.md).

1. Gluings of three half planes with a vertex of contact six, a simple zero of d lambda - v0 dk and one free segment:
   six for genus two (three up to reflection), none for genus one and three.
2. Flat model (check_even_genus_contact.py): for each length m of the free segment the alternating gluing has one
   solution, the other two have none in the scanned range. Numerical.
3. Algebraic model, 30 digits, with other formulas: W^2 = (y^3 + b y + c)^2 + d y^2 + e y + f,
   lambda = W + y^3 + b y + c, dk = (W + y^3 + (b + al) y + be) dy/(2W) with real periods.
   Newton's method for vanishing Taylor coefficients of orders two to five of lambda(k) at y = 1/s0.
   The start is the symmetric curve of contact seven (check_rhombic_contact.py).
4. The two models agree in the ratio of the periods and in v0/T^2.
Numerical. About 15 s on eight processes."""
import sys
from collections import Counter
from itertools import pairwise, permutations
from multiprocessing import Pool

import mpmath as mp
import numpy as np
from check_even_genus_contact import periods

mp.mp.dps = 30
N = 9
# order on L (3 is the free segment), gluing, closed loops as chains of segments
TYPES = [((3, 1, 2), ((2,), (1,)), ((3, 1), (2,))), ((3, 1, 2), ((), (2, 1)), ((1,), (2,))),
         ((1, 3, 2), ((), (2, 1)), ((1,), (3, 2)))]


def corners(order, U1, U2):
    par = {}

    def find(x):
        par.setdefault(x, x)
        while par[x] != x:
            x = par[x]
        return x
    pos = {s: i for i, s in enumerate(order)}
    pairs = [(('p', 0), ('q', 0)), (('r', len(U2)), ('q', len(order)))]
    for n, U in (('p', U1), ('r', U2)):
        for j, s in enumerate(U):
            pairs += [((n, j), ('q', pos[s])), ((n, j + 1), ('q', pos[s] + 1))]
    for a, b in pairs:
        par[find(a)] = find(b)
    pts = [('q', i) for i in range(len(order) + 1)] + [('p', i) for i in range(len(U1) + 1)] + [
        ('r', i) for i in range(len(U2) + 1)]
    return sorted(Counter(find(x) for x in pts).values())


def gluings(g):
    return [(o, s[:c], s[c:]) for i in range(g + 1) for o in [(*range(1, i + 1), 0, *range(i + 1, g + 1))]
            for s in permutations(range(1, g + 1)) for c in range(g + 1) if corners(o, s[:c], s[c:]) == [2, 2 * g + 2]]


def flat(a):
    """Periods of dk on the two loops; the loops have periods r, 1 for dw and the free segment has length m."""
    k, m, r, n = a
    order, typ, loops = TYPES[k]
    ell = [0, 0, m]
    for lo, w in zip(loops, (r, 1.)):
        ell[lo[-1] - 1] = w - (m if 3 in lo else 0)
    if min(ell) <= 0:
        return np.nan, np.nan
    T = dict(zip(order, periods(typ, ell, n, order=order)[1]))
    return tuple(sum(T[i] for i in lo) for lo in loops)


def mul(a, b):
    return [mp.fsum(a[i] * b[k - i] for i in range(k + 1)) for k in range(N)]


def inv(a):
    r = [1 / a[0]]
    for k in range(1, N):
        r.append(-mp.fsum(a[i] * r[k - i] for i in range(1, k + 1)) / a[0])
    return r


def root(a):
    r = [mp.sqrt(a[0])]
    for k in range(1, N):
        r.append((a[k] - mp.fsum(r[i] * r[k - i] for i in range(1, k))) / (2 * r[0]))
    return r


def sextic(p):
    b, c, d, e, f = p
    return [mp.mpf(1), 0, 2 * b, 2 * c, b * b + d, 2 * b * c + e, c * c + f]


def normalize(p):
    """al, be with real periods, and the two real periods between neighbouring branch points of the upper half plane."""
    u = sorted((z for z in mp.polyroots(sextic(p), maxsteps=300, extraprec=80) if mp.im(z) > 0), key=mp.re)
    if len(u) != 3:
        raise ArithmeticError('branch points')
    allr, n, rows = u + [mp.conj(z) for z in u], 90, []
    for i, j in ((0, 1), (1, 2)):
        h, m = (u[j] - u[i]) / 2, (u[j] + u[i]) / 2
        rest, tot = [z for z in allr if z not in (u[i], u[j])], [mp.mpc(0)] * 3
        for t in range(1, n + 1):                             # Gauss-Chebyshev
            y, q = m + h * mp.cos(mp.pi * (2 * t - 1) / (2 * n)), mp.mpf(1)
            for r in rest:
                q *= mp.sqrt((y - r) / (m - r))
            tot = [a + g / q for a, g in zip(tot, (y**3 + p[0] * y, y, 1))]
        c = 1j * mp.fprod(mp.sqrt(m - r) for r in rest)
        rows.append([a * mp.pi / n / c for a in tot])
    s = mp.lu_solve(mp.matrix([[mp.im(r[1]), mp.im(r[2])] for r in rows]), mp.matrix([-mp.im(r[0]) for r in rows]))
    return s[0], s[1], [abs(mp.re(r[0] + s[0] * r[1] + s[1] * r[2])) for r in rows]


def band(p, s0):
    """Taylor coefficients a_1, ..., a_7 of lambda in k at y = 1/s0 on the sheet W ~ -y^3, and the periods."""
    al, be, T = normalize(p)
    b, c, d, e, f = p
    zero = [mp.mpf(0)] * (N - 2)
    pw, s = [[mp.mpf(1), mp.mpf(0), *zero]], [mp.mpf(s0), mp.mpf(1), *zero]
    for _ in range(6):
        pw.append(mul(pw[-1], s))

    def poly(co):
        return [mp.fsum(x * pw[j][k] for j, x in enumerate(co)) for k in range(N)]
    r, g, g0 = root(poly(sextic(p))), poly([1, 0, b, c]), poly([1, 0, b + al, be])
    lam = [-x for x in mul(poly([0, d, e, f]), inv([x + y for x, y in zip(g, r)]))]
    num = poly([2 * al, 2 * be - 2 * c, (b + al)**2 - b * b - d, 2 * (b + al) * be - 2 * b * c - e,
                be * be - c * c - f])
    ks = inv(mul(mul(num, inv([x + y for x, y in zip(g0, r)])), inv([2 * x for x in r])))
    out, h = [], lam
    for j in range(1, 8):
        h = mul([(i + 1) * h[i + 1] for i in range(N - 1)] + [mp.mpf(0)], ks)
        out.append(h[0] / mp.factorial(j))
    return out, T


def seventh():
    h, K = mp.mpf('0.5629562922385735'), mp.mpf('-16.884424529467794')
    Q = -mp.exp(-2 * mp.pi * h)

    def s(j):
        return mp.fsum(mp.fsum(mp.mpf(x)**j for x in range(1, m + 1) if m % x == 0) * Q**m for m in range(1, 25))
    g2, g3 = 4 * mp.pi**4 / 3 * (1 + 240 * s(3)), 8 * mp.pi**6 / 27 * (1 - 504 * s(5))
    b = -3 * K / 2
    return [b, mp.mpf(0), 3 * K * K - g2 / 4 - b * b, mp.mpf(0), -(4 * K**3 - g2 * K - g3) / 4]


def newton(p, s0):
    """b is fixed (scaling)."""
    for _ in range(8):
        J = mp.matrix(4, 4)
        a = band(p, s0)[0]
        for j in range(4):
            h = mp.mpf(10)**-12 * (1 + abs(p[j + 1]))
            A, B = (band([x + (s * h if i == j + 1 else 0) for i, x in enumerate(p)], s0)[0] for s in (1, -1))
            for i in range(4):
                J[i, j] = (A[i + 1] - B[i + 1]) / (2 * h)
        d = mp.lu_solve(J, mp.matrix(a[1:5]))
        p = [p[0]] + [p[j + 1] - d[j] for j in range(4)]
        if mp.norm(d) < mp.mpf(10)**-20 * (1 + mp.norm(mp.matrix(p))):
            break
    return p, mp.det(J)


def main():
    ok = True

    def report(name, good, text=''):
        nonlocal ok
        ok &= bool(good)
        print(('ok    ' if good else 'FAIL  ') + name, text, flush=True)
    count = [len(gluings(g)) for g in (1, 2, 3, 4)]
    report('gluings for genus one to four', count[:3] == [0, 6, 0], str(count))
    ts, ms = np.linspace(-5, 5, 13), (.003, .1, 1., 10.)
    jobs = [(k, m, np.exp(t) + (m if k == 0 else 0), 16) for k in range(3) for m in ms for t in ts]
    with Pool(8) as po:
        R = po.map_async(flat, jobs, chunksize=4)
        p = seventh()
        a = band(p, 0)[0]
        report('contact seven at the symmetric curve', max(abs(x) for x in a[1:6]) < 1e-14 and abs(a[6]) > .03,
               mp.nstr(a[6], 8))
        p, det = newton(p, mp.mpf(0))
        report('the four conditions are independent there', abs(det) > 1e-9, mp.nstr(det, 6))
        s0, last, fam = mp.mpf('0.00675'), None, []
        while s0 < .12:
            guess = p if last is None else [x + (x - y) * mp.mpf('1.5') for x, y in zip(p, last)]
            last, (p, _) = p, newton(guess, s0)
            a, T = band(p, s0)
            fam.append((s0, a, T))
            s0 *= mp.mpf('1.5')
        report('contact six along a family',
               all(max(abs(x) for x in a[1:5]) < 1e-20 and abs(a[5]) > 1e-3 for _, a, _ in fam),
               'a6 = ' + ', '.join(mp.nstr(a[5], 4) for _, a, _ in fam))
        ratio = [T[1] / T[0] for _, _, T in fam]
        report('the ratio of the periods varies', all(x > y for x, y in pairwise(ratio)),
               ', '.join(mp.nstr(x, 6) for x in ratio))
        P = np.array(R.get())
        F = (P[:, 0] / P[:, 1] / np.array([j[2] for j in jobs])).reshape(3, len(ms), len(ts))
        for k in range(3):
            hit = [sum(1 for x, y in pairwise(f) if x > 0 and y > 0 and (x - 1) * (y - 1) < 0) for f in F[k]]
            report(f'gluing {TYPES[k][:2]}: solutions for m = {ms}', hit == [1 if k == 0 else 0] * 4, str(hit))
        # the same curve in both models
        _, a, T = fam[-1]
        r, want = float(T[0] / T[1]), float(a[0] / 2 / T[1]**2)
        lo, hi = 1e-3, r - 1e-3
        for _ in range(3):
            grid = np.linspace(lo, hi, 8)
            V = po.map(flat, [(0, m, r, 26) for m in grid], chunksize=1)
            f = [x / y / r - 1 for x, y in V]
            i = next(i for i in range(len(f) - 1) if f[i] * f[i + 1] < 0)
            lo, hi = grid[i], grid[i + 1]
        t = f[i] / (f[i] - f[i + 1])
        got = 1 / abs(V[i][1] * (1 - t) + V[i + 1][1] * t)**3
        report('both models agree', abs(got / want - 1)
               < 1e-3, f'ratio {r:.6f}, m = {lo + t * (hi - lo):.5f}, v0/T^2: {got:.5f}, {want:.5f}')
    print('PASS' if ok else 'FAIL')
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
