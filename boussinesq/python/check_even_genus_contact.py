"""Contact 2g + 3 from flat surfaces (#387, notes/even-genus-contact.md).

If the band has contact 2g + 3 at a point, dw = d lambda - v0 dk has one zero.
Half of the curve is then two upper half planes U1, U2 and one lower half plane L,
glued along two pairs of rays and g segments. Segment i of L (from the left) has length l_i.

1. Count of the gluings with one vertex: 2(g+1)!/(g+2) for even g, none for odd g.
2. A variational solver for u = Im k (boundary values piecewise linear on geometric meshes) gives the periods T_i of dk.
   The three sides of the gluing must give the same T. Known cases: genus two, l/|T|^3 = v0/|T|^2 with the values of
   check_rhombic_contact.py, and genus four, T1/T2 = 2.6845988... from check_genus_four_maximal.py.
3. Contact 2g + 3 occurs exactly at fixed directions l ~ -T(l). Numerical fixed points for g = 2, 4, 6, 8 in the
   alternating type, and absence of one in the scanned range for the other types (g = 2 all, g = 4 symmetric).
Numerical except for the counts. About 20 s on eight processes."""
import os
import sys
from itertools import permutations
from math import factorial
from multiprocessing import Pool

os.environ['OMP_NUM_THREADS'] = '1'
import numpy as np


def vertices(g, U1, U2):
    par = {}

    def find(x):
        par.setdefault(x, x)
        while par[x] != x:
            x = par[x]
        return x
    pairs = [(('p', 0), ('q', 0)), (('r', len(U2)), ('q', g))]
    for n, U in (('p', U1), ('r', U2)):
        for j, s in enumerate(U):
            pairs += [((n, j), ('q', s - 1)), ((n, j + 1), ('q', s))]
    for a, b in pairs:
        par[find(a)] = find(b)
    return len({find(x) for x in [('q', i) for i in range(g + 1)] + [('p', i) for i in range(len(U1) + 1)]
                + [('r', i) for i in range(len(U2) + 1)]})


def gluings(g):
    return [(s[:c], s[c:]) for s in permutations(range(1, g + 1)) for c in range(g + 1) if vertices(g, s[:c], s[c:])
            == 1]


def symmetric(t, g):
    return tuple(g + 1 - x for x in reversed(t[0])) == t[1]


def alternating(g):
    return tuple(range(2, g + 1, 2)), tuple(range(1, g, 2))


def G1(x):
    a = abs(x)
    return np.where(a > 0, x * np.log(np.where(a > 0, a, 1)) - x, 0.)


def G2(x):
    a = abs(x)
    return np.where(a > 0, x * x / 2 * np.log(np.where(a > 0, a, 1)) - .75 * x * x, 0.)


class Line:
    """Nodes as (mark, offset), so that differences near a mark keep full relative accuracy."""

    def __init__(self, M, mk, off):
        self.M, self.mk, self.off = np.array(M), np.array(mk), np.array(off)

    def diff(self, i, j):
        return (self.M[self.mk[i]] - self.M[self.mk[j]]) + (self.off[i] - self.off[j])


def cells(L):
    """Double integrals of log|x - y| over pairs of cells, with expansions for distant or very unequal cells."""
    a = np.arange(len(L.mk) - 1)
    A, B = np.meshgrid(a, a, indexing='ij')
    h = L.diff(a + 1, a)
    aa, ba, ab, bb = L.diff(A, B), L.diff(A + 1, B), L.diff(A, B + 1), L.diff(A + 1, B + 1)
    hi, hj, m = h[A], h[B], (aa + bb) / 2
    D = G2(ba) + G2(ab) - G2(bb) - G2(aa)
    dist = np.where(A == B, 0, np.min([abs(aa), abs(bb), abs(ab), abs(ba)], axis=0))
    with np.errstate(all='ignore'):
        xa, xb = aa + hi / 2, ab + hi / 2
        S = hi * (G1(xa) - G1(xb)) + hi**3 / 24 * (1 / xa - 1 / xb)
        F = hi * hj * (np.log(abs(m)) - (hi**2 + hj**2) / (24 * m**2)
                       - (3 * hi**4 + 10 * hi**2 * hj**2 + 3 * hj**4) / (960 * m**4))
    c = (hi < .03 * dist) & (hi <= hj)
    D = np.where(c, S, D)
    D = np.where(c.T, S.T, D)
    return np.where(np.maximum(hi, hj) < .05 * dist, F, D), h


