"""#217. Exact impulse boundary, real limit and tests on scalar products.

Check the sharp product identity symbolically, including the v=0 boundary.
Test arbitrary complex shears and smooth nonconstant flows against the
necessary inequality. The regular sign test needs a folded phase.
Numerical slack tolerance 2e-8 at scale one.
"""
import numpy as np
import sympy as sp
from lax3 import monodromy


def exact():
    a, x, v, d, F, A, B = sp.symbols("a x v d F A B", positive=True)
    L = a+x
    D = L+a*x*v/2
    R, Y = D**2/2, a*a*x*x*d/4
    P = F*D*R/(R**2+Y**2)
    Q = 2*F-L*P
    C = R+sp.I*Y
    for b in (a, x):
        assert sp.cancel(F*sp.re(sp.diff(C, b)*sp.conjugate(C))/(R**2+Y**2)-P-Q/b) == 0
    p, q = sp.symbols("p q")
    assert sp.cancel((L*(p+q/a)-(L*p+q))*(L*(p+q/x)-(L*p+q))-q**2) == 0
    assert sp.factor((L*A-2*F)*(L*B-2*F)-(2*F-L)**2-L*(L*(A*B-1)-2*F*(A+B-2))) == 0
    assert sp.cancel(P.subs({d: 0, F: D/2})-1) == 0
    t = sp.symbols("t")
    assert sp.expand(4*sp.cos(t)**3-3*sp.cos(t)-sp.expand_trig(sp.cos(3*t))) == 0


def free(x):
    return np.array([[1, x, x*x/2], [0, 1, x], [0, 0, 1]], complex)


def jump(z, d):
    return np.array([[1, 0, 0], [z, 1, 0], [abs(z)**2/2+1j*d, z.conjugate(), 1]])


def test(T, equality=False):
    C = T[0, 2]
    if C.real < .5-1e-12:
        assert not equality
        return 0
    F = np.sqrt(abs(C)/2)
    A, B = F*(T[[0, 1], [1, 2]]/C).real
    P = F*np.sqrt(2*C.real)*C.real/abs(C)**2
    Q = 2*F-P
    gap = (A-2*F)*(B-2*F)-Q**2
    assert min(A-2*F, B-2*F, gap) >= -2e-8
    if equality:
        assert abs(gap) < 2e-8
    return 1


def covariance(d, c, scale):
    def zero(t):
        return 0.

    def h(t):
        return 1+d*t*(1-t)

    def f(t):
        return scale*t/(1+(scale-1)*t)

    def speed(t):
        return scale/(1+(scale-1)*t)**2

    T = monodromy(0, 0, (zero, zero, lambda t: -c/h(t)**3, zero))
    S = monodromy(0, 0, (zero, zero, lambda t: -c*(speed(t)/h(f(t)))**3, zero))
    assert abs(T[0, 1]-T[1, 2]) < 2e-8
    C = T[0, 2]
    assert abs(C-S[0, 2]) < 2e-8
    for i, j, factor in [(0, 1, scale), (1, 2, 1/scale)]:
        assert abs(S[i, j]/C-2-factor*(T[i, j]/C-2)) < 2e-8


def main():
    exact()
    for d, c, scale in [(-2., 17., .7), (1., -32., 1.8), (4., 90., .3)]:
        covariance(d, c, scale)
    rng = np.random.default_rng(217)
    count = 0
    for _ in range(400):
        a = rng.uniform(.1, .9)
        d = rng.uniform(-50, 50)
        for v in (0., rng.uniform(0, 4)):
            test(free(1-a)@jump(v, d)@free(a), True)
        ts = np.sort(rng.random(4))
        T = free(ts[0])
        for length in np.diff(np.r_[ts, 1.]):
            T = free(length)@jump(rng.random()+1j*rng.normal(), rng.normal()*8)@T
        count += test(T)
    assert count > 100

    def zero(x):
        return 0.0

    for sign in (-1, 1):
        pot = (zero, zero, lambda x, sign=sign: -sign*(20+np.sin(13*x)), zero)
        C = monodromy(0, 0, pot)[0, 2]
        assert C.real < .5 and sign*C.imag > 0
    print(count, "random products in the impulse region")
    print("ALL PASS")


if __name__ == "__main__":
    main()
