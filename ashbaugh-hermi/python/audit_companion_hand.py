"""Codex. Independent checks for the spectral powers companion, sections 4 and 5.
Use python-flint and SymPy. No gamma expansion or trapezoidal grid is used.
See notes/codex-companion-hand-review.md for analytic reductions and tail bounds.
"""
import sympy as S
from flint import acb, ctx
from flint import arb as A

if not __debug__:
    raise SystemExit("Assertions must be enabled")
ctx.prec = 130


def multiplier():
    t, r = S.symbols('t r')
    k = S.Rational(7, 15)
    u = 2*t/9
    psi = 1-2/(1+u)+1/(1+4*u)
    theta = 1-t/3+t*t/30
    rho = 1/theta-1-k*t
    # Clear exactly the positive factors from the scalar comparison.
    D = (1+u)*(1+4*u)
    assert S.cancel((1-psi)*D-(1+7*u)) == 0
    poly = S.cancel((rho*(1-psi)-psi/2)*D*9/t*45*(30*theta))
    assert poly == 1080-3135*t+2611*t*t-334*t**3
    assert S.discriminant(poly+334*t**3-334*t**2, t) < 0
    assert all(poly.diff(t).subs(t, x) > 0 for x in (1, 4))
    tail = (1/(theta-t**2*r**5/30)-1)/t
    assert S.cancel((tail.subs(t, 4/(1-r*r))-1)*(8*r*r+9*r+3)
                    - 2*r*r*(r*r+3*r+1)) == 0
    print("Cubic and outer multiplier verified")


def integral(fun, lo, hi):
    tol = A('1e-26')
    z = acb.integral(fun, lo, hi, abs_tol=tol, rel_tol=tol)
    assert z.is_finite() and z.imag.contains(0)
    return z.real


def square():
    def g(v):
        return (-v*v/2).exp()

    def w(v):
        return v*(v*v-1)*g(v)
    # Integrate |v w|, rather than evaluating its antiderivative.
    cost = integral(lambda v, _: -v*w(v), 0, 1)
    assert cost < A('.10835')
    k, c = A(7)/15, A(1)/2
    for u, b, want in [(A(13)/50, A(5)/2, '.004'), (A(0), A(14)/5, '.009')]:
        mass = integral(lambda v, _: -w(v), u, 1)
        high = integral(lambda v, _: w(v), 1, b)
        q = integral(lambda v, _: (v*v-1)*g(v), 1, b)/high
        upper = cost-u**3/3+3*u**5/10
        slack = high-2*mass/k-upper*q/c
        assert slack > A(want)
        print('Split slack', slack)
    for b, times in [(A(1), [(29, '6.74'), (160, '6.92')]),
                    (A(5)/2, [(160, '6.77'), (400, '9.9')]), (A(14)/5, [(400, '7.08')])]:
        p = (1+b*b)*g(b)
        cost_bound = A('.10835') if b == 1 else (A('.26')**3/3 if b < A("2.7") else A(0))
        for s, value in times:
            assert p*((4+12*s*p/(b*g(b))).sqrt()-2)/3-s*cost_bound > A(value)
    pi = A.pi()

    def peak(t):
        return 1/(4*t)-(pi/t).sqrt()/4+A(1)/6+3*(pi*t).sqrt()/64+t/40
    L, a, tau, delta, B = A('5.78'), A('4.4'), A(1)/5, A(10)/3, A('7.9')
    assert L.sqrt().bessel_j(0) > 0 and L/a**2 > tau
    K = (g(2*L/a)/g(L/a))*(2*tau*L).exp()
    cold = 4*(1+K*(peak(tau)-(-L*tau).exp()))
    assert K < 1 and cold < A('4.47') < A('4.56') < B-delta
    assert (B**3-delta**3)/(3*(B-delta)) < L**2
    print('Cold comparison', cold, B-delta)
    theta = A('1.13')
    for s, threshold in [('4.4', '3.13'), ('5', '3.34'), ('29', '3.35')]:
        q = A(s)*(pi/2).sqrt()-4*peak(theta/A(s))/g(theta)
        assert q > A(threshold)
    assert integral(lambda v, _: g(v/5), 0, delta) < A('3.11')


