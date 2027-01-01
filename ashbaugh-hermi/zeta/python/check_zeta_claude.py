"""Tests of zeta-rate-referee.md and zeta-top.md with separate formulas. Prepared for Lotfi Hermi."""
import mpmath as mp
import sympy as S

mp.mp.dps = 40


def at(q):
    return mp.atanh(q)


def T(v):
    return at(mp.sqrt(6*v))/mp.sqrt(6*v) if v else mp.mpf(1)


def f(v):
    return 1-T(v)-mp.log(1-6*v)/2


def theta(w):
    """tan t - t = (2 sqrt2/3) w^{3/2}, analytic in t^2 at 0, real or imaginary t."""
    c = 2*mp.sqrt(2)/3*mp.mpc(w)**1.5
    return mp.findroot(lambda t: mp.tan(t)-t-c, mp.mpc(mp.sqrt(2)*mp.sqrt(mp.mpc(w))))


def g(w):
    return mp.re(-mp.log(mp.cos(theta(w)))) if w else mp.mpf(0)


# 1. f(v) by its integral, and g(w) from actual Bessel zeros
v = mp.mpf('.03')
assert abs(f(v)+mp.quad(lambda t: mp.log(1-6*v*t*t), [0, 1])/2) < 1e-25
for nu, k in ((60, 5), (200, 30)):
    z = mp.besseljzero(nu, k)/nu
    w = -mp.airyaizero(k)*mp.mpf(2)**(-mp.mpf(1)/3)*mp.mpf(nu)**(-mp.mpf(2)/3)
    assert abs(mp.log(z)-g(w)) < 1/mp.mpf(nu)**2

# 2. straightening: solve v h^3 + w h = f+g near h = 1, test smoothness across W = -3V


def h(v, w):
    return mp.findroot(lambda x: v*x**3+w*x-f(v)-g(w), (mp.mpf(1), mp.mpf('1.01')))


def h0(v):
    return (3*(at(mp.sqrt(6*v))-mp.sqrt(6*v))/mp.sqrt(6*v)**3)**(mp.mpf(1)/3)


for v in (mp.mpf('.01'), mp.mpf('.04')):
    w = -3*v*h0(v)**2
    V, W = v*h0(v)**3, w*h0(v)
    assert abs(f(v)+g(w)-V-W) < 1e-25 and abs(mp.diff(g, w)-h0(v)) < 1e-12
    # double contact in w: V+W agrees to first order, second difference is regular

    def e(s):
        return f(v)+g(w+s)-V-(w+s)*h0(v)
    assert abs(e(mp.mpf('1e-6'))) < 1e-10 and abs(e(mp.mpf('-1e-6'))) < 1e-10
for v, w in ((.01, .02), (.02, .05), (.005, .01), (.01, -.01)):
    assert abs(h(mp.mpf(v), mp.mpf(w))-1) < .05

# 3. Jacobian on the critical curve, by numerical differentiation along w^3/v fixed
for v in (mp.mpf('.02'), mp.mpf('.05')):
    w = -3*v*h0(v)**2

    def phi(s):
        return f(v*mp.exp(s))+g(w*mp.exp(s/3))
    d1, d2 = mp.diff(phi, 0, 1, h=mp.mpf('1e-9')), mp.diff(phi, 0, 2, h=mp.mpf('1e-9'))
    V = (T(v)-1)/2
    lam = mp.sqrt(d2*3/(2*V))
    q2 = 6*v
    r = at(mp.sqrt(q2))
    dVdr = mp.diff(lambda r: (r*mp.coth(r)-1)/2, r)
    dudr = mp.sinh(2*r)/6
    assert abs(d1) < 1e-12
    assert abs(mp.sqrt(v/V)/(1-q2)**1.5/lam-dudr/dVdr) < 1e-10

# 4. top coefficients from the residue formula against zeta-rate.md, and its ODE
a, x = S.symbols('a x')
N = 5
B = sum((-6)**j*S.factorial(j)/S.rf(S.Rational(5, 2), j)*x**j for j in range(N+1))


def top(n):
    y, out = B-1, 0
    for j in range(n+1):
        out += S.expand_func(S.ff(-a-n-1, j))/S.factorial(j)*S.series(S.expand(y**j), x, 0, n+1).removeO().coeff(x, n)
    return S.factor(S.simplify(out))


assert S.simplify(top(1)-S.Rational(12, 5)*(a+2)) == 0
assert S.simplify(top(2)-S.Rational(72, 175)*(a+3)*(7*a+8)) == 0
assert S.simplify(top(4)-S.Rational(864, 336875)*(a+5)*(539*a**3+2079*a**2+2574*a+1024)) == 0

# 5. a complex critical point of V(r) exists and is not a zero of u' or V
z = mp.findroot(lambda z: mp.sinh(z)-z, mp.mpc(2.7, 7.5))
r = z/2
assert abs(mp.im(z)) > 7 and abs(mp.diff(lambda r: r*mp.coth(r), r)) < 1e-20 and abs(mp.sinh(2*r)/6) > 1
print("critical point 2r =", mp.nstr(z, 12), " |V| =", mp.nstr(abs((r*mp.coth(r)-1)/2), 8))
print("PASS")
