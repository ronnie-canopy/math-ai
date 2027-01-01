"""Check period-three trace inversion against direct walks and certify
the weighted quotient dimension and next-moment separation in Section 8.
"""
from math import prod

import numpy as np
from check_span_eight import TARGET, P
from flint import nmod_mat, nmod_mpoly_ctx


def system(r, ms, known=None):
    d, f = r//3, 2*r//3
    ctx = nmod_mpoly_ctx.get(tuple('u'+str(i) for i in range(2*d+1)), P)
    z = ctx.constant(0)
    coords = ctx.gens() if known is None else list(map(ctx.constant, known))
    h = [z]+list(coords[:d+1])
    b = [z]+list(coords[d+1:])
    s, t, v, logs = [z], [z], [z+1], [{}]
    for i in range(1, r+2):
        row = {}
        for j in range(1, i):
            for l, coeff in logs[i-j].items():
                c = coeff*(i-j)*pow(i, -1, P)
                row[l] = row.get(l, z)-c*v[j]
                if j <= f+1:
                    row[l+1] = row.get(l+1, z)-c*b[j]
                if j <= d+1:
                    row[l+2] = row.get(l+2, z)-c*h[j]
                if j == 1:
                    row[l+3] = row.get(l+3, z)+c
        if i == 1:
            row[3] = z-1
        if i <= d+1:
            row[2] = row.get(2, z)+h[i]
        v.append(-sum(c*ms[j] for j, c in row.items()))
        row[0] = row.get(0, z)+v[i]
        a = -sum(c*ms[j+1] for j, c in row.items())
        if d < i <= f+1:
            b.append(a)
        if i <= f+1:
            row[1] = row.get(1, z)+b[i]
            a -= b[i]
        s.append(a)
        if i <= r:
            t.append(-sum(c*ms[j+2] for j, c in row.items()))
        logs.append(row)
    eq = s[f+2:r+1]+t[f+1:]
    deg = list(range(f+2, r+1))+list(range(f+1, r+1))
    weights = list(range(1, d+2))+list(range(1, d+1))
    if r % 3 == 0:
        u = d*(s[d]-h[-1])
        p1 = u-h[-1]
        p0 = f*t[f]-(f+1)*b[-1]-d*h[-1]*s[d]
        eq.append(b[-1]-u*p1+p0)
        # V=u*p0 has top weight 3d+3/2. Use V=u*(u*p1-B_f).
        eq.append(v[-1]-u*(u*p1-b[-1]))
        weights = [2*w for w in weights]
        weights[d] -= 1
        deg = [2*w for w in deg]+[4*d+2, 6*d+3]
    return eq, s[-1], weights, deg, h, b, v


