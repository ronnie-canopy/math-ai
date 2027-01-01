"""Certify factorial blocks for every rational L by a prime with no finite roots."""
from math import comb, factorial

from check_span_factor import reduced
from flint import nmod_mat, nmod_poly
from sympy import isprime, primerange


def pencil(n):
    m = n-1
    h = [comb(m-1+i, i) for i in range(n)]
    rows = [(j, v) for j in range(n) for v in range(n-j)]
    a, b = [], []
    for j, v in rows:
        c, d = [], []
        for i, f in rows:
            r, t = m-j-i, m-v-f
            if r <= 0 or t < 0:
                c.append(-int(r == 0 and j+v == m and i+f == m))
                d.append(0)
            else:
                c.append(factorial(r)*h[t])
                d.append(-factorial(r)*h[t-1] if t and j+v < m and i+f < m else 0)
        a.append(c)
        b.append(d)
    return a, b


PRIMES = [1039, 1021, 1019, 1019, 1013, 1013, 1019, 1009, 1021, 1009,
          1009, 1019, 1013, 1019, 1009, 1013, 1019, 1033, 1013, 1009,
          1031, 1019, 1013, 1019, 1009, 1039, 1009, 1009, 1009,
          1021, 1009, 1013, 1033, 1013, 1013, 1009, 1019, 1013, 1009, 1019, 1009, 1013, 1009, 1013, 1013, 1013, 1021]


def certificate(n):
    a, b = pencil(n)
    for p in (PRIMES[n-4:n-3] or primerange(1009, 2000)):
        assert isprime(p)
        aa = nmod_mat(a, p)
        bb = nmod_mat(b, p)
        if not aa.det():
            continue
        poly = (aa.inv()*bb).charpoly()
        x = nmod_poly([0, 1], p)
        g = poly.gcd(x.pow_mod(p, poly)-x)
        if poly[n] and (g.is_one() or g == x):
            if n <= 12:
                for ell in (0, 1, n+1, 3*n+1):
                    old = reduced(n, ell, [0]+[factorial(i) for i in range(1, n)], False)
                    assert int((aa+ell*bb).det())**2 % p == int(nmod_mat(old, p).det())**2 % p
            return p
    raise AssertionError(n)


def main():
    for n in range(4, 51):
        print(n, certificate(n), flush=True)
    print("ALL PASS")


if __name__ == "__main__":
    main()