def periods(typ, ell, n=26, X=1e8, eps=1e-40, order=None):
    """The increments of Re k on the segments, seen from U1, L and U2. order lists the segments on L from the left.
    A segment on L that is on neither U1 nor U2 is free, with u = 0 there."""
    U1, U2 = typ
    order = tuple(range(1, len(ell) + 1)) if order is None else order
    glued = set(U1) | set(U2)
    ell = np.array(ell, float)
    q = np.append(0, np.cumsum(ell)) - ell.sum() / 2
    eta = ell.sum() / 2
    step, st2 = np.log(10) * 10 / n, 8 / n
    fine = .2 * ell.min() * np.exp(-step * np.arange(int(np.ceil(np.log(.2 * ell.min() / eps) / step)), -1, -1))
    ray = np.append(fine, fine[-1] * np.exp(st2 * np.arange(1, int(np.ceil(np.log(X / fine[-1]) / st2)) + 1)))
    nr, seg = len(ray), []
    for le in ell:
        mids = np.linspace(fine[-1], le - fine[-1], max(4, int(np.ceil(le * 3 * n / ell.sum()))) + 1)[1:-1]
        seg.append((np.append(fine, mids[mids <= le / 2]), np.append(mids[mids > le / 2] - le, -fine[::-1])))
    left, right, N, idx = np.arange(nr - 1), np.arange(nr - 1, 2 * nr - 2), 2 * nr - 2, []
    for i, (a, b) in enumerate(seg):
        idx.append(np.arange(N, N + len(a) + len(b)))
        N += (len(a) + len(b)) * (i + 1 in glued)

    def plane(segments, start, lt, rt, sheet, sign):
        M, mk, off = [start], [0] * (nr + 1), [*(-ray[::-1]), 0.]
        un, marks = [-2, *(left[::-1] if lt else [-1] * (nr - 1)), -1], [nr]
        for i in segments:
            j = len(M)
            M.append(M[-1] + ell[i])
            a, b = seg[i]
            mk += [j - 1] * len(a) + [j] * (len(b) + 1)
            off += [*a, *b, 0.]
            un += [*(idx[i] if i + 1 in glued else [-1] * len(idx[i])), -1]
            marks.append(len(mk) - 1)
        mk += [len(M) - 1] * nr
        off += list(ray)
        un += [*(right if rt else [-1] * (nr - 1)), -2]
        return Line(M, mk, off), np.array(un), np.array(marks), sheet, sign
    planes = [plane([i - 1 for i in U1], q[0], True, False, 0, 1),
              plane([i - 1 for i in order], q[0], True, True, 1, -1),
              plane([i - 1 for i in U2], q[-1] - sum(ell[i - 1] for i in U2), False, True, 2, 1)]
    K, rhs, store = np.zeros((N, N)), np.zeros(N), []
    for L, un, marks, sheet, sign in planes:
        z = L.M[L.mk] + L.off + 1j * eta * sign               # explicit part Im z^(1/3), branch point outside the plane
        th, r = np.angle(z) % (2 * np.pi) + (2 * np.pi if sheet == 2 else 0), abs(z)
        u0, c0, prim = r**(1 / 3) * np.sin(th / 3), r**(1 / 3) * np.cos(th / 3), .75 * r**(4 / 3) * np.cos(4 * th / 3)
        D, h = cells(L)
        A = -D / np.outer(h, h) / np.pi
        P = np.zeros((len(z), N))
        ok = np.nonzero(un >= 0)[0]
        P[ok, un[ok]] = 1
        base = np.where(un == -2, 0, -u0)
        dP, db = np.diff(P, axis=0), np.diff(base)
        K += dP.T @ A @ dP
        rhs -= dP.T @ (A @ db + sign * np.where(h > 1e-3 * r[1:], np.diff(prim) / h, (c0[1:] + c0[:-1]) / 2))
        store.append((L, marks, h, base, P, c0, sign))
    f, T = np.linalg.solve(K, rhs), []
    for L, m, h, base, P, c0, sign in store:
        A, B = np.meshgrid(m, np.arange(len(h)), indexing='ij')
        xa, xb = L.diff(A, B), L.diff(A, B + 1)
        mm, hh = (xa + xb) / 2, h[B]
        with np.errstate(all='ignore'):
            lg = np.where(hh < .01 * abs(mm), np.log(abs(mm)) - hh**2 / (24 * mm**2), (G1(xa) - G1(xb)) / hh)
        T.append(np.diff(c0[m] - sign / np.pi * (lg @ np.diff(P @ f + base))))
    return T


