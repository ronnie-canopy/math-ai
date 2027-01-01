"""Discrete I-III, #350, from actual operators: no invariant formula is used for the return moments.

A. Period three: six roots near (1/3, ..., 1/3, 32/33) give twenty positive arrays with equal returns (Discrete I).
B. A second positive group of twenty with the same nine moments and a different tenth (Discrete II).
C. Two real operators with the same thirteen moments and different fourteenth ones.
D. Number of real lifts for r = 2 when the sextic has six, four, two or no real roots: 20, 8, 4, 0 (Discrete III).
All arithmetic in mpmath with 80 digits; moments from powers of the band matrix.
"""
from itertools import combinations

import mpmath as mp

mp.mp.dps = 80


def polymul(p, q):
    r = [mp.mpf(0)]*(len(p)+len(q)-1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            r[i+j] += a*b
    return r


def divide(p, a):
    """Quotient and remainder by the monic quadratic a; coefficients from the top."""
    p, out = list(p), []
    for i in range(len(p)-2):
        c = p[i]
        out.append(c)
        p[i+1] -= c*a[1]
        p[i+2] -= c*a[2]
    return out, p[-2:]


def lift(half, other, a, k, b0):
    """The operator of the ordered split, coefficients (b, c, d) in site order 0, 1, 2 (Discrete I, Section 3)."""
    def reduce(roots):
        p = [mp.mpf(1)]
        for t in roots:
            p = polymul(p, [1, -t])
        q, (u, v) = divide(p, a)
        return u, -v/u, q[1]
    u, b2, qr = reduce(half)
    v, b1, qs = reduce(other)
    c2 = -(b2*b2+a[1]*b2+a[2])
    return (b0, b1, b2), (k/u*(b2+qr)/c2, k/v*(b1+qs)/c2, c2), (k/u, k/c2, k/v)


def moments(op, n):
    b, c, d = op
    vec, out = {0: mp.mpf(1)}, []
    for _ in range(n):
        new = {}
        for i, x in vec.items():                  # row vector times L
            for shift, t in ((1, mp.mpf(1)), (0, b[i % 3]), (-1, c[i % 3]), (-2, d[i % 3])):
                new[i+shift] = new.get(i+shift, 0)+x*t
        vec = new
        out.append(vec[0])
    return out


def close(x, y, tol='1e-45'):
    return all(abs(s-t) < mp.mpf(tol)*(1+abs(s)) for s, t in zip(x, y, strict=True))


def lifts(roots, a, k, b0):
    ops = []
    for half in combinations(range(6), 3):
        other = [roots[i] for i in range(6) if i not in half]
        ops.append(lift([roots[i] for i in half], other, a, k, b0))
    return ops


def positive(op):
    return all(abs(mp.im(t)) < mp.mpf('1e-40') and mp.re(t) > 0 for t in op[1]+op[2])


def group(roots, a, k, b0, n):
    """All twenty lifts, checked to be distinct with equal return moments."""
    ops = lifts(roots, a, k, b0)
    ms = [moments(op, n) for op in ops]
    assert all(close(ms[0], m) for m in ms)
    assert min(abs(p[0][1]-q[0][1]) for p, q in combinations(ops, 2)) > mp.mpf('1e-12')
    return ops, ms[0]


def second_root(m):
    """The other solution of nine moments: scan the pencil of Section 2 for the last equation,
    solved by secant steps."""
    p, q, r = m[1], m[2], m[3]
    mm = [mp.mpf(1)]+m

    def data(x):
        v, l = -(r+x*q)/p, -q-p*x
        t, al = [mp.mpf(1), x, v, l], [mp.mpf(1), x, v+p]
        prod = polymul(mm, t)
        for i in range(3):
            prod[i] -= al[i]
        j = polymul(prod, t)[5:10]
        d, e = j[2]/(2*p), j[1]/2
        return j[3]-q/p*j[2]-p*j[1], (x, v, l, x, v+p, d, e, 2*d-j[0], (j[4]-2*d*r-2*e*q)/3)
    f = [data(mp.mpf(s))[0] for s in (0, 1, 2)]
    c = (f[2]-2*f[1]+f[0])/2
    return [data(x) for x in mp.polyroots([c, f[1]-f[0]-c, f[0]], maxsteps=500, extraprec=400)]


def sextic(data):
    u, v, l, al, be, d, e, k, w = data
    a = [mp.mpf(1), al, be]
    h = [w/k*t for t in polymul(polymul(a, a), a)]
    for scale, p in ((-k, polymul([1, u, v, l], a)), (1, polymul([d, e], polymul(a, a)))):
        for i, t in enumerate(reversed(p)):
            h[-1-i] += scale*t
    h[-1] += k*k
    return a, k, mp.polyroots(h, maxsteps=2000, extraprec=600)


def part_ab():
    roots = [mp.mpf(1)/3+mp.mpf(j)/100 for j in range(-2, 3)]
    odds = mp.fprod((1-t)/t for t in roots)
    roots.append(odds/(1+odds))
    a, k = [mp.mpf(1), mp.mpf(-1), mp.mpf(0)], mp.mpf(1)/1000

    def fold(b0):
        """Discriminant of the pencil equation as a function of b_0; zero at a collision of the two germs."""
        op = lift(roots[:3], roots[3:], a, k, b0)
        op = (tuple(t-b0 for t in op[0]), op[1], op[2])
        m = moments(op, 9)
        x = [s[1][0] for s in second_root(m)]
        true = -op[0][1]-op[0][2]
        x.sort(key=lambda t: abs(t-true))
        assert abs(x[0]-true) < mp.mpf('1e-25')
        return mp.re(x[1]-true), m
    u, v = mp.mpf(0), mp.mpf('0.1')
    fu, fv = fold(u)[0], fold(v)[0]
    while abs(fv) > mp.mpf('1e-14'):              # secant steps to the collision
        u, fu, v = v, fv, v-fv*(v-u)/(fv-fu)
        fv = fold(v)[0]
    b0 = v+mp.mpf('1e-9')
    gap, m = fold(b0)
    tenth = []
    for _, data in second_root(m):
        aa, kk, r6 = sextic([mp.re(t) for t in data])
        ops, ms = group(r6, aa, kk, mp.mpf(0), 10)
        assert close(ms[:9], m, '1e-30'), max(abs(s-t) for s, t in zip(ms, m, strict=False))
        assert all(positive(op) for op in ops)
        tenth.append(ms[9])
    print('A, B. two germs with twenty positive arrays each, nine equal moments; gap of the germs', mp.nstr(gap, 3),
          ' tenth moments differ by', mp.nstr(mp.re(tenth[1]-tenth[0]), 3))
    assert abs(tenth[1]-tenth[0]) > mp.mpf('1e-25')


def part_c():
    out = []
    for d in (2, 3):
        a, k = [mp.mpf(1), mp.mpf(0), mp.mpf(0)], mp.mpf(2*d)
        r6 = mp.polyroots([mp.mpf(1)/(2*d), -d, 0, 0, 0, 0, 4*d*d], maxsteps=2000, extraprec=600)
        real = [t for t in r6 if abs(mp.im(t)) < mp.mpf('1e-40')]
        pairs = [t for t in r6 if mp.im(t) > mp.mpf('1e-40')]
        assert len(real) == 2
        half = [real[0], pairs[0], mp.conj(pairs[0])]
        op = lift(half, [real[1], pairs[1], mp.conj(pairs[1])], a, k, mp.mpf(0))
        assert all(abs(mp.im(t)) < mp.mpf('1e-40') for row in op for t in row) and all(abs(t) > .01 for t in op[2])
        out.append(moments(op, 14))
    assert all(abs(s-t) < mp.mpf('1e-40') for s, t in zip(out[0][:13], out[1][:13], strict=True))
    print('C. real operators, fourteenth moments', [mp.nstr(mp.re(m[13]), 12) for m in out])
    assert abs(out[0][13]-24) < 1e-30 and abs(out[1][13]-36) < 1e-30


def part_d():
    a = [mp.mpf(1), mp.mpf(0), mp.mpf(-1)]       # endpoints -1, 1: H(-1) = H(1) = k^2
    for pairs, expected in ((0, 20), (1, 8), (2, 4), (3, 0)):
        real = [mp.mpf(t) for t in ('0.2', '-0.35', '0.55', '0.1', '-0.6', '0.31')][:6-2*pairs]
        cplx = [mp.mpc('0.3', '0.7'), mp.mpc('-0.2', '1.1'), mp.mpc('0.15', '0.4')][:pairs]
        r6 = real+[f(t) for t in cplx for f in (mp.mpc, mp.conj)]

        def ratio(s, r6=r6):                       # Moebius map fixing -1, 1 and the real line balances the endpoints
            return [(t+s)/(1+s*t) for t in r6]
        val = [mp.fprod((1+t)/(1-t) for t in r6)]
        c = mp.re(val[0])**(-mp.mpf(1)/6)
        s = (c*c-1)/(c*c+1)
        for sign in (1, -1):
            new = ratio(sign*(1-mp.sqrt(1-s*s))/s if s else mp.mpf(0))
            if abs(mp.fprod((1+t)/(1-t) for t in new)-1) < mp.mpf('1e-40'):
                r6 = new
        for cand in (ratio((c-1)/(c+1)),):
            if abs(mp.fprod((1+t)/(1-t) for t in cand)-1) < mp.mpf('1e-40'):
                r6 = cand
        ops, _ = group(r6, a, mp.mpf(1), mp.mpf(0), 8)
        count = sum(all(abs(mp.im(t)) < mp.mpf('1e-40') for row in op for t in row) for op in ops)
        print(f'D. {6-2*pairs} real roots: {count} real arrays')
        assert count == expected


if __name__ == '__main__':
    part_ab()
    part_c()
    part_d()
    print('PASS')
