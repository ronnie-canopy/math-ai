"""Degree six on the two-sphere, for notes/claude-s3-elliptic-conditions.md, Section 11.

Omega is the interior of the closure of {z>0, q>0} and {y>0, q<0}, where
q = z^2+p x^2+r y^2 and p>0>r solve t^2-5t-80=0. Checked in exact arithmetic:
  1. zq has two independent harmonic multiples of degree six;
  2. Omega has at least 15 Dirichlet eigenvalues strictly below 42.
     The triangles have one orientation and a simple boundary, so they are disjoint.
Part 2 uses piecewise linear trial functions on a polyhedron inside the cone
over Omega. Floating point only proposes the 15 vectors.
Section 15 of the same note, in dimension d>=4, uses two ranks. They are computed
modulo a prime, which can only lower a rank, so the bounds below are rigorous:
  3. at a null point of a divisor on S^5 the exceptional second forms cost at
     least four dimensions;
  4. the Cartan cubic in five variables has at most seven multiples of degree six.
Section 17 treats even degrees on the two-sphere:
  5. two multiples of degree eight and 28 eigenvalues below 72 for another cone;
  6. elimination with symbolic k, excluding (k-2)/2 multiples for even k >= 8.
Section 20 treats one fewer multiple via exact ideal membership:
  7. --through 100 tests cubic divisors for all even degrees 10 to 100 and
     quartic divisors for degrees 10, 12, 14. The default only checks 10.
  8. --twelve checks the nonsingular quadratic exclusion and the quintic identities.
Run: python3 check_cone_domain.py --twelve --through 100  (numpy, scipy, sympy, python-flint)
"""
from concurrent.futures import ProcessPoolExecutor
from fractions import Fraction as F
from math import comb, factorial, isqrt

import numpy as np
import sympy as sp
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import eigsh
from sympy import QQ, field, ring


# numbers u+v*sqrt(345)
class Q:
    def __init__(s, u, v=0):
        s.u, s.v = F(u), F(v)

    def __add__(s, o):
        return Q(s.u+o.u, s.v+o.v)

    def __mul__(s, o):
        return Q(s.u*o.u+345*s.v*o.v, s.u*o.v+s.v*o.u)

    def inv(s):
        n = s.u**2-345*s.v**2
        return Q(s.u/n, -s.v/n)

    def zero(s):
        return s.u == 0 == s.v


def harmonic_multiples():
    p, r = Q(F(5, 2), F(1, 2)), Q(F(5, 2), F(-1, 2))
    assert (p*r+Q(80)).zero() and (p+r+Q(-5)).zero()
    G = {(0, 0, 3): Q(1), (2, 0, 1): p, (0, 2, 1): r}
    monos = [(i, j, 3-i-j) for i in range(4) for j in range(4-i)]
    cols = []
    for a in monos:
        c = {}
        for b, g in G.items():
            e = [a[i]+b[i] for i in range(3)]
            for i in range(3):
                if e[i] > 1:
                    t = tuple(e[h]-2*(h == i) for h in range(3))
                    c[t] = c.get(t, Q(0))+g*Q(e[i]*(e[i]-1))
        cols.append({t: x for t, x in c.items() if not x.zero()})
    rank, piv = 0, {}
    for c in cols:
        while c:
            t = max(c)
            if t not in piv:
                f = c[t].inv()
                piv[t] = {s: x*f for s, x in c.items()}
                rank += 1
                break
            f = c[t]*Q(-1)
            for s, x in piv[t].items():
                y = c.get(s, Q(0))+f*x
                if y.zero():
                    c.pop(s, None)
                else:
                    c[s] = y
    return len(cols)-rank


