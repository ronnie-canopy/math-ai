"""#302. Simple protected mode and inverse profiles for X.5.1(iv).
Check the jet determinant and reconstruction exactly, including stationary
points (separate from the division by h'). Reconstruct a non-polynomial
profile by independent Schrödinger shooting. No assertion about roundoff
at a zero of h' and no numerical inference of global simplicity.
"""
import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp


def exact():
    x, v = sp.symbols('x v')
    # Tensor coordinates (ab, a'b, ab', a'b') map to four Wronskian jets.
    matrix = sp.Matrix([[0, 1, -1, 0], [1, 0, 0, 0], [0, 1, 1, 0], [2*v, 0, 0, 2]])
    assert abs(matrix.det()) == 4
    h = sp.Function('h')(x)
    p = h.diff(x)
    a, b = [(p.diff(x)+sign*h)/(2*p) for sign in (1, -1)]
    potential = (2*p*p.diff(x, 2)-p.diff(x)**2+h**2)/(4*p**2)
    # Tkachuk (21)-(22), with 2 epsilon = 1. Work off h*h' = 0.
    plus = -p/h
    minus = (plus.diff(x)-1)/plus
    assert sp.cancel((plus-minus)/2+a) == 0
    for sign, r in [(1, a), (-1, b)]:
        assert sp.cancel(r.diff(x)+r**2-potential-sign*sp.S.Half) == 0
    assert sp.cancel(h.diff(x, 4)-4*potential*p.diff(x)-2*potential.diff(x)*p+h) == 0
    for f, expected in [(x, x**2/4), (1+x**2/2, (4+x**2)/16), (x**3, x**2/36)]:
        assert sp.cancel(potential.subs(h, f).doit()-expected) == 0
    for f in [x**2, x**3+x**4]:
        assert not sp.limit(potential.subs(h, f).doit(), x, 0, dir='+').is_finite
    print('jet determinant, Riccati pair, K and five polynomial profiles exact')


def shoot():
    # h = x + 0.3 sin x, h'(0) = 1.3, h''(0) = h(0) = 0.
    def rhs(x, y):
        h, p = x + .3*np.sin(x), 1 + .3*np.cos(x)
        v = (-.6*p*np.cos(x) - (.3*np.sin(x))**2 + h*h)/(4*p*p)
        a, da, b, db = y
        return [da, (v+.5)*a, db, (v-.5)*b]

    x = np.linspace(0, 2, 201)
    sol = solve_ivp(rhs, (0, 2), [1, 0, 1.3, 0], t_eval=x, method='DOP853', rtol=1e-12, atol=1e-14)
    assert sol.success
    a, da, b, db = sol.y
    error = max(abs(da*b-a*db-x-.3*np.sin(x)))
    assert error < 1e-10
    print('maximum shooting error', error)


def main():
    exact()
    shoot()
    print('ALL PASS')


if __name__ == '__main__':
    main()
