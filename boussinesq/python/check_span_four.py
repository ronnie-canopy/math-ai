"""Span four. Check high moments against the full inverse with arbitrary inputs.
Differentiate both middle equations at all six roots, including the zero pair.
Enumerate the limiting signatures over a splitting field for small periods.
"""
from itertools import product
from math import gcd, prod
from random import Random

from check_span_product import P, inverse
from flint import nmod_mat, nmod_poly
from sympy import Matrix, simplify, symbols


def scaling(n):
    h = gcd(n, 4)
    scale = max(1, h-1)
    q = 16 if h == 4 else 6
    rng = Random(n)
    base = [1]+[rng.randrange(P) for _ in range(5*n-2)]
    pairs = [(j, i) for j in range(1, n) for i in range(4*j//n+1)]
    weights = [scale*(1+i) if h != 4 or j % (n//4) or i != 4*j//n else 4*i
               for j, i in pairs]
    if h > 1:
        weights.append(4 if h == 4 else 3)
    a = [rng.randrange(1, P) for _ in weights]
    rows, powers = [], []
    for x in range(1, q+scale+4):
        ms = base+[68*pow(x, 4*scale, P), 20*pow(x, q, P), 0]
        eq, extra, _, v, _ = inverse(n, 4, ms, [b*pow(x, w, P) % P for b, w in zip(a, weights)])
        data = [v[-1], extra]+([f for f, _ in eq[-h:]] if h > 1 else [])
        rows.append([int(f.to_dict().get((0,)*len(a), 0)) for f in data])
        powers.append([pow(x, i, P) for i in range(q+scale+3)])
    mat = nmod_mat(powers, P).solve(nmod_mat(rows, P))
    expected = [(q, 4), (q+scale, -20*a[0])]
    b = 1
    for j in range(1, h):
        i = j*4//h
        c = a[pairs.index((j*n//h, i))]
        expected.append((weights[-1]*j, -i*c-a[-1]*b))
        b = -(i+1)*c
    if h > 1:
        expected.append((q, 4-a[-1]*b))
    for j, (w, val) in enumerate(expected):
        assert int(mat[w, j]) == val % P
        assert all(not mat[i, j] for i in range(w+1, len(rows)))


def slopes():
    z, b, c = symbols('z b c')
    f = Matrix([c-z*b+z**3/3, -z*c-b**2/2+z**2*b-z**4/4])
    for sub, force, slope in [({z: 0}, -b**2/2, 1/b), ({b: z**2/3}, z**4/36, 3/z**2)]:
        assert simplify(f.subs(c, 0).subs(sub)-Matrix([0, force])) == Matrix([0, 0])
        jac = f.jacobian([z, b]).subs(c, 0).subs(sub)
        assert simplify((-jac.inv()*f.diff(c).subs(sub))[0]-slope) == 0


def signatures(n):
    p = 2013265921
    rng = Random(n)
    k, l, m = [(j*n+3)//4 for j in (1, 2, 3)]
    h = gcd(n, 4)

    def roots(deg, val):
        return [int(x) for x, _ in nmod_poly([-val % p]+[0]*(deg-1)+[1], p).roots()]
    edges = roots(h, 1 if h == 4 else 8*pow(3, -1, p)) if h > 1 else [0]
    assert len(edges) == h

    def den(i, j):
        return prod(i-a for a in range(1, j+1) if a != i)

    def d(i):
        return pow(den(i, n), -1, p)
    slow = []
    for i in range(k+1, l+1):
        while True:
            f = rng.randrange(1, p)
            choices = [roots(4, -24*(f+(u**3*den(i, k) if h == 4 else 0))) for u in edges]
            if all(len(v) == 4 for v in choices):
                slow.append(choices)
                break
    middle = []
    for i in range(l+1, m+1):
        f = pow(rng.randrange(1, p), 4, p)*pow(36, -1, p) % p
        group = [(z, 3*pow(z*z, -1, p)) for z in roots(4, 36*f)]
        group += [(0, pow(b, -1, p)) for b in roots(2, -2*f)]
        assert len(group) == 6
        middle.append(group)
    seen = set()
    for j, u in enumerate(edges):
        for aa in product(*(v[j] for v in slow)):
            const = sum(d(i)*a for i, a in enumerate(aa, k+1)) % p
            coeff = []
            for s in range(l+1, m+1):
                val = -u*pow(2, -1, p) if h == 2 else 0
                for i, a in enumerate(aa, k+1):
                    val += a**3*pow(6*(s-i)*den(i, l), -1, p)
                coeff.append(val*den(s, l)*d(s) % p)
            for bb in product(*middle):
                lead = sum(d(i)*z for i, (z, _) in enumerate(bb, l+1)) % p
                corr = sum(x*y for x, (_, y) in zip(coeff, bb)) % p
                seen.add((lead, const, corr))
    assert len(seen) == h*4**(l-k)*6**(m-l)


def main():
    slopes()
    for n in range(3, 13):
        scaling(n)
        signatures(n)
    print("ALL PASS")


if __name__ == "__main__":
    main()
