"""Separate tests of zeta-left.md, zeta-whole.md and zeta-second.md. Prepared for Lotfi Hermi.

Columns 0 to 3 at a = 1/2 come from formula (3) of zeta-left.md by solving the
Schwarzian equation as a power series in t to third order in h. They are
compared with the exact table of check_zeta_whole.py (small n) and with the
proposed asymptotics (large n). About 25 seconds.
"""
import sys
from math import factorial

import mpmath as mp
from flint import arb, ctx
from flint import arb_series as S
from flint import fmpq as Q

N = int(sys.argv[1]) if len(sys.argv) > 1 else 1200
ctx.prec = 3000
ctx.cap = N+20
C = N+20
t = S([0, 1])
half = arb(1)/2


def shift(s, k):                       # divide by t^k
    return S([s[i+k] for i in range(C-k)])


def D(s):
    return S([(i+1)*s[i+1] for i in range(C-1)])


q = (2*t).exp()-1
u = shift(q, 1)                        # q/t
root = u.sqrt()                        # sqrt(q)/sqrt(t)
# R0 = int sqrt(q) dt = t^{3/2} * r(t)
r = S([root[i]/(arb(i)+arb(3)/2) for i in range(C)])
w0 = t*((arb(9)/8*r*r).log()/3).exp()
d0 = D(w0)
assert all(abs(float((2*w0*d0*d0-q)[i])) < 1e-300 for i in range(40))


def solve(rhs):
    """2 w w0'^2 + 4 w0 w0' w' = rhs, regular solution."""
    a, b = 2*d0*d0, 4*w0*d0            # a = 2+..., b = 4t+...
    al, bl = [a[i] for i in range(C)], [b[i] for i in range(C)]
    out = []
    for m in range(C-8):
        acc = arb(0)
        if m:
            acc = sum((al[m-i]*out[i] for i in range(m)), arb(0))+sum((bl[m-i+1]*i*out[i] for i in range(1, m)), arb(0))
        out.append((rhs[m]-acc)/(2+4*m))
    return S(out)


# expand w = w0 + h w1 + h^2 w2 + h^3 w3, with truncated polynomials in h
def mul(A, B, n):
    return [sum((A[k]*B[j-k] for k in range(j+1)), S([0])) for j in range(n+1)]


W = [w0]
J = 3
for n in range(1, J+1):
    w = W+[S([0])]
    d1 = [D(x) for x in w]
    d2 = [D(x) for x in d1]
    d3 = [D(x) for x in d2]
    inv = [1/d1[0]]
    for j in range(1, n+1):
        inv.append(-inv[0]*sum((d1[k]*inv[j-k] for k in range(1, j+1)), S([0])))
    A = mul(d2, inv, n)
    sch = [x-y*3/2 for x, y in zip(mul(d3, inv, n), mul(A, A, n))]
    cub = mul(w, mul(d1, d1, n), n)[n]
    W.append(solve(-2*cub-sch[n-1]/2))
T = mul(W, mul(W, W, J), J)

# multiplicity product as polynomials in d, through h^3


def Poly(*c):
    return list(c)


def pm(a, b):
    o = [Q(0)]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            o[i+j] += x*y
    return o


def pa(a, b, c=1):
    n = max(len(a), len(b))
    return [(a[i] if i < len(a) else Q(0))+c*(b[i] if i < len(b) else Q(0)) for i in range(n)]


n_ = [Q(-2), Q(1, 2)]                 # number of offsets, d/2-2, as a polynomial
n1 = pa(n_, [Q(1)])
n2 = pa(pa(n_, n_), [Q(1)])
base = pm(pm(n_, n1), n2)
nn = pm(n_, n1)
s2 = [x/6 for x in base]
s4 = [x/30 for x in pm(base, pa([3*x for x in nn], [Q(-1)]))]
s6 = [x/42 for x in pm(base, pa(pa([3*x for x in pm(nn, nn)], [-3*x for x in nn]), [Q(1)]))]
M = [[Q(1)], [-x for x in s2], [x/2 for x in pa(pm(s2, s2), s4, -1)],
     [-x/6 for x in pa(pa(pm(pm(s2, s2), s2), pm(s2, s4), -3), s6, 2)]]
for d in (8, 9, 13):                   # test against the actual product
    j, e = Q(d, 2)-2, [Q(1), Q(0), Q(0), Q(0)]
    while j > 0:
        e = [e[i]-(j*j*e[i-1] if i else 0) for i in range(4)]
        j -= 1
    assert e == [sum(c*Q(d)**i for i, c in enumerate(m)) for m in M]

