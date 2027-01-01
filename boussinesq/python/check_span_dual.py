"""Test the highest terms for spans 2 and 3 against the full trace recurrence.
Check distinct signed and cube-root sums in the two successive node limits.
"""
from itertools import product
from math import gcd
from random import Random

from check_span_product import P, inverse
from flint import nmod_mpoly_ctx


def leading(n, r):
    # Use T=t^2, so the fractional weight 3/2 becomes integral.
    t, = nmod_mpoly_ctx.get(('t',), P).gens()
    rng = Random(100*n+r)
    h = gcd(n, r)
    size = n*(r+1)
    q = 2*(r+1)+(1 if h == 3 else 2)
    ms = [1]+[rng.randrange(P) for _ in range(size-2)]
    ms.extend([17*r*t**(2*r), r*(r+1)*t**q, 0])
    vals, top = [], {}
    for j in range(1, n):
        for i in range(j*r//n+1):
            a = rng.randrange(1, P)
            w = 2*(i+1)
            if h == 3 and j == n//3 and i == 1:
                w = 3
            vals.append(a*t**w)
            if i == 0:
                top[n-j] = a
    if h > 1:
        vals.append(t**(2*r//(r-1)))
    # Evaluate the unmodified inverse at enough t values to interpolate.
    from flint import nmod_mat
    count = q+5
    samples = []
    for x in range(1, count+1):
        eq, extra, _, v, _ = inverse(n, r, [int(a(x)) if callable(a) else a for a in ms],
                                 [int(a(x)) for a in vals])
        data = [v[-1], extra, eq[(n-1)*r-sum(j*r//n for j in range(1, n))-1][0]]
        samples.append([int(a.to_dict().get((0,)*len(vals), 0)) for a in data])
    mat = nmod_mat([[pow(x, i, P) for i in range(count)] for x in range(1, count+1)], P)
    coeff = mat.solve(nmod_mat(samples, P))
    assert int(coeff[q, 0]) == r
    assert int(coeff[q+2, 1]) == (-r*(r+1)*top[n-1]) % P
    assert all(not coeff[i, j] for j, k in enumerate([q, q+2, 2*r]) for i in range(k+1, count))
    assert coeff[2*r, 2]


def signs(n, r):
    # Choose node masses from the desired r-th powers, retaining all edge choices.
    from flint import nmod_poly
    rng = Random(n*50+r)
    k = (n+r-1)//r
    end = (2*n+r-1)//r
    if r == 2:
        roots = [1, P-1]
    else:
        b = pow(2, (P-1)//3, P)
        assert b != 1
        roots = [1, b, b*b % P]
    edges = roots if n % r == 0 else [0]

    def denominator(i, stop):
        out = 1
        for j in range(1, stop+1):
            if i != j:
                out = out*(i-j) % P
        return out

    def check_group(start, stop, choices):
        sums = []
        for i in range(start+1, stop+1):
            d = pow(denominator(i, n), -1, P)
            for _ in range(10000):
                a = rng.randrange(1, P)
                polys = [nmod_poly([(a+(2 if r == 2 else 6)*pow(u, r-1, P)*denominator(i, k)) % P]+[0]*(r-1)+[1], P)
                         for u in choices]
                lists = [[int(x)*d % P for x, _ in f.roots()] for f in polys]
                if all(len(v) == r for v in lists):
                    break
            else:
                raise AssertionError("no split polynomial")
            sums.append(lists)
        values = [sum(v) % P for j in range(len(choices))
                  for v in product(*(entry[j] for entry in sums))]
        assert len(set(values)) == len(values)
    check_group(k, end, edges)
    if r == 3:
        check_group(end, n, [0])


def main():
    for r in (2, 3):
        for n in range(2, 10):
            leading(n, r)
            signs(n, r)
    print("ALL PASS")


if __name__ == "__main__":
    main()
