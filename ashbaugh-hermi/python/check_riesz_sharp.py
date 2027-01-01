"""Diagnostics for Theorem 4. No finite sample proves the asymptotics."""
from math import e, erfc, exp, log, log1p, pi, sqrt

from scipy.special import ai_zeros, gammaincc

k = pi*e
alpha = -ai_zeros(1)[0][0]
x = (30*2**(1/3)*alpha)**0.6
assert 1/sqrt(26) > 1/6
assert erfc(1/sqrt(8)) < 1-23/(24*sqrt(2*pi)) < 2*exp(-7/6)
assert abs(x/45+2**(1/3)*alpha*x**(-2/3)-x/18) < 1e-14
print("x*, Airy coefficient, limsup bound", x, k*x/18, k/(10*x))
count = 0
for d in (3, 10, 51, 100, 1000, 10000, 100000, 1000000):
    n = d/2+1
    m = n+1
    assert gammaincc(m+1, m) > 0.5
    for a in (0, 1e-5, .001, .01, .05, .1, .25, .49, min(.49, x*d**(-.4)/3)):
        rho = 1/(1-a)
        I = rho-1-log(rho)
        if m*I > 650:
            continue  # avoid underflow of the reference tail
        tail = gammaincc(m+1, rho*m)
        scaled = log(tail)+m*I+log1p(a*sqrt(m))
        assert scaled > -1.5-1/(12*m)-log(2*pi)/2
        # Log loss after factoring out exp(-cdt), with cdt=n*(rho-1).
        loss = -log(tail)-n*(rho-1)-n*log1p(-a)
        assert abs(loss-(I+log1p(a*sqrt(m))-scaled)) < 1e-8
        count += 1
print(count, "gamma checks passed")
