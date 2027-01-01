"""Separate test of formula (1) of zeta-phase.md, both orders, shifts 0 to 3.
Prepared for Lotfi Hermi · Claude. Usage: check_zeta_phase_claude.py ORDER a [a ...]

The columns are computed from the integral formula with a power series solution
of the Schwarzian equation to third order in h, and compared with the exact
table of check_zeta_whole.py for small orders. The two-term law is then tested
by extrapolation in powers of n^(-1/2) along each parity. The first neglected
term has relative order n^(-3/2), from the error |delta|^(3/2) in the local expansion.
"""
import sys
from math import factorial

import mpmath as mp
from flint import arb, ctx
from flint import arb_series as S
from flint import fmpq as Q

N = int(sys.argv[1]) if len(sys.argv) > 1 else 1000
AS = [Q(*map(int, v.split("/"))) for v in (sys.argv[2:] or ["1/2", "1", "1/3", "3/4"])]
C = N+24
ctx.prec, ctx.cap = 2400, C
J = 3
t = S([0, 1])


def drop(s, k):
    return S([s[i+k] for i in range(C-k)])


def D(s):
    return S([(i+1)*s[i+1] for i in range(C-1)])


def real(v):
    return mp.mpf(v.mid().str(40, radius=False))


def mul(A, B, n=J):
    return [sum((A[k]*B[j-k] for k in range(j+1)), S([0])) for j in range(n+1)]


# forward Airy coordinate w = w0 + h w1 + h^2 w2 + h^3 w3
q = (2*t).exp()-1
root = drop(q, 1).sqrt()
rr = S([root[i]/(arb(i)+arb(3)/2) for i in range(C)])
v0 = ((arb(9)/8*rr*rr).log()/3).exp()
w0 = t*v0
d0 = D(w0)
a_, b_ = 2*d0*d0, 4*w0*d0
al, bl = [a_[i] for i in range(C)], [b_[i] for i in range(C)]
W = [w0]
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
    rhs = -2*mul(w, mul(d1, d1, n), n)[n]-sch[n-1]/2
    out = []
    for m in range(C-8):
        acc = sum((al[m-i]*out[i] for i in range(m)), arb(0))+sum((bl[m-i+1]*i*out[i] for i in range(1, m)), arb(0))
        out.append((rhs[m]-acc)/(2+4*m))
    W.append(S(out))
# w/w0 = 1 + sum (h/t)^j e_j, with e_j regular
e = [S([1])]+[(t**(j-1)*W[j] if j > 1 else W[j])/v0 for j in range(1, J+1)]


def power(s):                          # (w/w0)^s in powers of h/t
    out = [S([1])]
    for n in range(1, J+1):
        out.append(sum((e[k]*out[n-k]*((s+1)*k-n) for k in range(1, n+1)), S([0]))/n)
    return out


# multiplicity product through h^3, as polynomials in d
def pm(a, b):
    o = [Q(0)]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            o[i+j] += x*y
    return o


def fit(vals, deg):                    # Lagrange through d = 4, 6, 8, ...
    tot = [Q(0)]*(deg+1)
    xs = [Q(4+2*i) for i in range(deg+1)]
    for i, xi in enumerate(xs):
        p = [Q(1)]
        for j, xj in enumerate(xs):
            if j != i:
                p = pm(p, [-xj/(xi-xj), 1/(xi-xj)])
        tot = [u+vals[i]*v for u, v in zip(tot, p)]
    return tot


