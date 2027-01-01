"""Check every nonidentity root ratio and the odd-order Weyl derivative.

Compare with central differences in a compactly supported nonconstant
fifth-order potential. The scaled Vandermonde uses rows indexed by jet
order. Interchanging the two spectral roots conjugates the Laplace ray.
"""
from math import gcd

import numpy as np
import sympy as sp
from scipy.integrate import quad, solve_ivp


def exact():
    for n in range(3, 32, 2):
        positive = {j for j in range(n) if 4*min(j, n-j) < n}
        negative = set(range(n))-positive
        assert gcd(n, len(positive)) == 1
        assert {(i-j) % n for i in negative for j in positive} == set(range(1, n))
    for n in (3, 5, 7, 9):
        x = sp.Symbol("x")
        # The nodes 1/(1-omega) are roots of x^n - (x-1)^n.
        poly = sp.Poly(x**n-(x-1)**n, x)
        assert poly.degree() == n-1 and poly.gcd(poly.diff()).degree() == 0


def integration():
    n, k = 5, 1.6
    z = np.exp(2j*np.pi*np.arange(n)/n)
    v = z[None, :]**np.arange(n)[:, None]
    plus, minus = np.where(z.real > 0)[0], np.where(z.real < 0)[0]

    def potential(x):
        if not -1 < x < 0:
            return 0.
        return np.exp(4+1/(x*(1+x)))

    def graph(eps):
        def ode(x, vec):
            y = vec.reshape(n, -1)
            out = k*np.roll(y, -1, axis=0)
            out[-1] += 1j*eps*k**(1-n)*potential(x)*y[0]
            return out.ravel()
        result = solve_ivp(ode, (-1, 0), v[:, plus].ravel(), method="DOP853",
                           rtol=2e-13, atol=2e-14)
        assert result.success
        y = np.linalg.solve(v, result.y[:, -1].reshape(n, -1))
        return y[minus]@np.linalg.inv(y[plus])

    step = 0.005
    derivative = (graph(step)-graph(-step))/(2*step)
    theory = np.empty_like(derivative)
    for (i, j) in np.ndindex(theory.shape):
        a, b = z[minus[i]], z[plus[j]]
        integral = quad(lambda x, a=a, b=b: np.exp(k*(b-a)*x)*potential(x), -1, 0,
                        complex_func=True, epsabs=1e-13)[0]
        theory[i, j] = 1j*a*k**(1-n)*integral/n
    error = np.max(abs(derivative-theory))
    print("derivative error", error)
    assert error < 2e-9


def main():
    exact()
    integration()
    print("ALL PASS")


if __name__ == "__main__":
    main()
