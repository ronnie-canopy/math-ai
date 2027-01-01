"""For Lotfi Hermi. Direct formal check of the last three diagonals."""
from math import factorial

import mpmath as mp
from flint import ctx
from flint import fmpq as Q
from flint import fmpq_series as S

if not __debug__:
    raise RuntimeError("Enable assertions")


def data(N):
    ctx.cap = 2*N+12
    x = S([0, 1])
    co = S([Q((-2)**j, factorial(2*j)) for j in range(ctx.cap)])
    si = S([Q((-2)**j, factorial(2*j+1)) for j in range(ctx.cap)])
    t = si/co
    inv = (x*((3*(t-1)/(2*x)).log()*Q(2, 3)).exp()).reversion()
    g = -co.log()(inv)
    tau = 1-1/t
    tan2 = 2*x*t**2
    g1 = ((15*tau/tan2+9*tau-5)/(72*tau*tan2))(inv)
    assert g1[0] == Q(1, 70)
    f = S([0]+[Q(6**m, 2*m*(2*m+1)) for m in range(1, ctx.cap)])
    return x, f, g, g1


def arrays(N, a, params):
    x, f, g, g1 = params
    # Expand A_0 exp(d(v-f)) and exp(-(d+2a)g + d*w) separately.
    L = (-(1-6*x).log()*Q(3, 2)).exp()
    R = (-2*a*g).exp()
    C = (a+Q(1, 2))*(a-Q(3, 2))-26*x/(1-6*x)
    c2 = -Q(2, 3)*(a**3-Q(3, 2)*a*a+a/2+Q(3, 4))
    C2 = C*C/2+c2+24*x*(1+6*x)/(1-6*x)**2
    # (explicit order, left polynomial, right polynomial) in the amplitude.
    blocks = [(0, L, R), (1, L*C, R), (1, -24*x*L, R*g1),
              (2, L*C2, R), (2, -24*x*(C+2*a)*L, R*g1),
              (2, 288*x*x*L, R*g1*g1)]

    def build(h, phase):
        rows = []
        for k in range(N+1):
            rows.append([h[i+k] for i in range(N+1)])
            h = h*phase/(k+1)
        return rows
    return [(m, build(l, x-f), build(r, x-g)) for m, l, r in blocks]


def diag(n, a, arr):
    terms = {}
    for off, left, right in arr:
        for m in range(n-off+1):
            l = n-off-m
            for k in range(m+1):
                v = left[k][m]
                if not v:
                    continue
                for h in range(l+1):
                    i, j = m+k, l+h
                    terms[i, j] = terms.get((i, j), 0)+v*right[h][l]
    for j in range(2*n, 0, -1):
        for i in range(2*n-j+1):
            c = terms.pop((i, j), 0)
            if c:
                terms[i, j-1] = terms.get((i, j-1), 0)+(3*(a+i)+j+Q(1, 2))*c
                terms[i+1, j-1] = terms.get((i+1, j-1), 0)-3*c
    assert all(not v for (i, j), v in terms.items() if i > n)
    return [terms.get((n-i, 0), 0) for i in range(min(2, n)+1)]


def independent_top(n, a):
    b = [Q(1)]
    u = [Q(1)]
    for k in range(1, n+1):
        b.append(-12*k*b[-1]/(2*k+3))
        u.append(-sum((k+(n+a)*j)*b[j]*u[k-j] for j in range(1, k+1))/k)
    return u[-1]


if __name__ == "__main__":
    from check_zeta_rate import P
    N = 128
    params = data(N)
    mp.mp.dps = 50
    r = mp.findroot(lambda t: mp.sinh(2*t)-2*t, 1.38+3.75j)
    v = mp.sinh(r)**2/2
    A = r/(3*mp.sqrt(-2*v))
    for a in (Q(1), Q(1, 2)):
        arr = arrays(N, a, params)
        for n in (1, 2, 3, 32, 80, 112, 128):
            row = diag(n, a, arr)
            assert row[0] == independent_top(n, a)
            if n <= 3:
                assert all(val == P[n][n-m](a) for m, val in enumerate(row)), (n, row)
                continue
            # Compare absolute scaled amplitudes, avoiding division by cosines.
            pred = mp.cos(mp.arg(A)+2*mp.pi*float(a)-n*mp.arg(v))
            scaled = []
            for m, val in enumerate(row):
                scale = 3**mp.mpf(float(a))*abs(v)**n*mp.sqrt(mp.pi*n)/(2*abs(A))
                scaled.append(scale*mp.mpf(int(val.p))/int(val.q)*factorial(m)*(-2)**m/n**(2*m))
            print(a, n, *(mp.nstr(x, 8) for x in scaled+[pred]), flush=True)
    print("PASS")
