"""Section 3 of the heat trace paper. Run without -O.

certify_table checks the reflection rates for d = 2,...,14 with fractions.
check_slices supplies floating-point diagnostics only."""
import math
from fractions import Fraction

import mpmath as mp


def certify_table():
    """Rational lower bounds. Use 3.14159 < pi < 3.14160 and e < 2.71829."""
    F = Fraction
    pi_lo, pi_hi, e_hi = F(314159, 100000), F(314160, 100000), F(271829, 100000)
    S = F(11, 80)
    volumes = [F(1), F(2)]
    targets = [693, 955, 1182, 1316, 1431, 1531, 1620, 1700, 1772,
               1838, 1899, 1956, 2008]
    for d, cents in enumerate(targets, 2):
        volumes.append(2*pi_lo*volumes[d-2]/d)
        lo, hi = F(0), F(4)
        assert hi**d > volumes[d]**2
        for _ in range(40):
            mid = (hi+lo)/2
            if mid**d <= volumes[d]**2:
                lo = mid
            else:
                hi = mid
        M_hi = 2/(lo*(d+1)*(d+2))
        L_lo = (F(d*d, 4)+2*d)*lo
        assert S >= 2*M_hi
        x = F(1, 2)+S/M_hi
        z = (x-1)/(x+1)
        assert 0 < z < 1
        log_lo = 2*sum(z**j/j for j in range(1, 201, 2))
        shift = min(1/(e_hi*M_hi), log_lo/S, L_lo-d/(2*S))
        if not shift > F(cents, 100) > pi_hi*e_hi*d/6:
            raise ArithmeticError((d, float(shift)))
    print("Rational table verified for dimensions 2 through 14")


def check_slices():
    mp.mp.dps = 50
    T = mp.e / (4 * mp.pi)
    ratio = Fraction(32**2 * 3**3 * 5**2, 7**7)
    assert ratio < Fraction(21, 25)
    C = (2 + mp.log(mp.mpf(ratio.denominator) / ratio.numerator)) / (10*T)

    def young(a, t):
        return a*mp.log(4*a/(mp.pi*t)) - (1+a)*mp.log1p(a) + (1-a)*mp.log1p(-a)

    def log_B(p):
        dual = p / (p-1)
        return (mp.log(p)/p - mp.log(dual)/dual)/2

    def optimal(t):
        b = mp.pi*mp.e*t/4
        return 2*b/(1+mp.sqrt(1+4*b*b))

    for i in range(101):
        t = T * mp.power(10, -mp.mpf(i)/10)
        a = mp.mpf(2)*t/(5*T)
        p, q = 2/(1+a), 1/(1-a)
        value = 2*log_B(p)+log_B(q)-(a*mp.log(mp.pi*t)+mp.log(q)/q)/2
        assert abs(value-young(a, t)/2) < mp.mpf('1e-43')
        assert young(optimal(t), t)/2 <= value + mp.mpf('1e-43')
        assert value <= -C*t + mp.mpf('1e-43')
    print("Young coefficient, chord and optimized cutoff", float(C), float(-young(optimal(T), T)/(2*T)))
    # Three equal time steps. Compare the expanded logarithm in Section 3
    # with the sharp Young constants and the free kernel norm directly.
    for i in range(1, 501):
        t = T*i/500
        a = 8*mp.pi*mp.e*t/27
        p, q = 3/(1+a), 1/(1-a/3)
        kernel = -((1-1/q)*mp.log(4*mp.pi*t/9) + mp.log(q)/q)/2
        direct = 6*(log_B(p) + log_B(q) - log_B(mp.mpf(3)) + kernel)
        expanded = (a*mp.log(27*a/(8*mp.pi*t)) - (1+a)*mp.log1p(a)
                    + (2-a)*mp.log1p(-a/2))
        assert abs(direct-expanded) < mp.mpf('1e-43')
        assert direct < -a
    print("Three-step Young diagnostic passed at 500 times")
    print("d, reflection rate, main exponential rate, ground energy upper limit on rate")
    for d in (2, 3, 4, 5, 10, 64, 633, 634, 1000):
        R = mp.gamma(1+mp.mpf(d)/2)**(1/mp.mpf(d))/mp.sqrt(mp.pi)
        M = 2*R**2/((d+1)*(d+2))
        rate = 2*mp.exp(-2*M/T)/T
        assert rate > 9/mp.sqrt(mp.e)
        for i in range(9):
            t = T/10**i
            scale = mp.sqrt(t)/R
            D = d*scale*mp.quad(lambda u: mp.exp(-u*u)*(1-u*scale)**(d-1),
                                 [0, min(12, 1/scale)])
            assert D >= mp.exp(-M/T)*mp.sqrt(t/T) >= -mp.expm1(-rate*t)
        lam = (mp.besseljzero(mp.mpf(d)/2-1, 1)/R)**2 if d <= 10 else None
        if lam is not None:
            assert lam > max(rate, C*d)
        print(d, float(rate), float(mp.pi*mp.e*d/6), float(lam) if lam else '-')
    assert math.ceil(20*float(T)/(1-3*float(T))) == 13


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    certify_table()
    check_slices()
