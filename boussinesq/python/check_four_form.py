"""Check the coefficient-four form criterion in notes/four-form.md.

Symbolic flux and a sharp soliton family, then a sign-changing potential
with ground state obtained by numerical integration. Avoid evaluating
sqrt(abs(u)) by finite differences near double zeros.
"""

import numpy as np
import sympy as s
from scipy.integrate import solve_ivp


def symbolic():
    x, b, a = s.symbols("x b a", real=True)
    f, df, ddf, dt, ddt, q = s.symbols("f df ddf dt ddt q", real=True)
    u = (f+df*x+ddf*x**2/2)**2*s.exp(s.I*(dt*x+ddt*x**2/2))
    du, ddu = (u.diff(x, k).subs(x, 0) for k in (1, 2))
    flux = 2*f**2*s.re(ddu)-du*s.conjugate(du)+q*f**4
    assert s.expand(flux-f**3*(4*ddf+(q-3*dt**2)*f)) == 0
    # W=f(f'-a f) and 4(a'+a^2)=-q-m.
    m = s.symbols("m", real=True)
    da = -(q+m)/4-a**2
    dw = df**2+f*ddf-da*f**2-2*a*f*df
    assert s.expand(4*dw-4*(df-a*f)**2-(m+3*dt**2)*f**2-flux/f**2) == 0
    w = 1/s.cosh(x)
    u = w**2*s.exp(s.I*b*x)
    q = -4+8*w**2+3*b**2
    p = -b*(8-10*w**2+2*b**2)
    residual = s.I*(u.diff(x, 3)+q*u.diff(x)+q.diff(x)*u/2)-p*u
    assert s.simplify(s.expand_trig(residual/u)) == 0
    c = 8/(a*(1+a))
    potential = c*(a**2*s.tanh(x)**2-a*w**2)+4*(1-a)/(1+a)-3*b**2
    assert s.simplify(potential+q) == 0


def numerical():
    # Independently integrate the second- and third-order equations.
    def q(x):
        return .5*np.cos(2*x)+.1*np.sin(3*x)

    def rhs(x, y):
        w, v, u, r, t = y
        dq = -np.sin(2*x)+.3*np.cos(3*x)
        return v, -q(x)*w/4, r, t, -q(x)*r-dq*u/2

    sol = solve_ivp(rhs, (0., 5.), [1., .1, 1., .2, .02-q(0)/2],
                    method="DOP853", rtol=1e-12, atol=1e-14, max_step=.05)
    assert sol.success
    w, v, u, r, t = sol.y
    assert min(w) > .5
    assert max(abs(r-2*w*v)) < 1e-10
    err = max(abs(u-w*w))
    print("square residual", err)
    assert err < 1e-10
    assert max(abs(2*u*t-r*r+q(sol.t)*u*u)) < 1e-10


def main():
    symbolic()
    numerical()
    print("ALL PASS")


if __name__ == "__main__":
    main()
