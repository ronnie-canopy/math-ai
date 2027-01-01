"""XII.7.2. Check the positive kernel and Taylor signs independently.
Exact polynomial identity and constant-symbol inverse coefficient, then
direct integration of the periodic jet equation vs two kernel integrals.
The absolute value of the Green function would hide a jump sign error.
"""
from math import comb, factorial

import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp


def exact(r):
    t, u = sp.symbols("t u")
    b = [sp.Rational((-1)**(j+1)*comb(2*r, r+j), comb(2*r, r)) for j in range(1, r+1)]
    B = sum(v*u**j for j, v in enumerate(b, 1))
    assert B.subs(u, 1) == sp.Rational(1, 2)
    # Fourier transform of -d/dt B(exp(-t)), extended evenly.
    xi = sp.Symbol("xi", real=True)
    ft = sum(2*(j+1)**2*v/((j+1)**2+xi**2) for j, v in enumerate(b))
    assert sp.cancel(ft-sp.prod(j**2/(j**2+xi**2) for j in range(1, r+1))) == 0
    assert sp.expand(1-r*sp.integrate((1-t)**(r-1)*(1-u*t)**r, (t, 0, 1))-B) == 0
    # Integral over the two ordered gaps a,b>0 with U=exp(-a), V=exp(-b).
    U, V = sp.symbols("U V")
    a, b, c = [B.subs(u, val) for val in (U, V, U*V)]
    integrand = sp.cancel((a*b+c*(1-a-b))/(U*V))
    value = sp.integrate(integrand, (U, 0, 1), (V, 0, 1))
    # Constant G=1: differentiate the inverse of k product (k^2+j^2).
    symbol = u*sp.prod(u**2+j*j for j in range(1, r+1))
    assert 2*value == sp.expand(symbol).coeff(u, 3)/factorial(r)**2


def cycles(r):
    # G=1/(1+0.24 cos(2 pi x)); log ratio has an explicit primitive.
    dx = 1/32
    x = np.arange(-26, 26+dx, dx)
    j = len(x)//2
    tau = x+0.24*np.sin(2*np.pi*x)/(2*np.pi)
    w = (1+0.24*np.cos(2*np.pi*x))**(-r)
    t = tau[:, None]-tau[None, :]
    coeff = [0.]+[(-1)**(p+1)*comb(2*r, r+p)/comb(2*r, r) for p in range(1, r+1)]
    B = np.polynomial.polynomial.polyval(np.exp(-abs(t)), coeff)
    kernel = w[:, None]*np.where((-1)**r*t >= 0, B, 1-B)*w[None, :]
    assert kernel.min() > 0
    return np.array([kernel[j, j], -dx*kernel[j]@kernel[:, j],
                     dx**2*(kernel[j]@kernel)@kernel[:, j]])


def floquet(r):
    # Independent: propagate U_j=L_j u for L_N u = lambda u on one period.
    # Read Im G_H at z=i lambda from the expanding spectral projection.
    m = 2*r
    n = m+1
    radius = 0.08
    roots = np.exp(2j*np.pi*np.arange(24)/24)

    def ode(x, y):
        f = 1+0.24*np.cos(2*np.pi*x)
        fp = -0.48*np.pi*np.sin(2*np.pi*x)
        fpp = -0.96*np.pi**2*np.cos(2*np.pi*x)
        potential = f*f/4 - fpp/(2*f) + 0.75*(fp/f)**2
        a = np.diag(np.ones(m), 1)+potential*np.diag([j*(n-j) for j in range(1, n)], -1)
        Y = y.reshape(-1, n, n)
        dY = a@Y
        dY[:, -1] += (radius*factorial(r)**2*roots)[:, None]*Y[:, 0]
        return dY.ravel()

    initial = np.tile(np.eye(n, dtype=complex), (len(roots), 1, 1))
    sol = solve_ivp(ode, (0, 1), initial.ravel(), method="DOP853",
                    rtol=3e-13, atol=1e-14, max_step=0.01)
    assert sol.success
    vals, vec = np.linalg.eig(sol.y[:, -1].reshape(initial.shape))
    # Continue the selected subspace around the circle, even on the other sheet.
    mask = abs(vals) > np.exp(-0.5 if r % 2 == 0 else 0.5)
    assert np.all(mask.sum(axis=1) == r+int(r % 2 == 0))
    diag = ((vec[:, 0, :]*mask)*np.linalg.inv(vec)[:, :, -1]).sum(axis=1)*factorial(r)**2
    return np.array([np.mean(diag/roots**j)/radius**j for j in range(3)])


def main():
    for r in range(1, 8):
        exact(r)
    for r in (1, 2, 3):
        a, b = cycles(r), floquet(r)
        err = max(abs(b/a-1))
        print(f"order {2*r+1}, normalized coefficients {a}, relative error {err:.3g}")
        assert err < 2e-5, (a, b)
    print("ALL PASS")


if __name__ == "__main__":
    main()
