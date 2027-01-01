"""Part V, Theorem 2.11: prescribed intervals of multiplicity three.

A. The gluing count: involutions sigma_0, ..., sigma_N on the N + 1 intervals of multiplicity one, connected, totally
   ramified at infinity; genus N - 1; dividing exactly when one sheet is moved by every sigma_k; 2^(N-1) classes,
   one for each odd set of zigzags; number of real components (exact, N <= 6).
B. Genus one: for prescribed end points all real curves of Proposition V.2.2 are computed from the discriminant. There
   are 27 = 3 * 9 complex solutions and three real ones; two are dividing. For these two the operator is built from the
   Weierstrass function, and its monodromy matrix has three unimodular eigenvalues exactly on the prescribed intervals.
C. Genus two: quartic plane models with one node and six prescribed branch points. Nine real covers are refined by
   Newton's method from stored values, and a random search finds no other;
   the gluing read off from the sheets over the upper half plane gives the nine classes of A, four
   of them dividing, one for each odd set.
D. The expansions at infinity: q_1 = -3 e_2, p = -(3/2) e_3, and q_1, p are real (exact algebra).
E. The curve of Proposition II.4.6 with three intervals: the only zigzag is the central one.
Numerical in B, C and E, exact in A and D.
"""
import itertools
import sys

import numpy as np
import sympy as sp

P = np.polynomial.polynomial
FAIL = []
FOUND = []
ROUNDS = 6
# approximate solutions (A, B, c) for ENDS from a longer random search; refined and tested below
START = (
    (-7696.76107, -1491.55244, -42.8123986, 259900.013, 75549.8628, 5831.2174, 91.2438068, -90.8438068),
    (-36.2735393, -28.5129393, -9.67000942, 56.0245017, 130.699737, 51.290467, 5.62548115, -5.22548115),
    (-24.8683927, -8.10619315, -2.04621974, -6.96238697, -57.2650455, -15.5712796, 4.33521715, -3.93521715),
    (-383.455754, 11.5295562, 11.4566861, 2890.08723, -130.443143, -128.513833, 2.03853867, -1.63853867),
    (-3.81382204, -0.468706834, -7.72810847, -2.86440779, -0.0439445045, 16.4128137, 0.409640433, -0.0096404327),
    (-4.89955259, 1.87577113, -3.81556947, 3.63579597, 3.9393071, -13.733601, 0.229101736, 0.170898264),
    (-24.0996386, 11.4222717, -2.47425966, -19.1664871, 56.9892444, -18.0348726, -3.04224097, 3.44224097),
    (-43.4086473, 31.8159558, -10.1740658, 80.8026508, -158.385452, 57.7379902, -5.82983705, 6.22983705),
    (-4880.32537, 1132.75796, -38.5993841, 131223.133, -45689.3643, 4211.24222, -76.9894695, 77.3894695),
)
ENDS = (-6, -2, -1, 1.2, 2, 5)


def report(name, ok, note=''):
    print(('PASS ' if ok else 'FAIL ') + name + (': ' + note if note else ''))
    if not ok:
        FAIL.append(name)


# a transposition of {0,1,2} is named by the sheet that it fixes
def moves(fix):
    m = [0, 1, 2]
    i, j = [k for k in range(3) if k != fix]
    m[i], m[j] = j, i
    return m


def canon(seq):
    return min(tuple(p[s] for s in seq) for p in itertools.permutations(range(3)))


def dividing(seq):
    """Two-colour the six half planes so that glued ones agree and tau exchanges the colours."""
    parent = list(range(6))

    def find(a):
        while parent[a] != a:
            a = parent[a]
        return a
    for f in seq:
        m = moves(f)
        for i in range(3):
            if m[i] != i:
                parent[find(i)] = find(3 + m[i])
    return all(find(i) != find(3 + i) for i in range(3))


def components(seq):
    """Components of the real points: arcs over the intervals, joined at the end points."""
    n = len(seq) - 1
    parent = {}

    def find(a):
        parent.setdefault(a, a)
        while parent[a] != a:
            a = parent[a]
        return a
    for k in range(1, n + 1):
        for side, f in ((0, seq[k - 1]), (1, seq[k])):
            i, j = [s for s in range(3) if s != f]
            parent[find(('J', k, i))] = find(('J', k, j))
            parent[find(('J', k, f))] = find(('I', k - 1 + side))
    parent[find(('I', 0))] = find(('I', n))
    return len({find(a) for a in list(parent)})


def zigzags(seq):
    return tuple(k for k in range(1, len(seq)) if seq[k - 1] != seq[k])


