"""Part IX.3.1 and IX.3.3. Check the flux and joining identities and both limiting budgets.

Integrate the two end layers and the central layer separately. A single
quadrature on the growing interval can miss all three. Compare equal and
unequal lengths with the predicted limits. No numerical lower-bound proof.
"""

import numpy as np
import sympy as sp
from check_threshold_converse import cut
from scipy.integrate import quad, solve_ivp


def identities():
    f, d, dd, t, q = sp.symbols("f d dd t q", real=True)
    # u=f^2 exp(i theta), theta'=t. Flux divided by f^3.
    flux = 2*f**2*(2*d*d+2*f*dd-f*f*t*t)-(4*f*f*d*d+f**4*t*t)+q*f**4
    assert sp.expand(flux-f**3*(4*dd+(q-3*t*t)*f)) == 0
    b, db, L, R = sp.symbols("b db L R")
    s = b*L+(1-b)*R
    ds = db*(L-R)-(b*L**2+(1-b)*R**2)/2
    assert sp.expand(-s*s-2*ds-b*(1-b)*(L-R)**2+2*db*(L-R)) == 0
    a, c = sp.symbols("a c", positive=True)
    assert sp.simplify(4*(1/a+1/c)*(a+c)-16-4*(a-c)**2/(a*c)) == 0


def edge(sign):
    # z=kappa*x measured inwards, a scaled by kappa, E/kappa^3=sign*8/(3 sqrt(3)).
    primitive = solve_ivp(lambda z, v: [(1-cut(z)[0]**2)/2], (0, 1), [0.],
                          dense_output=True, method="DOP853", rtol=1e-12, atol=1e-14)

    def density(z):
        b, db, ddb = cut(z)
        a = 1/(1+primitive.sol(z)[0])
        da = -(1-b*b)*a*a/2
        dda = b*db*a*a-(1-b*b)*a*da
        u = -sign/np.sqrt(3)
        t, dt, ddt = u*b*a, u*(db*a+b*da), u*(ddb*a+2*db*da+b*dda)
        return abs(-sign*8/(3*np.sqrt(3))-2*a*a*t-2*t**3-3*a*dt-da*t-ddt)

    assert density(0) < 1e-13
    return quad(density, 0, 1, epsabs=1e-10, epsrel=1e-10, limit=200)[0], primitive.sol(1)[0]


def budgets(a, c, j, end):
    # |k|=2^-2j, r=sqrt(|E|), eta=r/kappa, y=rx.
    integral, F = end
    eta = 2.**(-j)*2/np.sqrt(3)
    shift = eta*(1+2*F)
    width = eta
    assert 2*eta < min(a, c)

    def middle(z):
        b, db, _ = cut((1+z)/2)
        L, R = 2/(a+shift+width*z), -2/(c+shift-width*z)
        s = b*L+(1-b)*R
        ds = db*(L-R)/(2*width)-(b*L**2+(1-b)*R**2)/2
        return width*abs(-s*s-2*ds)

    Q = quad(middle, -1, 1, epsabs=1e-11, epsrel=1e-11)[0]
    P = a+c-2*eta+2*eta*(3*np.sqrt(3)/8)*integral
    return np.array([Q, P])


def clusters():
    # Differentiate the mixed Lagrange form in scaled modified jets.
    a, b, c, x, y, z, v, w, l, m, r = sp.symbols("a b c x y z v w l m r", real=True)
    # x,y,z stand for conjugated components of the second jet.
    flux = c*x-b*y+a*z
    rhs = (b, c-v*a/2, -sp.I*(l-w)*a/r-v*b/2,
           y, z-v*x/2, sp.I*(m-w)*x/r-v*y/2)
    derivative = sum(sp.diff(flux, u)*du for u, du in zip((a, b, c, x, y, z), rhs, strict=True))
    assert sp.expand(derivative+sp.I*(l-m)*a*x/r) == 0
    # A normalized eigenfunction of the tent model saturates the Dirichlet bound.
    h, t = sp.symbols("h t", positive=True)
    assert sp.simplify(h/4-t*(h-t)/h-(t-h/2)**2/h) == 0
    # Exact interval model for the excluded critical scale. Frequencies
    # are multiples of 2*pi/3. Coefficients give a double zero at both ends.
    roots = [-4, -1, 5]
    weights = [2, -3, 1]
    assert {k**3-21*k for k in roots} == {20}
    assert len({k % 3 for k in roots}) == 1
    assert sum(weights) == sum(k*w for k, w in zip(roots, weights, strict=True)) == 0
    # Six derivatives of the constant generator suffice to see the
    # leading terms of the two independent three-coordinate responses.
    A = sp.Matrix([[0, 1, 0], [-sp.Rational(21, 2), 0, 1], [-20*sp.I, -sp.Rational(21, 2), 0]])
    X = sp.Matrix([[0, 0, 0], [1, 0, 0], [0, 1, 0]])
    Y = sp.zeros(3)
    Y[2, 0] = sp.I
    for D in (-X/2, -Y):
        cols = []
        for _ in range(7):
            cols.append([sp.im(D[0, 2]), sp.re(D[1, 2]), sp.im(D[1, 2])])
            D = D*A-A*D
        mat = sp.Matrix(cols).T
        assert mat.rank() == 3
        print("critical response pivots", mat.rref()[1])
    # A cluster of two near +1 and a level near -4. Test the allocations
    # using the integrated, asymmetric block budgets, without rounding gaps.
    end = edge(1)
    for power in (sp.Rational(5, 2), 4):
        scale = sp.Symbol("scale", positive=True)
        gap = scale**power
        ratio = sp.limit(gap/scale**3, scale, 0, dir="+")
        assert ratio == (sp.oo if power < 3 else 0)
        levels = [1, 1+float((gap/scale**2).subs(scale, sp.Rational(1, 2**40))), -4]
        T = sum(np.sqrt(abs(x)) for x in levels)
        for a, c in [(2, 2), (1, 3)]:
            costs = sum(np.sqrt(abs(x))*budgets(a, c, 32, end) for x in levels)
            assert abs(np.prod(costs)/T**2-4*(a+c)*(1/a+1/c)) < 1e-7
    print("mixed flux and cluster allocations passed")


def main():
    identities()
    clusters()
    end = edge(1)
    assert np.allclose(end, edge(-1), atol=1e-12, rtol=0)
    for a, c in [(2, 2), (1, 3), (0.5, 0.5), (4, 4)]:
        expected = np.array([4*(1/a+1/c), a+c])
        for j in (5, 10, 20, 32):
            actual = budgets(a, c, j, end)
            assert np.max(abs(actual-expected)) < 200*2.**(-j)
        print(a, c, "Q, P", *actual, "product", np.prod(actual))
        assert np.allclose(actual, expected, rtol=0, atol=5e-8)
    print("ALL PASS")


if __name__ == "__main__":
    main()
