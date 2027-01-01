"""XII.6.3, Dirichlet comparison and strict enlargement of the cubic class.
Test the free Dirichlet diagonal exactly, and a smooth sign-changing profile
with S >= delta D but 3D - q1 indefinite, by form identities and ODE inversion.
"""
import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp


def free():
    a, b = sp.symbols("a b", positive=True)
    assert sp.simplify((a+b)/4 - 1/(1/a+1/b) - (a-b)**2/(4*(a+b))) == 0
    x, L = sp.symbols("x L", positive=True)
    for m in (2, 4, 6, 8):
        value = sp.integrate((x*(L-x)/L)**m, (x, 0, L))
        assert sp.simplify(value - L**(m+1)*sp.factorial(m)**2/sp.factorial(2*m+1)) == 0


def periodic():
    # phi = 2+cos(x), Q = -7/8 phi''/phi. For q1 = 4Q the periodic
    # test phi has strictly negative form for 3D - q1, D=-d^2.
    x = sp.Symbol("x")
    phi = 2+sp.cos(x)
    q = -sp.Rational(7, 8)*sp.diff(phi, x, 2)/phi
    assert sp.integrate(3*sp.diff(phi, x)**2-4*q*phi**2, (x, 0, 2*sp.pi)) == -sp.pi/2
    f = sp.Function("f")(x)
    assert sp.simplify(phi**2*sp.diff(f/phi, x)**2 - sp.diff(f, x)**2 -
                       f**2*sp.diff(phi, x, 2)/phi + sp.diff(f**2*sp.diff(phi, x)/phi, x)) == 0
    for L in (1, 4, 12, 25):
        def ode(t, y):
            return y[1], -0.875*np.cos(t)*y[0]/(2+np.cos(t))
        grid = np.linspace(0, L, 201)

        def side(a, b, sign, grid=grid):
            sol = solve_ivp(ode, (a, b), (0, sign), method='DOP853', dense_output=True,
                            atol=1e-14, rtol=1e-12)
            assert sol.success
            return sol.sol(grid)
        u, up = side(0, L, 1)
        v, vp = side(L, 0, -1)
        w = up*v-u*vp
        assert np.max(abs(w/w[0]-1)) < 1e-9
        G = u*v/w[0]
        assert np.min(G) >= -1e-10
        assert np.max(G-8*grid*(L-grid)/L) < 1e-9


def main():
    free()
    periodic()
    print("ALL PASS")


if __name__ == "__main__":
    main()
