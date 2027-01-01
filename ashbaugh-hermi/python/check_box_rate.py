"""Codex. Rational finite checks for Box and Ball, plus ripple diagnostics."""
from fractions import Fraction as F
from math import prod

import mpmath as mp
from check_memory_near_ball import second


def check_row(d, g, r, a, levels, rates, weights, ceilings):
    g, r, a = F(g), F(r), F(a)
    levels, weights = list(map(F, levels)), list(map(F, weights))
    lo, hi = F('3.14159'), F('3.14160')
    volume = {2: lo, 3: 4*lo/3, 4: lo**2/2}[d]
    assert (hi**2/r)**d < volume**2
    X = lo**2/a
    assert X**d > {2: hi, 3: 4*hi/3, 4: hi**2/2}[d]**2
    assert ((12*d/g-X)/(d-1))**(d-1) < volume**2*a/hi**2
    for i, b in enumerate([g, F(d+2), F(12)]+levels):
        term = value = F(1)
        for j in range(1, 32):
            term *= -b/(2*j*(2*j+d))
            value += (2*j+1)*term
        sign = 1 if i == 0 or (i >= 3 and i % 2) else -1
        assert min(sign*value, sign*(value-63*term)) > 0, (d, b)
    lower = g
    for b, u, v, ceiling in zip(levels, rates, weights, ceilings):
        assert b-g < u and 2*(d+2)*(b-d-2)/b/(b-d+1) > v
        total = r
        for m in range(3, 15, 2):
            mass = r*(m*m-1)/m**4
            if d == 2 and m == 3:
                total += mass/2 if u == 26 else mass
            elif a*(m*m-1) < u:
                total += mass
        assert total < F(ceiling) < lower, (total, ceiling, lower)
        lower += v
    assert r*(1+hi**2/8-lo**4/96) < F(ceilings[-1]) < lower


def ripple():
    mp.mp.dps = 45

    def response(m):
        return mp.besseli(m, x)/(m*mp.besseli(m, x)+x*mp.besseli(m+1, x))
    for s in [mp.mpf('.25'), mp.mpf(6), mp.mpc(-3, 4), mp.mpc(-32, -40)]:
        x = mp.sqrt(s)
        a = response(1)
        for k in (3, 4, 7, 16, 40, 100):
            new = (1-a)**2-s*a+sum((m*(1-a)-s*a)**2*response(abs(m))/2
                                    for m in (k, 2-k))
            assert abs(new-2*second(s, k)) < mp.mpf('1e-33')


def residues():
    rates = range(1, 6)
    for eta in (F(0), F(1, 1000)):
        def numerator(s):
            return s**2+eta*(1+s**4+sum(rates)*s**3)
        weights = [numerator(-i)/prod(j-i for j in rates if j != i)
                   for i in rates]
        assert all(w*(-1)**j > 0 for j, w in enumerate(weights))
        assert sum(weights) == eta
        assert sum(i*w for i, w in zip(rates, weights)) == 0
        assert sum(w/i for i, w in zip(rates, weights)) == eta/120
        assert sum(w/3**i for i, w in zip(rates, weights)) < 0


if __name__ == '__main__':
    check_row(2, '3.389', '3.142', '1.8', ['28.5', 73, 138, 221],
              [26, 70, 135, 218], ['.250', '.105', '.056', '.035'],
              ['3.298', '3.574', '3.636', '3.700', '3.831'])
    check_row(3, '4.32', '3.8', '1.8', [36, 85], [32, 81],
              ['.253', '.113'], ['4.176', '4.322', '4.633'])
    check_row(4, '5.27', '4.444', 2, [43], [38],
              ['.258'], ['4.883', '5.418'])
    print('Rational signs and cumulative weights passed')
    residues()
    ripple()
    print('24 real and complex transform comparisons passed')
