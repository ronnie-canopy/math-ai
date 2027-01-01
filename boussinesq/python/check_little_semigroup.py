"""Symmetric semigroup extension. Test even gaps and the reflected phase
sign using independent truncated coefficient extractions over QQ.
"""
from math import comb

import sympy as sp


def multiplier(n, a, phase):
    # Log derivative of exp(phase)/(1+a*s/2)^n
    log = [0]+[k*phase.get(k, 0)+n*sp.Rational(-a, 2)**k for k in range(1, 2*abs(n))]
    out = [sp.S.One]
    for k in range(1, 2*abs(n)):
        out.append(sum(log[j]*out[k-j] for j in range(1, k+1))/k)
    return out


def check(gaps):
    n = len(gaps)
    assert all(2*n-1-k not in gaps for k in gaps)
    a = {k: k+1 for k in gaps}
    b = {k: 2-k*k for k in gaps}

    def rows(sign, phase):
        h = multiplier(n, sign, phase)
        return [[sum(comb(m, j)*sign**(m-j)*h[k-j] for j in range(min(m, k)+1))
                 for m in range(2*n)] for k in gaps]

    l = rows(1, a)
    r = rows(-1, {k: (-1)**(k+1)*v for k, v in b.items()})
    g = sp.zeros(n)
    u, v = multiplier(-n, 1, a), multiplier(-n, 1, b)
    for i, k in enumerate(gaps):
        for j, m in enumerate(gaps):
            g[i, j] = sum(u[k-p]*v[m-q]*sp.Rational((-1)**(p+q)*comb(p+q, p), 2**(p+q+1))
                          for p in range(k+1) for q in range(m+1))
    assert g.det() and sp.Matrix(l+r).det() == (-1)**n*2**(2*n*n)*g.det()
    if any(k % 2 == 0 for k in gaps):
        assert sp.Matrix(l+rows(-1, b)).det() != sp.Matrix(l+r).det()


def main():
    for gaps in [(1,), (1, 3), (1, 2, 5), (1, 2, 4, 7), (1, 2, 3, 6, 7, 11)]:
        check(gaps)
    print("ALL PASS")


if __name__ == "__main__":
    main()
