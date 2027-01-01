"""#215. Fixed-length stationarity in notes/phase-all.md.

Check Euler identities with arbitrary real multipliers, a broken
free arc on the entire matrix. Compare
quadratic-denominator flows to a constant ODE by projective change
of variable. DOP853 tolerance 1e-12, observable tolerance 2e-9.
"""
import numpy as np
import sympy as sp
from scipy.integrate import quad, solve_ivp
from scipy.linalg import expm


def differential():
    t, F, L, P, b, th, m = sp.symbols("t F L P b theta m", real=True)
    u = 2*P/(t*L)
    rhs = {th: u, b: -sp.Rational(3, 4)*t*u**2,
           L: sp.exp(-b)*(sp.cos(3*th)+m/t**2), P: sp.exp(-b)*sp.sin(3*th)}

    def dt(e):
        return sp.diff(e, t)+sum(sp.diff(e, v)*w for v, w in rhs.items())

    def dx(e):
        return -dt(e)*t**2*sp.exp(b)/(2*F)

    h = L*sp.exp(-b)/t
    assert sp.simplify(dx(dx(h))+m/(2*F**2)) == 0
    z = sp.exp(b)*t/F*(1-sp.I*P/L)
    c2 = dx(z)+z*z
    c3 = sp.expand(dx(c2)+c2*z)
    assert sp.simplify(sp.re(c3)) == 0
    assert sp.simplify(dt(sp.simplify(c3/sp.I)*h**3)) == 0
    a, d, v, j, x = sp.symbols("a d v j x", real=True)
    N = sp.Matrix([[0, 1, 0], [0, 0, 1], [0, 0, 0]])
    H = sp.Matrix([[1, 0, 0], [v+sp.I*j, 1, 0], [(v*v+j*j)/2+sp.I*d, v-sp.I*j, 1]])
    T = (x*N).exp()*H*(a*N).exp()
    C = T[0, 2]
    assert sp.simplify(sp.im(C)-a*x*(j*(a-x)+a*x*d/2)/2) == 0

    D = a+x+a*x*v/2
    R, Y = D**2/2, a**2*x**2*d/4
    assert sp.expand(C.subs(j, 0)-R-sp.I*Y) == 0
    for b, entry in [(x, T[1, 2]), (a, T[0, 1])]:
        assert sp.simplify(entry.subs(j, 0)-sp.diff(R+sp.I*Y, b)) == 0
        assert sp.simplify(b*sp.re(entry.subs(j, 0)*(R-sp.I*Y))
                           - D*R*(b+D-a-x)-2*Y**2) == 0


def compare(k, l, c):
    def h(x):
        return 1+k*x+l*x*x

    def frame(x):
        return np.array([[h(x), 0, 0], [k+2*l*x, 1, 0], [2*l, (k+2*l*x)/h(x), 1/h(x)]])

    def rhs(x, v):
        A = np.array([[0, 1, 0], [0, 0, 1], [1j*c/h(x)**3, 0, 0]])
        return (A@v.reshape(3, 3)).ravel()

    ode = solve_ivp(rhs, (0, 1), np.eye(3, dtype=complex).ravel(),
                    rtol=1e-12, atol=1e-14, method="DOP853")
    assert ode.success
    time = quad(lambda x: 1/h(x), 0, 1)[0]
    A = np.array([[0, 1, 0], [0, 0, 1], [1j*c, k*k-4*l, 0]])
    exact = frame(1)@expm(time*A)@np.linalg.inv(frame(0))
    err = np.max(abs(exact-ode.y[:, -1].reshape(3, 3)))
    print(k, l, c, err)
    assert err < 2e-9


def main():
    differential()
    for k, l, c in [(0, 0, 100), (.3, 0, -160), (-1, .9, 90), (.3, -.5, -70)]:
        compare(k, l, c)
    print("ALL PASS")


if __name__ == "__main__":
    main()
