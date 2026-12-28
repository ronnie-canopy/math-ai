"""#350. Exact period-three positivity, quadratic collision and delayed separation.
Check the parity and lattice counts in the general real construction on small triangles.
"""
from itertools import combinations
from math import gcd

import sympy as sp
from check_discrete_moments import R, laurent, scalar, x, z


def fold():
    roots = [R(1, 3)]*5 + [R(32, 33)]
    for subset in combinations(roots, 3):
        left = sp.prod(subset)
        right = sp.prod(1-t for t in subset)
        assert left/(left+right)+1 > sum(subset)
    k = R(11552, 11400615)
    a = z*(z-1)
    h = k*k*R(8019, 32)
    target = h*sp.prod(z-t for t in roots)
    p = R(783, 32)*k
    mu = R(48, 29)
    d, e = k+R(729, 8)*k*k, R(3645, 32)*k*k
    for b in [0, 1, -1]:
        u = 2*b-1
        beta = b*(b-1)
        data = (sp.Integer(u), beta-p, -p*(b+mu-1), sp.Integer(u), beta,
                d, e+(d-k)*b, k, k*h)
        U = (z-b)*a-p*(z+mu-1)
        H = k*k-k*U*a+(d*z+e-k*b)*a**2+h*a**3
        assert sp.expand(H-target) == 0
        ms = [row[0] for row in laurent(data, 9)]
        eq, _ = scalar(ms)
        assert eq.subs(x, u) == 0
        assert eq.diff(x).subs(x, u) == 2*k*(2*mu-1)*b
        if not b:
            assert eq.expand().coeff(x, 2) == -R(1667207830963456, 117405053028982575)
    print('Fold and strict signs verified')


def witness():
    # Simple roots near the limiting list. Work in the uncentered coordinate.
    roots = [R(1, 3)+R(j, 100) for j in range(-2, 3)]
    odds = sp.prod((1-t)/t for t in roots)
    roots.append(odds/(1+odds))
    a = z*(z-1)
    k = R(1, 1000)
    h = k*k/sp.prod(roots)
    H = h*sp.prod(z-t for t in roots)
    L = sp.cancel((H-k*k)/a)
    Z = sp.rem(L, a, z)
    p = Z.coeff(z, 1)/k
    mu = 1+Z.subs(z, 0)/(k*p)
    d, e = sp.Poly(sp.cancel((L-Z)/a)-h*a+k*z, z).all_coeffs()
    b = -((2*d-k)*(mu-1)**2+k*p-2*e*(2*mu-1))/(k*(2*mu-1))+R(1, 10**18)
    u, beta = 2*b-1, b*(b-1)
    data = (u, beta-p, -p*(b+mu-1), u, beta, d, e+(d-k)*b, k, k*h)
    readings = [row[0] for row in laurent(data, 10)]
    _, candidates = scalar(readings[:10])
    assert len(candidates) == 2 and data in candidates
    predictions = []
    for row in candidates:
        moments = [item[0] for item in laurent(row, 10)]
        assert moments[:10] == readings[:10]
        predictions.append(moments[-1])
        u, v, ell, alpha, beta, d, e, k, W = row
        assert W > 0 and k > 0
        y = z-b
        A = y*y+alpha*y+beta
        U = y**3+u*y**2+v*y+ell
        poly = k*k-k*U*A+(d*y+e)*A**2+W/k*A**3
        eps = R(1, 10000)
        for t in roots:
            assert poly.subs(z, t-eps)*poly.subs(z, t+eps) < 0
        for t in [0, 1]:
            assert A.subs(z, t-eps)*A.subs(z, t+eps) < 0
        # In coordinates normalized by the two roots of A, errors < 4 eps.
        for triple in combinations(roots, 3):
            left = sp.prod(t-4*eps for t in triple)
            right = sp.prod(1-t+4*eps for t in triple)
            assert left/(left+right)+1 > sum(triple)+12*eps
    assert predictions[0] != predictions[1]
    print('Two positive twenty-lift germs, distinct tenth moments')


def delayed():
    for d in [2, 3]:
        data = (0, 0, 0, 0, 0, d, 0, 2*d, 1)
        moments = [row[0] for row in laurent(data, 14)]
        assert moments == [1]+[0]*8+[3]+[0]*4+[12*d]
        poly = (2*d)**2-d*z**5+z**6*R(1, 2*d)
        assert poly.subs(z, 3) < 0 and sp.Poly(poly, z).count_roots() == 2
        assert sp.gcd(poly, poly.diff(z)) == 1
    print('Order fourteen separation verified')


def triangles():
    for n in range(2, 21):
        for r in range(2, 21):
            h = gcd(n, r)
            interior = [(i, j) for i in range(1, r+1) for j in range(1, n)
                        if i*n > r*j and i*n+j < (r+1)*n]
            assert 2*len(interior) == (r+1)*(n-1)-h+1
    for i in range(2):
        for j in range(2):
            def sign(a, b, i=i, j=j):
                return (a*b+(1+j)*a+(1+i)*b) % 2
            for u, v in [(0, 1), (1, 0), (1, 1)]:
                assert sign(i+u, j+v) != sign(i, j)
    print('Parity and 361 Newton triangles verified')


if __name__ == '__main__':
    fold()
    witness()
    delayed()
    triangles()
    print('PASS')
