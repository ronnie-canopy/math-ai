"""Paper VII, last theorem of Section 7: every multiplicity function in odd order n = 2k + 1, and the least genus.

A. Gluing. Sheets A (k of them) and B (k + 1); over an interval of multiplicity n - 2r the gluing is a matching of r
   pairs from A x B. Exact breadth-first search over all chains of matchings: the least total ramification with an
   n-cycle at infinity is max(2k, Var(r)), so the least genus is max(0, Var(r)/2 - k). Orders 3, 5, 7.
B. The explicit chain of the proof (shift the pairs one by one) for random functions r, orders 3 to 15.
C. The kernel identity: for differentials with one pole the fibre sums vanish below order n - 1 (constant coefficients
   of order 5 and 7, exact), so the fibre sum is a multiple of the Cauchy function.
D. Genus one, order five: lambda = w (e + b) + a e^2 + c e on w^2 = (e - e1)(e - e2)(e - e3); the variation of
   the number of real points is at most 2(n - 1) + 4g = 12, and 12 occurs; for one example the number of unimodular
   Floquet multipliers of the fifth-order operator equals the number of real points.
E. The gluing count with simple real branch points, summed over all level sequences,
   against the framed simple purely real Hurwitz numbers with one real pole of order 3 or 5,
   computed from the equation of Kazarian, Lando and Natanzon.
A, C and E exact, B exact on samples, D numerical.
"""
import itertools
import random
import sys

import numpy as np
import sympy as sp

FAIL = []


def report(name, ok, note=''):
    print(('PASS ' if ok else 'FAIL ') + name + (': ' + note if note else ''))
    if not ok:
        FAIL.append(name)


def perm(match, n):
    p = list(range(n))
    for a, b in match:
        p[a], p[b] = b, a
    return p


def cycles(p, q):
    """Number of cycles of the product of two permutations."""
    n, seen, c = len(p), set(), 0
    for i in range(n):
        if i not in seen:
            c += 1
            while i not in seen:
                seen.add(i)
                i = p[q[i]]
    return c


def matchings(k, r):
    for aa in itertools.combinations(range(k), r):
        for bb in itertools.permutations(range(k, 2 * k + 1), r):
            yield tuple(zip(aa, bb))


def part_a():
    ok, tested = True, 0
    for k, length in ((1, 5), (2, 5), (3, 3)):
        n = 2 * k + 1
        nodes = {r: [perm(m, n) for m in matchings(k, r)] for r in range(k + 1)}
        dist = {(r, s): np.array([[n - cycles(p, q) for q in nodes[s]] for p in nodes[r]])
                for r in range(k + 1) for s in range(k + 1)}
        full = np.array([cycles(nodes[k][0], q) == 1 for q in nodes[k]])
        start = np.full(len(nodes[k]), 10 ** 6)
        start[0] = 0
        for m in range(1, length + 1):
            for mid in itertools.product(range(k + 1), repeat=m):
                r = (k, *mid, k)
                v = start
                for a, b in itertools.pairwise(r):
                    v = np.min(v[:, None] + dist[a, b], axis=0)
                var = sum(abs(a - b) for a, b in itertools.pairwise(r))
                # ramification can also be put at isolated points: closure of the distances inside level k
                extra = np.min(v[:, None] + dist[k, k], axis=0)
                ok &= extra[full].min() == max(2 * k, var)
                tested += 1
    report('A least ramification max(2k, Var r)', ok, f'{tested} level sequences in orders 3, 5, 7')


def chain(r, k):
    """Matchings of sizes r_0 = k, ..., r_M = k; pair i is (a_i, b_i) before and (a_i, b_{i+1}) after its shift."""
    old, new, stack = list(range(k)), [], []          # unshifted pairs, shifted pairs, free A-sheets (last first)
    out = [[(i, k + i) for i in range(k)]]
    order = []
    for a, b in itertools.pairwise(r):
        for _ in range(a - b):
            if old:
                stack.insert(0, old.pop())
            else:
                stack.insert(0, new.pop())
        for _ in range(b - a):
            i = stack.pop()
            new.append(i)
            order.append(i)
        out.append([(i, k + i) for i in old] + [(i, k + i + 1) for i in new])
    return out


