"""Recover P from a critical value's moment derivatives, theta and the
constant-test log equations. Include the overlapping degrees when r>N.
Build Psi directly by powers, invert with the log recurrence, and check
small prime reductions of the ordered-root obstruction by enumeration.
"""
from itertools import product
from math import gcd
from random import Random

from flint import nmod_poly

P = 1000003


def psi(u):
    # [x^(r+1)] (1+Y) log(1+Y) by its Taylor series.
    r = len(u)-1
    zero = u[0]*0
    row = u+[zero]
    row[0] = zero
    ans = zero
    for k in range(2, r+2):
        row = [sum((row[j]*u[i-j] for j in range(k-1, i)), zero) for i in range(r+2)]
        ans += row[-1]*((-1)**k*pow(k*(k-1), -1, P) % P)
    return ans


def logs(u):
    h = [u[0]*0]
    for i in range(1, len(u)):
        h.append(u[i]-sum(j*h[j]*u[i-j] for j in range(1, i))*pow(i, -1, P))
    return h


def recover(n, r):
    rng = Random(1000*n+r)
    D = n-1
    h = gcd(n, r)
    nu = [1]+[rng.randrange(P) for _ in range((r+1)*D)]

    def mean(f):
        return sum(int(v)*w for v, w in zip(f.coeffs(), nu, strict=False)) % P
    u = [nmod_poly([1], P)]
    for i in range(1, r+1):
        width = ((r+1-i)*n+r-1)//r
        edge = h > 1 and i == r+1-r//h
        a = nmod_poly([rng.randrange(1, P) for _ in range(width+edge)], P)
        u.append(a)
        u[i] -= mean(logs(u)[-1])
    theta = int(u[1][D])
    assert theta
    target = psi(u)
    zero = u[0]*0
    guess = [u[0]]+[zero]*r
    z = nmod_poly([0, 1], P)
    for i in range(1, r+1):
        m = r+1-i
        pivot = (-1)**(m-1)*pow(theta, m, P)*pow(m, -1, P) % P
        if i == 1:
            guess[i] = theta*z**D
        for j in range(D-int(i == 1), 0, -1):
            known = sum((guess[l]*logs(guess)[r+1-l]*l for l in range(1, r+1)), zero)
            diff = target-known*pow(r+1, -1, P)
            guess[i] = guess[i]+(int(diff[m*D+j])*pow(pivot, -1, P) % P)*z**j
        guess[i] = guess[i]-mean(logs(guess[:i+1])[-1])
        assert guess[i] == u[i], (n, r, i)
    return int(target[0])


def triples():
    # Equal centroid: larger modulus means a shorter opposite side.
    from sympy import I, expand, symbols

    a, b, c, e = symbols("a b c e", real=True)
    x, y = a+I*b, c+I*e
    z = -x-y

    def sq(v):
        return v*v.conjugate()
    assert expand(sq(y-z)-sq(x-z)-3*(sq(y)-sq(x))) == 0
    # Independent local certificate at (N,r)=(3,8).
    u = [nmod_poly([1], P), nmod_poly([], P)]
    for v in (0, 1, 7, 230):
        for w in (0, 1, 11, 501):
            h = logs(u+[u[0]*v, u[0]*w]+[u[1]]*4)
            assert (6*h[6])[0] == (2*v**3-3*w*w) % P
            assert h[7][0] == v*v*w % P


def main():
    triples()
    cases = [(n, r) for n in range(3, 8) for r in range(2, 12)]
    cases += [(3, 17), (4, 13), (3, 25), (4, 16), (8, 8), (9, 12)]
    for n, r in cases:
        recover(n, r)
    for p in (2, 3, 5, 7):
        for r in (p, p*p):
            d = p-1
            for rest in product(range(p), repeat=d-1):
                y = (1, *rest)
                assert sum(y) % p or any(sum(pow(v, i, p) for v in y) % p for i in range(r-d+1, r))
    print(len(cases), "recoveries. ALL PASS")


if __name__ == "__main__":
    main()
