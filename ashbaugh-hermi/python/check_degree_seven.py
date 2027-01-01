"""R_7 = 6 on the three-sphere, for Section 25 of notes/claude-s3-elliptic-conditions.md.

A cubic divisor G is replaced by its highest part for a torus acting on coordinates
s, t, x, e with q = 2st+2xe. For each possible highest part this program bounds the
number of harmonic multiples of degree seven, in exact arithmetic over Q with
parameters. A null space of dimension at least r is a determinantal ideal. Groebner
bases show that the ideals which would allow seven multiples are empty, or
belong to a divisor in one coordinate or to three equally spaced mirrors.
Run: python3 check_degree_seven.py   (sympy, a few seconds)
With --all-degrees it instead checks the finite part of Section 28, degrees 4 to 62 (python-flint, a few seconds).
"""
from itertools import combinations

import sympy as sp
from sympy import QQ, ring


def block(ring_, terms, k, torus, weight):
    """Null space data of R -> Delta(G R) for deg(GR)=k on quotients R with GR of given torus weight.
    terms: {(s,t,x,e): coefficient}.  Delta = 2 d_s d_t + 2 d_x d_e.  Constant pivots are removed."""
    deg = sum(next(iter(terms)))

    def tw(m):
        return tuple(sum(a*b for a, b in zip(m, T)) for T in torus)
    gw = {tw(m) for m in terms}
    assert len(gw) == 1
    gw = gw.pop()
    n = k-deg
    mons = [(a, b, c, n-a-b-c) for a in range(n+1) for b in range(n+1-a) for c in range(n+1-a-b)]
    mons = [m for m in mons if tuple(x+y for x, y in zip(tw(m), gw)) == weight]
    eq = {}
    for u, m in enumerate(mons):
        for g, c in terms.items():
            s, t, x, e = (i+j for i, j in zip(m, g))
            for key, f in (((s-1, t-1, x, e), 2*s*t), ((s, t, x-1, e-1), 2*x*e)):
                if f:
                    r = eq.setdefault(key, {})
                    r[u] = r.get(u, ring_.zero)+c*f
    rows = [{u: c for u, c in r.items() if c} for r in eq.values()]
    cols = set(range(len(mons)))
    while True:
        piv = next(((i, u) for i, r in enumerate(rows) for u, c in r.items() if c.is_ground), None)
        if piv is None:
            break
        pr = rows.pop(piv[0])
        u = piv[1]
        c0 = pr[u].LC
        cols.discard(u)
        new = []
        for r in rows:
            if u in r:
                f = r[u]
                r = {v: r.get(v, ring_.zero)-f*pr.get(v, ring_.zero)/c0 for v in set(r) | set(pr)}
                r = {v: c for v, c in r.items() if c}
            if r:
                new.append(r)
        rows = new
    cols = sorted(cols)
    return [[r.get(c, ring_.zero) for c in cols] for r in rows], len(cols)


def det(M):
    if len(M) == 1:
        return M[0][0]
    return sum((-1)**j*M[0][j]*det([r[:j]+r[j+1:] for r in M[1:]]) for j in range(len(M))
               if M[0][j]) if any(M[0]) else M[0][0]


def nullity_at_least(data, r):
    """Generators of the ideal where the null space has dimension at least r."""
    M, n = data
    size = n-r+1
    if size <= 0:
        raise ValueError
    return [d for R in combinations(range(len(M)), size) for C in combinations(range(n), size)
            if (d := det([[M[i][j] for j in C] for i in R]))]


def basis(gens):
    gens = sorted(gens, key=lambda f: (sum(f.LM), len(f)))      # small ones first, much faster
    return sp.polys.groebnertools.groebner(gens, gens[0].ring) if gens else []


def empty(gens):
    return any(g.is_ground for g in basis(gens))


def inside(gens, p):                                  # p vanishes on the zero set
    R = gens[0].ring
    S, *v = ring([str(x) for x in R.symbols]+['zz'], QQ, sp.polys.orderings.grevlex)

    def lift(f):
        return S.from_dict({m+(0,): c for m, c in f.items()})
    return empty([lift(g) for g in gens]+[1-v[-1]*lift(p)])


