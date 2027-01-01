"""Disc traces and odd zeta values, notes/disc-odd-zeta.md. Prepared for Lotfi Hermi. Exact rational arithmetic.
W(s) = 4^s Tr L^{-s} / 2 for the unit disc.  Usage: check_disc_odd_zeta.py [S]   (default 22)"""
import sys
from fractions import Fraction as F
from math import factorial

from check_ball_zeta import value


def gf(S):
    """[y^(s-1) e^i] of Phi(y,e) = 1/(1 + y (log 0F1(;1+e;-w))'|_{w=e y}), as Phi[s-1][i], i <= S//2."""
    E = S//2+1

    def mul(a, b):
        out = [F(0)]*E
        for i, x in enumerate(a):
            if x:
                for j in range(E-i):
                    out[i+j] += x*b[j]
        return out

    def inv(a):
        out = [F(0)]*E
        out[0] = 1/a[0]
        for n in range(1, E):
            out[n] = -sum(a[k]*out[n-k] for k in range(1, n+1))/a[0]
        return out
    c = []
    poch = [F(1)]+[F(0)]*(E-1)
    for m in range(S+1):
        if m:
            poch = mul(poch, [F(m), F(1)]+[F(0)]*(E-2))
        c.append([x*(-1)**m/factorial(m) for x in inv(poch)])
    d = [[x*(m+1) for x in c[m+1]] for m in range(S)]
    L = []
    for n in range(S):
        acc = d[n][:]
        for k in range(1, n+1):
            acc = [x-y for x, y in zip(acc, mul(c[k], L[n-k]))]
        L.append(mul(acc, inv(c[0])))
    g = [[F(0)]*E]+[[F(0)]*min(n, E)+L[n][:max(0, E-n)] for n in range(S-1)]
    Phi = [[F(1)]+[F(0)]*(E-1)]
    for p in range(1, S):
        acc = [F(0)]*E
        for k in range(1, p+1):
            acc = [x-y for x, y in zip(acc, mul(g[k], Phi[p-k]))]
        Phi.append(acc)
    return Phi


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    S = int(sys.argv[1]) if len(sys.argv) > 1 else 22
    a = {s: {j: c*4**s/2 for j, c in value(2, s).items()} for s in range(2, S+1)}
    Phi = gf(S)
    n = 0
    for s in range(2, S+1):
        for j in range(max(2, s//2+1), s+1):
            assert a[s].get(j, F(0)) == Phi[s-1][s-j]
            n += 1
    print('generating function: %d top-half coefficients agree exactly through s=%d' % (n, S))
    b = {}
    for m in range(2, S+1):
        row = {m: F(1), 0: -a[m].get(0, F(0))}
        for j in range(2, m):
            if a[m].get(j):
                for s, v in b[j].items():
                    row[s] = row.get(s, F(0))-a[m][j]*v
        b[m] = row
    pos = [m for m in range(3, S+1, 2) if all(v > 0 for v in b[m].values())]
    print('odd n with all inverse coefficients positive:', pos)
    assert pos == list(range(3, S+1, 2)) or S > 29
    print('zeta(3) =', ' + '.join('%s W(%d)' % (v, s) if s else str(v) for s, v in sorted(b[3].items(), reverse=True)))
    # other dimensions: sign of the trace coefficients in the formulas for odd zeta values
    for d, N in ((3, 18), (4, 18), (5, 18)):
        s0 = d//2+1
        A = {s: value(d, s) for s in range(s0, N+1)}
        top = {s: max(j for j in A[s] if j) for s in A}
        lead = {s: A[s][top[s]] for s in A}
        B = {}
        for s in A:
            row = {s: F(1)/lead[s]}
            for j, c in A[s].items():
                src = [x for x in B if top[x] == j] if j and j < top[s] else []
                for k, v in (B[src[0]].items() if src else ()):
                    row[k] = row.get(k, F(0))-c/lead[s]*v
            B[s] = row
            if top[s] % 2:
                assert all(v*lead[s] > 0 for v in row.values()), (d, s)
        print('d=%d: odd zeta values through %d have trace coefficients of one sign' % (d, top[N]))
    from math import comb

    from check_ball_zeta import mult_poly, solve
    for d in (3, 4, 5, 6):                   # generating function with m_d(e-1), and (2^j-1) for odd d
        m = mult_poly(d)
        me = [sum(c*comb(i, k)*(-1)**(i-k) for i, c in enumerate(m) if i >= k) for k in range(len(m))]
        for s in range(d//2+1, S+1):
            v = value(d, s)
            for j in range(max(2, s//2+1), s+1):
                c = sum(me[k]*Phi[s-1][s-j-k] for k in range(len(me)) if 0 <= s-j-k < len(Phi[s-1]))/F(4**s)
                c *= (2**j-1) if d % 2 else 1
                assert c == v.get(j, F(0)), (d, s, j)
    print('generating function also exact for balls d=3..6 through s=%d' % S)
    assert solve(3, 3) == {3: F(-32, 7), 2: F(-20, 7), 0: F(142, 105)}
    print('PASS')