def part_b():
    rng = random.Random(1)
    ok = True
    for _ in range(4000):
        k = rng.randint(1, 7)
        r = [k] + [rng.randint(0, k) for _ in range(rng.randint(1, 9))] + [k]
        var = sum(abs(a - b) for a, b in itertools.pairwise(r))
        while var < 2 * k:                               # isolated points of threefold ramification
            r += [k - 1, k]
            var += 2
        ms = chain(r, k)
        ps = [perm(m, 2 * k + 1) for m in ms]
        ok &= all(len(m) == s and len({x for e in m for x in e}) == 2 * s for m, s in zip(ms, r))
        ok &= sum(2 * k + 1 - cycles(p, q) for p, q in itertools.pairwise(ps)) == var
        ok &= cycles(ps[0], ps[-1]) == 1
    report('B the chain of the proof', ok, '4000 random functions, orders 3 to 15')


def part_c():
    t, lam = sp.symbols('t lam')
    ok = True
    for pol in (t ** 5 - 3 * t ** 3 + t ** 2 + 2 * t - 1, t ** 7 + 2 * t ** 5 - t ** 4 + 3 * t):
        n = sp.degree(pol, t)
        dp = sp.diff(pol, t)
        for j in range(n):
            # sum of t^j / P'(t) over the roots of P = lam
            f = sp.Poly(pol - lam, t)
            inv = sp.invert(sp.Poly(dp, t, domain=sp.QQ.frac_field(lam)), sp.Poly(f, t, domain=sp.QQ.frac_field(lam)))
            m = sp.rem(sp.Poly(t ** j, t, domain=sp.QQ.frac_field(lam)) * inv,
                       sp.Poly(f, t, domain=sp.QQ.frac_field(lam)))
            tr = 0
            for i, c in enumerate(reversed(m.all_coeffs())):
                tr += c * power_sum(f, i)
            ok &= sp.simplify(tr - (1 if j == n - 1 else 0)) == 0
    report('C fibre sums vanish below order n - 1', bool(ok))


def power_sum(f, i):
    c = f.all_coeffs()
    n = len(c) - 1
    e = [1] + [(-1) ** j * c[j] / c[0] for j in range(1, n + 1)]
    p = [sp.Integer(n)]
    for m in range(1, i + 1):
        s = (-1) ** (m - 1) * m * (e[m] if m <= n else 0)
        s += sum((-1) ** (j - 1) * e[j] * p[m - j] for j in range(1, min(m - 1, n) + 1))
        p.append(sp.expand(s))
    return p[i]


def real_count(lams, a, b, c, es):
    """Real points of w^2 = R(e) = (e - e1)(e - e2)(e - e3) with w (e + b) + a e^2 + c e = lam, and the distance to a
    branch value (smallest modulus of the imaginary parts of the nonreal roots, or gap of the real ones)."""
    lams = np.asarray(lams, float)
    left = np.polymul(np.polymul([1, b], [1, b]), np.poly(es))
    comp = np.zeros((len(lams), 5, 5))
    comp[:, 1:, :4] = np.eye(4)
    comp[:, 0, :] = -left[1:]
    comp[:, 0, 0] += a * a                              # minus (lam - a e^2 - c e)^2
    comp[:, 0, 1] += 2 * a * c
    comp[:, 0, 2] += c * c - 2 * a * lams
    comp[:, 0, 3] += -2 * c * lams
    comp[:, 0, 4] += lams ** 2
    r = np.linalg.eigvals(comp)
    d = abs(r[:, :, None] - r[:, None, :]) + 1e9 * np.eye(5)
    return np.sum(abs(r.imag) < 1e-9 * (1 + abs(r)), axis=1), d.min(axis=(1, 2))