cols = []                              # cols[i][n] = coefficient of lambda^i d^-n
for i in range(J+1):
    tot = [arb(0)]*(N+1)
    pw = [S([1])]+[S([0])]*J
    for _ in range(i):
        pw = mul(pw, T, J)
    dT = [D(x) for x in T]
    ker = mul(pw, dT, J)
    for j in range(i+1):
        k = (-t).exp()*ker[j]
        for deg, c in enumerate(M[i-j]):
            for e, sg in ((0, 1), (-1, -1)):     # factor 1-1/d
                # d^{3+deg+e} k_m m!/d^{m+1} contributes to n = m-2-deg-e
                for n in range(N+1):
                    m = n+2+deg+e
                    if 0 <= m < C-14:
                        tot[n] += sg*arb(24)**i/6*arb(c)*k[m]*arb(m).gamma()*m if m else sg*arb(24)**i/6*arb(c)*k[0]
    cols.append(tot)
P = []
for i in range(J+1):                   # undo the triangular factor in (2)
    P.append([2*cols[i][n]/factorial(3*i+2)-sum(((-1)**(i-rr)*P[rr][n]/factorial(i-rr) for rr in range(i)), arb(0))
              for n in range(N+1)])

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from check_zeta_whole import logzeros, rows

for n, row in enumerate(rows(18, Q(1, 2), logzeros(18)), 1):
    for i in range(min(n, J)+1):
        assert abs(P[i][n]-arb(row[i])) < arb(10)**-100, (n, i)
print("columns 0..3 agree with the exact table through order 18")

Dn = [1, 4, Q(32, 21), Q(-1024, 1001)]


def cosq(n, i):
    return mp.cos((2*n+1)*mp.pi/4-i*mp.pi/2)/mp.cos((2*n+1)*mp.pi/4)


for i in range(1, J+1):
    vals = []
    for n in (N//8, N//4, N//2, N*3//4, N-14):
        n -= n % 2
        pred = 2*mp.mpf(1)/factorial(3*i+2)*(9*mp.mpf(n)**3/(8*mp.pi))**i*cosq(n, i)*float(Dn[i])/factorial(i)
        vals.append((n, mp.mpf(str((P[i][n]/P[0][n]).mid().str(30, radius=False)))/pred))
    # polynomial extrapolation in 1/n through all five points
    lim = sum(v*mp.fprod(mp.mpf(1)/n2_/(mp.mpf(1)/n2_-mp.mpf(1)/n1_) for n2_, _ in vals if n2_ != n1_)
              for n1_, v in vals)
    print("shift", i, "ratio to prediction", [(n, mp.nstr(v, 7)) for n, v in vals], "extrapolated", mp.nstr(lim, 6))
    assert abs(lim-1) < .01
n = N-14
z0 = (-1)**(n//2)*arb.pi()**n*P[0][n]/arb(n+1).gamma()/arb(n).sqrt()*(-1)**(n+1)*8*arb.pi()/3
print("unshifted column over its law at n=%d: %.5f" % (n, float(z0)))
assert abs(float(z0)-1) < .05

# zeta-second.md: slope of the moving singularity, from the two exact equations
mp.mp.dps = 40
rs = mp.findroot(lambda x: mp.sinh(2*x)-2*x, mp.mpc(1.384, 3.749))
vs = mp.sinh(rs)**2/2


def critical(eta):
    """Solve both phase equations with dV/dr = 0 at given eta."""
    def F(rr, s, V):
        e1 = ((s-mp.tanh(s))*mp.coth(rr))**2-4*V*V*(1-eta/(3*V))**3
        e2 = 1-rr*mp.coth(rr)+mp.log(mp.cosh(rr)/mp.cosh(s))+2*V-eta
        return e1, e2

    def G(rr, s, V):
        h = mp.mpf('1e-12')
        a = [(F(rr+h, s, V)[i]-F(rr-h, s, V)[i])/(2*h) for i in (0, 1)]
        b = [(F(rr, s+h, V)[i]-F(rr, s-h, V)[i])/(2*h) for i in (0, 1)]
        return (*F(rr, s, V), a[0]*b[1]-a[1]*b[0])
    # sinh r* / sqrt(6 v*) = -1/sqrt3 on the branch: sqrt(6v*) = -sqrt3 sinh r*
    s0 = rs+mp.cosh(rs)*eta/(mp.sqrt(3)*mp.sinh(rs))
    return mp.findroot(G, (rs, s0, vs+eta*(1+1/mp.sqrt(3))/2), tol=1e-20)[2]


e = mp.mpf('1e-4')
slope = (critical(e)-critical(-e))/(2*e)
print("slope of the singularity", mp.nstr(slope, 10), "claimed", mp.nstr((1+1/mp.sqrt(3))/2, 10))
assert abs(slope-(1+1/mp.sqrt(3))/2) < 1e-6
c = -slope
assert abs(c*(1+c)+mp.mpf(1)/6) < 1e-6
print("PASS")
