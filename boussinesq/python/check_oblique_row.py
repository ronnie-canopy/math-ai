"""#321. One analytic potential, two angular sectors for the dual row.

Compare local differential iteration with backward integration on the
measurement ray and with conserved flux at the opposite real-energy edge.
Use ordinary jets. The q term in the concomitant matters at finite radius.
"""

import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp


def algebra():
    a, b, c, d, e, f, g, h, j, x, y, X, Y, l = sp.symbols("a b c d e f g h j x y X Y l")
    E = sp.Matrix([[f, g], [h, j]])
    row = sp.Matrix([[b, c]])

    def ric(t):
        return sp.Matrix([d, e])+E*t-t*(a+(row*t)[0])
    t, T = sp.Matrix([x, y]), sp.Matrix([X, Y])
    G = E-t*row
    rate = a+(row*T)[0]
    diff = ric(T)-ric(t)
    assert (diff-(G-sp.eye(2)*rate)*(T-t)).expand() == sp.zeros(2, 1)
    L = sp.Matrix([[1, l]])
    dl = (G[0, 0]-G[1, 1])*l-G[0, 1]+l*l*G[1, 0]
    assert sp.expand(dl*(Y-y)+(L*diff)[0]-((L*G)[0]-rate)*(L*(T-t))[0]) == 0


def compare(z, sign, edge):
    roots = np.exp(sign*2j*np.pi*np.arange(3)/3)
    V = roots[None, :]**np.arange(3)[:, None]
    # q=cos(x), p=sin(x), alpha=-ip-q'/2

    def mat(q, s):
        return np.outer(roots/3, (0.5-1j)*s/z**2-q*roots/z)

    def rhs(t, l, B):
        G = B[1:, 1:]-np.outer(t, B[0, 1:])
        return np.r_[B[1:, 0]+G@t-B[0, 0]*t,
                     (G[0, 0]-G[1, 1])*l-G[0, 1]+l*l*G[1, 0]]
    gaps = z*np.array([roots[1]-1, roots[2]-1, roots[1]-roots[2]])

    def full(x, u):
        return gaps*u+rhs(u[:2], u[2], mat(np.cos(x), np.sin(x)))

    # t is stable forward in both cases. Ignore the row during this solve.
    sol = solve_ivp(lambda x, u: full(x, np.r_[u, 0j])[:2], (-3., 3.),
                    np.zeros(2, complex), dense_output=True, method="DOP853",
                    rtol=1e-12, atol=1e-15)
    assert sol.success
    t = sol.sol(0.)
    if edge:
        D = np.diag([1, z, z*z])@V
        H = D.conj().T@np.array([[1, 0, 1], [0, -1, 0], [1, 0, 0]])@D
        row = np.r_[1, t].conj()@H
        assert abs(row@np.r_[1, t]) < 1e-9
        target = row[2]/row[1]
    else:
        rev = solve_ivp(lambda x, u: [full(x, np.r_[sol.sol(x), u])[2]],
                        (3., 0.), [0j], method="DOP853", rtol=1e-12, atol=1e-15)
        assert rev.success
        target = rev.y[0, -1]

    # Taylor coefficients via discrete Fourier extraction on a complex circle.
    grid = 48
    points = np.exp(2j*np.pi*np.arange(grid)/grid)
    B = [mat(np.cos(x), np.sin(x)) for x in points]
    u = np.zeros((grid, 3), complex)
    errors = []
    for _ in range(7):
        coeff = np.fft.fft(u, axis=0)/grid
        coeff[20:] = 0
        deriv = np.fft.ifft(np.roll(coeff*np.arange(grid)[:, None], -1, axis=0), axis=0)*grid
        F = np.array([rhs(v[:2], v[2], b) for v, b in zip(u, B, strict=True)])
        u = (deriv-F)/gaps
        errors.append(abs(u.mean(axis=0)[2]-target))
    print(sign, edge, errors[0], errors[-1])
    assert errors[-1] < 1e-9 and errors[-1] < 1e-4*errors[0]


def main():
    algebra()
    for sign in (-1, 1):
        compare(24*np.exp(-sign*0.28j), sign, False)
        compare(24*np.exp(sign*1j*np.pi/6), sign, True)
    print("ALL PASS")


if __name__ == "__main__":
    main()
