"""#300. Exact neutral eigenpair at the cubic half shift, Arb corner
certificate, and independent periodic monodromy. A determinant interval
containing zero at the neutral corner is insufficient. Its kernel is
proved algebraically before checking the complementary two by two minor.
"""
import numpy as np
import sympy as sp
from flint import acb, acb_mat, arb, ctx
from lax3 import monodromy
from scipy.optimize import brentq


def adj(a):
    return a.conjugate().transpose()


def minors(a, start):
    return [acb_mat([[a[i, j] for j in range(start, stop)]
                     for i in range(start, stop)]).det().real for stop in range(start+1, 4)]


def algebra():
    x, y = sp.symbols("x y", real=True)
    z = y-sp.I*x/2
    lam = x**3-x+1
    poly = sp.Poly((3*x**2-4)**3-lam**2, x)
    lo, hi = sp.Rational(138049, 100000), sp.Rational(138050, 100000)
    assert poly.eval(lo) < 0 < poly.eval(hi)
    assert poly.count_roots(1, sp.oo) == 1
    assert sp.rem(sp.expand(z**3+z+sp.I*(lam-1)), 4*y**2-3*x**2+4, y) == 0
    u = sp.Matrix([1, z, z**2+sp.Rational(1, 2)])
    v = u[::-1, 0].conjugate()
    d = 3*z**2+1
    assert sp.expand((v.adjoint()*u)[0]-d) == 0
    a = sp.Matrix([[0, 1, 0], [-sp.Rational(1, 2), 0, 1],
                   [-sp.I*(lam-1), -sp.Rational(1, 2), 0]])
    for expr in list(a*u-z*u)+list(a.adjoint()*v-sp.conjugate(z)*v):
        assert sp.rem(sp.expand(expr), 4*y**2-3*x**2+4, y) == 0
    e = sp.Matrix([1, 0, 0])
    h = sp.Matrix([[0, 0, 0], [0, 0, 1+sp.I], [0, 1-sp.I, 0]])
    w = d*v-h*u
    h += w*e.T+e*w.adjoint()-(u.adjoint()*w)[0]*e*e.T
    assert (h-h.adjoint()).expand() == sp.zeros(3)
    assert (h*u-d*v).expand() == sp.zeros(3, 1)


def certificate():
    ctx.prec = 128
    x = arb('1.380495 +/- 0.000005')
    assert x.contains(arb(138049)/100000) and x.contains(arb(138050)/100000)
    s = (3*x*x-4).sqrt()/2
    lam = x**3-x+1
    i = acb(0, 1)
    z = s-i*x/2
    u = acb_mat([[1], [z], [z*z+arb(1)/2]])
    v = acb_mat([[u[2-j, 0].conjugate()] for j in range(3)])
    e = acb_mat([[1], [0], [0]])
    h = acb_mat([[0, 0, 0], [0, 0, 1+i], [0, 1-i, 0]])
    w = v*(3*z*z+1)-h*u
    h = h+w*adj(e)+e*adj(w)-(e*adj(e))*(adj(u)*w)[0, 0]
    for q in (1, -1):
        for p in (-1, 1):
            a = acb_mat([[-s, 1, 0], [-arb(q)/2, -s, 1], [-i*(lam+p), -arb(q)/2, -s]])
            f = h*a+adj(a)*h
            vals = minors(f, int((q, p) == (1, -1)))
            print(q, p, vals)
            assert all(value > arb(1) for value in vals)
    root = brentq(lambda t: (3*t**2-4)**3-(t**3-t+1)**2, 1.38049, 1.38050)
    energy = root**3-root+1
    assert lam.contains(arb(energy))
    return energy


def periodic(lam, sign, amp):
    def q(x):
        return 1-amp*(1+np.cos(2*np.pi*x))

    def dq(x):
        return 2*np.pi*amp*np.sin(2*np.pi*x)

    def p(x):
        return sign*(-1+amp*(1+np.sin(2*np.pi*x)))

    def ddp(x):
        return -sign*amp*(2*np.pi)**2*np.sin(2*np.pi*x)

    matrix = monodromy(sign*lam, 0., (q, dq, p, ddp))
    return np.sort(np.log(abs(np.linalg.eigvals(matrix))))


def main():
    algebra()
    lam = certificate()
    for sign in (1, -1):
        for amp in (0, .2):
            rates = periodic(lam, sign, amp)
            gap = lam**(1/3)/2
            assert abs(rates[1]) < 1e-8
            if amp:
                assert rates[0] < -gap and rates[2] > gap
            else:
                assert max(abs(rates-np.array([-gap, 0, gap]))) < 1e-8
    print("ALL PASS")


if __name__ == "__main__":
    main()
