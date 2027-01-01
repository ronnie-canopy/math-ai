"""Exact tests for notes/dyson-markov.md. Compare the signed Poisson solution
with path sums. Conditional variances differ, so only the averaged sum is Nv.
"""
from fractions import Fraction as F
from itertools import pairwise, product

import sympy as sp


def closed_form():
    a, b, k = sp.symbols("a b k")
    P = sp.Matrix([[a, 1-a], [1-b, b]])
    pi = sp.Matrix([[1-b, 1-a]]) / (2-a-b)
    y = [k, 0]
    sign = [1, -1]
    c = (sp.eye(2) - sp.diag(*sign)*P).inv()*sp.Matrix(y)
    assert sp.simplify(c[0]-c[1]-k/(1-a)) == 0
    v = sum(pi[i]*P[i, j]*(y[i]+sign[i]*c[j]-c[i])**2
            for i, j in product(range(2), repeat=2))
    assert sp.factor(v-pi[0]*k**2*(a+b)/(1-a)) == 0
    assert sp.factor(v.subs(b, 1-a)-k**2*a/(1-a)) == 0


def paths():
    # a=2/3, b=1/2, k=2. Conditional variances 8 and 9.
    P = [[F(2, 3), F(1, 3)], [F(1, 2), F(1, 2)]]
    pi = [F(3, 5), F(2, 5)]
    c = [F(9, 2), F(-3, 2)]
    n = 8
    for height in (2, 5, 8):
        mean = square = budget = resets = 0
        for path in product(range(2), repeat=n+1):
            prob = pi[path[0]]
            s = 1
            z = x = d = losses = count = 0
            for i, j in pairwise(path):
                prob *= P[i][j]
                x += s*2*(1-i)
                dz = s*(2*(1-i)+(-1)**i*c[j]-c[i])
                s *= (-1)**i
                z += dz
                assert z == x+s*c[j]-c[path[0]]
                d += (-1)**count*dz
                if d < 0 or d >= height:
                    losses += d*d
                    count += int(d >= height)
                    d = 0
            mean += prob*z
            square += prob*z*z
            budget += prob*(d*d+losses)
            resets += prob*count
        assert mean == 0 and square == budget == n*F(42, 5)
        assert height**2*resets <= square <= (height+4)*(height+(height+8)*resets)


def cancellation():
    p, k = sp.symbols("p k")
    P = sp.Matrix([[1-p, p, 0], [0, 0, 1], [1, 0, 0]])
    pi = sp.Matrix([[1, p, p]])/(1+2*p)
    assert (pi*P-pi).applyfunc(sp.simplify).is_zero_matrix
    c = [0, -k, k]
    freq = 0
    for i, j in product(range(3), repeat=2):
        if P[i, j] == 0:
            continue
        stretch = (i, j) in ((0, 1), (2, 0))
        freq += pi[i]*P[i, j]*int(stretch)
        assert (k+c[j] if stretch else -c[j]) == c[i]
    assert sp.simplify(freq*k**2/(1-freq)-2*p*k**2) == 0


def main():
    closed_form()
    paths()
    cancellation()
    print("ALL PASS")


if __name__ == "__main__":
    main()
