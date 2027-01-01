"""Scalar inequalities behind the range k <= (9d/2)^(d/2) in polya-low-eigenvalues.tex.

The argument uses the first Riesz mean in place of the second. Polynomials are exact (SymPy).
Real numbers are enclosed in ball arithmetic (Arb). Run without -O so that assertions are active.
"""
from flint import acb, arb, ctx
from sympy import Poly, cancel, diff, expand, integrate, symbols
from sympy import Rational as R

ctx.prec = 120
t, v, z = symbols('t v z')
W, s, T, A, D0 = R(19, 8), R(1, 2), R(11, 4), R(43, 10), R(-78, 25)
KINKS = [(R(279, 100), R(9, 10)), (R(47, 100), R(21, 10)), (R(11, 25), W)]


def ball(x):
    x = R(x)
    return arb(int(x.p))/int(x.q)


def positive(p, cuts):
    """Positive coefficients after t = (a+b v)/(1+v) on each piece, so p > 0 on (cuts[0], cuts[-1])."""
    a_ = Poly(p, t).all_coeffs()[::-1]
    n = len(a_)-1
    for a, b in zip(cuts, cuts[1:]):
        g = Poly(expand(sum(c*(a+b*v)**i*(1+v)**(n-i) for i, c in enumerate(a_))), v).all_coeffs()
        assert len(g) == n+1 and min(g) > 0, (a, b, [float(c) for c in g])


def polynomials():
    x = W*(1-t)                                   # d/dx = -(1/W) d/dt
    F = t**4
    U = (t+16*t**2)/5
    a = 4/W*integrate(diff(F, t)**2, (t, 0, t))
    D = expand(a/2-4*F**2-W*integrate(U, (t, 0, t)))
    S = expand(4*F**2+U/2)
    print('D =', D, '  S =', S)
    pair = cancel(D0-D+x*(2+S)-2*(1-F-x*(1+F))**2/x)
    assert Poly(pair, t).degree() <= 12
    positive(pair, [R(0), R(1, 5), R(2, 5), R(1, 2), R(3, 5), R(7, 10), R(4, 5), R(1)])
    J = 2*D+4*S-2*A*(1-s*x)*F
    # The majorant is sum c (v - x)_+; its breakpoints in t are 1 - v/W.
    ends = [R(0)]+[1-u/W for _, u in KINKS[1::-1]]+[R(1)]
    assert ends == [0, R(11, 95), R(59, 95), 1]
    for i, (lo, hi) in enumerate(zip(ends, ends[1:])):
        gap = expand(sum(c*(u-x) for c, u in KINKS[2-i:])-J)
        if i == 0:
            gap = cancel(gap/t)
        cuts = [lo+(hi-lo)*R(j, 6) for j in range(7)]
        positive(gap, cuts)
    J0 = 2*D0+8-2*A
    assert sum(c for c, _ in KINKS) == 8-2*A*s      # the slopes agree on x <= 0
    eta = sum(c*u for c, u in KINKS)-J0
    print('polynomials passed, J(0) =', J0, ' eta =', eta, float(eta))
    return eta


def norm():
    # chi = b(1-e^{-u})-su, u = T-y, and chi' - chi = 1 - s y
    b = s-1+s*T
    assert b == R(7, 8) and 1-s*T < 0
    assert cancel(b*(1/z-1/(z+1))-s/z**2-(3*z-4)/(8*z**2*(z+1))) == 0
    g, pi = arb(1).exp()/12, arb.pi()

    def f(h, _):
        c = h.cos()
        return c*c*(9+16*c*c)/(1+8*c*c)*(acb(g)/c).erfc()
    top = arb(31)/20
    val = acb.integral(f, acb(0), acb(top)).real
    rest = (pi/2-top)*9*(pi/2-top)**2               # cos h <= pi/2-h, and 9+16c^2 <= 9(1+8c^2)
    N = ball(T).exp()/(8*pi)*(val+rest)
    print('N <', N.str(8))
    assert N < ball(R(5181, 5000))
    return ball(R(5181, 5000))


def theta():
    from fractions import Fraction as Q
    x = ball(R(4105, 10000))
    assert 18*x < arb(2).exp()
    even = [Q(1), Q(5, 6), Q(221, 1512), Q(16565, 1297296), Q(51281261, 70396470144)]
    odd = [Q(1, 2), Q(5, 32), Q(113, 6144), Q(3935, 3096576)]

    def val(a):
        return sum((arb(c.numerator)/c.denominator*x**i for i, c in enumerate(a)), arb(0))
    th = (-x/6).exp()*(val(even)-(2*arb.pi()*x).sqrt()*val(odd))
    print('Theta <', th.str(8))
    assert th < ball(R(42631, 100000))
    return ball(R(42631, 100000))


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    eta, N, th = ball(polynomials()), norm(), theta()
    left = th*sum((ball(c)*ball(u).exp() for c, u in KINKS), arb(0))+ball(A)**2*N/4
    print('needed: ', left.str(8), '<', eta.str(8))
    assert left < ball(R(1138, 100)) < eta
    print('ALL PASS')