def part_a():
    ok = True
    for n in range(1, 7):
        classes = {canon(s) for s in itertools.product(range(3), repeat=n + 1) if s[0] != s[-1]}
        ok &= len(classes) == 3 ** (n - 1)
        div = [s for s in classes if dividing(s)]
        ok &= all(len(set(s)) == 2 for s in div) and all(len(set(s)) == 3 for s in classes if s not in div)
        z = {zigzags(s) for s in div}
        odd = {c for r in range(1, n + 1, 2) for c in itertools.combinations(range(1, n + 1), r)}
        ok &= len(div) == 2 ** (n - 1) and z == odd
        ok &= all(components(s) == n + 1 - len(zigzags(s)) for s in classes)
    report('A gluing count, N <= 6', ok, '3^(N-1) real covers, 2^(N-1) dividing')


def gluing(coef, ends):
    """The sheet fixed by each sigma_k. coef(l) = (A(l), B(l)) of eta^3 + A eta + B.

    The sheets are followed along a line at a fixed height, and from there down to one point of each simple interval."""
    e = np.array(ends, float)
    h = 0.4 * min(np.diff(e))
    big = 3 * max(abs(e))
    mids = np.r_[-big, e[1:-1:2] + 0.45 * (e[2::2] - e[1:-1:2]), big]

    def follow(path, lab):
        for l in path:
            r = np.roots([1, 0, *coef(l)] if len(coef(l)) == 2 else coef(l))
            if lab is not None:
                p = min(itertools.permutations(range(3)), key=lambda p: sum(abs(r[p[i]] - lab[i]) for i in range(3)))
                r = r[list(p)]
            lab = r
        return lab
    lab, out = None, []
    for k, x in enumerate(mids):
        lab = follow(np.linspace(mids[k - 1], x, 1500) + 1j * h if k else [x + 1j * h], lab)
        low = follow(x + 1j * h * np.linspace(1, 0, 600), lab)
        out.append(int(np.argmin(abs(low.imag))))
    return tuple(out)


def part_b():
    import mpmath as mp
    A, g, b, C, x = sp.symbols('A g b C x')
    ok, okop = True, True
    for ends in ((-2, -1, 1, 3), (0, 1, 2, 7)):
        e = sp.Poly(sp.expand(4 * (A - 3 * g * x) ** 3 + 27 * (x ** 2 + b * x + C) ** 2
                              - 27 * sp.prod([x - t for t in ends])), x).all_coeffs()
        e = [t for t in map(sp.expand, e) if t != 0]
        bs = sp.solve(e[0], b)[0]
        cs = sp.solve(e[1].subs(b, bs), C)[0]
        r1, r2 = (sp.Poly(sp.expand(t.subs({b: bs, C: cs})), A, g) for t in e[2:])
        res = sp.Poly(sp.resultant(r1.as_expr(), r2.as_expr(), A), g)
        ok &= res.degree() == 27
        found = []
        for gr in res.nroots(n=30, maxsteps=300):
            if abs(sp.im(gr)) > 1e-15:
                continue
            gr = sp.re(gr)
            for ar in sp.Poly(r1.as_expr().subs(g, gr), A).nroots(n=30, maxsteps=300):
                if abs(sp.im(ar)) < 1e-12 and abs(r2.as_expr().subs({A: sp.re(ar), g: gr})) < 1e-10:
                    ar = sp.re(ar)
                    found.append([float(t) for t in (gr, ar, bs.subs({A: ar, g: gr}), cs.subs({A: ar, g: gr}))])
        ok &= len(found) == 3
        ndiv = 0
        for gam, a0, bv, cv in found:
            seq = gluing(lambda l, a0=a0, gam=gam, bv=bv, cv=cv: (a0 - 3 * gam * l, l * l + bv * l + cv), ends)
            p0 = (bv - gam ** 3) / 2
            g2 = -4 * (a0 - 3 * gam ** 4 / 16 + 3 * gam * p0)
            g3 = -4 * (cv - 3 * g2 * gam ** 2 / 16 + 11 * gam ** 6 / 64 - gam ** 3 * p0 - p0 ** 2)
            ok &= dividing(seq) == (g2 ** 3 > 27 * g3 ** 2)
            if not dividing(seq):
                continue
            ndiv += 1
            ok &= len(zigzags(seq)) == 1
            e3, e2, e1 = sorted(np.roots([4, 0, -g2, -g3]).real)
            m = (e2 - e3) / (e1 - e3)
            per = 2 * float(mp.ellipk(m)) / np.sqrt(e1 - e3)
            okop &= operator_test(e3, e2, e1, m, per, gam, p0, ends)
        ok &= ndiv == 2
    report('B genus one: 27 solutions, 3 real, 2 dividing with one zigzag each', ok)
    report('B monodromy: three unimodular multipliers exactly on the prescribed intervals', okop)


