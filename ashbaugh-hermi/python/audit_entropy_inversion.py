"""Codex. Rational Laurent coefficients and independent sine integrals."""
from fractions import Fraction as Q

import mpmath as mp


def coefficient(n):
    # Coefficient of x^(n+1) in exp(-n sum x^k/(k(2k+1))).
    p = [Q(1)]
    for j in range(1, n+2):
        p.append(-Q(n, j)*sum(p[j-k]/(2*k+1) for k in range(1, j+1)))
    return -p[-1]/n


def value(q):
    return mp.mpf(q.numerator)/q.denominator


def sine_integral(n):
    def kernel(v):
        if v == 0 or v == 1:
            return mp.mpf(0)
        m = ((2-v)*mp.log(2-v) + v*mp.log(v) - 2)
        return 2*(1-v)*mp.exp(n*m)*mp.sinpi(n*v)
    return mp.quad(kernel, [mp.mpf(i)/n for i in range(n+1)])/(mp.pi*n)


def run():
    mp.mp.dps = 55
    c = [coefficient(n) for n in range(1, 41)]
    assert c[:2] == [Q(2, 45), Q(16, 2835)]
    assert min(c) > 0
    for n in range(1, 9):
        err = abs(sine_integral(n)/value(c[n-1])-1)
        assert err < mp.mpf('1e-45')
        print(n, c[n-1], 'relative discrepancy', mp.nstr(err, 3))
    w0 = 4/mp.e**2
    a = [value(q)/w0**n for n, q in enumerate(c, 1)]
    for N in (1, 2, 5, 10, 20, 40):
        mass = mp.mpf(2)/3-w0-sum(a[:N])
        moment = w0-sum(n*v for n, v in enumerate(a[:N], 1))
        assert 0 < (N+1)*mass < moment
        for t in map(mp.mpf, ('0', '.00001', '.01', '.1', '1', '10', '100')):
            s = (t+1)*mp.log1p(t)-(t*mp.log(t) if t else 0)
            r = mp.exp(-2*s)
            approx = w0/r+mp.mpf(1)/3+sum(v*r**n for n, v in enumerate(a[:N], 1))
            gap = (2*t+1)**2-approx
            assert -mp.mpf('1e-45') < gap <= mass*r**(N+1)+mp.mpf('1e-45')
        print('N', N, 'endpoint remainder', mp.nstr(mass, 10))
    print('PASS')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Assertions required')
    run()
