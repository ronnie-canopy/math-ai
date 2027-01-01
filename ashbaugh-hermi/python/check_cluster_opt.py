"""Exact scalar checks for the curved spectral cutoff. Run with SymPy."""
from math import comb, factorial, isqrt

from check_moments import Q, atan_inv, exp_sum, polynomials
from sympy import Poly, diff, integrate, symbols
from sympy import Rational as R

t = symbols('t')
w, c, k = R(5, 2), R(199, 500), R(15, 4)
# f'(t) = (60/43) ((3/5) 2t + (2/5) (2t)^2) below 1/2.
f = (36*t**2+32*t**3)/43
g = (60*t-17)/43
h = R(1, 2)


def check_polynomials():
    assert f.subs(t, h) == g.subs(t, h)
    assert diff(f, t).subs(t, h) == diff(g, t) and g.subs(t, 1) == 1
    a, b = 0, 0
    for profile, lo, hi in [(f, 0, h), (g, h, 1)]:
        A = a + 4/w*integrate(diff(profile, t)**2, (t, lo, t))
        G = b + w*integrate(2*profile-profile**2, (t, lo, t))
        gap = k*t*t - (A - 2*profile**2 + 4*profile - 2*G
                       - 2*c*(1-w*(1-t)/2)*profile)
        if lo == 0:
            gap = (gap/t**2).cancel()
        poly = Poly(gap, t, domain='QQ')
        assert poly.eval(lo) > 0 and poly.count_roots(lo, hi) == 0
        for left, right in ([(0, h/2), (h/2, h)] if lo == 0 else [(h, 1)]):
            pp = Poly(poly.as_expr().subs(t, left+(right-left)*t), t)
            n = pp.degree()
            coeff = [sum(pp.nth(j)*R(comb(i, j), comb(n, j)) for j in range(i+1))
                     for i in range(n+1)]
            assert min(coeff) > R(1, 1000)
            print(left, right, min(coeff))
        a, b = A.subs(t, hi), G.subs(t, hi)
    assert a < R(1982, 1000)
    assert 2*k/w > 2
    assert k*R(11, 100) < c+2-a
    print('A(1)', a, 'counting margin', c+2-a-k*R(11, 100))


def check_heat():
    # The eighth or higher even Taylor polynomial is an upper bound.
    x = Q('.84736')
    assert 4*Q('2.18')*x < exp_sum(Q(2), 16)
    assert Q('.398')*(exp_sum(Q(3), 20)+2*Q(3**21, factorial(21))) < 8
    pi0 = 16*atan_inv(5, 9)-4*atan_inv(239, 4)
    E, O = polynomials(x, 8)
    root = Q(isqrt(int(2*x*pi0*10**20)), 10**10)
    assert root**2 < 2*x*pi0 and O > 0
    z = Q(5, 2)-x/6
    bound = Q(8, 25)*(E-root*O)*(exp_sum(z, 18)+2*z**19/factorial(19))
    assert 0 < bound < Q('1.1095')
    print('heat comparison', float(bound))


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    check_polynomials()
    check_heat()


def interval_test():
    """Independent finite-level sum check using interval sine modes."""
    from math import pi
    for length in (7, 19, 51):
        p = .5

        def value(x):
            u = max(0., min(1., 1-x/2.5))
            return (36*u**2+32*u**3)/43 if u <= .5 else (60*u-17)/43
        count = int(length*3**.5/pi)
        xs = [(i*pi/length)**2-p for i in range(1, count+1)]
        fs = list(map(value, xs))
        trk = sum(max(-x, 0) for x in xs)
        row = sum((p+x)*f for x, f in zip(xs, fs) if x > 0)
        energy = sum(f*f*(p+x) for f, x in zip(fs, xs))
        # Exact position second moment on [0,length] closes the omitted rows.
        pos = 2*sum(f*f*length**2*(1/3-1/(2*i*i*pi*pi)) for i, f in enumerate(fs, 1))
        W = direct = 0.
        for i, fi in enumerate(fs, 1):
            pos -= 2*fi**2*(length/2)**2
            for j, fj in enumerate(fs, 1):
                if (j-i) % 2:
                    X = -8*length*i*j/(pi*pi*(i*i-j*j)**2)
                    pos -= 2*fi*fj*X**2
                    W += fi*fj*(4*i*j/(length*(i*i-j*j)))**2
            for j in range(i+1, 30001, 2):
                fj = fs[j-1] if j <= count else 0.
                X = -8*length*i*j/(pi*pi*(i*i-j*j)**2)
                grad = -((j*j-i*i)*pi**2/length**2)*X/2
                direct += 2*((fi-fj)*X+(fi+fj)*grad)**2
        exact = pos+2*energy+2*W-2*sum(f*f for f in fs)
        assert abs(direct-exact) < .001*exact
        residual = 0.
        for x in xs:
            if x <= 0:
                continue
            u = 1-x/2.5
            # Composite midpoint rule for the tail primitive.
            residual += 2.5*u*sum(value(2.5*(1-u*(i+.5)/5000)) *
                                (2-value(2.5*(1-u*(i+.5)/5000))) for i in range(5000))/5000
        assert W <= p*trk+2*row-p*residual
        print('interval length, direct norm squared, trace identity', length, direct, exact)


if __name__ == '__main__':
    interval_test()
