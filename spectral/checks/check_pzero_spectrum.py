"""IV, Theorem 5.4 (thm:pzero): point spectra for p = 0.

A  exact: the pair profile, its wave, the determinant 1 + X + X^2/16
B  N pairs: p = 0, integral of q_1, D from the differential equation against the product
C  a new pair far to the left separates: L1 error against the size of alpha
D  constants of sum |E|^(1/3) <= 7000 ||q_1||_1, a direct version of (i). The paper states 8500, from Theorem 5.1
E  smallest cost found: two equal point masses. An upper estimate only, not a proof of optimality
The limit of infinitely many pairs is not tested.
"""
import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp
from scipy.optimize import fsolve

R3 = np.sqrt(3)


def exact():
    y, k = sp.symbols("y kappa", positive=True)          # y = exp(s/2), s = sqrt(3) kappa x
    r = sp.sqrt(3)

    def dx(f):
        return r*k/2*y*sp.diff(f, y)
    ch = (y**2+y**-2)/2
    q = 9*k**2*(1+2*ch)/(2+ch)**2
    a = (r+sp.I)/2                                       # exp(i pi/6)
    for sg in (1, -1):
        phase = a if sg == 1 else sp.conjugate(a)
        amp = (y/phase+phase/y)/2/(2+ch)                 # cosh(s/2 - i sg pi/6)/(2 + cosh s)
        d = -sg*sp.I*k/2+dx(amp)/amp
        res = dx(dx(d))+3*d*dx(d)+d**3+q*d+dx(q)/2+sg*sp.I*k**3
        assert sp.simplify(sp.expand_complex(sp.numer(sp.together(res)))) == 0
    x = 4*y**-2
    assert sp.simplify(3*dx(dx(sp.log(1+x+x**2/16)))-q) == 0
    # integral of q_1: 3 times the change of (log det)', slopes 0 and -2 sqrt(3) kappa
    slope = dx(sp.log(1+x+x**2/16))
    assert sp.simplify(3*(sp.limit(slope, y, sp.oo)-sp.limit(slope, y, 0))-6*r*k) == 0
    print("A exact profile, wave and determinant")


def pairs(kap, alpha):
    kap = np.asarray(kap, float)
    k = np.concatenate([kap*np.exp(2j*np.pi/3), kap*np.exp(1j*np.pi/3)])
    al = np.concatenate([alpha, alpha])
    cau = 1j/(k[:, None]-k.conj()[None, :])
    one = np.ones(len(k))

    def coef(x):
        t = al*np.exp(2*k.imag*x)
        n = cau+np.diag(t)
        g = np.linalg.solve(n, one)
        gx = -np.linalg.solve(n, 2*k.imag*t*g)
        return -3*np.sum(gx), -3*np.real(np.sum(k.conj()*gx))
    return k, coef


def evans(coef, lam, a, b):
    z = abs(lam)**(1/3)*np.exp(-1j*np.sign(lam)*np.pi/6)
    th = z*np.exp(2j*np.pi*np.arange(3)/3)
    assert np.allclose(th**3, -1j*lam)
    pm = th[None, :]**np.arange(3)[:, None]
    pi = np.linalg.inv(pm)
    e1, e2 = pi@np.eye(3, k=-1)@pm, pi@np.eye(3, k=-2)@pm

    def rhs(x, w):
        q, p = coef(x)
        return (th-z)*w-(q.real/2)*(e1@w)-1j*p*(e2@w)
    s = solve_ivp(rhs, (a, b), np.array([1, 0, 0], complex), method="DOP853", rtol=1e-10, atol=1e-12)
    return s.y[0, -1]


