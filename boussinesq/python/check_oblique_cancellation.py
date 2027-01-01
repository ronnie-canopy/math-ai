"""Check #323 by exact modal algebra and Taylor integration in ordinary jets.

The integration uses the original third-order equation, without the modified
jet or integrations by parts. Turning off the cubic potential is a control.
A nonzero fifth coefficient at finite z is not a large-z rate estimate.
"""

import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp


def algebra():
    i, r = sp.I, sp.sqrt(3)
    a, g = (-1 - i*r)/2, (-1 + i*r)/2
    z = sp.Symbol("z", positive=True)
    b = (1 - i/r)/2
    basis = sp.Matrix([[w**k for w in (1, a, g)] for k in range(3)])
    perturbation = sp.Matrix([[0, 0, 0], [-b, 0, 0], [0, b-1, 0]])
    expected = sp.Matrix([[-1, g, 0], [0, -g, a], [1, 0, -a]])
    assert sp.simplify(3*basis.inv()*perturbation*basis - expected) == sp.zeros(3)
    s, t, c = (1-a)*z, (1-g)*z, 1/(3*z)
    # Boundary terms from integration by parts at y=0 vanish.
    assert sp.simplify(c*(1-a)-1/t) == 0
    x, y, h = sp.symbols("L_F2v L_FQv L_F2Q")
    cubic = a*c*(-x/2+(1/s-1/t)*y-c*h/(2*t))
    reduced = cubic.subs(y, ((s-t)*x+c*h)/2).subs(h, s/3)
    assert sp.simplify(reduced+i*a*r/(54*z**2)) == 0
    edge_z = (r-i)/2
    kappa = 3*(1+i*r)/2
    assert sp.simplify(kappa*a/(9*edge_z**2)-sp.Rational(1, 3)) == 0
    assert sp.simplify(-i*kappa*a/(3*edge_z**2)+i) == 0


def coefficients(z, correction):
    # y=-x. Factor out exp(z*x) from all three ordinary derivatives.
    def rhs(y, state):
        w = state.reshape(3, 6)
        if 0 < y < 1:
            h = y*(1-y)
            f = np.exp(4-1/h)
            d = (1-2*y)/h**2
            q = f*d
            dq = f*(d*d-2/h**2-2*(1-2*y)**2/h**3)
        else:
            f = q = dq = 0.0
        out = z*w
        out[:2] -= w[1:]
        out[2] -= z**3*w[0]
        b = (1-1j/np.sqrt(3))/2
        out[2, 1:] += q*w[1, :-1]-b*dq*w[0, :-1]
        out[2, 2:] += -f*f*w[1, :-2]/2+b*f*q*w[0, :-2]
        out[2, 3:] -= correction*1j*np.sqrt(3)*f**3*w[0, :-3]/18
        return out.ravel()

    roots = z*np.exp(-2j*np.pi*np.arange(3)/3)
    basis = roots[None, :]**np.arange(3)[:, None]
    w = np.zeros((3, 6), complex)
    w[:, 0] = basis[:, 0]
    sol = solve_ivp(rhs, (1, 0), w.ravel(), method="DOP853", rtol=2e-12, atol=1e-15, max_step=0.01)
    assert sol.success and sol.t[-1] == 0
    modes = np.linalg.solve(basis, sol.y[:, -1].reshape(3, 6))
    for j in range(6):
        modes[1:, j] = (modes[1:, j]-modes[1:, :j]@modes[0, j:0:-1])/modes[0, 0]
    assert np.isfinite(modes).all()
    return modes[1:]


def main():
    algebra()
    for z in (1, 2+0.4j, 1-0.3j, 4*np.exp(-1j*np.pi/6)):
        u, v = coefficients(z, True)
        uncorrected, _ = coefficients(z, False)
        print(z, abs(u[3]), abs(uncorrected[3]), abs(u[5]))
        assert max(abs(u[1]), abs(u[3]), abs(v[2])) < 1e-11
        assert min(abs(uncorrected[3]), abs(v[1]), abs(u[5])) > 1e-8
    print("ALL PASS")


if __name__ == "__main__":
    main()
