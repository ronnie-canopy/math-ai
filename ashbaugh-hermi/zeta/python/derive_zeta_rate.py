"""Symbolic derivation of the coefficients in notes/zeta-rate.md:
d^(-n) has the coefficient sum_i P_{n,i}(a) (a)_i F(a+i). Usage: derive_zeta_rate.py [N], default 2 (7 seconds).
N = 3 takes about a minute."""
import sys
from functools import lru_cache

import sympy as sp

n = int(sys.argv[1]) if len(sys.argv) > 1 else 2
e, z, y, q, a, h = sp.symbols('e z y q a h')   # e=1/d, y=alpha X, q=eta
R = sp.Rational


def ser(f, k):
    return sp.series(f, e, 0, k+1).removeO()


# zero expansion j=nu(1+sum c_m nu^(-2m/3)), DLMF 10.21.40, b=alpha 2^(-1/3)
b = sp.Symbol('b')
cm = [1, b, R(3, 10)*b**2, -b**3/350+R(1, 70), -R(479, 63000)*b**4-R(1, 3150)*b]
j2 = [sp.expand(sum(cm[i]*cm[m-i] for i in range(m+1))) for m in range(n+2)] if n+2 <= 5 else None
# exponent: -tau x^{..}: tau nu^2 nu^(-2m/3) = tau^{m/3} x^{1-m/3}; tau=12 z e^2, x=N(1+q), N=(1-e)/(2e)
# (tau^{1/3} b)^m with X=(12z)^{1/3}: tau^{1/3}=X e^{2/3}; x^{-1/3}=(1-e)^{-1/3}(2e)^{1/3}(1+q)^{-1/3}; b X=y 2^{-1/3}
# so (b tau^{1/3}x^{-1/3})^m = (y e (1-e)^{-1/3}(1+q)^{-1/3})^m ;
# pure tau^{m/3}x^{-m/3} without b^m only for multiples of 3: (tau/x)=24 z e^3/((1-e)(1+q))
Nn = (1-e)/(2*e)
w = (1-e)**R(-1, 3)*(1+q)**R(-1, 3)
ex = 0
for m in range(1, n+2):
    for (k,), c in sp.Poly(j2[m], b).terms():
        ex += -c*Nn*(1+q)*(y*e*w)**k*(24*z*e**3/((1-e)*(1+q)))**R(m-k, 3)
# multiplicity: prod_{j=1/2 or 1..,}^{d/2-2} (1-j^2/nu^2): sum_j j^(2r)=: S_r polynomial in d (Bernoulli), nu^2=x/tau
d = 1/e


def S(r):   # sum_{j>0, j = d/2-2 mod 1} j^{2r}, same polynomial for both parities
    t = sp.Symbol('t')
    B = sp.bernoulli(2*r+1, t+1)-sp.bernoulli(2*r+1, 1)
    return sp.expand((B/(2*r+1)).subs(t, d/2-2))


for r in range(1, n+2):
    ex += -S(r)/r*(24*z*e**3/((1-e)*(1+q)))**r
# scale q = h * (..), collect: E over Gamma: moments of eta
K = 2*n
exq = sp.series(sp.powsimp(sp.expand(ex)), q, 0, K+1).removeO()
coeffs = [sp.expand(ser(sp.simplify(sp.expand(exq).coeff(q, i)), n)) for i in range(K+1)]
lead = coeffs[0].coeff(e, 0)
assert sp.simplify(lead+z+y) == 0, lead
# weights: e has weight 2, q weight 1; exponentiate up to weight 2n
W = sum(coeffs[i].coeff(e, k)*h**(2*k+i)*q**i for i in range(K+1) for k in range(n+1) if 0 < 2*k+i <= 2*n)
tot = 1
term = 1


def trunc(f):
    P = sp.Poly(sp.expand(f), h)
    return sum(c*h**k for (k,), c in P.terms() if k <= 2*n)


for k in range(1, 2*n+1):
    term = trunc(term*W/k)
    tot += term
tot = sp.Poly(sp.expand(tot), h, q)
# moments of eta=x/N-1, x~Gamma(N): from E x^m


def mom(m):
    return sp.expand(ser(sp.simplify(sum(sp.binomial(m, i)*(-1)**(m-i)*sp.rf(Nn, i)/Nn**i for i in range(m+1))), n))


M = [mom(m) for m in range(K+1)]
Hn = [0]*(n+1)
for (kh, kq), c in tot.terms():
    k = (kh-kq)//2
    assert (kh-kq) % 2 == 0
    for t in range(n+1-k):
        Hn[k+t] += c*M[kq].coeff(e, t)
# Mellin: y^j -> (-1)^j prod (3 th -3/2 -i), z^i th^j -> S_j(a+i)


@lru_cache(None)
def Sj(j, i):   # dict shift->poly, integral z^{a+i-1} e^-z theta^j psi
    if j == 0:
        return {i: sp.Integer(1)}
    o = {}
    for s, c in Sj(j-1, i).items():
        o[s] = o.get(s, 0)-(a+i)*c
    for s, c in Sj(j-1, i+1).items():
        o[s] = o.get(s, 0)+c
    return o


th = sp.Symbol('th')
from sympy import Poly

for k in range(1, n+1):
    out = {}
    for (iz, iy), c in Poly(sp.expand(Hn[k]), z, y).terms():
        op = Poly(sp.expand((-1)**iy*sp.prod([3*th-R(3, 2)-i for i in range(iy)])), th)
        for (jt,), c2 in op.terms():
            for s, c3 in Sj(jt, iz).items():
                out[s] = out.get(s, 0)+c*c2*c3
    print('order', k)
    for s in sorted(out):
        v = sp.factor(sp.expand(out[s]))
        if v != 0:
            print('   F(a+%d) * (a)_%d *' % (s, s), v)
