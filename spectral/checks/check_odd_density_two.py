"""#297, notes/odd-density-two.md. Rigorous Arb upper sums for the full
real frequency axis. The derivative allowance covers whole cells, unlike
midpoint sampling. Check the operator ball separately on noncommuting
matrices and compare periodic and constant Green diagonals at r = 2.
"""
from fractions import Fraction as Q

import numpy as np
from check_odd_uniform_density import diagonal
from flint import acb, arb, ctx


def upper(n):
    # Integrate -2 to 2, folding both signs onto the nonnegative axis.
    pi = arb.pi()
    alpha = (-1)**(n//2+1)*(pi/(2*n)).sin()
    delta = arb(1)/2-arb(2)**(-n)
    assert (sum(arb(2)**(-m) for m in range(2, n+1))-delta).contains(0)
    steps = 128*n
    h = arb(1)/steps
    total = arb(0)
    for i in range(2*steps):
        end = (i+1)*h
        rho2 = alpha**2+end**2
        z = acb(alpha, end-h/2)
        val = acb(0, 1)*z**n
        err = n*h/2*rho2**(n//2)
        a = 2*rho2
        if abs(a-1) > arb(1)/100:
            series = (a**(n-1)-1)/(a-1)
        else:
            series = sum(a**j for j in range(n-1))
        w2 = delta*series/2**n
        w = w2.sqrt()
        bad = (val.imag+err).upper()
        bad = (bad+abs(bad))/2
        for sign in (-1, 1):
            low = abs(val-sign)-err
            assert low > w
            total += (w+bad*w2/low**2)/(low**2-w2)
    tails = arb(2)/(n+1)/2**(n+1)
    bound = (total*h+tails)*n/pi
    assert bound < arb(19)/20, (n, bound)
    return bound


def large():
    r = Q(9, 10)
    assert 1/(8*(1-1/(2*r*r))) < Q(33, 100) < Q(58, 100)**2
    assert Q(61, 60)*r < 1
    assert 1/(1-(Q(3, 100)/r)**2) < Q(101, 100)**2
    assert Q(2, 61) < Q(1, 20)
    assert Q(95, 100)-Q(33, 100)*Q(2, 59) > Q(93, 100)
    low = 2*r*61*Q(58, 100)*r**59*Q(102, 100)/3
    assert low < Q(1, 20)
    assert Q(58, 100)*Q(101, 100)/r < Q(9, 10)*Q(75, 100)
    assert Q(93, 100)*Q(62, 100) > Q(75, 100)**2


def ball():
    rng = np.random.default_rng(297)
    for _ in range(20):
        t = np.diag(.8*rng.random(6)*np.exp(2j*np.pi*rng.random(6)))
        y = rng.standard_normal((6, 6))+1j*rng.standard_normal((6, 6))
        y /= np.linalg.norm(y, 2)
        z = y@np.linalg.inv(np.eye(6)+t@y)
        d = np.diag(np.sqrt(1-abs(t.diagonal())**2))
        assert np.linalg.norm(d@z@d+t.conj().T, 2) <= 1+1e-12


def main():
    ctx.prec = 112
    large()
    ball()
    for n in (3, 5, 9, 17):
        for sign in (-1, 1):
            for variable in (False, True):
                assert diagonal(n, sign, .3, variable, r=2).imag > 1/40
    bounds = [(float(upper(n)), n) for n in range(3, 61, 2)]
    print("largest upper bound and order", max(bounds))
    print("ALL PASS")


if __name__ == "__main__":
    main()
