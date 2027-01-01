"""Compact left half-line pairs with one identical Weyl combination.

Check reconstruction algebra over a differential field, then integrate both
independent Weyl equations with exact free tail data at a finite point.
Use the modified jet, avoiding differentiation of q. The interpolation is
in the logarithm of the positive density, never across its endpoint zero.
"""

import math

import numpy as np
import sympy as sp
from lax3 import zeta_plus
from numpy.polynomial import Polynomial
from scipy.integrate import solve_ivp
from scipy.special import expit


def identities():
    x, nu, alpha = sp.symbols("x nu alpha", real=True)
    g = sp.Function("g", real=True)(x)
    v = sp.Function("v", real=True)(x)
    s = (g.diff(x)/g-g)/2
    a = s+sp.I*v
    q = 3*v**2-s**2-2*s.diff(x)-2*nu/g
    p = -alpha-v.diff(x, 2)-3*(s*v.diff(x)+v*s.diff(x))-3*s**2*v+v**3-q*v
    residual = (a.diff(x, 2)+3*a*a.diff(x)+a**3+q*a+q.diff(x)/2
                + sp.I*(p+alpha+sp.I*nu))
    assert sp.cancel(residual) == 0
    assert sp.cancel(2*(s.diff(x)+s**2-v**2)-s**2-v**2+q+2*nu/g) == 0
    b, c = sp.symbols("b c", real=True)
    tail = {g: -2*b, v: c, nu: b**3-3*b*c**2, alpha: c**3-3*b*b*c}
    assert sp.simplify(q.subs(tail).doit()) == 0
    assert sp.simplify(p.subs(tail).doit()) == 0
    print("exact differential identities and both free tails pass")


def cutoff(x):
    # Smooth 0 to 1 on [-2,-1], with derivatives through order two.
    y = x+2
    if y <= .001 or y >= .999:
        return float(y > .5), 0., 0.
    z = expit(1/(1-y)-1/y)
    h1 = 1/(1-y)**2+1/y**2
    h2 = 2/(1-y)**3-2/y**3
    a = z*(1-z)
    return z, a*h1, a*(h2+(1-2*z)*h1*h1)


def coefficients(seed, h):
    t = 1.
    nu = seed.imag
    rho = zeta_plus(seed)*np.exp(-2j*np.pi/3)
    assert rho.real < 0
    # Taylor solve f''' = -i seed f from the endpoint. All test cases
    # have |seed|<=1 and |h|<=1. The degree-55 tail is below 1e-50.
    jet = [0, 0, 1] if h is None else [0, 1, h]
    for j in range(3, 56):
        jet.append(-1j*seed*jet[j-3])
    f = Polynomial([a/math.factorial(j) for j, a in enumerate(jet)])
    f1, f2 = f.deriv(), f.deriv(2)
    tau = Polynomial([t])-(f*Polynomial(f.coef.conj())).integ()
    flat = np.log(-2*rho.real)

    def coeff(x):
        if x <= -2 or x == 0:
            return 0., 0., 0., 0.
        F = f(x)
        a = f1(x)/F
        a1 = f2(x)/F-a*a
        a2 = -1j*seed-3*a*a1-a**3
        g = abs(F)**2/tau(x).real
        v, v1, v2 = a.imag, a1.imag, a2.imag
        L1 = 2*a.real+g
        g1 = g*L1
        if x >= -1:
            return 0., 0., -3*g1, -3*(v1*g+v*g1)
        L2 = 2*a1.real+g1
        L = np.log(g)-flat
        B, C, D = cutoff(x)
        v, v1, v2 = (rho.imag+B*(v-rho.imag), C*(v-rho.imag)+B*v1,
                     D*(v-rho.imag)+2*C*v1+B*v2)
        L1, L2 = C*L+B*L1, D*L+2*C*L1+B*L2
        g = np.exp(flat+B*L)
        g1 = g*L1
        s, s1 = (L1-g)/2, (L2-g1)/2
        q = 3*v*v-s*s-2*s1-2*nu/g
        p = -seed.real-v2-3*(s*v1+v*s1)-3*s*s*v+v**3-q*v
        return q, p, q-3*g1, p-3*(v1*g+v*g1)
    return coeff


def check(h):
    seed = 1. if h is None else .3+.5j
    coef = coefficients(seed, h)
    assert max(abs(a) for a in coef(-2)) == 0
    assert abs(coef(-.15)[2]) > .001
    worst = 0.
    for lam in [1j, -.4+.7j, 1.7+.4j, .3+.5j]:
        z = zeta_plus(lam)
        data = []
        for j in (0, 2):
            def rhs(x, u, j=j, lam=lam):
                q, p = coef(x)[j:j+2]
                return [u[1], u[2]-q*u[0]/2, -1j*(p+lam)*u[0]-q*u[1]/2]
            sol = solve_ivp(rhs, (-2, 0), [1, z, z*z], method="DOP853", max_step=.02,
                            rtol=2e-12, atol=2e-14)
            assert sol.success
            data.append(sol.y[1:, -1]/sol.y[0, -1])
        (m, n), (M, N) = data
        if h is None:
            err = max(abs(M-m), abs(N-n-1j/(lam-seed)))
        else:
            err = max(abs(N-n-h*(M-m)),
                      abs(M-h.conjugate()-(m-h.conjugate())*(lam-seed)/(lam-seed.conjugate())))
        worst = max(worst, err)
    print(f"h={h}, endpoint error {worst:.3g}")
    assert worst < 1e-8


def main():
    identities()
    for h in [None, 0., .3-.4j]:
        check(h)
    print("ALL PASS")


if __name__ == "__main__":
    main()