def mons(weights, n):
    if not weights:
        if not n:
            yield ()
    else:
        w = weights[-1]
        for i in range(n//w+1):
            for m in mons(weights[:-1], n-i*w):
                yield m+(i,)


def add(m, t):
    return tuple(i+j for i, j in zip(m, t, strict=True))


def quotient(eq, degrees, size, weights):
    def weight(m):
        return sum(i*j for i, j in zip(m, weights, strict=True))
    d = len(eq)
    basis, nf = [], {}
    forms = [{m: int(c) for m, c in f.to_dict().items()} for f in eq]
    assert [max(map(weight, f)) for f in forms] == degrees
    top = sum(degrees)-sum(weights)
    # Each product sums at most len(f) residues times residues.
    assert max(map(len, forms))*P**2 < 2**63
    dense = {}
    for k in range(top+max(weights)+1):
        level = list(mons(weights, k))
        lookup = {a: i for i, a in enumerate(level)}
        rows = []
        for deg, f in zip(degrees, forms, strict=True):
            for m in mons(weights, k-deg):
                row = [0]*len(level)
                lower = np.zeros(size, dtype=np.int64)
                for a, c in f.items():
                    b = add(a, m)
                    if b in lookup:
                        row[lookup[b]] = c
                    else:
                        lower += c*dense[b]
                rows.append(row+(lower % P).tolist())
        pivots = {}
        if rows:
            mat, rank = nmod_mat(rows, P).rref()
            for row in mat.tolist()[:rank]:
                i = next(j for j, val in enumerate(row) if val)
                assert i < len(level)
                pivots[i] = row
        for i, a in enumerate(level):
            if i not in pivots:
                nf[a] = {len(basis): 1}
                basis.append(a)
        for i, row in pivots.items():
            out = {j: -int(v) % P for j, v in enumerate(row[len(level):]) if v}
            for j, v in enumerate(row[:len(level)]):
                if j != i and v:
                    out[next(iter(nf[level[j]]))] = -int(v) % P
            nf[level[i]] = out
        for a in level:
            dense[a] = np.zeros(size, dtype=np.int64)
            for i, val in nf[a].items():
                dense[a][i] = val
    assert len(basis) == size and max(map(weight, basis)) == top

    def multiply(v):
        return nmod_mat([[nf[add(m, v)].get(j, 0) for j in range(size)] for m in basis], P)
    return basis, [multiply(tuple(int(i == j) for j in range(d))) for i in range(d)]


def walk_check(r, seed):
    """Compare with walks on Z and the characteristic polynomial of a Bloch matrix."""
    from random import Random

    from sympy import Matrix, symbols

    rng = Random(seed)
    rows = [{s: rng.randint(1, 7) for s in range(-r, 1)} | {1: 1} for _ in range(3)]
    rows[0][0] = 0
    rows[0][-1], rows[1][-1] = -2, 3
    walk, ms = {0: 1}, [1]
    for _ in range(3*r+4):
        nxt = {}
        for i, val in walk.items():
            for s, a in rows[i % 3].items():
                nxt[i+s] = (nxt.get(i+s, 0)+a*val) % P
        walk = nxt
        ms.append(walk.get(0, 0))
    assert ms[:3] == [1, 0, 1]
    x, z = symbols('x z')
    mat = Matrix.zeros(3)
    for i, row in enumerate(rows):
        for s, a in row.items():
            q, j = divmod(i+s, 3)
            mat[i, j] += a*x**(-q)
    poly = (x*(mat-z*Matrix.eye(3)).det()).expand()

    def coeff(j, stop):
        return [int(poly.coeff(z, j).coeff(x, i)) % P for i in range(1, stop+1)]
    known = coeff(2, r//3+1)+coeff(1, r//3)
    eq, extra, _, _, h, b, v = system(r, ms, known)
    assert not any(eq) and not extra
    for j, values in enumerate((v, b, h)):
        assert all(a == b0 for a, b0 in zip(values[1:], coeff(j, len(values)-1), strict=True))


def verify(r):
    eq, s, weights, degrees, *_ = system(r, TARGET[:3*r+4]+[0])
    size = prod(degrees)//prod(weights)

    basis, mats = quotient(eq, degrees, size, weights)
    for i, m in enumerate(mats):
        for a in mats[:i]:
            assert m*a == a*m
    one = nmod_mat([[int(i == 0) for i in range(size)]], P)

    def apply(v, f):
        result = v*0
        for ex, c in f.to_dict().items():
            u = v*c
            for i, j in enumerate(ex):
                for _ in range(j):
                    u = u*mats[i]
            result += u
        return result
    assert all(not apply(one, f).rank() for f in eq)
    # Multiplication by s, propagated along the monomial basis.
    values = {basis[0]: apply(one, s)}
    for i, m in enumerate(basis[1:], 1):
        j = next(j for j, v in enumerate(m) if v)
        pred = tuple(a-int(k == j) for k, a in enumerate(m))
        row_index = basis.index(pred)
        assert all(int(mats[j][row_index, k]) == int(i == k) for k in range(size))
        values[m] = values[pred]*mats[j]
    mult = nmod_mat([values[m].tolist()[0] for m in basis], P)
    rows, v = [], one
    for _ in range(size):
        rows.append(v.tolist()[0])
        v = v*mult
    det = int(nmod_mat(rows, P).det())
    print(r, size, det, flush=True)

    return size, det


def main():
    expected = [(2, 416672), (27, 161827), (24, 437386), (50, 491233), (675, 162706), (735, 564215)]
    for r, pair in enumerate(expected, 2):
        for seed in range(3):
            walk_check(r, seed)
        assert verify(r) == pair
    print("ALL PASS")


if __name__ == "__main__":
    main()
