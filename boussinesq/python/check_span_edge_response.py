"""One distinguished germ suffices. Count the zero a_1 solutions by the
kernel of multiplication in the local quotient, including the r=8 collisions.
Interpolate the edge response in the unmodified moment inverse. These are
finite tests, not a check of generic irreducibility.
"""
from math import comb, gcd
from random import Random

from check_span_cubic import quotient
from check_span_product import P, inverse
from flint import nmod_mat, nmod_mpoly_ctx


def zero_count(r, d):
    ctx = nmod_mpoly_ctx.get(tuple(f'a{i}' for i in range(1, d+1)), P)
    zero = ctx.constant(0)
    u = [zero+1, *ctx.gens()]+[zero]*(r-d)
    logs = [zero]
    for i in range(1, r+1):
        logs.append(u[i]-sum(j*logs[j]*u[i-j] for j in range(1, i))*pow(i, -1, P))
    size = comb(r, d)
    b = r-d
    _, mats = quotient(logs[b+1:r]+[logs[r]-1], list(range(b+1, r+1)), size, list(range(1, d+1)))
    count = size-mats[0].rank()
    assert (b+1)*count <= size
    if d == 2:
        # U=1+B x^2 at a zero, H_r fixes B^(r/2) for even r.
        assert count == (r//2 if r % 2 == 0 else 0)
    return count


def scaling(n, r):
    h = gcd(n, r)
    step = max(1, h-1)
    q = (r+2)*step if h == 1 else r*step+h
    rng = Random(n*r)
    base = [1]+[rng.randrange(P) for _ in range(n*(r+1)-2)]
    pairs = [(j, i) for j in range(1, n) for i in range(r*j//n+1)]
    weights = [step*(1+i) if j % (n//h) or i != r*j//n else step*i+j//(n//h)
               for j, i in pairs]
    if h > 1:
        weights.append(step*(r//h)+1)
    a = [rng.randrange(1, P) for _ in weights]
    rows, powers = [], []
    for x in range(1, q+step+4):
        ms = base+[17*r*pow(x, r*step, P), 13*r*(r+1)*pow(x, q, P), 0]
        vals = [v*pow(x, w, P) % P for v, w in zip(a, weights, strict=True)]
        eq, extra, _, v, _ = inverse(n, r, ms, vals)
        data = [v[-1], extra]+([f for f, _ in eq[-h:]] if h > 1 else [])
        rows.append([int(f.to_dict().get((0,)*len(a), 0)) for f in data])
        powers.append([pow(x, i, P) for i in range(q+step+3)])
    mat = nmod_mat(powers, P).solve(nmod_mat(rows, P))
    expected = [(q, 13*r), (q+step, -13*r*(r+1)*a[0])]
    b = 1
    for j in range(1, h):
        i = j*r//h
        c = a[pairs.index((j*n//h, i))]
        expected.append((weights[-1]*j, -i*c-a[-1]*b))
        b = -(i+1)*c
    if h > 1:
        expected.append((q, 13*r-a[-1]*b))
    for j, (w, val) in enumerate(expected):
        assert int(mat[w, j]) == val % P
        assert all(not mat[i, j] for i in range(w+1, len(rows)))


def main():
    for r in range(3, 13):
        print(r, [zero_count(r, d) for d in range(2, min(4, r-1)+1)], flush=True)
    for n, r in [(3, 8), (4, 8), (3, 9), (3, 10), (4, 10), (5, 5), (6, 9)]:
        scaling(n, r)
    print("ALL PASS")


if __name__ == "__main__":
    main()
