"""Check the general trace identities against lattice walks and Bloch determinants.
Test the product bound by weighted elimination. Edge variables need fractional weights.
"""
from math import comb, gcd, prod
from random import Random

from check_span_cubic import TARGET, P, quotient
from flint import nmod_mat, nmod_mpoly_ctx
from sympy import Matrix, symbols


def inverse(n, r, ms, known=None):
    h = gcd(n, r)
    e, m, scale = r//h, n//h, max(1, h-1)
    p = [j*r//n for j in range(n)]
    pairs = [(j, i) for j in range(1, n) for i in range(p[j]+1)]
    weights = [(i+1)*scale if j % m or i < p[j] else e*scale*(j//m)+j//m
               for j, i in pairs]
    if h > 1:
        weights.append(e*scale+1)
    ctx = nmod_mpoly_ctx.get(tuple(f'y{i}' for i in range(len(weights))), P)
    zero = ctx.constant(0)
    coords = ctx.gens() if known is None else list(map(ctx.constant, known))
    c = dict(zip(pairs, coords[:len(pairs)], strict=True))
    logs, v = [{}], [zero+1]
    s = [[zero] for _ in p]
    # D(log D)' = D'. Solve the scalar trace for V first.
    for i in range(1, r+2):
        row = {n-j: c[j, i-1] for j in range(1, n) if i <= p[j]+1}
        if i == 1:
            row[n] = zero-1
        for k in range(1, i):
            for l, b in logs[i-k].items():
                a = b*(i-k)*pow(i, -1, P)
                row[l] = row.get(l, zero)-a*v[k]
                if k == 1:
                    row[l+n] = row.get(l+n, zero)+a
                for j in range(1, n):
                    if k <= p[j]+1:
                        row[l+n-j] = row.get(l+n-j, zero)-a*c[j, k-1]
        v.append(-sum(a*ms[l] for l, a in row.items()))
        row[0] = row.get(0, zero)+v[i]
        logs.append(row)
        for j in range(1, n if i <= r else 2):
            s[j].append(-sum(a*ms[l+j] for l, a in row.items()))
    eq = [(s[j][i], i*scale) for j in range(1, n) for i in range(p[j]+1, r+1)]
    # All numerator coefficients, including the interior.
    numer = {}
    for j in range(n):
        for i in range(p[j]+1):
            a = zero+ms[j] if i == 0 else i*s[j][i]
            for k in range(1, j+1):
                if i <= p[k]:
                    a -= (1+i)*ms[j-k]*c[k, i]
                if k < j:
                    for l in range(max(0, i-p[j-k]), min(i-1, p[k])+1):
                        a -= c[k, l]*(i-l)*s[j-k][i-l]
            numer[j, i] = a
    if h > 1:
        u = coords[-1]
        for l in range(1, h+1):
            a = v[-1] if l == h else c[l*m, l*e]+numer[l*m, l*e]
            eq.append((a-u*numer[(l-1)*m, (l-1)*e], l*(e*scale+1)))
    return eq, s[1][-1], weights, v, numer


def eliminate(eq, extra, weights):
    # Cancel only a linear pivot of exactly the equation weight.
    while True:
        pivot = next(((i, j, int(a)) for i, (f, d) in enumerate(eq)
                      for j, w in enumerate(weights) if w == d
                      for ex, a in f.to_dict().items() if ex[j] == 1), None)
        if pivot is None:
            return eq, extra, weights
        i, j, a = pivot
        f, _d = eq.pop(i)
        weights.pop(j)
        ctx = nmod_mpoly_ctx.get(tuple(f'y{i}' for i in range(len(weights))), P)
        args = list(ctx.gens())
        args.insert(j, ctx.constant(0))
        args[j] = -f.compose(*args)*pow(a, -1, P)
        eq = [(g.compose(*args), b) for g, b in eq]
        extra = extra.compose(*args)


def walk(n, r):
    rng = Random(100*n+r)
    rows = [{s: rng.randint(1, 7) for s in range(-r, 1)} | {1: 1} for _ in range(n)]
    ms, vec = [1], {0: 1}
    for _ in range(n*(r+1)+1):
        out = {}
        for i, b in vec.items():
            for s, a in rows[i % n].items():
                out[i+s] = (out.get(i+s, 0)+a*b) % P
        vec = out
        ms.append(vec.get(0, 0))
    x, z = symbols('x z')
    mat = z*Matrix.eye(n)
    for i, row in enumerate(rows):
        for s, a in row.items():
            k, j = divmod(i+s, n)
            mat[i, j] -= a*x**(-k)
    poly = (-x*mat.det(method='berkowitz')).expand()
    minor = mat[1:, 1:].det(method='berkowitz').expand()
    known = [int(poly.coeff(z, n-j).coeff(x, i+1)) % P
             for j in range(1, n) for i in range(j*r//n+1)]
    h = gcd(n, r)
    if h > 1:
        known.append(prod(rows[i][-r] for i in range(0, n, h)) % P)
    eq, extra, _, v, num = inverse(n, r, ms, known)
    assert not extra and not any(f for f, _ in eq)
    assert all(a == int(poly.coeff(z, 0).coeff(x, i)) % P for i, a in enumerate(v))
    assert all(a == int(minor.coeff(z, n-1-j).coeff(x, i)) % P for (j, i), a in num.items())


def test(n, r):
    eq, extra, w, *_ = inverse(n, r, TARGET[:n*(r+1)+1]+[0])
    size = gcd(n, r)*prod(comb(r, j*r//n) for j in range(1, n))
    assert prod(d for _, d in eq) == size*prod(w)
    eq, extra, w = eliminate(eq, extra, w)
    print(n, r, size, w, [d for _, d in eq], flush=True)
    basis, mats = quotient([f for f, _ in eq], [d for _, d in eq], size, w)
    one = nmod_mat([[1]+[0]*(size-1)], P)

    def evaluate(f):
        result = one*0
        for ex, a in f.to_dict().items():
            v = one*a
            for j, k in enumerate(ex):
                for _ in range(k):
                    v = v*mats[j]
            result += v
        return result
    for i, b in enumerate(mats):
        assert all(a*b == b*a for a in mats[:i])
    assert all(not evaluate(f).rank() for f, _ in eq)
    values = {basis[0]: evaluate(extra)}
    for ex in basis[1:]:
        j = next(j for j, k in enumerate(ex) if k)
        pred = tuple(k-int(i == j) for i, k in enumerate(ex))
        values[ex] = values[pred]*mats[j]
    mult = nmod_mat([values[m].tolist()[0] for m in basis], P)
    rows, v = [], one
    for _ in basis:
        rows.append(v.tolist()[0])
        v = v*mult
    det = int(nmod_mat(rows, P).det())
    print(det, flush=True)
    return det


def dimensions(n, r):
    """Check the reversed polynomial flags and the edge weight product."""
    h = gcd(n, r)
    m, e = n//h, r//h
    scale = max(1, h-1)
    p = [j*r//n for j in range(n)]
    k = [sum(a < i for a in p) for i in range(1, r+1)]
    for i in range(1, r+1):
        powers = {0} | {n-j for j in range(1, n) if p[j] >= i-1
                        and not (j % m == 0 and p[j] == i-1)}
        assert powers == set(range(k[r-i]))
    for t in range(1, n+1):
        assert [i for i in range(1, r+1) if k[r-i] >= t] == list(range(1, r-sum(a < t for a in k)+1))
        assert sum(a < t for a in k) == (t-1)*r//n
    a = prod((i+1)*scale if j % m or i < p[j] else (j//m)*(e*scale+1)
             for j in range(1, n) for i in range(p[j]+1))
    b = prod(scale*i for j in range(1, n) for i in range(p[j]+1, r+1))
    if h > 1:
        a *= e*scale+1
        b *= prod(l*(e*scale+1) for l in range(1, h+1))
    assert b == a*h*prod(comb(r, j*r//n) for j in range(1, n))


def main():
    for n in range(2, 41):
        for r in range(2, 41):
            dimensions(n, r)
    for n in range(2, 7):
        for r in range(2, 7):
            walk(n, r)
    for n, r, det in [(4, 2, 860110), (4, 3, 694071), (4, 4, 802999), (4, 5, 754737),
                    (5, 2, 303454), (5, 3, 999529), (6, 2, 31401), (6, 3, 322154), (7, 2, 227400)]:
        assert test(n, r) == det
    print("ALL PASS")


if __name__ == "__main__":
    main()