def operator_test(e3, e2, e1, m, per, gam, p0, ends):
    from scipy.special import ellipj
    lam = np.concatenate([np.linspace(ends[0] - 3, ends[-1] + 3, 160)] + [np.array([t - 0.01, t + 0.01]) for t in ends])
    n = 1500
    h = per / n

    def coeff(x):
        w = e3 + (e2 - e3) * ellipj(np.sqrt(e1 - e3) * x, m)[0] ** 2
        s, c, d, _ = ellipj(np.sqrt(e1 - e3) * x, m)
        wx = 2 * (e2 - e3) * np.sqrt(e1 - e3) * s * c * d
        q1 = -3 * w + 0.75 * gam ** 2
        return q1, -3 * wx, -gam / 2 * q1 + p0
    Y = np.tile(np.eye(3, dtype=complex), (len(lam), 1, 1))

    def rhs(x, Y):
        q1, q1x, p = coeff(x)
        out = np.empty_like(Y)
        out[:, 0], out[:, 1] = Y[:, 1], Y[:, 2]
        out[:, 2] = (-1j * lam - q1x / 2 - 1j * p)[:, None] * Y[:, 0] - q1 * Y[:, 1]
        return out
    for j in range(n):
        x = j * h
        k1 = rhs(x, Y)
        k2 = rhs(x + h / 2, Y + h / 2 * k1)
        k3 = rhs(x + h / 2, Y + h / 2 * k2)
        k4 = rhs(x + h, Y + h * k3)
        Y = Y + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
    spread = np.array([np.max(abs(np.log(abs(np.linalg.eigvals(M))))) for M in Y])
    inside = np.array([any(ends[2 * i] < t < ends[2 * i + 1] for i in range(len(ends) // 2)) for t in lam])
    print(f'   gamma {gam:.4f} p0 {p0:.4f} period {per:.4f}: max |log|rho|| inside {spread[inside].max():.1e}, '
          f'min outside {spread[~inside].min():.1e}')
    return spread[inside].max() < 1e-6 and spread[~inside].min() > 1e-3


def newton(ends, batch, rounds, seed):
    """Real (A, B, c) with 4 A^3 + 27 B^2 = 27 prod(l - l_i) (l - c)^2, deg A = 2, B monic of degree 4."""
    rng = np.random.default_rng(seed)
    T = P.polyfromroots(ends)
    s = float(max(abs(np.array(ends))))
    weight = np.array([8 / 3, 5 / 3, 2 / 3, 4, 3, 2, 1, 1])

    def mul(a, b):
        out = np.zeros((a.shape[0], a.shape[1] + b.shape[1] - 1))
        for i in range(a.shape[1]):
            out[:, i:i + b.shape[1]] += a[:, i:i + 1] * b
        return out

    def fj(v):
        k = len(v)
        a, bb, c = v[:, :3], np.hstack([v[:, 3:7], np.ones((k, 1))]), v[:, 7]
        a2 = mul(a, a)
        f = mul(bb, bb)
        f[:, :7] += 4 / 27 * mul(a2, a)
        f -= mul(np.tile(T, (k, 1)), np.stack([c * c, -2 * c, np.ones(k)], 1))
        J = np.zeros((k, 9, 8))
        for i in range(3):
            J[:, i:i + 5, i] += 12 / 27 * a2
        for i in range(4):
            J[:, i:i + 5, 3 + i] += 2 * bb
        J[:, :8, 7] -= mul(np.tile(T, (k, 1)), np.stack([2 * c, -2 * np.ones(k)], 1))
        return f[:, :8], J[:, :8]
    sols = []
    for n in range(rounds + 1):
        scale = (s * 10 ** rng.uniform(-0.3, 2, size=(batch, 1))) ** weight  # the node can lie far outside
        v = rng.normal(size=(batch, 8)) * scale
        if n == 0:
            v = np.array(START)
            scale = np.tile(s ** weight, (len(v), 1))
        for _ in range(150):
            f, J = fj(v)
            d = np.linalg.solve(J + 1e-14 * np.eye(8), f[..., None])[..., 0]
            size = np.max(abs(d) / (abs(v) + scale), axis=1)
            v = v - d / np.maximum(1, size / 0.3)[:, None]
            good = np.all(np.isfinite(v), axis=1)
            v, scale = v[good], scale[good]
        f, J = fj(v)
        d = np.linalg.solve(J + 1e-14 * np.eye(8), f[..., None])[..., 0]
        for w in v[np.max(abs(d) / (abs(v) + scale), axis=1) < 1e-9]:
            if not any(np.max(abs(w - u) / (abs(u) + s ** weight)) < 1e-5 for u in sols):
                sols.append(w)
        if n == 0:
            FOUND.append(len(sols))
    return sols


def part_c():
    sols = newton(ENDS, 1500, ROUNDS, 1)
    # A(c) = B(c) = 0 also gives a double zero of the discriminant: a smooth point of threefold ramification,
    # genus three
    s = max(map(abs, ENDS))
    sols = [v for v in sols if abs(P.polyval(v[7], v[:3])) > 1e-4 * (s + abs(v[7])) ** (8 / 3)
            or abs(P.polyval(v[7], np.r_[v[3:7], 1.0])) > 1e-4 * (s + abs(v[7])) ** 4]
    seqs = [canon(gluing(lambda l, v=v: (P.polyval(l, v[:3]), P.polyval(l, np.r_[v[3:7], 1.0])), ENDS)) for v in sols]
    for v, s in sorted(zip(sols, seqs), key=lambda t: t[1]):
        print(f'   node {v[7]:9.4f} gluing {s} zigzags {zigzags(s)}', 'dividing' if dividing(s) else '')
    want = {canon(s) for s in itertools.product(range(3), repeat=4) if s[0] != s[-1]}
    report('C genus two: nine real covers, one for each class', len(sols) == 9 and set(seqs) == want)
    report('C the random search adds no solution', FOUND == [9] and len(sols) == 9)
    div = {zigzags(s) for s in seqs if dividing(s)}
    report('C four dividing covers, one for each odd set', div == {(1,), (2,), (3,), (1, 2, 3)}, str(sorted(div)))


def part_e():
    """Proposition II.4.6: the sheets y of its cubic, for kappa with three intervals."""
    found = set()
    for g2, g3, kap in ((60.0, 10.0, 6.0), (60.0, 10.0, 20.0), (140.0, 20.0, 9.0)):
        def cub(l, g2=g2, g3=g3, k=kap):
            return [-8 * l, -4 * (3 * k * k - g2), 12 * k * l, l * l + 4 * (4 * k ** 3 - g2 * k - g3)]
        t = sp.symbols('t')
        y = sp.symbols('y')
        disc = sp.Poly(sp.discriminant(sp.Poly([sp.nsimplify(c) for c in cub(sp.sqrt(t))], y), y), t)
        z = sorted(float(r) for r in map(sp.re, [r for r in disc.nroots() if abs(sp.im(r)) < 1e-12]) if r > 1e-9)
        z = [r for i, r in enumerate(z) if i == 0 or r - z[i - 1] > 1e-6]
        ends = [-np.sqrt(r) for r in z[::-1]] + [np.sqrt(r) for r in z]
        seq = gluing(cub, ends)
        print(f'   kappa {kap}: ends', np.round(ends, 3), 'gluing', canon(seq), 'zigzags', zigzags(seq), dividing(seq))
        found.add((len(ends), zigzags(seq), dividing(seq)))
    report('E Proposition II.4.6 with three intervals has Z = {2}', found == {(6, (2,), True)})


def part_d():
    x, k = sp.symbols('x k', real=True)
    al, u, v, w3, z3 = (sp.Function(n, real=True)(x) for n in ('al', 'u', 'v', 'w3', 'z3'))
    c2, c3 = sp.symbols('c2 c3', real=True)
    a = [1, sp.I * al, u + sp.I * v, w3 + sp.I * z3]
    f = sum(a[j] / k ** j for j in range(4))
    fb = sum(sp.conjugate(sp.sympify(a[j])).doit() / k ** j for j in range(4))
    th = 1 + c2 / k ** 2 + c3 / k ** 3

    def dx(h):
        return sp.expand(sp.diff(h, x) + sp.I * k * h)

    def co(h, n):
        return sp.expand(h).coeff(k, n)
    r1 = co(dx(f) * fb * th, -1)                      # residue of psi_x psi^tau theta
    r2 = co(dx(dx(f)) * fb * th, -1)
    ru = sp.solve(r1, u)[0]
    q1 = 3 * sp.diff(al, x)
    lhs = dx(dx(dx(f))) + q1 * dx(f) + sp.I * k ** 3 * f
    ok = sp.simplify(co(lhs, 1)) == 0
    q0 = -co(lhs, 0) - sp.diff(q1, x) / 2
    q0 = sp.expand(q0.subs(u, ru).doit())
    ok &= sp.simplify(q0 - 3 * sp.I * sp.diff(v, x)) == 0
    e2 = co(f * fb * th, -2).subs(u, ru)
    ok &= sp.simplify(sp.expand(q1 + 3 * e2)) == 0
    rw = sp.solve(r2, w3)[0]
    e3 = co(f * fb * th, -3).subs(w3, rw).subs(u, ru).doit()
    ok &= sp.simplify(sp.expand(3 * sp.diff(v, x) + sp.Rational(3, 2) * e3)) == 0
    report('D q_1 = -3 e_2 and p = -(3/2) e_3, both real', bool(ok))


if __name__ == '__main__':
    part_a()
    part_d()
    part_e()
    part_c()
    part_b()
    print('ALL PASS' if not FAIL else 'FAILED: ' + ', '.join(FAIL))
    sys.exit(bool(FAIL))