def part_d():
    rng = np.random.default_rng(3)
    es = (-1.0, 0.2, 0.8)
    best, arg, ok = 0, None, True
    g = np.sort(np.concatenate([np.linspace(-12, 12, 700), np.linspace(-1.5, 1.5, 700)]))
    for _ in range(300):
        a, b, c = rng.normal(size=3) * (1.5, 1, 2)
        m, _ = real_count(g, a, b, c, es)
        m = m[m % 2 == 1]
        var = int(np.sum(abs(np.diff(np.r_[1, m, 1]))))
        ok &= var <= 12
        if var > best:
            best, arg = var, (a, b, c)
    report('D variation at most 12 in genus one, order five; 12 occurs', ok and best == 12,
           f'largest {best} at {np.round(arg, 3)}')
    floquet_test(arg, es)


def floquet_test(par, es):
    """The fifth-order operator H = A (L + b) + a L^2 + c L, L = -d^2 + V, V = e1 + e2 + e3 - 2 mu,
    where mu runs over the gap, mu'^2 = -4 R(mu), and A = i (d^3 - (3/2) V d - (3/4) V' + d0 d) commutes with L and has
    A^2 = R(L). The composition is exact; the 5 x 5 period matrix is integrated and its unimodular eigenvalues are
    counted."""
    mu, nu = sp.symbols('mu nu')                        # mu and mu'
    e1, e2, e3 = map(sp.nsimplify, es)
    R = sp.expand((mu - e1) * (mu - e2) * (mu - e3))

    def red(h):
        return sp.rem(sp.expand(h), nu ** 2 + 4 * R, nu)

    def der(h):
        return red(sp.diff(h, mu) * nu - 2 * sp.diff(h, nu) * sp.diff(R, mu))

    def comp(p, q):
        """Product of operators given by coefficient lists, index = order."""
        out = [sp.Integer(0)] * (len(p) + len(q) - 1)
        for i, pi in enumerate(p):
            dq = list(q)
            for t in range(i + 1):                       # d^i q = sum binom(i, t) q^(t) d^(i - t)
                for j, h in enumerate(dq):
                    out[i - t + j] += sp.binomial(i, t) * pi * h
                dq = [der(h) for h in dq]
        return [red(h) for h in out]

    def add(*terms):
        n = max(len(p) for _, p in terms)
        return [red(sum(k * (p[i] if i < len(p) else 0) for k, p in terms)) for i in range(n)]
    V = e1 + e2 + e3 - 2 * mu
    d0 = sp.Symbol('d0')
    L = [V, 0, -1]
    A = [-sp.Rational(3, 4) * der(V) * sp.I, sp.I * (d0 - sp.Rational(3, 2) * V), 0, sp.I]
    com = add((1, comp(A, L)), (-1, comp(L, A)))
    val = {sp.solve(t, d0)[0] for h in com if h != 0 for t in sp.Poly(h, mu, nu).coeffs() if t.has(d0)}
    ok = len(val) == 1
    dval = val.pop()
    A = [sp.expand(sp.sympify(h).subs(d0, dval)) for h in A]
    ok &= all(h == 0 for h in add((1, comp(A, L)), (-1, comp(L, A))))
    LL = comp(L, L)
    cub = sp.Poly(R, mu).all_coeffs()
    ok &= all(h == 0 for h in add((1, comp(A, A)), (-cub[0], comp(LL, L)), (-cub[1], LL), (-cub[2], L), (-cub[3], [1])))
    report('D the pair of orders two and three commutes and has the curve w^2 = R(e) (exact)', bool(ok))
    a, b, c = (sp.nsimplify(round(t, 4)) for t in par)
    H = add((1, comp(A, add((1, L), (b, [1])))), (a, LL), (c, L))
    print('   leading coefficients', H[5], H[4], 'a =', a)
    ok = H[5] == -sp.I and H[4] == a                 # constant; e^(i alpha x) removes the term of order four
    fn = [sp.lambdify((mu, nu), h, 'numpy') for h in H[:5]]
    lams = np.linspace(-3, 3, 241)
    count, gap = real_count(lams, float(a), float(b), float(c), es)
    from scipy.special import ellipk
    per = 2 * ellipk((es[2] - es[1]) / (es[2] - es[0])) / np.sqrt(es[2] - es[0])
    n = 4000
    h = per / n
    dR = np.polyder(np.poly(es))
    Y = np.tile(np.eye(5, dtype=complex), (len(lams), 1, 1))
    z = np.array([es[1], 0.0])

    def rhs(z, Y):
        co = [complex(t(z[0], z[1])) for t in fn]
        out = np.empty_like(Y)
        out[:, :4] = Y[:, 1:]
        s = lams[:, None] * Y[:, 0]
        for t in range(5):
            s = s - co[t] * Y[:, t]
        out[:, 4] = s * 1j                              # H = -i d^5 + ...
        return np.array([z[1], -2 * np.polyval(dR, z[0])]), out
    for _ in range(n):
        k1, m1 = rhs(z, Y)
        k2, m2 = rhs(z + h / 2 * k1, Y + h / 2 * m1)
        k3, m3 = rhs(z + h / 2 * k2, Y + h / 2 * m2)
        k4, m4 = rhs(z + h * k3, Y + h * m3)
        z, Y = z + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4), Y + h / 6 * (m1 + 2 * m2 + 2 * m3 + m4)
    print(f'   closure of the period: {abs(z[0] - es[1]) + abs(z[1]):.1e}')
    ok &= abs(z[0] - es[1]) + abs(z[1]) < 1e-8
    logs = abs(np.log(abs(np.linalg.eigvals(Y))))
    uni = np.sum(logs < 1e-5, axis=1)
    use = gap > 0.03                                     # away from branch values and coincident points
    seen = sorted(set(count[use].tolist()))
    worst = max(np.sort(q)[k - 1] for q, k in zip(logs[use], count[use]))
    least = min(np.sort(q)[k] for q, k in zip(logs[use], count[use]) if k < 5)
    report('D unimodular multipliers of the fifth-order operator = real points',
           ok and np.array_equal(uni[use], count[use]),
           f'{use.sum()} of {len(lams)} energies, multiplicities {seen}, |log|rho|| <= {worst:.1e} or >= {least:.1e}')


