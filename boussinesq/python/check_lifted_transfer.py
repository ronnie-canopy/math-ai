"""#304. Sheet counts for simultaneous real transfer, in radians.
Track the whole path. Principal arguments of the endpoint alone lose turns.
Check the two shears and diagonal squeeze exactly, then test arbitrary
directions and the energy ordering in a smooth nonconstant background.
Only the proof handles the universal cover, approximation and gluing.
"""
from math import atan2, cos, hypot, pi, sin

import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp


def algebra():
    r, c, s, k = sp.symbols('r c s k', real=True, nonzero=True)
    d = sp.diag(r, 1/r)
    rotation = sp.Matrix([[c, s], [-s, c]])
    m = d*rotation*d.inv()
    assert sp.simplify(sp.trace(m.T*m)-2*(c*c+s*s)-(r**2-r**-2)**2*s*s) == 0
    w = sp.Matrix([[1, 1], [0, 1]])*sp.Matrix([[1, 0], [k, 1]])
    assert w.det() == 1 and w.trace() == k+2
    for z in (-12, -5, 1, 4):
        assert all(sp.sign(x) == sp.sign(z) for x in w.subs(k, z).eigenvals())
    print('two shear traces and common squeeze exact')


def shear(x, y, a, b):
    # x = derivative, y = value. Only one coordinate changes.
    u, v = x+a*y, y+b*x
    length = hypot(u, v)
    return u/length, v/length, atan2(x*v-y*u, x*u+y*v)


def step_counts():
    energies = [-3., -.25, 0., 1.5, 8.]
    for j, high in enumerate(energies):
        cut = (high + energies[j-1])/2 if j else high-1
        scale = 6/(high-cut)
        for e in energies:
            for theta in np.linspace(0, 2*pi, 31):
                x, y, angle = cos(theta), sin(theta), 0.
                for n in range(1, 65):
                    x, y, delta = shear(x, y, scale*(cut-e), 0.)
                    angle += delta
                    x, y, delta = shear(x, y, 0., 1.)
                    angle += delta
                    assert abs(angle-(n*pi if e > cut else 0)) < pi
    print('all threshold steps, 31 directions and powers 1 through 64 OK')


def smooth():
    # Independent checks of the spatial angle and the angular derivative
    # in energy. Both equations have normalization (value, derivative)=(0,1).
    def shoot(e):
        def rhs(x, u):
            y, v, angle, _ = u
            p = e - .7*cos(x) + .3*sin(2.2*x)
            return [v, -p*y, cos(angle)**2+p*sin(angle)**2, y*y]

        sol = solve_ivp(rhs, [0, 7], [0, 1, 0, 0], rtol=1e-12, atol=1e-14,
                        method='DOP853', max_step=.025)
        assert sol.success
        y, v, angle, mass = sol.y
        assert np.max(abs(np.unwrap(np.arctan2(y, v))-angle)) < 1e-8
        return angle[-1], mass[-1]/(y[-1]**2+v[-1]**2)

    for energy in [-1., 0., 1., 9., 23.]:
        step = 1e-5
        derivative = (shoot(energy+step)[0]-shoot(energy-step)[0])/(2*step)
        formula = shoot(energy)[1]
        assert formula > 0 and abs(derivative-formula) < 2e-6*(1+formula)
    print('nonconstant angle and energy derivative OK')


def main():
    algebra()
    step_counts()
    smooth()
    print('ALL PASS')


if __name__ == '__main__':
    main()
