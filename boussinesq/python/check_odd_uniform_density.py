"""Uniform diagonal estimate #295. Certify constants, sample the free symbol
and compare scaled periodic Green jumps with the free value and constant
dispersion derivative. The central multiplier belongs to the right space
only for odd k. Sampling cannot establish uniform nonvanishing.
"""
from fractions import Fraction as Q
from math import comb

import numpy as np
from flint import arb, ctx
from scipy.integrate import solve_ivp
from scipy.optimize import brentq


def constants():
    ctx.prec = 128
    pi = arb.pi()
    # VII.2.2(iii) as shortened. Bound 2 pi n J at n=3 and then n>=5.
    assert (arb(16)/9*3+2)*arb(3).sqrt() < 13
    assert (pi/10).sin() < arb(31)/100
    assert 1/(1-Q(62, 100)**2) < Q(13, 10)**2
    assert 1/(1-Q(31, 100)**2) < Q(11, 10)**2
    assert Q(16, 9)*(Q(5, 8)+Q(26, 10)*Q(5, 4)) < 7
    assert Q(22, 10)*Q(5, 4) < 3
    assert 2*arb(6)/5*13/pi < 10
    assert Q(6, 5)**9 > 5
    assert pi/15 < arb(1)/4 and (arb(16)/15).sqrt() < arb(10)/9
    assert arb(3)/2 * 5/6 > pi/3
    assert Q(6, 5)*Q(10, 9) == Q(4, 3)
    assert Q(3, 4) > Q(4, 5)**2
    assert Q(9, 8) < Q(11, 10)**2
    assert 18*Q(3, 4)**8 <= 2
    assert 2 + Q(11, 5)*Q(81, 40) < Q(13, 2)
    assert Q(13, 2)*Q(25, 16)*Q(1, 5)/(2*(1-Q(5, 4)*Q(1, 5))) == Q(65, 48)
    assert 65/(48*pi) < arb(7)/16
    assert arb(5)/2*(pi/5).sin() > arb(8)/6
    for n in range(9, 102, 2):
        assert 2*n*Q(3, 4)**(n-1) <= 2
        y = np.linspace(-2, 2, 20001)
        z = np.sin(np.pi/n)/2+1j*y
        g = 1j*z**n-1
        assert np.min(abs(g)/np.maximum(1, abs(z)**n)) > 4/5
        weight = np.maximum(.75, abs(z))**(n-2)
        assert n*np.trapezoid(weight/abs(g)**2, y) < 13/2*25/16


def diagonal(n, sign, phase, variable, free=False, r=3):
    # H = i d^n + i(q d^m + d^m q)/2 + p, m = n-2. All coefficients <= 1.
    m = n-2
    amp = min(.6, 1/max(comb(m, j)*(2*np.pi)**(j-m) for j in range(m+1)))*(2*np.pi)**(-m) if variable else 0
    assert all(amp*comb(m, j)*(2*np.pi)**j/2 <= .501 for j in range(1, m+1))
    q = 0 if free else .8
    mat = np.diag(np.full(n-1, r, dtype=complex), 1)
    mat[-1, 0] = -1j*sign*r
    mat[-1, m] = -q/r
    freq = 2*np.pi
    coeff = np.array([comb(m, j)*(1j*freq)**j/r**(j+1) for j in range(m+1)])
    coeff[0] *= 2

    def rhs(x, flat):
        a = mat.copy()
        wave = np.exp(1j*(freq*x+phase))
        a[-1, m::-1] -= amp*(wave*coeff).real/2
        if variable:
            a[-1, 0] += 1j*.4*wave.imag/r**(n-1)
        return (a@flat.reshape(n, n)).ravel()

    sol = solve_ivp(rhs, (0, 1), np.eye(n, dtype=complex).ravel(),
                    method="DOP853", rtol=1e-12, atol=1e-14)
    assert sol.success
    vals, basis = np.linalg.eig(sol.y[:, -1].reshape(n, n))
    k = n//2
    order = np.argsort(abs(vals))
    assert abs(abs(vals[order[k]])-1) < 1e-10
    idx = order[:k+k % 2]
    jump = -1j*n*(basis[:, idx]@np.linalg.inv(basis)[idx, :])[0, -1]
    if not variable:
        orientation = (-1)**(k+1)
        root = brentq(lambda x: orientation*(x**n-q*x**m)-sign*r**n, -5, 5)
        exact = .5*n*r**(n-1)/abs(n*root**(n-1)-m*q*root**(m-1))
        assert abs(jump.imag-exact) < 1e-9
    return jump


def main():
    constants()
    for n in (3, 5, 7, 9, 11, 17):
        for sign in (-1, 1):
            base = diagonal(n, sign, 0, False, free=True)
            values = [diagonal(n, sign, 0, False)]
            values.extend(diagonal(n, sign, t, True) for t in (0, 1, 2))
            err = max(abs(v-base) for v in values)
            assert err < 65/(48*np.pi)
            for variable in (True, False):
                value = diagonal(n, sign, .7, variable, r=4)
                assert abs(2*value.imag-1) <= 10/16
            print(n, sign, err)
    print("ALL PASS")


if __name__ == "__main__":
    main()
