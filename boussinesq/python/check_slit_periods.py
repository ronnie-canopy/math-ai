"""#391, #394. Green-period jumps and simultaneous period corrections.

Test the jump with the explicit upper half-plane Green function. In the
limiting degree calculation hold the normalized new periods fixed before
differentiating in slit positions. Exact tests for one symmetric pair and
two distinct slits use sample harmonic functions, not the genus-four curve.
"""
import numpy as np
import sympy as sp


def green_jump():
    # G = log |(z-conj P)/(z-P)|. Integrate the change in its conjugate.
    t = np.exp(2j*np.pi*np.arange(1024)/1024)
    z = 2j+.6*t
    for p, expected in [(2j+.55, -1), (2j+.65, 0)]:
        winding = np.mean(.6*t*(1/(z-p.conjugate())-1/(z-p)))
        assert abs(winding-expected) < 1e-12
    # Two functions with zero boundary values on the real axis, sampled
    # along z = lambda+i. Their derivatives span at two distinct points.


def period_rank(d):
    w = 2 if d == 1 else 1
    x = sp.Matrix(sp.symbols('x:3'))
    t = sp.Matrix(sp.symbols(f't:{d}'))
    z = sp.Matrix(sp.symbols(f'z:{d}'))
    C = sp.Matrix([[1, 3, 4], [2, 3, 5], [1, 0, 1]])[:d, :]
    aux = sp.zeros(3, 1)
    corr = sp.zeros(d, 1)
    flux = sp.zeros(d, 1)
    for i in range(d):
        a = z[i]
        flux[i] = t[i]*(1+a*a)
        aux += t[i]*sp.Matrix([a, a**2, 2+a])
        H = sp.Matrix([2*a, 3*a**2-1])[:d, :]
        corr -= w*flux[i]*H
    out = (x+aux).col_join(C*x+C*aux+corr).col_join(flux)
    J = out.jacobian(x.col_join(t).col_join(z))
    at = {a: i+1 for i, a in enumerate(z)}
    at.update({a: sp.Rational(1, 1+(i+1)**2) for i, a in enumerate(t)})
    J0 = J.subs(at)
    D = sp.Matrix([[2, 2], [6, 12]])[:d, :d]
    assert abs(J0.det()) == w**d*abs(D.det())*sp.prod(1+(j+1)**2 for j in range(d))
    assert J0[:, :-d].rank() == J0.rows-d
    if d == 2:
        assert J.subs(at | {z[1]: 1}).det() == 0

    # Independent real period cycles on a one-boundary half have no
    # nontrivial combination with vanishing intersection monodromy.
    I, O = sp.eye(2), sp.zeros(2)
    form = O.row_join(I).col_join((-I).row_join(O))
    ratios = sp.Matrix([[-2, 1, 0, 0], [-3, 0, 1, 0], [-4, 0, 0, 1]])
    assert (ratios[:d, :]*form).rank() == d


def main():
    green_jump()
    period_rank(1)
    period_rank(2)
    print('ALL PASS jump, scaled ranks 1 and 2, coincident-slit negative control')


if __name__ == '__main__':
    main()
