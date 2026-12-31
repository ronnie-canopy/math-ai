"""#268. Laurent coefficients of the differential of a point charge."""
import sympy as sp


def main():
    t, r, m, x, y, mass = sp.symbols('t r m x y mass', real=True)
    # t = 1/kappa, s = x - i y. Mass is nu/(2 pi).
    w = 1/t+r**2*t-m*t**2/3
    s = x-sp.I*y
    assert sp.series(w**3-3*r**2*w+m-t**-3, t, 0, 1).removeO().expand() == 0
    charge = sp.I*(1/(w-sp.conjugate(s))-1/(w-s))
    form = -t**2*w.diff(t)*(1+mass*charge)
    series = sp.series(form, t, 0, 4).removeO().expand()
    assert -3*series.coeff(t, 2) == 3*r**2+6*y*mass
    assert -3*series.coeff(t, 3)/2 == -m+6*x*y*mass
    print('ALL PASS q and p Laurent coefficients with arbitrary slit location and mass')


if __name__ == '__main__':
    main()
