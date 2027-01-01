"""Exact coefficient and periodic Floquet test for notes/zero-slope.md.

Compare the central binomial coefficient with the constant symbol. For a
nonconstant smooth potential differentiate the transfer in the energy
parameter by the ODE and measure the phase derivative of the simple mode.
No large random transfer products or finite-difference eigenvalues.
"""
from math import factorial, pi

import numpy as np
import sympy as sp
from scipy.integrate import quad, solve_ivp


def periodic(r):
    m = 2*r
    n = m+1

    # y+-=sqrt(G) exp(+- integral 1/(2G)), Wronskian of modulus 1.
    def green(x):
        return 1.2 + 0.2*np.cos(2*pi*x)

    def ode(x, Y):
        G = green(x)
        gp = -0.4*pi*np.sin(2*pi*x)
        gpp = -0.8*pi**2*np.cos(2*pi*x)
        V = gpp/(2*G)+(1-gp**2)/(4*G**2)
        A = np.diag(np.arange(m, 0, -1), 1)+V*np.diag(np.arange(1, m+1), -1)
        T, U = Y.reshape(2, n, n)
        # U = i times energy derivative, H = i L.
        dU = A@U
        dU[-1] += T[0]/factorial(m)
        return np.stack((A@T, dU)).ravel()

    sol = solve_ivp(ode, (0, 1), np.stack((np.eye(n), np.zeros((n, n)))).ravel(),
                    method='DOP853', rtol=2e-13, atol=2e-15, max_step=0.005)
    assert sol.success
    T, U = sol.y[:, -1].reshape(2, n, n)
    vals, vecs = np.linalg.eig(T)
    j = np.argmin(abs(vals-1))
    assert abs(vals[j]-1) < 1e-9
    measured = (-1)**r * (np.linalg.inv(vecs)[j] @ U @ vecs[:, j])
    expected = quad(lambda x: green(x)**m, 0, 1, epsabs=1e-12)[0]/factorial(r)**2
    assert abs(measured/expected-1) < 2e-8, (r, measured, expected)


def main():
    a = sp.Symbol('a', positive=True)
    xi = sp.Symbol('xi')
    for r in range(1, 8):
        symbol = xi*sp.prod(xi**2+(2*j*a)**2 for j in range(1, r+1))
        assert sp.simplify(1/sp.diff(symbol, xi).subs(xi, 0)-(2*a)**(-2*r)/factorial(r)**2) == 0
    for r in (1, 2, 3):
        periodic(r)
    print('ALL PASS')


if __name__ == '__main__':
    main()