def solitons():
    rng = np.random.default_rng(5)
    for kap in ([1.], [1., .6], [1.3, .8, .5]):
        k, coef = pairs(kap, np.exp(rng.uniform(-2, 2, len(kap))))
        x = np.linspace(-60, 60, 24001)
        c = np.array([coef(t) for t in x])
        # rounding only: the tolerance follows the condition number of the Cauchy matrix
        tol = 2e-15*np.linalg.cond(1j/(k[:, None]-k.conj()[None, :]))
        assert np.max(abs(c[:, 1])) < tol and np.max(abs(c[:, 0].imag)) < tol
        q = c[:, 0].real
        assert abs(np.trapezoid(q, x)-6*R3*sum(kap)) < 1e-8
        assert 2*sum(kap) <= 7000*np.trapezoid(abs(q), x) and np.pi*max(kap) <= np.trapezoid(abs(q), x)
        err = 0
        for lam in (-2.5, -.4, .15, 1.7, kap[0]**3, -kap[-1]**3):
            kk = -1j*abs(lam)**(1/3)*np.exp(-1j*np.sign(lam)*np.pi/6)
            err = max(err, abs(evans(coef, lam, -45, 45)-np.prod((kk-k.conj())/(kk-k))))
        assert err < 1e-7, err
        print(f"B {kap} min q_1 {q.min():.1e}, D against the product {err:.1e}")


def splitting():
    x = np.linspace(-90, 40, 13001)
    old, new = [1., .7], .5
    a0 = np.array([1., 3.])
    q0 = np.array([pairs(old, a0)[1](t)[0].real for t in x])
    k = np.concatenate([np.array(old)*np.exp(2j*np.pi/3), np.array(old)*np.exp(1j*np.pi/3)])
    kn = new*np.exp(2j*np.pi/3)
    b2 = abs(np.prod((kn-k)/(kn-k.conj())))**2           # |beta|^2 of the old wave at -infinity
    last = np.inf
    for la in (4, 8, 16, 32):
        al = np.exp(la)
        q1 = np.array([pairs([*old, new], np.array([*a0, al]))[1](t)[0].real for t in x])
        block = np.array([pairs([new], np.array([al/b2]))[1](t)[0].real for t in x])
        e = np.trapezoid(abs(q1-q0-block), x)
        assert e < last
        last = e
        print(f"C log alpha {la:2d}, L1 error {e:.2e}")
    assert last < 1e-4


def constants():
    F = sp.Rational
    pi = F(22, 7)
    e0 = F(41, 10)**3
    # sigma <= (c0 + c1 e) mu, then e/4 against the right side
    c0, c1 = (2+8*pi+F(1, 8)+F(1, 16))*F(16, 15), F(16, 15)
    rhs0 = pi**2*F(708, 1000)+F(3, 32)*c0+F(3, 32)*pi
    rhs1 = F(3, 32)*c1
    assert F(708, 1000)**2 > F(1, 2) and e0*(F(1, 4)-rhs1) > rhs0
    a, b = F(15, 2), 96
    assert (F(41, 10)*9+F(4)*F(82, 10)/7*a)*b < 7000
    assert 3*a-F(81, 8)-F(17, 4)*sp.sqrt(a) > 0
    print(f"D constants, total {float((F(41, 10)*9+F(4)*F(82, 10)/7*a)*b):.0f}")


def masses():
    z = np.exp(-1j*np.pi/6)
    th = z*np.exp(2j*np.pi*np.arange(3)/3)
    pm = th[None, :]**np.arange(3)[:, None]
    n = np.linalg.inv(pm)@np.eye(3, k=-1)@pm

    def kick(m):
        return np.eye(3)-m/2*n+m*m/8*n@n

    def f(v):
        w = kick(v[0])@(np.exp((th-z)*v[1])*(kick(v[0])[:, 0]))
        return [w[0].real, w[0].imag]
    m, d = fsolve(f, [3.7, 1.4], xtol=1e-13)
    assert max(map(abs, f([m, d]))) < 1e-11 and abs(2*m-7.44591) < 1e-4
    assert np.pi < 2*m < 6*R3
    print(f"E two equal masses at distance {d:.6f}: cost {2*m:.6f}, pair ratio {1/m:.4f} (soliton {1/(3*R3):.4f})")


def main():
    exact()
    constants()
    masses()
    solitons()
    splitting()
    print("ALL PASS")


if __name__ == "__main__":
    main()
