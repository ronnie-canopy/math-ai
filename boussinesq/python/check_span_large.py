"""Larger spans. Check the two-dimensional kernel and the original implicit series."""
from math import comb, factorial, prod
from random import Random

from check_span_uniform import P, rank
from flint import nmod_mat


def series(h, ell):
    return [sum(comb(h-2+j, j)*ell**(i-j) for j in range(i+1)) % P for i in range(h)]+[0]*h


def kernel(h, ell):
    rng = Random(123)
    c = [0]+[rng.randrange(1, P) for _ in range(h-1)]
    z = series(h, ell)
    full = [(j, f) for j in range(h) for f in range(h-j)]
    inner = [(j, f) for j, f in full if j+f < h-1]

    def entry(t, v, j, f, shift):
        a = h-1-t-j
        if a < 0:
            return 0
        if shift is not None:
            return int(shift == a)*z[h-1-v-f]
        if a == 0:
            return -pow(ell, h-1-v-f, P)
        return c[a]*z[h-1-v-f]

    def mat(rows, cols, shift=None):
        return nmod_mat([[entry(t, v, j, f, shift) for j, f in cols] for t, v in rows], P)

    inv = mat(full, full).inv()
    tail = -mat(inner, full[h:]).inv()*mat(inner, full[:h])
    lift = nmod_mat([[int(i == j) for j in range(h)] for i in range(h)]+tail.tolist(), P)
    zmat = nmod_mat([[z[h-1-v-f] for f in range(h)] for v in range(h)], P)
    top = nmod_mat(inv.tolist()[:h], P)
    forms = []
    for a in (0, 1, h-1):
        form = zmat*top*mat(full, full, a)*lift
        forms.append(form+form.transpose())
    x = nmod_mat([[(-1)**i*comb(h-1, i), int(i == 0)-ell*int(i == 1)] for i in range(h)], P)
    assert forms[2].rank() == h-2 and (forms[2]*x).rank() == 0
    d, b = (x.transpose()*f*x for f in forms[:2])
    assert d[0, 0] and b[1, 1] and not b[0, 0] and not b[0, 1]


def extreme(h, m):
    """Test the bordered matrix with only the shifts used in Sections 3 and 5."""
    rng = Random(441)
    ell = h*(m+1)+1
    z = series(h, ell)
    n = m*h
    long = [(k, f) for k in range(1, n+1) for f in range(h-(k-1)//m)]
    short = [(k, f) for k, f in long if k >= m]
    c = {m*i: rng.randrange(1, P) for i in range(1, h)}
    c.update({m*(i+1)-1: rng.randrange(1, P) for i in (0, 1, h-1)})

    def entry(l, v, k, f):
        a = n+m-k-l
        if a == 0:
            return -pow(ell, h-1-v-f, P)
        return c.get(a, 0)*z[h-1-v-f] % P

    b = nmod_mat([[entry(*row, *col) for col in long] for row in short], P)
    r = nmod_mat([[int(k+l == m+1)*z[h-1-v-f] for k, f in long] for l, v in long], P)
    basis, nullity = b.nullspace()
    assert nullity == (m-1)*h
    assert (basis.transpose()*r*basis).rank() == nullity


def direct(h, m, e):
    n, r = m*h, e*h
    period = m*(r+1)
    rng = Random(441)
    c = {(q, k): rng.randrange(1, P) for q in range(e) for k in range(m*q//e+1, n)}
    terms = {(r-q, n-k): a for (q, k), a in c.items()}
    cols, free, _ = rank(n, r, [h-1], epsilon=1, perturb=terms)
    for i, (w, z) in enumerate(free):
        s = (n*(r+1-w)-z-1) % period+1
        q = (s-1)//n
        for j in range(len(cols[i])):
            end = j % period+1
            b = (period-end-1)//n
            delta = end-s
            if end == period or delta < 0 or (max(0, delta-1)//n != e-1-q-b):
                cols[i][j] = 0
    base, _, _ = rank(n, r, [h-1], epsilon=1, perturb={})
    cols[-h:] = base[-h:]
    det = int(nmod_mat(cols, P).det())
    idx = [(q, k, f) for q in range(e) for k in range(m*q//e+1, n+1) for f in range(h-(k-1)//m)]
    assert len(idx) == len(free)
    values = series(h, r+1)

    def entry(b, l, v, q, k, f):
        key = e-1-q-b, n+m-k-l
        if key == (0, 0):
            return -pow(r+1, h-1-v-f, P)
        return c.get(key, 0)*values[h-1-v-f] % P

    mat = nmod_mat([[entry(*row, *col) for col in idx] for row in idx], P)
    scale = prod(e-q+e*(h-1-v) for q, _, v in idx)
    predicted = factorial(h)*e**(h-1)*(r+1)*scale*int(mat.det())
    print(n, r, det, predicted % P, flush=True)
    assert det and (det**2-predicted**2) % P == 0


def main():
    for h in range(3, 15):
        for e in (3, 5, 8):
            kernel(h, h*e+1)
    for h in range(3, 9):
        for m in range(2, 8):
            extreme(h, m)
    for triple in ((3, 2, 3), (3, 2, 5), (3, 2, 7), (4, 2, 5), (3, 3, 4), (3, 3, 7),
                   (3, 4, 5), (3, 5, 7), (5, 2, 3)):
        direct(*triple)
    print("ALL PASS")


if __name__ == "__main__":
    main()
