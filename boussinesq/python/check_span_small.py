"""Low gcd return moments. Compare physical series and differentiate walks on Z."""
from math import gcd, prod
from random import Random

from check_span_large import direct
from check_span_uniform import P, rank
from flint import nmod_mat, nmod_poly


def coprime(n, r):
    rng = Random(2026)
    idx = [(j, q) for j in range(n) for q in range(r-r*j//n)]
    c = {(j, q): rng.randrange(1, P) for j, q in idx if j}
    terms = {(r-q, j): a for (j, q), a in c.items()}
    cols, free, _ = rank(n, r, [], epsilon=1, perturb=terms)
    assert len(idx) == len(free)
    determinant = int(nmod_mat(cols, P).det())
    c[n, 0] = -1
    matrix = nmod_mat([[c.get((n-j-l, r-1-q-b), 0) for j, q in idx] for l, b in idx], P)
    predicted = (r+1)*prod(r-q for _, q in idx)*int(matrix.det())
    assert determinant and (determinant**2-predicted**2) % P == 0, (n, r)


def walks(n, r):
    # Entry a[i,k] maps an input at i+k to an output at i. The endpoints
    # of the differentiated link need not lie in the fundamental period.
    size = n*(r+1)
    rng = Random(1234)
    a = [[rng.randrange(1, P) for _ in range(r+1)]+[1] for _ in range(n)]
    left, right = {0: 1}, {0: 1}
    prefix, suffix = {}, {}
    for t in range(size):
        for state, dest in ((left, prefix), (right, suffix)):
            for i, val in state.items():
                if -size <= i <= size:
                    dest.setdefault(i, [0]*size)[t] = val
        lnew, rnew = {}, {}
        for i, val in left.items():
            for k in range(-r, 2):
                if -size <= i+k <= size:
                    lnew[i+k] = (lnew.get(i+k, 0)+val*a[i % n][k+r]) % P
        for j, val in right.items():
            for k in range(-r, 2):
                i = j-k
                if -size <= i <= size:
                    rnew[i] = (rnew.get(i, 0)+val*a[i % n][k+r]) % P
        left, right = lnew, rnew

    jac = []
    for site in range(n):
        for k in range(-r, 1):
            col = nmod_poly([], P)
            for i in range(site-size, size+1, n):
                if i in prefix and i+k in suffix:
                    col += nmod_poly(prefix[i], P)*nmod_poly(suffix[i+k], P)
            jac.append([int(col[j]) for j in range(size)])
    assert nmod_mat(jac, P).det(), (n, r)


def main():
    counts = [0, 0, 0]
    for n in range(2, 11):
        for r in range(2, 11):
            h = gcd(n, r)
            if h == 1:
                coprime(n, r)
            elif h == 2 and n > 2:
                direct(2, n//2, r//2)
            walks(n, r)
            counts[min(h, 3)-1] += 1
    print("Walk Jacobians by gcd 1, 2, >=3:", counts)
    print("ALL PASS")


if __name__ == "__main__":
    main()
