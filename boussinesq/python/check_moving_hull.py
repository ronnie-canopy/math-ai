"""VI moving phases. Test the bounded analytic ratio at moving heights,
Jacobi recovery from three diagonals against direct inversion, and continuum
recovery against independent left and right solutions. Avoid Dirichlet zeros.
"""
from itertools import pairwise

import numpy as np
from scipy.integrate import solve_ivp


def ratio():
    # Vary an atom at -1 while keeping the positive ray reflectionless.
    e = np.linspace(0.001, 3, 4000)
    base = 1j*(1-0.8/(e+1))/np.sqrt(e)
    err = []
    for n in (10, 100, 1000, 10000):
        z = e+1j/n
        f = 1j*(1-(0.8+1/n)/(z+1))/np.sqrt(z)
        q = (f**0.25-base**0.25)/(f**0.25+base**0.25)
        assert np.max(abs(q)) < 1
        assert np.max(abs(f/base-((1+q)/(1-q))**4)) < 1e-13
        err.append(np.mean(abs(q)**2))
    assert all(x > 5*y for x, y in pairwise(err))


def lattice():
    j = np.arange(31)
    for lam in (0, 0.4):
        a = 1+lam*np.cos(2*j[:-1])
        b = lam*np.sin(np.sqrt(2)*j)
        z = 0.7+0.06j
        g = np.linalg.inv(np.diag(b-z)+np.diag(a, 1)+np.diag(a, -1))
        u = g.diagonal()
        squares = 1+4*a*a*u[:-1]*u[1:]
        total = 2*(z-b[1:-1])*u[1:-1]
        h = (total+(squares[1:]-squares[:-1])/total)/2
        assert np.max(abs(h-(2*a[1:]*g.diagonal(1)[1:]-1))) < 1e-11


def continuum():
    # Integrate inward from free tails for a compact perturbation.
    z = 1.3+0.15j
    for lam in (0, 0.6):
        def flow(start, end, data, lam=lam):
            def rhs(t, y):
                return [y[1], (lam*np.cos(3*t)-z)*y[0]]
            return solve_ivp(rhs, (start, end), np.array(data, complex), rtol=1e-12,
                             atol=1e-14, dense_output=True).sol
        left = flow(-2, 2, [1, -1j*np.sqrt(z)])
        right = flow(2, -2, [1, 1j*np.sqrt(z)])
        x = np.array([0, 0.4, 1.1])
        c = flow(0, 2, [1, 0])(x)[0]
        s = flow(0, 2, [0, 1])(x)[0]
        w = np.linalg.det(np.stack([left(0), right(0)]))
        g = -left(x)[0]*right(x)[0]/w
        u, v, _ = np.linalg.solve(np.stack([c*c, 2*c*s, s*s], axis=1), g)
        assert abs((v-0.5)/u-right(0)[1]/right(0)[0]) < 1e-10
        assert abs((v+0.5)/u-left(0)[1]/left(0)[0]) < 1e-10
        if lam == 0:
            assert np.max(abs(g-0.5j/np.sqrt(z))) < 1e-10


def main():
    ratio()
    lattice()
    continuum()
    print("ALL PASS")


if __name__ == "__main__":
    main()