def fixed(a):
    typ, ell, n, steps = a
    ell, change = np.array(ell, float), []
    for _ in range(steps):
        t = -periods(typ, ell, n)[1]
        if t.min() <= 0:
            return ell, change, False
        new = t / t.sum() * len(t)
        change.append(np.max(abs(new / ell - 1)))
        ell = new
    return ell, change, True


def ratio(a):
    """(T1/l1)/(T2/l2) for the lengths given by one ratio."""
    typ, s = a
    ell = [s, 1.] if len(typ[0]) + len(typ[1]) == 2 else [s, 1., 1., s]
    T = periods(typ, ell, 20)[1]
    return T[0] / T[1] / s


def main():
    ok = True

    def report(name, good, text=''):
        nonlocal ok
        ok &= bool(good)
        print(('ok    ' if good else 'FAIL  ') + name, text, flush=True)
    count = {g: gluings(g) for g in range(1, 8)}
    report('number of gluings with one vertex',
           all(len(v) == (0 if g % 2 else 2 * factorial(g + 1) // (g + 2)) for g, v in count.items()),
           str({g: len(v) for g, v in count.items()}))
    sym = {g: [t for t in v if symmetric(t, g)] for g, v in count.items()}
    report('one symmetric type in genus two, four in genus four', len(sym[2]) == 1 and len(sym[4]) == 4)
    report('the alternating type has one vertex', all(vertices(g, *alternating(g)) == 1 for g in range(2, 41, 2)),
           'g <= 40')
    rng = np.random.default_rng(1)
    jobs = [(alternating(2), [.1, 3], 40, 6), (alternating(4), [1] * 4, 26, 9),
            (alternating(4), rng.uniform(.1, 3, 4), 26, 9),
            (alternating(6), rng.uniform(.1, 3, 6), 20, 9), (alternating(8), [1] * 8, 16, 9)]
    grid = np.exp(np.linspace(-6, 6, 25))
    other = [t for g in (2, 4) for t in (count[2] if g == 2 else sym[4]) if t != alternating(g)]
    with Pool(8) as po:
        R = po.map_async(fixed, jobs, chunksize=1)
        Q = po.map_async(ratio, [(t, s) for t in [*other, alternating(4)] for s in grid], chunksize=4)
        P = po.apply_async(periods, (alternating(2), [1., 1.], 50))
        R, Q, P = R.get(), np.array(Q.get()).reshape(-1, len(grid)), P.get()
    t = np.concatenate(P)
    report('three sides give the same periods', np.ptp(np.concatenate([P[0], P[1][1:], P[1][:1], P[2]])) < 1e-4,
           str(t.round(6)))
    v = 51.125327 / (2 * np.pi)**2
    report('genus two: l/|T|^3 against the known example',
           abs(1 / abs(t[1])**3 / v - 1) < 3e-4, f'{1 / abs(t[1])**3:.5f}, {v:.5f}')
    for (typ, *_), (ell, change, good) in zip(jobs, R):
        report(f'fixed direction, genus {len(ell)}',
               good and change[-1] < 1e-3, f'{(ell / ell[len(ell) // 2]).round(4)}, last change {change[-1]:.0e}')
    report('genus four: ratio of the certified curve', abs(R[1][0][0] / R[1][0][1] / 2.6845988536733 - 1) < 1e-3)
    for t, row in zip([*other, alternating(4)], Q):
        hit = [i for i in range(len(grid) - 1) if row[i] > 0 and row[i + 1] > 0 and (row[i] - 1) * (row[i + 1] - 1) < 0]
        want = 1 if t == alternating(4) else 0
        report(f'type {t}: {len(hit)} solutions in the scan', len(hit) == want)
    print('PASS' if ok else 'FAIL')
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
