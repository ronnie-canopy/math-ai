"""Paper VII, Theorem 7.6: multiplicity functions in even order n = 2k and the least genus max(G, (Var m - 2(n - 1))/4),
where G is the number of bounded gaps.

A. Exhaustive search over chains of matchings of k + k sheets, orders 2, 4, 6 (exact).
B. The gluing of the proof (one cyclic exchange in each band) for random functions, orders 2 to 14 (exact).
C. Genus one, order four: H = L^2 + b A + c L with the commuting Lame pair L, A, A^2 = R(L):
   at most one gap and variation at most 10, both attained;
   the unimodular Floquet multipliers of H are counted by the real points (numerical).
"""
import itertools
import random
import sys

import numpy as np
from check_multiplicity_functions import cycles, perm

FAIL = []


def report(name, ok, note=''):
    print(('PASS ' if ok else 'FAIL ') + name + (': ' + note if note else ''))
    if not ok:
        FAIL.append(name)


def matchings(k, r):
    for aa in itertools.combinations(range(k), r):
        for bb in itertools.permutations(range(k, 2 * k), r):
            yield tuple(zip(aa, bb))


def least_genus(r, k):
    """Prediction from the levels r_0 = k, ..., r_M = k - 1 (m = n - 2 r)."""
    var = sum(abs(a - b) for a, b in itertools.pairwise(r))
    return max(sum(x == k for x in r[1:]), (var - (2 * k - 1)) // 2)


def part_a():
    ok, tested, gap_wins = True, 0, 0
    for k, length in ((1, 9), (2, 7), (3, 6)):
        n = 2 * k
        nodes = {r: [perm(m, n) for m in matchings(k, r)] for r in range(k + 1)}
        dist = {(r, s): np.array([[n - cycles(p, q) for q in nodes[s]] for p in nodes[r]])
                for r in range(k + 1) for s in range(k + 1)}
        full = np.array([cycles(nodes[k][0], q) == 1 for q in nodes[k - 1]])
        for m in range(length):
            for mid in itertools.product(range(k + 1), repeat=m):
                r = (k, *mid, k - 1)
                if any(a == b for a, b in itertools.pairwise(r)):
                    continue
                v = np.full(len(nodes[k]), 10 ** 6)
                v[0] = 0
                for a, b in itertools.pairwise(r):
                    v = np.min(v[:, None] + dist[a, b], axis=0)
                    for _ in range(k):                    # further ramification without a jump
                        v = np.minimum(v, np.min(v[:, None] + dist[b, b], axis=0))
                g = (v[full].min() - (n - 1)) / 2
                ok &= g == least_genus(r, k)
                gap_wins += sum(x == k for x in r[1:]) > (sum(abs(a - b) for a, b in itertools.pairwise(r)) - n + 1) / 2
                tested += 1
    report('A least genus over all gluings', ok, f'{tested} level sequences, in {gap_wins} the gaps decide')


def glue(r, k):
    """The gluing of the proof. Returns the levels with added points and the systems of pairs."""
    cuts = [i for i, x in enumerate(r) if x == k] + [len(r)]
    bands = [list(r[a + 1:b]) for a, b in itertools.pairwise(cuts)]       # levels below k in each band
    last = len(bands) - 1

    def drops(lv, end):
        return sum(max(0, a - b) for a, b in itertools.pairwise([k, *lv, *([k] if end else [])]))
    d = [drops(b, i < last) for i, b in enumerate(bands)]
    while sum(x - 1 for x in d) < k - 1:                    # a point of index three in the first band
        lv = bands[0]
        assert lv[0] >= 1
        bands[0] = [lv[0], lv[0] - 1, *lv]
        d[0] += 1
    need, s = k - 1, []
    for x in d:
        s.append(min(x - 1, need))
        need -= s[-1]
    pi, used, out = {a: a for a in range(k)}, 1, [[(a, k + a) for a in range(k)]]
    levels = [k]
    for i, lv in enumerate(bands):
        block = [used - 1, *range(used, used + s[i])]
        used += s[i]
        target = dict(pi)
        for x, y in zip(block, block[1:] + block[:1]):
            target[x] = pi[y]
        now = {a: ('old' if a in block and s[i] else 'done') for a in range(k)}   # pairs present
        free = []
        for b in [*lv, *([k] if i < last else [])]:
            while levels[-1] > b:
                pick = next((a for a in reversed(block) if now.get(a) == 'old'), None)
                if pick is None:
                    pick = block[-1] if now.get(block[-1]) == 'done' and i == last and s[i] == 0 and not free else next(
                        a for a in reversed(range(k)) if now.get(a) == 'done')
                now.pop(pick)
                free.append(pick)
                levels.append(levels[-1] - 1)
                levels.pop(-2)
            while levels[-1] < b:
                taken = {pi[a] if st == 'old' else target[a] for a, st in now.items()}
                # Restore the most recently freed index first. At an inserted point
                # the removed and added edges must share an end (a 3-cycle).
                order = [a for a in reversed(free) if a != block[-1]] + [a for a in free if a == block[-1]]
                pick = next(a for a in order if target[a] not in taken)
                free.remove(pick)
                now[pick] = 'done'
                levels.append(levels[-1] + 1)
                levels.pop(-2)
            out.append([(a, k + (pi[a] if st == 'old' else target[a])) for a, st in now.items()])
            levels.append(levels[-1])
        pi = target
    return d, out


def part_b():
    rng = random.Random(2)
    ok = True
    for _ in range(4000):
        k = rng.randint(1, 7)
        r = [k]
        for _ in range(rng.randint(0, 9)):
            r.append(rng.choice([x for x in range(k + 1) if x != r[-1]]))
        while r[-1] == k - 1:
            r.pop()
        r.append(k - 1)
        if r[0] != k:
            r.insert(0, k)
        d, ms = glue(tuple(r), k)
        ps = [perm(m, 2 * k) for m in ms]
        ok &= all(len({x for e in m for x in e}) == 2 * len(m) for m in ms)
        total = sum(2 * k - cycles(p, q) for p, q in itertools.pairwise(ps))
        ok &= total == 2 * sum(d) - 1 and cycles(ps[0], ps[-1]) == 1
        ok &= (total - (2 * k - 1)) // 2 == least_genus(r, k)
        seen = [len(m) for m in ms]
        it = iter(seen)
        ok &= all(x in it for x in r)                       # the prescribed levels occur in this order
    report('B the gluing of the proof', ok, '4000 random functions, orders 2 to 14')


def real_count(lams, b, c, es):
    """Real points of w^2 = R(e) with e^2 + b w + c e = lam, and the least distance of the roots."""
    lams = np.asarray(lams, float)
    cub = np.poly(es)
    comp = np.zeros((len(lams), 4, 4))
    comp[:, 1:, :3] = np.eye(3)
    comp[:, 0, 0] = -2 * c + b * b
    comp[:, 0, 1] = -(c * c - 2 * lams) + b * b * cub[1]
    comp[:, 0, 2] = 2 * c * lams + b * b * cub[2]
    comp[:, 0, 3] = -lams ** 2 + b * b * cub[3]
    r = np.linalg.eigvals(comp)
    d = abs(r[:, :, None] - r[:, None, :]) + 1e9 * np.eye(4)
    return np.sum(abs(r.imag) < 1e-9 * (1 + abs(r)), axis=1), d.min(axis=(1, 2))


def part_c():
    rng = np.random.default_rng(5)
    es = (-1.0, 0.2, 0.8)
    g = np.sort(np.concatenate([np.linspace(-15, 25, 900), np.linspace(-2, 2, 900)]))
    ok, best = True, {}
    for _ in range(400):
        b, c = rng.normal(size=2) * (1.0, 1.5)
        m, _ = real_count(g, b, c, es)
        m = m[m % 2 == 0]
        var = int(np.sum(abs(np.diff(np.r_[0, m, 2]))))
        z = np.flatnonzero(m == 0)
        gaps = int(np.sum(np.diff(z) > 1))
        ok &= var <= 10 and gaps <= 1
        best.setdefault((gaps, var), (b, c))
    tops = [max((v for v in best if v[0] == s), key=lambda t: t[1]) for s in (0, 1) if any(v[0] == s for v in best)]
    report('C at most one gap and variation at most 10',
           ok and max(v[1] for v in best) == 10 and any(v[0] == 1 for v in best),
           f'(gaps, variation) found: {sorted(best)}')
    for t in tops:
        floquet(best[t], es, t)


def floquet(par, es, label):
    from scipy.special import ellipk
    b, c = par
    lams = np.linspace(-4, 8, 301)
    count, gap = real_count(lams, b, c, es)
    R = np.poly(es)
    dR = np.polyder(R)
    per = 2 * ellipk((es[2] - es[1]) / (es[2] - es[0])) / np.sqrt(es[2] - es[0])
    n = 4000
    h = per / n
    s1 = sum(es)

    def rhs(z, Y):
        mu, nu = z
        V, V1, V2 = s1 - 2 * mu, -2 * nu, 4 * np.polyval(dR, mu)          # mu'' = -2 R'(mu)
        # L^2 u = u'''' - 2 V u'' - 2 V' u' + (V^2 - V'') u;  A u = i(u''' + (d0 - 3 V / 2) u' - (3/4) V' u)
        d0 = s1 / 2
        out = np.empty_like(Y)
        out[:, :3] = Y[:, 1:]
        u, u1, u2, u3 = (Y[:, j] for j in range(4))
        out[:, 3] = (lams[:, None] * u + 2 * V * u2 + 2 * V1 * u1 - (V * V - V2) * u
                     - b * 1j * (u3 + (d0 - 1.5 * V) * u1 - 0.75 * V1 * u) - c * (V * u - u2))
        return np.array([nu, -2 * np.polyval(dR, mu)]), out
    z, Y = np.array([es[1], 0.0]), np.tile(np.eye(4, dtype=complex), (len(lams), 1, 1))
    for _ in range(n):
        k1, m1 = rhs(z, Y)
        k2, m2 = rhs(z + h / 2 * k1, Y + h / 2 * m1)
        k3, m3 = rhs(z + h / 2 * k2, Y + h / 2 * m2)
        k4, m4 = rhs(z + h * k3, Y + h * m3)
        z, Y = z + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4), Y + h / 6 * (m1 + 2 * m2 + 2 * m3 + m4)
    lg = abs(np.log(abs(np.linalg.eigvals(Y))))
    use = gap > 0.03
    uni = np.sum(lg < 1e-5, axis=1)
    report(f'C unimodular multipliers of the fourth-order operator = real points, (gaps, variation) = {label}',
           np.array_equal(uni[use], count[use]) and abs(z[0] - es[1]) < 1e-9,
           f'b = {b:.3f}, c = {c:.3f}, {use.sum()} energies, multiplicities {sorted(set(count[use].tolist()))}')


if __name__ == '__main__':
    part_a()
    part_b()
    part_c()
    print('ALL PASS' if not FAIL else 'FAILED: ' + ', '.join(FAIL))
    sys.exit(bool(FAIL))