def product(d):                        # prod_{j<=d/2-2} (1-j^2 h), d even
    c = [Q(1), Q(0), Q(0), Q(0)]
    for j in range(1, d//2-1):
        c = [c[i]-(j*j*c[i-1] if i else 0) for i in range(4)]
    return c


tab = [product(4+2*i) for i in range(11)]
MM = [fit([r[l] for r in tab], 3*l) for l in range(J+1)]
assert all(sum(c*Q(31)**i for i, c in enumerate(MM[l])) == [
    sum(c*Q(31)**i for i, c in enumerate(fit([r[l] for r in tab], 10)))][0] for l in range(J+1))

Dm = [Q(1), Q(4), Q(32, 21), Q(-1024, 1001)]
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from check_zeta_whole import logzeros, rows

LZ = logzeros(12)
mp.mp.dps = 40


def columns(a):
    r = a+Q(1, 2)
    b = 3*r
    # log of the gamma ratio, from Bernoulli polynomials

    def ber(x):
        return (2*arb(x)*t).exp()/drop((2*t).exp()-1, 1)*2
    hh = ber(a)-ber(Q(-1, 2))          # sum (B_n(a)-B_n(-1/2)) (2t)^n/n!
    lg = [arb(0)]+[(-1)**(n+1)*arb(n).gamma()*hh[n+1]/2 for n in range(1, C-1)]
    G = S(lg).exp()
    cols = []
    ea = (-2*arb(a)*t).exp()
    for m in range(J+1):
        NN = b+3*m
        Y = power(NN)
        base = (v0.log()*arb(NN)).exp()
        tot = [arb(0)]*(N+1)
        for j in range(m+1):
            X = base*Y[j]
            K = ea*t**(3*m-j)*((NN-j)*X+t*D(X))/NN
            for k, c in enumerate(MM[m-j]):
                if c == 0:
                    continue
                g = None
                for n in range(-k, N+1):
                    g = (arb(b)+n+k).gamma() if n == -k else g*(arb(b)+n+k-1)
                    if n >= 0:
                        tot[n] += arb(c)*24**m*g*K[n+k]
        gN = arb(NN).gamma()
        cols.append(S([v/gN for v in tot])*G)
    P = []
    for m in range(J+1):
        P.append(cols[m]-sum((P[i]*(-1)**(m-i)/factorial(m-i) for i in range(m)), S([0])))
    return P


def main():
    worst, hard = mp.mpf(0), []
    for a in AS:
        P = columns(a)
        for n, row in enumerate(rows(12, a, LZ), 1):
            for m in range(min(n, J)+1):
                assert abs(P[m][n]-arb(row[m])) < arb(10)**-60, (a, n, m, P[m][n], row[m])
        A = mp.mpf(int(a.p))/int(a.q)
        r, b = A+mp.mpf(1)/2, 3*A+mp.mpf(3)/2
        U = 9*mp.pi**2/8
        dm = [mp.mpf(int(v.p))/int(v.q) for v in Dm]
        print("a =", a, " exact table matched through order 12")
        for m in range(J+1):
            NN = b+3*m
            H = A*A-4*A-mp.mpf(9*m*(m+4))/5+(m*(6*A+mp.mpf(24+18*m)/5)*(1+dm[m-1]/dm[m]) if m else 0)
            for par in (0, 1):
                pts = []
                for n in [int(N*f)//4*4+par for f in (.3, .38, .47, .57, .68, .8, .92)]:
                    amp = 3*mp.sqrt(2)/4*mp.pi**(2-b)*U**(r-1+m)*dm[m]/factorial(m)
                    amp *= mp.gamma(n+NN)/mp.gamma(NN)/mp.pi**(n+3*m)/mp.mpf(n)**1.5
                    y = real(P[m][n])
                    if m == 0:
                        y -= mp.gamma(n)*mp.pi**(-n-1)*mp.re(-1j*mp.mpc(0, 1)**n*(1+mp.exp(2j*mp.pi*A)))
                    phi = mp.pi*(mp.mpf(1)/4-(NN+n)/2)
                    pts.append((n, n*(y/amp-mp.cos(phi))))
                phi0 = phi
                want = (mp.mpf(15)/8-3*NN/2)*mp.cos(phi0)-mp.pi*H*mp.sin(phi0)
                lim = sum(v*mp.fprod(mp.sqrt(n)/(mp.sqrt(n)-mp.sqrt(k)) for k, _ in pts if k != n) for n, v in pts)
                print("  shift %d parity %d: second-order term %s, claimed %s" % (m, par, mp.nstr(lim, 9),
                                                                                  mp.nstr(want, 9)), flush=True)
                worst = max(worst, abs(lim-want)/(1+abs(want))) if m < 2 else worst
                hard.append(abs(lim-want)/(1+abs(want))) if m > 1 else None
    print("largest relative error: shifts 0,1 %.1e, shifts 2,3 %.1e" % (worst, max(hard)))
    assert worst < 1e-4 and max(hard) < 1e-2
    print("PASS")


if __name__ == "__main__":
    main()
