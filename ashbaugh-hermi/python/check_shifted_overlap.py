"""Exact bounds for the shifted Fourier endpoint. Run with assertions."""
from math import comb, factorial

from check_moments import Q, atan_inv, exp_sum, polynomials
from sympy import Poly, cancel, diff, integrate, symbols
from sympy import Rational as R


def upper(z):
    assert 0 < z < 4
    return exp_sum(z, 18)+2*z**19/factorial(19)


def overlap():
    a, r = Q('.24814'), Q('.99')
    assert 120*a*a < exp_sum(Q(2), 16)
    # Enclose I1 and J0 by cross-multiplying the logarithms.
    lo, hi = Q('2.828427'), Q('2.828428')
    assert lo*lo < 8 < hi*hi

    def ratio(x):
        return (1+x)/(1-x)
    L, H = Q('2.64665'), Q('2.64666')
    assert upper(L)**2 < 199 < exp_sum(H, 18)**2
    j, k = Q('.19846'), Q('.19847')
    assert upper(6*hi*j) < ratio(r*lo/3)
    assert exp_sum(6*lo*k, 18) > ratio(r*hi/3)
    for i1 in (L, H):
        I = [r, i1]
        for m in [2, 3]:
            I.append((r/(1-r*r)**(m-1)+(2*m-3)*I[-1])/(2*m-2))
        for j0 in (j, k):
            J = [j0]
            for m in [1, 2, 3]:
                J.append(I[m]-8*J[-1])
            M = [Q('.4')*u+Q('2.16')*v for u, v in zip(I, J)]
            assert M[0] > Q('.824') and M[1] < Q('3.35') and M[2] > 48 and M[3] < 1350
    pi_hi = 16*atan_inv(5, 10)-4*atan_inv(239, 5)
    assert pi_hi**3 < Q('5.569')**2
    loss = a*(Q('.824')-a*a*Q('3.35')/3+a**4*48/10-a**6*1350/42)
    bound = upper(Q('.3'))*(Q('.76')-8*loss/Q('5.569'))
    assert 0 < bound < Q('.6575')
    assert Q('3.952')*Q('.6575')*upper(Q('2.3')) < 8*Q(9, 5)**2
    print('relative norm upper', float(bound))


def joint():
    t = symbols('t')
    w, B, s, q = R(14, 5), 2, R(5, 9), R(6, 5)
    K, c0, J, k = R('3.39'), R('3.84'), R('1.632'), R('3.952')
    x = w*(1-t)
    F = t**5
    P = R('.722')*t**2+R('5.6')*t**3-R('2.9')*t**4
    assert all(diff(P, t, 2).subs(t, i) > 0 for i in (0, 1)) and diff(P, t, 4) < 0
    D = 2/w*integrate(diff(F, t)**2, (t, 0, t))-2*B*F**2-w*integrate(P, (t, 0, t))
    S = B**2*F**2+P/2
    D0, S0 = D.subs(t, 1)+J, B**2-c0/2
    m = 2*k*q
    cross = cancel(D0-D+x*(S0+S)-2*(1-F-B*x*(1+F)/2)**2/x)
    gap = cancel((K*t**2-2*D-4*S+m*(1-s*x)*F)/t**2)
    for f in (cross, gap):
        poly = Poly(f, t, domain='QQ')
        print(poly.clear_denoms()[1].primitive()[1].all_coeffs())
        assert poly.eval(0) > 0 and poly.count_roots(0, 1) == 0
        deg = poly.degree()
        coeff = [sum(poly.nth(j)*R(comb(i, j), comb(deg, j)) for j in range(i+1))
               for i in range(deg+1)]

        def certify(c, left, right):
            if min(c) > R(1, 1000):
                print(left, right, float(min(c)))
                return
            assert right-left > R(1, 1024)
            rows = [c]
            while len(rows[-1]) > 1:
                last = rows[-1]
                rows.append([(a+b)/2 for a, b in zip(last, last[1:])])
            mid = (left+right)/2
            certify([row[0] for row in rows], left, mid)
            certify([row[-1] for row in reversed(rows)], mid, right)
        certify(coeff, R(0), R(1))
    assert c0 <= B**2 and 2*c0 <= m*s+2*K/w
    j0 = 2*D0+4*S0-m
    lower = 1-(j0+k*q**2)/K
    print('D0 S0 j0 lower', D0, S0, j0, float(lower))
    assert D0 == R(-264107, 78750) and S0 == R(52, 25) and j0 == R(-309971, 39375)
    assert j0 < 0 and lower > R('1.643')


def heat():
    x = Q('.4926')
    assert 15*x < exp_sum(Q(2), 18)
    pi0 = 16*atan_inv(5, 9)-4*atan_inv(239, 4)
    E, O = polynomials(x, 8)
    root = Q('1.759')
    assert root**2 < 2*x*pi0 and O > 0
    w = Q('2.8')
    bound = 2/w**2*(E-root*O)*upper(w-x/6)
    print('heat upper', float(bound))
    assert 0 < bound < Q('1.641')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    overlap()
    joint()
    heat()
