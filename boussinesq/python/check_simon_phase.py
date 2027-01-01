"""IX.6.3, notes/simon-phase.md. Weighted small-phase costs.

Check the ground-state equation and boundary identity exactly, compare
reduction of order with a backward ODE and the nonlinear costs on the
resulting profiles. Tolerances allow for truncation at t=200 and DOP853
error. Integrating forward would amplify the growing quadratic solution.
"""
import numpy as np
import sympy as sp
from scipy.integrate import quad, solve_ivp


def exact():
    t, c = sp.symbols("t c", real=True)
    p = t*(t+c)
    P = 6*p+c**2
    assert sp.expand((p*P.diff(t)).diff(t)-6*P) == 0
    f, df, u, du = sp.symbols("f df u du")
    boundary = (6-p*(df/f)**2)*u**2+2*p*df/f*u*du
    assert sp.simplify(p*(du-df/f*u)**2+boundary-p*du**2-6*u**2) == 0


def check(mu):
    c = mu-1
    P = 6*mu+c*c
    I = quad(lambda x: x**4/((1+c*x)*(6*(1+c*x)+c*c*x*x)**2),
             0, 1, epsabs=1e-15)[0]
    K = .75*(1/(P*P*I)-mu*6*(2+c)/P)

    def rhs(t, y):
        u, j, _ = y
        v = j/(t*(t+c))
        return v, 6*u, -.75*t*v*v

    end = 200.
    sol = solve_ivp(rhs, (end, 1), (1., -3*(end+c), 0.), dense_output=True,
                    method="DOP853", rtol=2e-13, atol=1e-14)
    assert sol.success
    scale, j, b = sol.y[:, -1]
    assert abs(K+.75*j/scale) < 2e-9
    b /= scale**2

    def cost(eps):
        def integrand(t):
            u, _, beta = sol.sol(t)
            beta *= (eps/scale)**2
            return -np.expm1(-beta)+2*np.exp(-beta)*np.sin(1.5*eps*u/scale)**2
        return mu*b+np.exp(eps**2*b)*quad(integrand, 1, end, epsabs=1e-14)[0]/eps**2

    q1, q2 = cost(.04), cost(.02)
    assert abs((4*q2-q1)/3-K) < 2e-5
    assert q2 >= K*np.sinc(.03/np.pi)**2
    print(f"mu={mu:g} K={K:.8f} a={K-mu*b:.8f} b={b:.8f} cost(.02)={q2:.8f}")
    if mu == 1:
        assert abs(K-2.25)+abs(b-1.125) < 1e-9


def main():
    exact()
    for mu in (.1, .25, 1., 4., 10.):
        check(mu)
    print("ALL PASS")


if __name__ == "__main__":
    main()
