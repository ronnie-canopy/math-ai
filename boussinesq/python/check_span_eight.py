"""Period-two inverse using the logarithm identity. Check finite walk examples
and a modular quotient in the trace coefficients, including the next moment.
"""
from math import comb
from random import Random

from check_span_degree import P, moment
from flint import nmod_mat, nmod_mpoly_ctx

TARGET = [1, 0, 1, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83]


def inverse_data(r, ms, trace=None):
    d = r//2
    ctx = nmod_mpoly_ctx.get(tuple('h'+str(i) for i in range(1, d+1)), P)
    zero = ctx.constant(0)
    h = [zero]+list(ctx.gens() if trace is None else map(ctx.constant, trace))
    v, log = [zero+1], [{}]
    eq = []
    for k in range(1, r+2):
        # k [x^k] log D from D * (log D)' = D', D=V+Ht-xt^2.
        row = {}
        for j in range(1, k):
            for l, coeff in log[k-j].items():
                c = coeff*(k-j)*pow(k, -1, P)
                row[l] = row.get(l, zero)-c*v[j]
                if j <= d+1:
                    row[l+1] = row.get(l+1, zero)-c*h[j]
                if j == 1:
                    row[l+2] = row.get(l+2, zero)+c
        if k == 1:
            row[2] = zero-1
        v.append(-sum(c*ms[j] for j, c in row.items()))
        row[0] = row.get(0, zero)+v[k]
        s = -sum(c*ms[j+1] for j, c in row.items())
        if k == d+1:
            h.append(s)
        if k <= d+1:
            row[1] = row.get(1, zero)+h[k]
            s -= h[k]
        if k == d:
            ad = d*s
        if d+1 < k <= r:
            eq.append(s)
        log.append(row)
    ad -= d*h[d+1]
    if r == 2*d:
        eq.append(v[-1]+ad*(h[-1]-ad))
    return eq, s, h, v


def weight(m):
    return sum((i+1)*a for i, a in enumerate(m))


def mons(d, n):
    if d == 0:
        if not n:
            yield ()
    else:
        for i in range(n//d+1):
            for m in mons(d-1, n-i*d):
                yield m+(i,)


def add(m, t):
    return tuple(i+j for i, j in zip(m, t, strict=True))


def quotient(eq, degrees, size):
    d = len(eq)
    basis, nf = [], {}
    forms = [f.to_dict() for f in eq]
    assert [max(map(weight, f)) for f in forms] == degrees
    top = sum(degrees)-d*(d+1)//2
    for k in range(top+d+1):
        level = list(mons(d, k))
        lookup = {a: i for i, a in enumerate(level)}
        rows = []
        for deg, f in zip(degrees, forms, strict=True):
            for m in mons(d, k-deg):
                row = [0]*(len(level)+size)
                for a, c in f.items():
                    b = add(a, m)
                    if b in lookup:
                        row[lookup[b]] = c
                    else:
                        for i, value in nf[b].items():
                            row[len(level)+i] += c*value
                rows.append([x % P for x in row])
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
    assert len(basis) == size and max(map(weight, basis)) == top

    def multiply(v):
        return nmod_mat([[nf[add(m, v)].get(j, 0) for j in range(size)] for m in basis], P)
    return basis, [multiply(tuple(int(i == j) for j in range(d))) for i in range(d)]


def verify(r):
    d = r//2
    eq, s, _, _ = inverse_data(r, TARGET[:2*r+3]+[0])
    degrees = list(range(d+2, r+1))+([r+2] if r % 2 == 0 else [])
    size = comb(r, d)*(1 if r % 2 else 2)
    basis, mats = quotient(eq, degrees, size)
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
    assert det == (415506, 4070, 86190, 178853, 906990, 434589, 770670, 525656, 471834, 770256)[r-2]


def walk_test(r):
    rng = Random(849)
    d, g = r//2, (r+1)//2
    a = [0]+[rng.randrange(1, 100) for _ in range(d)]
    b = [rng.randrange(1, 100) for _ in range(d+1)]
    u = [1, 1]+[rng.randrange(1, 100) for _ in range(2*g-1)]
    actual = [1]+[moment(k, a, b, u, 0) % P for k in range(1, 2*r+4)]
    trace = [(i+j) % P for i, j in zip(a, b, strict=True)]
    eq, s, h, v = inverse_data(r, actual, trace[:-1])
    assert not any(eq) and not s
    assert h[-1] == trace[-1]
    for k in range(1, r+2):
        coeff = sum(i*j for l, i in enumerate(a) for t, j in enumerate(b) if l+t+1 == k)
        assert v[k] == ((u[k] if k < len(u) else 0)-coeff) % P


def main():
    for r in range(2, 12):
        walk_test(r)
        verify(r)
    print("ALL PASS")


if __name__ == "__main__":
    main()
