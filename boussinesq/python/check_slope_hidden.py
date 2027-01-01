"""Exact tests for notes/slope-hidden.md. No spectral limits are simulated."""
from fractions import Fraction as F
from math import comb, prod

import sympy as sp


def blocks():
    t = sp.Symbol("t", positive=True)
    row = sp.Matrix([sp.symbols("a b")])
    A = sp.diag(t, 1/t)
    B = sp.Matrix([[0, 1], [-1, 0]])
    for k in range(1, 5):
        for sign, word in ((1, [A]*k+[B, B]), (-1, [B]+[A]*k+[B])):
            for pad in ([], [-sp.eye(2)]):
                M = sp.eye(2)
                for step in word+pad:
                    # The diagonal product is unchanged by the preceding stretch.
                    x, y = row*M
                    assert prod(row*M*A) == x*y
                    M = step*M
                assert M == (-1)**(1+len(pad))*A**(sign*k)


def law(b, q):
    return [comb(b, j)*q**j*(1-q)**(b-j) for j in range(b+1)]


def weights(nodes, point):
    return [prod(F(point-j, i-j) for j in nodes if j != i) for i in nodes]


def check(w, d, q):
    b = len(w)-1
    assert min(w) >= 0 and sum(w) == 1
    for n in range(d+1):
        for j in range(n+1):
            prob = sum(x*F(comb(b-n, k-j), comb(b, k)) for k, x in enumerate(w) if k >= j)
            assert prob == q**j*(1-q)**(n-j)


def moment(w, t):
    return sum(x*t**(2*j+1-len(w)) for j, x in enumerate(w))


def main():
    blocks()
    for d in range(1, 6):
        R = 63
        q = F(1, R+1)
        b = 2*d+1
        gap = [F(0)]*(b+1)
        for j, x in enumerate(law(b, q)):
            for i, c in enumerate(weights(range(d+1), j)):
                gap[i] += x*c
        check(gap, d, q)
        assert all(x == 0 or b-2*i >= 1 for i, x in enumerate(gap))
        b = 64
        base = law(b, q)
        nodes = range(1, d+2)
        co = weights(nodes, b)
        delta = min(base[i]/(2*c) for i, c in zip(nodes, co) if c > 0)
        heavy = base.copy()
        heavy[b] += delta
        for i, c in zip(nodes, co):
            heavy[i] -= delta*c
        check(heavy, d, q)
        assert moment(base, F(R)) == 1
        for t in (F(2), F(7), F(31)):
            lo, hi = moment(base, t), moment(heavy, t)
            assert lo < 1 < hi
            s = (1-lo)/(hi-lo)
            mix = [(1-s)*x+s*y for x, y in zip(base, heavy)]
            check(mix, d, q)
            assert moment(mix, t) == 1
    print("PASS signed blocks, all patterns through d=5, bounded drops and tilted roots")


if __name__ == "__main__":
    main()