def hurwitz(n, mmax):
    """Connected framed simple purely real Hurwitz numbers with one negative real pole of order n and m finite critical
    values, m <= mmax, from the cut-and-join equation of Kazarian, Lando and Natanzon, arXiv:1809.04340, Theorem 1.1
    (h = 1). A monomial is a sorted tuple of variables (sign, i) or ('q', i), of weight i or 2i."""
    def weight(mon):
        return sum(2 * i if t == 'q' else i for t, i in mon)

    def mul(p, q):
        out = {}
        for a, x in p.items():
            for b, y in q.items():
                if weight(a) + weight(b) <= n:
                    c = tuple(sorted(a + b))
                    out[c] = out.get(c, 0) + x * y
        return out

    def d(p, v):
        out = {}
        for a, x in p.items():
            if v in a:
                b = list(a)
                b.remove(v)
                out[tuple(b)] = out.get(tuple(b), 0) + x * a.count(v)
        return out

    def bar(i):
        return '+' if i % 2 == 0 else '-'

    def w(p):
        out = {}

        def put(q, vs, k=1):
            for a, x in q.items():
                c = tuple(sorted(a + vs))
                out[c] = out.get(c, 0) + k * x
        for i in range(1, n + 1):
            for j in range(1, n + 1 - i):
                put(d(p, (bar(i), i + j)), ((bar(i), i), ('+', j)))
                put(d(d(p, (bar(i), i)), ('+', j)), ((bar(i), i + j),))
            if 2 * i <= n:
                put(d(p, ('q', i)), (('+', 2 * i),), i)
                put(d(p, ('+', 2 * i)), (('q', i),))
        return out
    start = {(): sp.Integer(1)}
    base = {(('+', 1),): 1, (('-', 1),): 1, (('q', 1),): 1}
    term = {(): sp.Integer(1)}
    for k in range(1, n + 1):
        term = {a: x / k for a, x in mul(term, base).items()}
        for a, x in term.items():
            start[a] = start.get(a, 0) + x
    full = [start]
    for _ in range(mmax):
        full.append(w(full[-1]))
    # logarithm of sum u^m / m! full[m], with constant monomial 1 at m = 0
    ser = [{a: x / sp.factorial(m) for a, x in q.items() if a or m} for m, q in enumerate(full)]

    def smul(p, q):
        out = [{} for _ in range(mmax + 1)]
        for i, a in enumerate(p):
            for j in range(mmax + 1 - i):
                for c, x in mul(a, q[j]).items():
                    out[i + j][c] = out[i + j].get(c, 0) + x
        return out
    log = [{} for _ in range(mmax + 1)]
    pw = None
    for k in range(1, n + 1):
        pw = ser if pw is None else smul(pw, ser)
        for m in range(mmax + 1):
            for c, x in pw[m].items():
                log[m][c] = log[m].get(c, 0) + sp.Rational((-1) ** (k - 1), k) * x
    return [{c: x * sp.factorial(m) for c, x in q.items() if x} for m, q in enumerate(log)]


