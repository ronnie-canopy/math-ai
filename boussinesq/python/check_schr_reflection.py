"""Part V. Complex Darboux partners and diagonal resolvents.

Verify the jet transfer and soliton pivot exactly. Independently integrate
half-line Weyl data for smooth compact perturbations of a constant. Both
logarithmic derivatives use the positive x direction, including on the left.
Double precision tolerances include adaptive ODE error, not just roundoff.
"""
import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp


def exact():
    a, b, c, d, mu, nu, z = sp.symbols("a b c d mu nu z")

    def dx(y):
        return sum(sp.diff(y, x)*v for x, v in [(a, b), (b, c), (c, d)])
    m = (b/a-a)/2 + sp.I*nu/a
    v = mu + a*a/4 - b + c/(2*a) - b*b/(4*a*a) - nu*nu/(a*a)
    assert sp.cancel(dx(m)+m*m+mu+sp.I*nu-v) == 0
    u = mu-z-(b-a*a)/2
    transfer = sp.Matrix([[u, a], [dx(u)+a*(v-z), u+b]])
    assert sp.cancel(transfer.det()-(z-mu)**2-nu**2) == 0
    system = sp.Matrix([[0, 1], [v-z, 0]])
    error = transfer.applyfunc(dx)+transfer*system-(system+sp.Matrix([[0, 0], [2*b, 0]]))*transfer
    assert all(sp.cancel(y) == 0 for y in error)
    # f = exp(-(p-iq)x)(p-iq+tanh x), exp(2px) tau = h
    p, q, t = sp.symbols("p q t")
    h = (p*p+q*q+1+2*p*t)/(2*p)
    assert sp.cancel(2*p*h-(1-t*t)*h.diff(t)-(p+t)**2-q*q) == 0
    j = 2*p/(p*p+q*q+1)
    assert sp.cancel(1+(1-t*t)*sp.diff(h.diff(t)*(1-t*t)/h, t)/(1-t*t)
                     - (1-j*j)/(1+j*t)**2) == 0


def data(x, skew):
    # a is even for skew = 0. The second bump starts only at x = 1.
    a, b, c = 2., 0., 0.
    for t, amp in [(x, .3), (x-2, skew)]:
        if abs(t) < 1:
            h = 1/(1-t*t)
            y = amp*np.exp(-h)
            a += y
            b -= 2*t*h*h*y
            c += (4*t*t*h**4-2*h*h-8*t*t*h**3)*y
    return a, b, a*a/4+c/(2*a)-(b*b/4+1)/(a*a)


def slopes(x, skew, z, sign):
    def ode(t, y):
        _, b, w = data(t, skew)
        return [y[1], (w+sign*b-z)*y[0]]
    for end in (4, -4):
        y, dy = solve_ivp(ode, (end, x), [1., np.sign(end)*1j*np.sqrt(z-.75)],
                          method="DOP853", rtol=2e-12, atol=1e-13, max_step=.05).y[:, -1]
        yield dy/y


def main():
    exact()
    for x, skew in [(0, 0), (.4, 0), (0, .6)]:
        a, b, _ = data(x, skew)
        for z in (1+1j, -2+3j, 4+.5j):
            r, l = slopes(x, skew, z, -1)
            s, k = slopes(x, skew, z, 1)
            g, gs = 1/(l-r), 1/(k-s)
            diff = s+l-b/a-(-z+(a*a-b)/2+a*l)/a*(1-g/gs)
            assert abs(diff) < 2e-9
            if x == skew == 0:
                assert abs(gs-g) < 2e-10
            else:
                assert abs(gs-g) > 1e-8
    print("ALL PASS")


if __name__ == "__main__":
    main()
