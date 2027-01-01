"""For Lotfi Hermi. Independent first-shift formula at a=1/2."""
import sys
from math import factorial, pi

from check_zeta_whole import Q, S, bottom, ctx, logzeros, rows


def first(N):
    b = bottom(N)
    ctx.cap = N+20
    t = S([0, 1])
    f = (((2*t).exp()-1)/(2*t)).sqrt()
    # p = sqrt(2t) f, R = integral p dt = sqrt(2t) t g
    g = S([2*f[i]/(2*i+3) for i in range(N+15)])
    T = Q(9, 4)*t**3*g*g
    V = Q(9, 4)*(Q(5, 72)-t*g/(8*f)-5*g/(48*f**3))
    assert T[3] == 1 and V[0] == 0

    def diff(u):
        return S([(i+1)*u[i+1] for i in range(N+10)])
    A = 24*(-t).exp()*diff(T*V)
    B = (-t).exp()*T*diff(T)

    def moment(F, i):
        return factorial(i)*F[i] if i >= 0 else 0

    def integral(n):
        if n < 0:
            return 0
        return (moment(A, n+2)-sum(v*moment(B, n+2+k)
                    for k, v in enumerate([-24, 26, -9, 1])))/360
    return [b[n]+integral(n)-integral(n-1) for n in range(N+1)], b


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 40
    M = int(sys.argv[2]) if len(sys.argv) > 2 else 300
    assert 3 <= N <= M
    p, b = first(M)
    assert p[0] == 0
    for n, r in enumerate(rows(N, Q(1, 2), logzeros(N)), 1):
        assert r[:2] == [b[n], p[n]], (n, r[:2], b[n], p[n])
    print('Exact agreement through', N)
    for n in sorted(set([N, M]+[i for i in [50, 100, 200, 400, 800] if i <= M])):
        for j in [n-1, n]:
            print(j, (-1)**j*float(p[j]/b[j])*40*pi/(3*j**3))


def differences(N):
    from math import comb, prod
    s = [Q(1)]
    c = [Q(1)]
    b = [Q(1)]
    for j in range(1, N+1):
        s.append(-s[-1]*(6*j-1)*(6*j-3)*(6*j-5)/(24*j))
        c.append(-sum(c[j-k]*s[k] for k in range(1, j+1)))
        b.append((1-6*j)*c[j]/s[j])
        assert b[j] == 24**j*factorial(j)*c[j]/prod(1-2*k for k in range(3*j))
        yield sum((-1)**(j-i)*comb(j, i)*b[i] for i in range(j+1))


if __name__ == '__main__':
    delta = list(differences(100))
    assert delta[:3] == [4, Q(32, 21), Q(-1024, 1001)]
    assert all(delta)
    print('Nonzero leading constants through shift', len(delta))