def sqrt_bounds(x):
    """Rational bounds for the square root of a positive rational."""
    s = 1 << 80
    n = isqrt(x.numerator*s*s//x.denominator)
    return F(n, s), F(n+1, s)


def mesh(p, r, nr, nf, shift):
    def th0(f):
        return np.arctan(np.sqrt(-r/(np.sin(f)**2+p*np.cos(f)**2)))
    index, pts = {}, []
    den = 1 << 40

    def node(half, a, b):
        # a in [0,2nr], b in [0,nf]; angle about the y axis, half 1 is z<0
        if a == 0:
            key = ('pole',)
        elif b in (0, nf) and a <= nr:
            key = ('axis', a, b if half == 0 else nf-b)
        else:
            key = (half, a, b)
        if key in index:
            return index[key]
        f = np.pi*(half+b/nf)
        t0 = th0(f)
        far = np.pi-t0-shift
        th = a/nr*t0 if a <= nr else t0+(a-nr)/nr*(far-t0)
        if a == nr:
            th -= 1e-8          # just inside the convex cone q<=0<y
        v = [np.sin(th)*np.cos(f), np.cos(th), np.sin(th)*np.sin(f)]
        if b in (0, nf):
            v[2] = 0.
        if a == 0:
            v = [0., 1., 0.]
        index[key] = len(pts)
        pts.append(tuple(F(round(x*den), den) for x in v))
        return index[key]
    tri = []
    for half, top in ((0, 2*nr), (1, nr)):
        for a in range(top):
            for b in range(nf):
                A, B, C, D = (node(half, a, b), node(half, a+1, b), node(half, a+1, b+1), node(half, a, b+1))
                for t in ((A, B, C), (A, C, D)):
                    if len(set(t)) == 3:
                        tri.append(t)
    return pts, tri


def certify(box, level, count, nr=16, nf=32, shift=1.2e-2):
    """count eigenvalues strictly below level, for p, r in the rational box (p0, p1, r0, r1)."""
    p0, p1, r0, r1 = box
    assert p0 > 0 > r1
    pts, tri = mesh(float(p0+p1)/2, float(r0+r1)/2, nr, nf, shift)

    def dot(u, v):
        return sum(x*y for x, y in zip(u, v))

    def det(u, v, w):
        return (u[0]*(v[1]*w[2]-v[2]*w[1])-u[1]*(v[0]*w[2]-v[2]*w[0])+u[2]*(v[0]*w[1]-v[1]*w[0]))
    # one orientation, and each edge in at most two triangles with opposite directions
    edges = set()
    sign = 1 if det(*(pts[i] for i in tri[0])) > 0 else -1
    for t in tri:
        assert sign*det(*(pts[i] for i in t)) > 0
        for i in range(3):
            e = (t[i], t[(i+1) % 3])
            assert e not in edges
            edges.add(e)
    bd = [e for e in edges if (e[1], e[0]) not in edges]
    nxt = dict(bd)
    assert len(nxt) == len(bd)
    cyc = [bd[0][0]]
    while nxt[cyc[-1]] != cyc[0]:
        cyc.append(nxt[cyc[-1]])
    assert len(cyc) == len(bd)                       # one closed boundary polygon
    assert len(pts)-(len(edges)+len(bd))//2+len(tri) == 1   # a disk

    def form(u, v):                                  # bounds for the polar form of q
        X, Y, Z = u[0]*v[0], u[1]*v[1], u[2]*v[2]
        return Z+min(p0*X, p1*X)+min(r0*Y, r1*Y), Z+max(p0*X, p1*X)+max(r0*Y, r1*Y)
    # every triangle lies in the closed cone over Omega
    for t in tri:
        T = [pts[i] for i in t]
        if all(x[2] >= 0 for x in T):                # y>=0, or q>=0 on the triangle
            assert all(x[1] >= 0 for x in T) or all(form(a, b)[0] >= 0 for a in T for b in T)
        else:                                        # the cone q<=0<y is convex
            assert all(x[2] <= 0 and x[1] > 0 and form(x, x)[1] <= 0 for x in T)
    # The boundary polygon is simple. It has four arcs in the open half planes about the
    # y axis or the z axis, and the polar angle is strictly monotone on each of them.
    kinds, turn = [0, 0, 0, 0], [set(), set(), set(), set()]
    for i, j in bd:
        u, v = pts[i], pts[j]
        if u[2] == 0 == v[2]:                        # equator, angle about the z axis
            assert u[0]*v[0] > 0
            c = 0 if u[0] > 0 else 1
            s = u[0]*v[1]-u[1]*v[0]
        else:                                        # an arc in z>0 or in z<0, angle about the y axis
            assert u[2]*v[2] >= 0
            c = 2 if u[2]+v[2] > 0 else 3
            s = u[0]*v[2]-u[2]*v[0]
        assert s != 0
        turn[c].add(s > 0)
        kinds[c] += 1
    assert all(len(x) == 1 for x in turn)
    order = [next(c for c in range(4) if (pts[i][2] == 0 == pts[j][2]) == (c < 2) and
                  (pts[i][0] > 0 if c == 0 else pts[i][0] < 0 if c == 1 else (pts[i][2]+pts[j][2] > 0) == (c == 2)))
             for i, j in zip(cyc, cyc[1:]+cyc[:1])]
    assert sum(a != b for a, b in zip(order, order[1:]+order[:1])) == 4   # each arc is traversed once
    # elementwise bounds. On a plane at distance h from the origin and |X|<=R the radial
    # projection changes energy by at most R/h and mass by at least h/R^3.
    K, M = [], []
    for t in tri:
        u, v, w = (pts[i] for i in t)
        e = [tuple(b-a for a, b in zip(x, y)) for x, y in ((v, w), (w, u), (u, v))]
        cr = (e[0][1]*e[1][2]-e[0][2]*e[1][1], e[0][2]*e[1][0]-e[0][0]*e[1][2], e[0][0]*e[1][1]-e[0][1]*e[1][0])
        n0, n1 = sqrt_bounds(dot(cr, cr))            # twice the area
        d = abs(det(u, v, w))
        h0 = d/n1
        R0, R1 = sqrt_bounds(max(dot(x, x) for x in (u, v, w)))

        def up(x):
            return F(int(x*(1 << 40))+1, 1 << 40)

        def dn(x):
            return F(int(x*(1 << 40)), 1 << 40)
        ce, cm = up(R1/h0/(2*n0)), dn(h0/R1**3*n0/24)
        K.append((ce, [[dot(e[a], e[b]) for b in range(3)] for a in range(3)]))
        M.append(cm)
    inner = sorted(set(range(len(pts)))-set(cyc))
    pos = {v: i for i, v in enumerate(inner)}
    I, J, A, B = [], [], [], []
    for t, (c, k), m in zip(tri, K, M):
        for a in range(3):
            for b in range(3):
                if t[a] in pos and t[b] in pos:
                    I.append(pos[t[a]])
                    J.append(pos[t[b]])
                    A.append(float(c*k[a][b]))
                    B.append(float(m)*(1+(a == b)))
    n = len(inner)
    As = coo_matrix((A, (I, J)), (n, n)).tocsr()
    Bs = coo_matrix((B, (I, J)), (n, n)).tocsr()
    val, vec = eigsh(As, count+2, Bs, sigma=0, which='LM')
    o = np.argsort(val)
    val, vec = val[o], vec[:, o[:count]]
    V = [[0]*count for _ in pts]
    for v, i in pos.items():
        V[v] = [int(round(x*10**5)) for x in vec[i]]
    S = [[F(0)]*count for _ in range(count)]
    for t, (c, k), m in zip(tri, K, M):
        W = [V[i] for i in t]
        s = [sum(x) for x in zip(*W)]
        L = [[sum(k[a][b]*W[b][j] for b in range(3)) for j in range(count)] for a in range(3)]
        for i in range(count):
            for j in range(i, count):
                S[i][j] += level*m*(s[i]*s[j]+sum(x[i]*x[j] for x in W))-c*sum(W[a][i]*L[a][j] for a in range(3))
    for i in range(count):
        for j in range(i):
            S[i][j] = S[j][i]
    for i in range(count):                           # exact elimination, all pivots positive
        assert S[i][i] > 0, (i, float(val[count-1]))
        for a in range(i+1, count):
            f = S[a][i]/S[i][i]
            for b in range(i, count):
                S[a][b] -= f*S[i][b]
    return len(tri), kinds, val


def cone_root():
    """A rational box containing p > 0 > r for which z(z^2+p x^2+r y^2) has two multiples of degree eight.

    The multiples U in {x, y} times forms in the squares give two square systems. Krawczyk's
    test proves that both determinants vanish at one point of the box.
    """
    x, y, z, a, b = sp.symbols('x y z a b')
    G, D = z*(z**2+a*x**2+b*y**2), []
    for X in (x, y):
        U = [X*x**(2*i)*y**(2*j)*z**(4-2*i-2*j) for i in range(3) for j in range(3-i)]
        L = [sp.Poly(sum(sp.diff(sp.expand(G*u), v, 2) for v in (x, y, z)), x, y, z) for u in U]
        keys = sorted({m for q in L for m in q.monoms()})
        assert len(keys) == len(U)
        D.append(sp.Poly(sp.Matrix([[q.coeff_monomial(m) for q in L] for m in keys]).det(), a, b))
    J = [[d.diff(v) for v in (a, b)] for d in D]
    m = [F(.18532353), F(-1.69426839)]

    def at(q, v):
        return sum(F(int(c))*v[0]**i*v[1]**j for (i, j), c in q.terms())
    for _ in range(6):
        j = [[at(q, m) for q in row] for row in J]
        f = [at(d, m) for d in D]
        det = j[0][0]*j[1][1]-j[0][1]*j[1][0]
        Y = [[j[1][1]/det, -j[0][1]/det], [-j[1][0]/det, j[0][0]/det]]
        m = [F(round((m[i]-sum(Y[i][h]*f[h] for h in range(2)))*2**70), 2**70) for i in range(2)]
        Y = [[F(round(t*2**70), 2**70) for t in row] for row in Y]
    rad = F(1, 2**40)

    def rng(q):                                      # interval evaluation, a > 0 > b on the box
        lo = hi = F(0)
        for (i, j), c in q.terms():
            v = [F(int(c))*A**i*B**j for A in (m[0]-rad, m[0]+rad) for B in (m[1]-rad, m[1]+rad)]
            lo += min(v)
            hi += max(v)
        return lo, hi
    R = [[rng(q) for q in row] for row in J]
    f = [at(d, m) for d in D]
    for i in range(2):
        t = abs(sum(Y[i][h]*f[h] for h in range(2)))
        for l in range(2):
            v = [sum(Y[i][h]*R[h][l][e] for h, e in enumerate(c)) for c in ((0, 0), (0, 1), (1, 0), (1, 1))]
            t += rad*max(abs((i == l)-w) for w in v)
        assert t < rad
    return m[0]-rad, m[0]+rad, m[1]-rad, m[1]+rad


def even_degrees():
    """No real cubic has (k-2)/2 multiples of even degree k >= 8 on the two-sphere (Section 17).

    At a simple root on the null conic G = s^2 z+c s^2 t+g z^3+h stz+e t z^2+f s t^2+b t^2 z+a t^3.
    Highest weight 3 alone is tested for symbolic even k. Each polynomial
    is kept near its lowest powers of (s, t) and near its lowest powers of z.
    """
    Fk, k = field('k', QQ)
    Rg, c, g, h, e, f, b, a = ring('c,g,h,e,f,b,a', Fk)
    G = {(2, 1, 0): c, (0, 0, 3): g, (1, 1, 1): h, (0, 1, 2): e, (1, 2, 0): f, (0, 2, 1): b, (0, 3, 0): a}
    zero = Rg(0)

    def falling(x, n):
        o = Fk(1)
        for i in range(n):
            o *= x-i
        return o

    def inv_fact(n):                                 # (k/2)!/(k/2+n)!
        return falling(k/2, -n) if n < 0 else 1/falling(k/2+n, n)

    def outer(p, s):                                 # coefficient of s^s t^(s-p) in the harmonic of weight p
        j = abs(p)
        r = min(s, s-p)
        return falling(k-j, 2*r)*Fk(QQ(factorial(j), factorial(r)*factorial(j+r)))*Fk(QQ(-1, 2))**r

    def inner(p, i):                                 # coefficient of z^i, over (-1/2)^(k/2) k!/(k/2)!^2
        j = abs(p)
        if (i-j) % 2:
            return Fk(0)
        n = -(j+i)//2
        return Fk(QQ(factorial(j), factorial(i)))/falling(k, j)*inv_fact(n)*inv_fact(j+n)*Fk(QQ(-2))**(-n)
    K = sp.Symbol('k')

    def safe(poly):
        # Each scalar divisor is nonzero throughout k >= 8.
        assert poly != 0
        for term, _ in sp.factor_list(poly)[1]:
            assert sp.degree(term, K) == 1 and sp.Poly(term, K).eval(8)*sp.Poly(term, K).LC() > 0

    eqs = []
    for p, low in ((3, -4),):
        la = lb = 22
        A = {p-2: {(s-2, s-p): Rg(outer(p, s)) for s in range(p, la)}}
        B = {p-2: {i-1: Rg(inner(p, i)) for i in range(1, lb) if inner(p, i) != 0}}
        for j in range(p-1, low-1, -1):
            la -= 2
            lb -= 1
            X, Z = {}, {}
            for (s, t, z), v in G.items():
                for (s1, t1), w in A.get(j-s+t, {}).items():
                    if s+s1 < la:
                        X[s+s1, t+t1] = X.get((s+s1, t+t1), zero)+v*w
                for i, w in B.get(j-s+t, {}).items():
                    if i+z < lb:
                        Z[i+z] = Z.get(i+z, zero)+v*w
            hx = {(s, s-j): outer(j, s) for s in range(max(j, 0), la)}
            hz = {i: inner(j, i) for i in range(lb) if inner(j, i) != 0}
            bad = [m for m in hx if m[0] < 2]
            if bad:
                C = X.get(bad[0], zero)*(1/hx[bad[0]])
            elif 0 in hz:
                C = Z.get(0, zero)*(1/hz[0])
            else:
                C = zero
            new = [C*hx[m]-X.get(m, zero) for m in bad[1:]]
            if 0 not in hz:
                assert Z.get(0, zero) == 0
            elif bad:
                new.append(C*hz[0]-Z.get(0, zero))
            eqs += [(p-j, p, q) for q in new if q != 0]
            A[j-2] = {(m[0]-2, m[1]): C*hx.get(m, Fk(0))-X.get(m, zero) for m in set(hx) | set(X) if m[0] >= 2}
            B[j-2] = {i-1: C*hz.get(i, Fk(0))-Z.get(i, zero) for i in set(hz) | set(Z) if i >= 1}
    eqs.sort(key=lambda t: t[:2])
    solved, rest = [], []
    grade = {e: 3, f: 3, b: 4, a: 5}
    for gr, p, q in eqs:
        for v, x in solved:
            q = q.compose(v, x)
        for v in grade:
            if grade[v] == gr and v not in [w for w, _ in solved] and q.coeff(v) != 0:
                u = q.coeff(v)
                safe(sp.numer(sp.cancel(u.as_expr())))
                safe(sp.denom(sp.cancel(u.as_expr())))
                solved.append((v, -(q-u*v)*(1/u)))
                break
        else:
            if q != 0:
                rest.append((gr, p, q))
    assert len(solved) == 4
    for v, x in solved:                              # c = 0 leaves z times a quadratic form
        if v is not b:
            assert x.compose(c, zero) == 0
    # At c=1 a conic and three cubics have no common affine zero.
    # Use all 15 multiples of degree <=4.  Their determinant is univariate.
    from sympy.polys.matrices import DomainMatrix
    G, H = sp.symbols('g h')

    def powers(D):
        return [(i, j) for i in range(D+1) for j in range(D+1-i)]
    rows = []
    assert [gr for gr, _, _ in rest] == [5, 6, 7, 7]
    for _, _, q in rest:
        num, den = sp.fraction(sp.together(q.as_expr().subs(sp.Symbol('c'), 1)))
        safe(den)
        f = sp.Poly(num, G, H)
        common = sp.gcd_list(f.coeffs())
        safe(common)
        f = sp.Poly(sp.cancel(num/common), G, H)
        for a0, b0 in powers(4-f.total_degree()):
            rows.append([f.nth(i-a0, j-b0) if i >= a0 and j >= b0 else 0 for i, j in powers(4)])
    assert len(rows) == 15
    det = sp.Poly(DomainMatrix.from_Matrix(sp.Matrix(rows)).det().as_expr(), K)
    linear = K*(K+1)*((K-6)*(K+7))**3*((K-3)*(K+4))**4*((K-1)*(K+2))**3
    _, rem = det.exquo(sp.Poly(linear, K)).primitive()
    assert rem.degree() == 34 and all(rem.eval(i) % 13 for i in range(13))
    assert det.eval(6) == 0 and det.eval(8) != 0
    return det.degree()


P = 998244353                                        # 1 mod 4, so sqrt(-1) exists


def monomials(n, k):
    if n == 1:
        return [(k,)]
    return [(i,)+r for i in range(k, -1, -1) for r in monomials(n-1, k-i)]


def e(n, *ix):
    return tuple(ix.count(i) for i in range(n))


def times(f, g):
    o = {}
    for a, x in f.items():
        for b, y in g.items():
            m = tuple(i+j for i, j in zip(a, b))
            o[m] = (o.get(m, 0)+x*y) % P
    return {a: b for a, b in o.items() if b}


def laplace(f, pairs):
    """Sum of c d_i d_j over (i, j, c) in pairs."""
    o = {}
    for m, v in f.items():
        for i, j, c in pairs:
            w = m[i]*(m[i]-1) if i == j else m[i]*m[j]
            if w:
                a = list(m)
                a[i] -= 1
                a[j] -= 1
                a = tuple(a)
                o[a] = (o.get(a, 0)+c*w*v) % P
    return {a: b for a, b in o.items() if b}


def rank_mod(rows):
    piv = {}
    for r in rows:
        r = dict(r)
        while r:
            j = min(r)
            if j not in piv:
                c = pow(r[j], -1, P)
                piv[j] = {a: b*c % P for a, b in r.items()}
                break
            c = r[j]
            for a, b in piv[j].items():
                v = (r.get(a, 0)-c*b) % P
                if v:
                    r[a] = v
                else:
                    r.pop(a, None)
    return len(piv)


def null_loss(second, kappa):
    """Loss at weight two for k=6, d=5 with G = s^2 x_+ + s*second(y) + c s^2 t + lower weights.

    Coordinates s, t, x_+, x_-, y_1, y_2. kappa = 6 tr(second)+12c.
    """
    n, k = 6, 6
    lap = [(0, 1, 2), (2, 3, 2), (4, 4, 1), (5, 5, 1)]
    trace = second.get((0, 0), 0)+second.get((1, 1), 0)
    top = {e(n, 0, 0, 2): 1}
    nxt = {e(n, 0, 0, 1): (kappa-6*trace)*pow(12, -1, P) % P}
    for (i, j), v in second.items():
        nxt[e(n, 0, 4+i, 4+j)] = v % P
    U0 = [m for m in monomials(n, k-3) if m[0] == m[1]]
    U1 = [m for m in monomials(n, k-3) if m[0]-m[1] == -1]
    A = []
    for m in U0:
        r = {(0, a): v for a, v in laplace(times(top, {m: 1}), lap).items()}
        r.update({(1, a): v for a, v in laplace(times(nxt, {m: 1}), lap).items()})
        A.append(r)
    B = [{(1, a): v for a, v in laplace(times(top, {m: 1}), lap).items()} for m in U1]
    assert rank_mod(B) == len(B)
    A0 = [{a: v for a, v in r.items() if a[0] == 0} for r in A]
    size = len(U0)-rank_mod(A0)
    return size, rank_mod(A+B)-len(B)-(len(U0)-size)


def degree_six_divisors():
    im = pow(3, (P-1)//4, P)
    assert im*im % P == P-1
    square, nil = {(0, 0): 1}, {(0, 0): 1, (1, 1): -1, (0, 1): 2*im}
    shifted = {(0, 0): 2, (0, 1): 2*im}
    out = [null_loss(square, 0), null_loss(square, -12), null_loss(nil, 0), null_loss(shifted, -36)]
    assert all(size == 13 and loss >= 4 for size, loss in out)
    # J = det of the Hankel matrix (a b c; b c d; c d e), q = ae-4bd+3c^2
    n, lap = 5, [(0, 4, 4), (1, 3, -1), (2, 2, pow(3, -1, P))]
    q = {e(n, 0, 4): 1, e(n, 1, 3): -4, e(n, 2, 2): 3}
    J = {e(n, 0, 2, 4): 1, e(n, 1, 2, 3): 2, e(n, 2, 2, 2): -1, e(n, 0, 3, 3): -1, e(n, 1, 1, 4): -1}
    assert laplace(q, lap) == {(0,)*5: 10} and laplace(J, lap) == {}
    M = monomials(n, 3)
    w = len(M)-rank_mod([laplace(times(J, {m: 1}), lap) for m in M])
    assert w <= 7
    return [loss for _, loss in out], w


def cone_eight():
    box = cone_root()
    return box, certify(box, 72, 28)


def cap_orders(top=200):
    """Integers U at which the order s profile vanishes at 1/sqrt(U), 3 <= s <= top."""
    from sympy import Poly, symbols
    U = symbols('U')
    for s in range(3, top+1):
        J = s//2
        tail = [Poly(1, U)]                          # products of U-2a over a > i
        for a in range(J-1, 0, -1):
            tail.append(tail[-1]*Poly(U-2*a, U))
        tail.reverse()
        f = tail[0]
        for j in range(1, J+1):
            c = factorial(s)//(2**j*factorial(j)*factorial(s-2*j))
            f += tail[j-1]*Poly(U**(j-1), U)*((-1)**j*c)
        found = [x for x in f.ground_roots() if x.is_integer and x > 0]
        assert found == ([s+1] if s % 2 == 0 else []), (s, found)
    return top


def harmonic(j, k):
    """The degree k harmonic of weight j in s, t, z with q = 2st+z^2."""
    from flint import fmpq
    p, out = abs(j), {}
    for r in range((k-p)//2+1):
        n = k-p-2*r
        out[(p+r, r, n) if j >= 0 else (r, p+r, n)] = fmpq(
            (-1)**r*factorial(p)*factorial(k-p), 2**r*factorial(r)*factorial(p+r)*factorial(n))
    return out


def root_system(m, k, p, first, drop):
    """Conditions for a multiple of highest weight p in {3, 5} at a simple null root (Section 20).

    G = s^(m-1) z + lower weights, with no s^(m-2) z^2. The z-free coefficients of G in order of
    weight vanish before number `first`, which is one. Returns the variables, their grades and
    integer polynomials, after exact elimination of variables that occur once and linearly.
    """
    from math import lcm

    from flint import Ordering, fmpq_mpoly_ctx
    grade, place = {}, {}
    for a in range(m+1):
        for b in range(m+1-a):
            g = m-1-a+b
            if g > 0 and (a, b) != (m-2, 0):
                grade[f'g{a}_{b}'], place[f'g{a}_{b}'] = g, (a, b, m-a-b)
    if p == 5:
        grade['d'] = 2                        # a multiple of highest weight 3 may be missing
    ctx = fmpq_mpoly_ctx.get(sorted(grade, key=lambda n: -grade[n]), Ordering.degrevlex)
    names = [str(x) for x in ctx.gens()]
    gen = dict(zip(names, ctx.gens()))
    zero = ctx.constant(0)

    def bad(e):
        return e[0] < m-1 or e[2] < 1
    Q, eqs = {}, []
    for j in range(p, max(-k, p-drop)-1, -1):
        known, h = {}, harmonic(j, k)
        for n, e in place.items():
            for u, y in Q.get(j+grade[n], {}).items():
                w = (e[0]+u[0], e[1]+u[1], e[2]+u[2])
                known[w] = known.get(w, zero)+gen[n]*y
        pivot = next((e for e in h if bad(e)), None)
        if j == p:
            d = ctx.constant(1)
        elif pivot:
            d = known.get(pivot, zero)*(1/h[pivot])
        else:
            d = gen['d'] if (p, j) == (5, 3) else zero
        H = {e: d*h.get(e, 0)-known.get(e, zero) for e in set(h) | set(known)}
        eqs += [x for e, x in H.items() if bad(e) and x != 0]
        Q[j] = {(e[0]-m+1, e[1], e[2]-1): x for e, x in H.items() if not bad(e) and x != 0}
    free = [f'g{a}_{m-a}' for a in range(m-1, -1, -1)]
    fixed = {**{n: 0 for n in free[:first]}, free[first]: 1}

    def put(x, value):
        return x.compose(*[ctx.constant(value[n]) if n in value and isinstance(value[n], int)
                           else value.get(n, gen[n]) for n in names], ctx=ctx)
    eqs, gone = [x for x in (put(x, fixed) for x in eqs) if x != 0], set(fixed)

    def linear(x):
        D = x.to_dict()
        for i, n in enumerate(names):
            occ = [e for e in D if e[i]]
            if len(occ) == 1 and sum(occ[0]) == 1:
                return n, gen[n]-x*(1/D[occ[0]])
    while True:
        hit = next((r for r in map(linear, sorted(eqs, key=lambda x: len(x.to_dict()))) if r), None)
        if not hit:
            break
        gone.add(hit[0])
        eqs = [x for x in (put(x, dict([hit])) for x in eqs) if x != 0]
    ix = [i for i, n in enumerate(names) if n not in gone]
    out = []
    for x in eqs:
        D = x.to_dict()
        L = 1
        for v in D.values():
            L = lcm(L, int(v.q))
        out.append({tuple(int(e[i]) for i in ix): int(v*L) for e, v in D.items()})
    return [grade[names[i]] for i in ix], out


def no_solution(m, k, p, first):
    """An exact identity 1 = sum a_i f_i for root_system. Returns the number of terms used."""
    from flint import fmpq, fmpz_mat, nmod_mat
    q = (1 << 61)-1
    w, F1 = root_system(m, k, p, first, 11 if m == 3 else 13)
    one = (0,)*len(w)
    if any(set(f) == {one} for f in F1):
        return 1

    def size(e):
        return sum(a*b for a, b in zip(e, w))

    def monos(v, D):
        return [(i,)+r for i in range(D//v[0]+1) for r in monos(v[1:], D-i*v[0])] if v else [()]

    def pivots(R, rk):
        i, o = 0, []
        for r in range(rk):
            while int(R[r, i]) == 0:
                i += 1
            o.append(i)
            i += 1
        return o
    for D in range(4, 31):
        rows, cols = [], {one: 0}
        for f in F1:
            for mo in monos(w, D-max(map(size, f))) if D >= max(map(size, f)) else []:
                rows.append({cols.setdefault(tuple(map(sum, zip(mo, e))), len(cols)): v for e, v in f.items()})
        if not rows:
            continue
        A = nmod_mat(len(cols), len(rows)+1, q)
        A[0, len(rows)] = 1
        for i, r in enumerate(rows):
            for c, v in r.items():
                A[c, i] = v % q
        R, rk = A.rref()
        piv = pivots(R, rk)
        if piv[-1] == len(rows):
            continue            # 1 is not yet a combination
        use = [rows[i] for r, i in enumerate(piv) if int(R[r, len(rows)])]
        n = len(use)
        cs = sorted({c for r in use for c in r})
        pos = {c: i for i, c in enumerate(cs)}
        B = nmod_mat(n, len(cs), q)
        for i, r in enumerate(use):
            for c, v in r.items():
                B[i, pos[c]] = v % q
        R, rk = B.rref()
        assert rk == n
        idx = {cs[c]: i for i, c in enumerate(pivots(R, rk))}
        assert 0 in idx
        M, b, total = fmpz_mat(n, n), fmpz_mat(n, 1), {}
        for i, r in enumerate(use):
            for c, v in r.items():
                if c in idx:
                    M[idx[c], i] = v
        b[idx[0], 0] = 1
        x = M.solve(b)
        for i, r in enumerate(use):                  # exact check of the identity
            for c, v in r.items():
                total[c] = total.get(c, fmpq(0))+x[i, 0]*v
        assert total.pop(0) == 1 and all(v == 0 for v in total.values())
        return n
    raise AssertionError((m, k, p, first))


def shared_orders(k):
    """Pairs of orders b >= 1 whose degree k profiles on the two-sphere share a nonzero root."""
    x = sp.symbols('x')
    P = [sp.Poly(sp.diff(sp.legendre(k, x), x, b), x) for b in range(1, k)]
    P = [sp.Poly(sp.cancel(p.as_expr()/x), x) if p.eval(0) == 0 else p for p in P]
    return [(i+1, j+1) for j in range(k-1) for i in range(j) if sp.gcd(P[i], P[j]).degree() > 0]


def binary_double_root():
    """Section 10. Reconstruct the two comparisons for F=x^2(ax+y)."""
    x, y, a, u = sp.symbols('x y a U')

    def lap(f):
        return sp.diff(f, x, 2)+sp.diff(f, y, 2)
    f = x**2*(a*x+y)
    ul = -lap(f)/2
    columns = []
    for r in ((1-2*a*a)*x**3-3*a*x*x*y, y**3-a*x**3):
        us = sp.cancel((-lap(f*r)/2-ul*r)/f)
        assert sp.Poly(us, x, y).total_degree() == 1
        residual = sp.Poly((u*lap(lap(f*r))-8*(u-2)*ul*us)/48, x, y)
        columns.append([residual.coeff_monomial(t) for t in (x*y, y*y)])
    matrix = sp.Matrix(columns).T
    assert matrix == sp.Matrix([[u+3-(u+23)*a**2, -2*a*(u-1)], [a*(u-5), 2]]).applyfunc(sp.expand)
    assert sp.expand(matrix.det()-2*(u+3+a*a*(u-9)*(u+2))) == 0


def harmonic_ternary_count():
    """Check the exceptional harmonic cubic in Section 10 against a direct mode count."""
    # xyz is harmonic and needs three coordinates. The radial quadratic survives.
    x, y, z, w, u = sp.symbols('x y z w u')
    cubic = x*y*z
    t2 = x*x+y*y+z*z
    # w represents the squared transverse radius. Its radial Laplacian acting
    # on a linear polynomial times an order n-2 harmonic gives 2*(U-9).
    test = cubic*(t2-9*(t2+w)/u)
    assert sp.expand(sum(sp.diff(test, t, 2) for t in (x, y, z))
                     + 2*(u-9)*sp.diff(test, w)) == 0
    for n in range(4, 81):
        low = (8*n+10)//5
        for d in (low, low+1, 2*low):
            def forms(m, j):
                return comb(m+j-1, j) if j >= 0 else 0
            # Sum the degree bounds in the three variables at each transverse order.
            direct = sum((forms(d-2, j)-forms(d-2, j-2)) *
                         sum((e-1)//2 for e in range(n+3-j, 2, -2) if e != 4)
                         for j in range(n+1))
            cap = forms(d-1, n)
            tail = sum(forms(d-1, j) for j in range(n-2, -1, -2))
            loss = forms(d-2, n-1)
            assert direct == cap+tail-loss
            assert 2*tail <= 2*forms(d-1, n-2)+forms(d, n-3) < 2*loss


def dimension_margins():
    """The eleven inequalities behind R_k = K for 5d >= 8k-18, k >= 7 (Section 10 of hemisphere-comparison)."""
    binary_double_root()
    harmonic_ternary_count()
    n, d, a, e = sp.symbols('n d a e')

    def fall(x, j):                                  # x!/(x-j)!, also for negative j
        o = sp.Integer(1)
        for i in range(j):
            o *= x-i
        for i in range(-j):
            o /= x+1+i
        return o

    def C(b, j):
        return fall(n, j)*fall(d-2, -b-1)/fall(n+d-2, j-b-1)  # C_{d+b}(n-j)/K, K = C_{d-1}(n)
    for b, j in ((-3, 1), (1, 4), (0, 0), (-8, 2)):  # compare with binomials at one point
        assert C(b, j).subs({n: 7, d: 20}) == sp.Rational(comb(7-j+19+b, 19+b), comb(25, 18))

    def h(b, j):
        return C(b, j)-C(b, j+2)
    room = 1-C(0, 2)-C(0, 3)
    # Two unequal pairs at once, then the empty and degree-one first block.

    def pair(j):
        return C(-2, j)-2*C(-5, j+1)-2*h(-4, j+3)
    margins = [room-pair(0)-pair(1),
               room-h(0, 1), room-2*h(-1, 1), room-3*h(-2, 1), room-5*h(-3, 1),
               room-C(-2, 0), room-h(-2, 0)-h(-1, 2),
               room-h(-3, 0)-2*h(-2, 2), room-h(-3, 0)-6*h(-3, 2),
               1-h(1, 1), 1+h(-1, 3)+h(-1, 4)-h(-1, 0)-h(1, 2)+h(-1, 2)]

    def positive(x):
        return min(sp.Poly(x, a, e).coeffs()) > 0 and sp.Poly(x, a, e).eval((0, 0)) > 0
    for base in (4, 5):
        if base == 4:
            shift = {n: 4, d: 8+e}
        else:
            shift = {n: 5+a, d: (8*(5+a)+6+e)/5}
        for index, x in enumerate(margins):
            if base == 5 and index == 0:  # third pair unused, fourth pair has degree >= 2
                x += 2*h(-6, 3)+2*h(-6, 4)
            num, den = sp.fraction(sp.together(x))
            num, den = sp.expand(num.subs(shift)), sp.expand(den.subs(shift))
            if den.subs({a: 0, e: 0}) < 0:
                num, den = -num, -den
            assert positive(num) and positive(den)
    return len(margins)


def certify_simple_root(k):
    sizes = [no_solution(m, k, p, i) for m in ((4, 3) if k <= 14 else (3,))
             for p in (5, 3) for i in range(m)]
    return f'PASS degree {k}: {len(sizes)} exact identities, terms {sizes}.'


def quadratic_multiples(k):
    """Exclude nullity >=3 for a nonsingular real ternary quadratic in degree k.

    Scale and permute to p x^2 + r y^2 + z^2 with p>0. Project the
    three possible distributions of nullity to p using integer resultants.
    """
    from itertools import combinations, product

    from flint import fmpz_mpoly_ctx, fmpz_poly
    ctx = fmpz_mpoly_ctx.get(('p', 'r'))
    p, r = ctx.gens()
    one = ctx.constant(1)

    def determinant(par):
        # Monomials with exponents 2*v+par in the degree k-2 quotient.
        n = (k-2-sum(par))//2
        basis = [(a, b, n-a-b) for a in range(n+1) for b in range(n-a+1)]
        place = {v: i for i, v in enumerate(basis)}
        columns = []
        for v in basis:
            col = [ctx.constant(0)]*len(basis)
            for i, t in enumerate((p, r, one)):
                for j in range(3):
                    w = list(v)
                    w[i] += 1
                    if not w[j]:
                        continue
                    e = 2*w[j]+par[j]
                    w[j] -= 1
                    row = place[tuple(w)]
                    col[row] = col[row]+e*(e-1)*t
            columns.append(col)
        prev = one
        for i, u in enumerate(columns[:-1]):  # Bareiss elimination
            assert u[i]
            for b in columns[i+1:]:
                for j in range(i+1, len(basis)):
                    num = b[j]*u[i]-u[j]*b[i]
                    b[j] = num//prev
                    assert b[j]*prev == num
            prev = u[i]
        f = columns[-1][-1]
        assert f.total_degree() == len(basis)
        return f//f.content()

    def project(f, g):
        a = f.resultant(g, 1)
        assert a and a.degrees()[1] == 0
        b = fmpz_poly([int(a[(i, 0)]) for i in range(a.degrees()[0]+1)])
        return b//b.content()

    def exclude(a):
        # Every nonzero coefficient has the same sign.
        assert a and (min(a.coeffs()) >= 0 or max(a.coeffs()) <= 0)

    fs = [determinant(par) for par in product(range(2), repeat=3)
          if sum(par) % 2 == k % 2 and sum(par) <= k-2]
    pairs = {}
    for i, j in combinations(range(len(fs)), 2):
        pairs[i, j] = pairs[j, i] = project(fs[i], fs[j])
    for i, j, l in combinations(range(len(fs)), 3):
        exclude(pairs[i, j].gcd(pairs[i, l]).gcd(pairs[j, l]))
    for i, f in enumerate(fs):
        if f.total_degree() < 2:
            continue
        y = f.derivative(1)
        h = project(f, y).gcd(project(f, f.derivative(0)))
        for j in range(len(fs)):
            if i != j:
                exclude(h.gcd(pairs[i, j]))
        if f.total_degree() >= 3:
            exclude(h.gcd(project(f, y.derivative(1))))
    if k == 12:
        # Negative control. Two perpendicular mirrors give six dimensions.
        assert sum(not f(-1, 0) for f in fs) >= 2
    return k


def degree_twelve():
    sizes = [no_solution(5, 12, 5, i) for i in range(5)]
    assert shared_orders(12) == []
    # The bound really fails in degree 14. Each of orders 5 and 10
    # yields a sine-cosine pair vanishing on the same latitudes.
    x = sp.symbols('x')
    for order in (5, 10):
        assert sp.rem(sp.diff(sp.legendre(14, x), x, order), 5*x*x-1, x) == 0
    return sizes


if __name__ == '__main__':
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument('--through', type=int, default=10, help='last even degree for the simple root check')
    parser.add_argument('--twelve', action='store_true', help='also check the quadratic and degree twelve reductions')
    args = parser.parse_args()
    top = args.through
    if top < 10 or top % 2:
        parser.error('--through must be even and at least 10')
    if args.twelve:
        top = max(top, 12)
    lo, hi = sqrt_bounds(F(345))
    with ProcessPoolExecutor(6) as pool:             # independent parts
        six = pool.submit(certify, ((5+lo)/2, (5+hi)/2, (5-hi)/2, (5-lo)/2), 42, 15)
        eight, even = pool.submit(cone_eight), pool.submit(even_degrees)
        margins = pool.submit(dimension_margins)
        print(f'PASS the cap count at 1/sqrt(U) is binom(d+k-5,d-2) for all k <= {cap_orders()}.')
        checks = [pool.submit(certify_simple_root, k) for k in range(10, top+1, 2)]
        if args.twelve:
            quadratics = [pool.submit(quadratic_multiples, k) for k in range(13, 3, -1)]
            quintic = pool.submit(degree_twelve)
        losses, w = degree_six_divisors()
        print(f'PASS exceptional null second forms on S^5 cost {losses}, each at least 4.')
        print(f'PASS the Cartan cubic has at most {w} multiples of degree six, below 10.')
        assert harmonic_multiples() == 2
        print('PASS two independent harmonic multiples of degree six over Q(sqrt(345)).')
        n, kinds, val = six.result()
        print(f'PASS 15 trial functions strictly below 42 on {n} triangles, boundary edges {kinds}.')
        print('Upper levels 14 to 17 on this polyhedron, floating point:', np.round(val[13:17], 3))
        box, (n, kinds, val) = eight.result()
        print(f'PASS two multiples of degree eight with p = {float(box[0]):.8f}, r = {float(box[2]):.8f},')
        print(f'     and 28 trial functions strictly below 72 on {n} triangles. Level 28 there: {val[27]:.3f}.')
        print(f'PASS elimination for all even k >= 8, weight 3 determinant of degree {even.result()}.')
        print(f'PASS {margins.result()} polynomial margins for the cap count when 5d >= 8k-18, k >= 7.')
        assert shared_orders(10) == [] and shared_orders(12) == [] and shared_orders(14) == [(5, 10)]
        for check in checks:
            print(check.result(), flush=True)

        if args.twelve:
            print('PASS quintic at weight five, identity sizes', quintic.result(), flush=True)
            for q in reversed(quadratics):
                print(f'PASS quadratic multiplicity bound in degree {q.result()}.', flush=True)