def phase(m, t, slope=False):
    # Integrate the original divided phase integral, including the time
    # derivative when requested. The exponent is generally nonintegral.
    h = A(1).exp()/(6*A.pi())
    assert A('.016') < t and t < A('.02') and 33 <= m <= 34

    def integrand(x, analytic):
        g = 1-(x*x+h).pow(m, analytic=analytic)
        return (t*g).exp()*(g if slope else 1)
    return integral(integrand, 0, A(6)/5)+A(0, '1e-400')


def chords(m, ts, scale, boxes, floor):
    values = []
    for t, (lo, hi) in zip(ts, boxes):
        diff = (phase(A(m), A(t))-1)*scale
        assert A(lo) < diff < A(hi)
        values.append(diff)
    a, b, c = values
    assert a > b and c > b and 2*b-max(a, c) > A(floor)
    print('m', m, 'lower margin by chords', (2*b-max(a, c))/scale)


def crossing():
    # The two extra four-correction lower tests for a hand location
    # of the minimum. Use the gamma integral independently of the
    # log-gamma series in the companion checker.
    h = A(1).exp()/(6*A.pi())
    assert A('.144') < h < A('.145')
    m = A('33.386')
    for t, threshold in [('.016', '3e-5'), ('.018', '7e-6')]:
        t = A(t)

        def term(j):
            b = (2*j-1)/(2*m)
            return h**j*t**b*(1-b).gamma()
        low = (term(0)-term(1)/2-term(2)/8-term(3)/16
               - 5*term(4)/128-35*term(5)/128)*t.exp()
        assert low > 1+A(threshold)
        print('Coarse endpoint', t, 'surplus above one', low-1)
    assert A('.985')**2+h > A('1.114') and A('1.005')**2+h < A('1.1551')
    assert A('1.114').log() > A('.1')
    assert A('.016')*A('1.114')**33 > A('.5')
    assert A('.018')*A('1.1551')**34 < A('2.5')
    for r in [A('.5'), A('2.5')]:
        assert r*(-r).exp() > A('.2')
    assert A('.018')*A('.018').exp()/(33*A(1).exp()) < A('.00021')
    assert A('.00021')-A('.02')*A('.1')*A('.2')+A('1e-199') < -A('.00018')
    print('Power derivative strictly negative on the rectangle')


def interval():
    assert A('1.5')**33 > 600000
    assert (-A(500)).exp()/(1-(-A(500)).exp()) < A('1e-200')
    assert 1 < A('1.186')**35/(35*A('1.02')) < 11
    chords('33', ['.0165', '.0175', '.0185'], 10**4,
           [('7.19', '7.31'), ('6.95', '7.07'), ('7.27', '7.39')], '6')
    chords('33.385', ['.01711', '.01721', '.01731'], 10**6,
           [('1.84', '2.01'), ('1.53', '1.70'), ('1.80', '1.97')], '1')
    chords('33.38592911638', ['.017212839', '.017212844', '.017212849'], 10**15,
           [('3.19', '3.22'), ('2.54', '2.57'), ('3.33', '3.36')], '1.72')
    for m, t, loss in [('34', '.017', '.001'), ('33.386', '.017213', '1e-7'),
                     ('33.38592911639', '.017212844', '1.55e-14')]:
        assert phase(A(m), A(t)) < 1-A(loss)
    # The absolute m derivative of the integrated slope over [0,1.2]
    # is bounded by 150, uniformly on the critical rectangle.
    assert A('1.2')*2*A('.02').exp()/A('.017')*(A('1.02')/A(1).exp()+4/A(2).exp()) < 150
    mid = A('33.385929116385')
    left = phase(mid, A('.0172128437'), True)
    right = phase(mid, A('.0172128438'), True)
    print('Time slopes at midpoint power', left, right)
    assert left < -A('3e-9') and right > A('2.7e-9')
    assert 150*A('5e-12')+A('1e-199') < A('1e-9')


if __name__ == '__main__':
    multiplier()
    square()
    interval()
    crossing()
    print('PASS')