k = 7


def node():
    R, g, c = ring('g c', QQ, sp.polys.orderings.grevlex)
    # s (x^2+e^2+g x e+c q), q = 2st+2xe
    G = {(1, 0, 2, 0): R(1), (1, 0, 0, 2): R(1), (1, 0, 1, 1): g+2*c, (2, 1, 0, 0): 2*c}
    A = {N: block(R, G, k, [(1, -1, 0, 0)], (k-N,)) for N in range(2, 7)}
    assert [A[N][1] for N in A][:4] == [1, 1, 2, 2]
    # off g=c=0 the nullities are at most 1,1,1,2,2 and never all equal to that
    for N, r in ((4, 2), (6, 3)):
        assert all(inside(nullity_at_least(A[N], r), x) for x in (g, c))
    J = [f for N, r in ((2, 1), (3, 1), (5, 2)) for f in nullity_at_least(A[N], r)]
    assert empty(J)
    # at g=c=0 the nullities are 1,0,2,0,3

    def at(M):
        return sp.Matrix([[x.evaluate([(g, 0), (c, 0)]) if x else 0 for x in r] for r in M])
    v = [A[N][1]-(at(A[N][0]).rank() if A[N][0] else 0) for N in A]
    assert v == [1, 0, 2, 0, 3]
    return v


def binary(part):
    """x^3+e^3+b x^2 e+B x e^2+q(e1 x+E1 e): nullities n_3,...,n_7 by order in (x,e).
    The number of multiples is 2(n_3+n_4+n_5+n_6)+n_7."""
    R, b, B, e, E = ring('b B e E', QQ, sp.polys.orderings.grevlex)
    G = {(0, 0, 3, 0): R(1), (0, 0, 0, 3): R(1), (0, 0, 2, 1): b+2*e, (0, 0, 1, 2): B+2*E,
         (1, 1, 1, 0): 2*e, (1, 1, 0, 1): 2*E}
    A = {N: block(R, G, k, [(1, -1, 0, 0)], (k-N,)) for N in range(3, 8)}

    def I(*orders):
        return basis([f for N in orders for f in nullity_at_least(A[N], 1)])
    if part == 0:                                     # n_3,...,n_6 <= 1 and n_7 <= 2
        assert A[3][1] == A[4][1] == 1
        return all(empty(nullity_at_least(A[N], r)) for N, r in ((5, 2), (6, 2), (7, 3)))
    # So seven multiples need three of n_3,...,n_6 equal to one.
    # One unit coordinate: b=3w, B=3/w, e=-3w/7, E=-3/(7w), w^3=1.
    line = [b+7*e, B+7*E, b*B-9, b**3-27]
    if part == 1:
        return all(inside(I(3, 4), f) for f in line)
    if part == 2:
        return all(inside(I(4, 5, 6), f) for f in line)
    # The last triple allows in addition b=B=e=E=0, three mirrors.
    S = I(3, 5, 6)
    return all(inside(S, f*h) for f in line for h in (b, B, e, E))


def conic():
    """s x^2 + a x e^2 + f q e with (a,f) nonzero: at most one multiple."""
    R, f = ring('f', QQ)
    out = []
    for G in ({(1, 0, 2, 0): R(1), (0, 0, 1, 2): 1+2*f, (1, 1, 0, 1): 2*f},
              {(1, 0, 2, 0): R(1), (0, 0, 1, 2): R(2), (1, 1, 0, 1): R(2)}):
        count = 0
        for w in range(-3*k, 3*k+1):
            M, n = block(R, G, k, [(3, -3, -1, 1)], (w,))
            if n and not empty(nullity_at_least((M, n), 1)):
                assert n == 1
                count += 1
        out.append(count)
    assert max(out) <= 1
    return out


