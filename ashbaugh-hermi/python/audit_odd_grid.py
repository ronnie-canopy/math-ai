"""Codex. Integer checks for lexicographic cuts. No field operations."""
from itertools import accumulate


def conv(a, b):
    c = [0]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            c[i+j] += x*y
    return c


def check_poly(q):
    b = q//2
    A = [1]*q
    B = [min(u, q-u) for u in range(1, q)]
    for j in range(1, q):
        D = [min(u*(q-j), j*(q-u)) for u in range(1, q)]
        R = [(q-1)*d-j*(q-j)*w for d, w in zip(D, B)]
        assert min(R) >= 0
        for v in range(1, b+1):
            L = b+v
            prefix = sum(R[:L])
            assert prefix >= (q-1)*D[v-1]
            if j <= L:
                assert 2*prefix >= j*(q-j)*(b*b+b-v+v*v)
                if b >= 3:
                    assert prefix >= 2*b*j*(q-j)
                elif v == 1:
                    assert 3*prefix == (12, 11, 9)[j-1]*j*(q-j)
        C = conv(R, A)
        assert all(C[b+i] >= (q-1)*D[i] for i in range(q-1))


def prefixes(q, m):
    n = q**m
    degrees = [0]*n
    for i in range(1, n):
        degrees[i] = degrees[i//q]+i % q
    for s in range(m*(q-1)):
        r = list(accumulate((int(d <= s) for d in degrees), initial=0))
        I = r[n//2]+r[n-n//2]-r[n]
        for i, v in enumerate(r):
            assert (n-1)*(n*v-i*r[n]) >= i*(n-i)*I, (q, m, s, i)
    return n


def ternary():
    A, I = [1], [0]
    for m in range(1, 31):
        new = conv(A, [1, 1])
        if m > 1:
            for i, t in enumerate(I):
                new[i+1] += t
        A = conv(A, [1, 1, 1])
        I = new
        assert all(2*t <= 3*u for t, u in zip(I, A))
        for i, t in enumerate(I):
            assert t <= A[i]+(3*I[i-1] if i else 0)


def ternary_restrictions():
    # Direct elimination modulo 3, independent of the weight theorem.
    from itertools import product
    grid = list(product(range(3), repeat=2))
    for s in range(5):
        powers = [(i, j) for i, j in grid if i+j <= s]
        rows = [[x**i*y**j % 3 for i, j in powers] for x, y in grid]
        for mask in range(512):
            pivots = {}
            size = 0
            for index, row in enumerate(rows):
                if mask >> index & 1:
                    size += 1
                    v = row[:]
                    for j in range(len(v)):
                        if not v[j]:
                            continue
                        if j not in pivots:
                            pivots[j] = [a*v[j] % 3 for a in v]
                            break
                        v = [(a-v[j]*b) % 3 for a, b in zip(v, pivots[j])]
            prefix = sum(i+j <= s for i, j in grid[:size])
            assert len(pivots) >= prefix
            if mask == (1<<size)-1:
                assert len(pivots) == prefix
    print('All 512 ternary plane restrictions at all five degrees passed')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Assertions required')
    for q in range(5, 102, 2):
        check_poly(q)
    ternary()
    ternary_restrictions()
    for q, m in [(3, 10), (5, 6), (7, 5), (9, 4), (11, 4), (13, 3)]:
        print('alphabet', q, 'variables', m, 'sites', prefixes(q, m))
    print('PASS')
