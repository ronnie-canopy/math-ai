"""Scalar inequalities in Section 8 of polya-low-eigenvalues.tex, for k <= (15d/4)^(d/2).

Written from the formulas in the paper, independently of check_shifted_overlap.py.
Polynomials are exact (SymPy). Real numbers are enclosed in ball arithmetic (Arb).
Run without -O so that assertions are active.
"""
from fractions import Fraction

from flint import arb, ctx
from sympy import Poly, cancel, diff, expand, integrate, symbols
from sympy import Rational as R

ctx.prec = 120
t, v = symbols('t v')
W, s, q, K = R(14, 5), R(5, 9), R(6, 5), R(847, 250)
c, kappa, D0, S0 = R(96, 25), R(494, 125), R(-264107, 78750), R(52, 25)


def ball(x):
    x = R(x)
    return arb(int(x.p))/int(x.q)


def positive(p, cuts):
    """Positive coefficients after t = (a+b v)/(1+v) on each piece."""
    a_ = Poly(p, t).all_coeffs()[::-1]
    n = len(a_)-1
    for a, b in zip(cuts, cuts[1:]):
        g = Poly(expand(sum(z*(a+b*v)**i*(1+v)**(n-i) for i, z in enumerate(a_))), v)
        assert g.degree() == n and min(g.all_coeffs()) > 0
    assert Poly(p, t).count_roots(0, 1) == 0


def pair():
    y = W*(1-t)                                  # so d/dy = -(1/W) d/dt
    F = t**5
    a = 4/W*integrate(diff(F, t)**2, (t, 0, t))
    U = R(361, 500)*t**2+R(28, 5)*t**3-R(29, 10)*t**4
    WW = -W*integrate(U, (t, 0, t))
    D = R(125, 63)*t**9-4*t**10+R(203, 125)*t**5-R(98, 25)*t**4-R(2527, 3750)*t**3
    S = 4*t**10-R(29, 20)*t**4+R(14, 5)*t**3+R(361, 1000)*t**2
    assert expand(a-R(250, 63)*t**9) == 0
    assert expand(D-(a/2-4*F**2+WW)) == 0 and expand(S-(4*F**2+U/2)) == 0
    assert D0 == a.subs(t, 1)/2-4+WW.subs(t, 1)+R(204, 125) and S0 == 4-c/2
    U2 = diff(U, t, 2)
    assert diff(U2, t, 2) < 0 and U2.subs(t, 0) > 0 and U2.subs(t, 1) > 0 and c < 4
    lam = cancel(157500*(D0-D+y*(S0+S)-2*(1-F-y*(1+F))**2/y))
    p1 = [24566, -147780, 46701, 1069233, -1369350, -1267830, 1876500, 112500,
          112500, -200000, 882000, -882000]
    assert expand(lam-sum(z*t**i for i, z in enumerate(p1))) == 0
    positive(lam, [R(0), R(2, 5), R(3, 5), R(1)])
    J = 2*D+4*S-2*kappa*q*(1-s*y)*F
    gap = cancel(157500*(K*t**2-J)/t**2)
    p2 = [306180, -1551732, 2148300, -1341480, 2323776, 0, 0, -625000, -1260000]
    assert expand(gap-sum(z*t**i for i, z in enumerate(p2))) == 0
    positive(gap, [R(0), R(7, 20), R(2, 5), R(1)])
    J0 = 2*D0+4*S0-2*kappa*q
    assert J0 == R(-309971, 39375) and 2*c-2*kappa*q*s < 2*K/W
    lower = 1-(J0+kappa*q**2)/K
    assert lower > R(1643, 1000)
    print('pair inequality and counting passed, r >', float(lower))


def test_operator():
    # chi' - chi = 1 - s y with chi = 1 - e^{-u} - 5u/9, u = 13/5 - y
    u, e = symbols('u e')                        # e stands for e^{-u}
    assert expand((-e+R(5, 9))-(1-e-R(5, 9)*u)-(1-s*(R(13, 5)-u))) == 0
    assert 1-s*R(13, 5) < 0
    g0, r = ball(R(24814, 100000)), ball(R(99, 100))
    assert g0 < arb(1).exp()/arb(120).sqrt()
    # I_j = int (1-v^2)^-j, L_j = int (1-v^2)^-j/(9-8v^2) over [0, r]
    root8 = arb(8).sqrt()
    I = [r, r.atanh()]
    for j in (2, 3):
        I.append((r/(1-r*r)**(j-1)+(2*j-3)*I[-1])/(2*j-2))
    L = [(r*root8/3).atanh()/(3*root8)]
    for j in (1, 2, 3):
        L.append(I[j]-8*L[-1])
    # (9-5v^2)/(9-8v^2) = 5/8 + (27/8)/(9-8v^2)
    assert cancel((9-5*v**2)/(9-8*v**2)-R(5, 8)-R(27, 8)/(9-8*v**2)) == 0
    M = [arb(5)/8*i+arb(27)/8*l for i, l in zip(I, L)]
    inner = M[0]-g0**2*M[1]/3+g0**4*M[2]/10-g0**6*M[3]/42
    pi = arb.pi()
    N = 32*ball(R(13, 5)).exp()/(81*pi)*(19*pi/64-2*g0/pi.sqrt()*inner)
    assert N < ball(R(10119, 10000)) and R(10119, 10000) < 4/kappa
    print('test operator passed, N <', N.str(8), ' 4/kappa =', float(4/kappa))


def heat():
    # K_j and E A^j from Janson (6), (7); parity separates powers of sqrt(pi)
    k = [Fraction(-1, 2)]
    for j in range(1, 9):
        k.append(Fraction(3*j-4, 4)*k[-1]+sum(k[i]*k[j-i] for i in range(1, j)))
    x = ball(R(4926, 10000))
    pi = arb.pi()
    direct = arb(1)
    for j in range(1, 9):
        g = (arb(3*j-1)/2).gamma()
        m = 4*pi.sqrt()*arb(2)**(-arb(j)/2)*k[j].numerator/k[j].denominator/g
        direct += (-2*x.sqrt())**j*m             # m = E A^j / j!
    even = [Fraction(1), Fraction(5, 6), Fraction(221, 1512), Fraction(16565, 1297296),
            Fraction(51281261, 70396470144)]
    odd = [Fraction(1, 2), Fraction(5, 32), Fraction(113, 6144), Fraction(3935, 3096576)]

    def val(a):
        return sum((arb(z.numerator)/z.denominator*x**i for i, z in enumerate(a)), arb(0))
    poly = val(even)-(2*pi*x).sqrt()*val(odd)
    assert poly.overlaps(direct) and abs(float((poly-direct).mid())) < 1e-25
    assert 15*x < arb(2).exp()
    w = ball(W)
    bound = 2*w.exp()/w**2*(-x/6).exp()*poly
    assert bound < ball(R(1641, 1000))
    print('heat trace bound passed, r <', bound.str(8))


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    pair()
    test_operator()
    heat()
    print('ALL PASS')