def single():
    """Modes s^p x^w f(xe/q) of degree seven: no two share a root, so a zero serves at most p,-p or w,-w."""
    u = sp.symbols('u')
    modes = {}
    for p in range(k):
        for w in range(k-p):
            n = (k-p-w)//2
            if (k-p-w) % 2 or n < 1:
                continue
            a = [sp.Integer(1)]
            for i in range(1, n+1):
                a.append(-a[-1]*sp.Rational((n-i+1)*(w+n-i+1), i*(p+i)))
            modes[p, w] = sp.Poly(sum(a[i]*(sp.Rational(1, 2)-u)**i*u**(n-i) for i in range(n+1)), u)
    assert all(m.eval(0) != 0 for m in modes.values())
    assert all(sp.gcd(modes[x], modes[y]).degree() == 0 for x, y in combinations(modes, 2))
    return len(modes)


def fixed():
    out = []
    R, _ = ring('z', QQ)
    for G, T in (({(2, 0, 0, 1): 1, (1, 0, 2, 0): 1}, (3, -3, 1, -1)),
                 ({(2, 0, 0, 1): 1, (0, 0, 3, 0): 1}, (2, -2, 1, -1)),
                 ({(1, 0, 2, 0): 1, (0, 0, 0, 3): 1}, (5, -5, -1, 1)),
                 ({(1, 0, 2, 0): 1, (0, 1, 0, 2): 1}, (2, -2, -1, 1))):
        G = {m: R(c) for m, c in G.items()}
        tot = 0
        for w in range(-6*k, 6*k+1):
            M, n = block(R, G, k, [T], (w,))
            assert not M
            tot += n
        out.append(tot)
    return out


# Section 28. Everything below is an upper bound: ranks and common factors are computed modulo one prime,
# where a rank can only drop and a common factor can only appear.
P = 2147483629