def part_e():
    lg = hurwitz(4, 3)
    p2, m2 = ('+', 2), ('-', 2)
    ok = lg[1] == {(p2,): 1, (m2,): 1}                     # the terms printed in the paper
    ok &= lg[2] == {(('+', 3),): 1, (('-', 3),): 1, (('+', 1), ('-', 1)): 1, (('q', 1),): 1}
    ok &= lg[3].get((('+', 4),)) == 2 and lg[3].get((('-', 4),)) == 2 and lg[3].get((p2,)) == 1
    report('E the equation reproduces the terms printed in the paper', bool(ok))
    for k, mmax in ((1, 10), (2, 8)):
        n = 2 * k + 1
        kln = [int(q.get((('-', n),), 0)) for q in hurwitz(n, mmax)]
        nodes = [tuple(sorted(m)) for r in range(k + 1) for m in matchings(k, r)]
        idx = {m: i for i, m in enumerate(nodes)}
        step = np.zeros((len(nodes), len(nodes)), dtype=object)
        for m in nodes:
            for e in m:
                a, b = idx[m], idx[tuple(x for x in m if x != e)]
                step[a, b] = step[b, a] = 1
        top = [i for i, m in enumerate(nodes) if len(m) == k]
        ps = {i: perm(nodes[i], n) for i in top}
        ours, pw = [], np.eye(len(nodes), dtype=object)
        for _ in range(mmax + 1):
            tot = sum(pw[i, j] for i in top for j in top if cycles(ps[i], ps[j]) == 1)
            ours.append(sp.Rational(tot, sp.factorial(k) * sp.factorial(k + 1)))
            pw = pw.dot(step)
        ok = ours == kln
        if k == 1:
            ok &= [kln[2 * j] for j in range(1, 6)] == [2 ** (j - 1) for j in range(1, 6)]
        report(f'E order {n}: gluing count = purely real Hurwitz numbers', ok, str(kln))


if __name__ == '__main__':
    part_a()
    part_b()
    part_c()
    part_d()
    part_e()
    print('ALL PASS' if not FAIL else 'FAILED: ' + ', '.join(FAIL))
    sys.exit(bool(FAIL))
