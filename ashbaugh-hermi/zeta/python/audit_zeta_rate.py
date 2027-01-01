"""For Lotfi Hermi. Alternative spectral Mellin expansion through order three."""
from functools import lru_cache

import sympy as S
from check_zeta_rate import P

a, z, y, e = S.symbols('a z y e')
R = S.Rational


def cut(f, n=3):
    return S.series(f, e, 0, n+1).removeO().expand()


# nu^-2 = 24 z e^3, c nu^(-2/3) = y e. Expand log(j/nu).
u = e*y
h = 24*z*e**3
j = 1+u+3*u**2/10-u**3/350+h/70-479*u**4/63000-u*h/3150
logwt = -cut((1/e+2*a)*S.log(j))+y+z
for m in range(1, 5):
    # Symmetric offsets i include zero when appropriate. Divide by two.
    n = 2*m+1
    endpoint = 1/(2*e)-1
    ps = (S.bernoulli(n, endpoint)-S.bernoulli(n, 1-endpoint))/(2*n)
    logwt -= cut(ps*h**m/m)
for m in range(1, 4):
    logwt += (-1)**(m+1)*(S.bernoulli(m+1, a)-S.bernoulli(m+1, -R(1, 2)))*(2*e)**m/(m*(m+1))
logwt = cut(logwt)
assert logwt.coeff(e, 0) == 0


@lru_cache(None)
def moment(i, j):
    if j == 0:
        return {i: S.Integer(1)}
    ans = {k: (3*(a+i)+R(3, 2)+j-1)*v for k, v in moment(i, j-1).items()}
    for k, v in moment(i+1, j-1).items():
        ans[k] = ans.get(k, 0)-3*v
    return ans


w = [S.Integer(1)]
for n in range(1, 4):
    w.append(S.expand(sum(m*logwt.coeff(e, m)*w[n-m] for m in range(1, n+1))/n))
    out = {}
    for (i, j), coef in S.Poly(w[n], z, y).terms():
        for k, v in moment(i, j).items():
            out[k] = out.get(k, 0)+coef*v
    for k, v in out.items():
        expected = P[n][k](a) if k <= n else 0
        assert S.expand(v-expected) == 0, (n, k, S.factor(v-expected))
    assert set(range(n+1)) <= set(out)
    print("order", n, "matches, shifts above", n, "cancel")