def lune(k):
    return ((k+1)//2)*((k+1)//2-1)//2


def mode(k, p, w):
    """The polynomial f of the mode s^p x^w f, in v = 2xe/q. It is nonzero at v = 0 and v = 1."""
    from flint import nmod_poly
    n = (k-p-w)//2
    c = 1
    o = [1]
    for j in range(n):
        c = c*(j-n) % P*(n+p+w+1+j) % P*pow((w+1+j)*(j+1) % P, -1, P) % P
        o.append(c)
    return nmod_poly(o, P)


def shared(items):
    """For each polynomial add the weights of all polynomials with a common factor. Return the largest sums."""
    tot = [list(w) for w, _ in items]
    for i, (wi, f) in enumerate(items):
        for j in range(i):
            wj, g = items[j]
            if f.gcd(g).degree() > 0:
                for a in range(len(wi)):
                    tot[i][a] += wj[a]
                    tot[j][a] += wi[a]
    return [max(t[a] for t in tot) for a in range(len(items[0][0]))]


def torus(k):
    """Modes vanishing at one value of xe/q: those with p > 0, and all of them."""
    return shared([(((1 if w == 0 else 2)*(p > 0), (1+(p > 0))*(1+(w > 0))), mode(k, p, w))
                   for p in range(k) for w in range(k-p-1) if (k-p-w) % 2 == 0])


def latitude(k):
    """Sum of the orders a >= 1 whose angular polynomials share a pair of nonzero roots."""
    from flint import nmod_poly
    items = []
    for a in range(1, k-1):
        n = k-a
        c = 1
        o = [1]                     # coefficients in z^2 from the top: C_n^{(a+1)}
        for j in range(n//2):
            c = -c*(n-2*j)*(n-2*j-1) % P*pow(4*(j+1)*(n-j+a) % P, -1, P) % P
            o.append(c)
        items.append(((a,), nmod_poly(o[::-1], P)))
    return shared(items)[0]


# highest part: torus step (dp, dw), power of v and of 1-v (each up to a constant on a chain)
CHAINS = {'s(se+x^2)': ((1, -3), lambda p, w: max(w, 0)+2*max(-w, 0), 3, lambda p: 2*max(-p, 0), lambda p: p > 0),
          's^2e+x^3': ((2, -4), lambda p, w: max(w, 0)+3*max(-w, 0), 4, lambda p: 2*max(-p, 0), lambda p: True),
          'sx^2+e^3': ((1, 5), lambda p, w: 3*p+max(-w, 0), 1, lambda p: 2*max(-p, 0), lambda p: True),
          'sx^2+te^2': ((2, 4), lambda p, w: p+max(-w, 0), 1, lambda p: abs(p), lambda p: True)}
CONIC = ((1, 3), lambda p, w: p+max(-w, 0), 1, lambda p: 2*max(-p, 0), lambda p: True)     # sx^2+e(xe-cq)


def chains(k, tops=None, root=None):
    """Harmonic multiples of the highest parts: linear relations between the modes restricted to G = 0.
    For the conic, root is the value of v where xe = cq, and s^p has the factor (v-root)^p."""
    from flint import nmod_mat, nmod_poly
    out = []
    for (dp, dw), at0, unit, at1, ok in tops or CHAINS.values():
        groups = {}
        tot = 0
        for p in range(-k, k+1):
            for w in range(abs(p)-k, k-abs(p)+1, 2):
                if ok(p):
                    groups.setdefault((p % dp, w-(p//dp)*dw), []).append((p, w))
        for g in groups.values():
            if len(g) < 2:
                continue
            a0 = min(at0(p, w) for p, w in g)
            b0 = min(at1(p) for p, _ in g)
            rows = []
            for p, w in g:
                a, ra = divmod(at0(p, w)-a0, unit)
                b, rb = divmod(at1(p)-b0, 2)
                assert ra == rb == 0
                f = mode(k, abs(p), abs(w))*nmod_poly([0]*a+[1], P)*nmod_poly([1, -1], P)**b
                if root is not None:
                    f *= nmod_poly([-root, 1], P)**(p+k)
                rows.append(f.coeffs())
            m = max(map(len, rows))
            tot += len(g)-nmod_mat(len(g), m, [int(c) for r in rows for c in r+[0]*(m-len(r))], P).rank()
        out.append(tot)
    return out


def degree(k):
    return k, max(k-2, lune(k)), torus(k), latitude(k), chains(k)


def all_degrees(top=62):
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(6) as pool:
        rows = sorted(pool.map(degree, range(top, 3, -1)))
    # The second torus count bounds the multiples of the conic. In degree eight only v = 1/2 has a count above four.
    at = shared([(((1+(p > 0))*(1+(w > 0)),), mode(8, p, w)) for p in range(8) for w in range(7-p)
                 if (p+w) % 2 == 0 and int(mode(8, p, w)(pow(2, -1, P)))])[0]
    assert at <= 4 and chains(8, (CONIC,), pow(2, -1, P)) == [0]
    for k, m, t, l, c in rows:
        assert max(t[:1]+[l]+c) <= m and (t[1] <= m or k < 7 or k == 8), (k, m, t, l, c)
        if k < 13 or k == top:
            print(f'k={k:2d} max(K,L)={m:3d} | xe=cq with s, without s: {t} | z^2=cq: {l} | four chains: {c}')
    # beyond the computed range: at most g-1 gaps of size g on each line of a matrix of modes

    def line(n):
        return (n+25)//6
    assert all((k-1)*line(k-1)+k//2 <= 2*lune(k) for k in range(top, 5000))

    def orders(k):
        a, s = k-2, 0
        for gap in [3, 4]+[5]*k:
            if a < 1:
                return s
            s += a
            a -= gap
    assert all(orders(k) <= lune(k) for k in range(top, 5000))
    print(f'PASS degrees 4 to {top}')


if __name__ == '__main__':
    import sys
    if '--all-degrees' in sys.argv:
        all_degrees()
        sys.exit()
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(6) as pool:
        b = [pool.submit(binary, i) for i in range(4)]
        a, c, d, e = [pool.submit(f) for f in (node, conic, single, fixed)]
        print(f'PASS highest part s(x^2+e^2+g xe+c q): at most 6 multiples, orders 2 to 6 give {a.result()} at g=c=0.')
        print(f'PASS conic s x^2+a xe^2+f qe: at most {max(c.result())}.')
        print(f'PASS {d.result()} single modes have pairwise distinct zeros, so at most 2.')
        assert max(e.result()) <= 6
        print(f'PASS s(se+x^2), s^2e+x^3, sx^2+e^3, sx^2+te^2: {e.result()}.')
        assert all(x.result() for x in b)
        print('PASS binary cubics: at most 6 unless one coordinate or three equally spaced mirrors.')
