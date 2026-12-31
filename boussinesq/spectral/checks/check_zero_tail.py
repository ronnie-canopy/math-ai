"""Part III, fixed-energy limits and the zero-energy tail.

Compare the symmetric square with a separate cubic ODE, then approach zero
through imaginary energies on one fixed long random sample. For independent
uniform projective angles the reciprocal-square formula has a known Cauchy
tail constant. This last model tests the normalization only. Finite samples
do not show existence of an infinite-volume boundary value.
"""

import numpy as np
import sympy as sp
from check_cell_stress import B0, bump, direct, taylor, weyl_lines
from scipy.integrate import solve_ivp


def square(v):
    a, b = v
    return np.array([a*a, 2*a*b, 2*b*b])


def second(a):
    def rhs(x, y):
        return (np.array([[0, 1], [-a*bump(x)/4, 0]]) @ y.reshape(2, 2)).ravel()

    sol = solve_ivp(rhs, (0, 1), np.eye(2).ravel(), method="DOP853",
                    max_step=.025, rtol=2e-13, atol=1e-15)
    assert sol.success
    return sol.y[:, -1].reshape(2, 2)


def line(amps, backward):
    v = np.array([1., 0.])
    for a in amps[::-1]:
        m = second(a)
        v = np.linalg.solve(m, v) if backward else m @ v
        v /= np.linalg.norm(v)
    return square(v)


def main():
    a, b, c, d = sp.symbols("a b c d")
    form = sp.Matrix([[0, 0, 1], [0, -1, 0], [1, 0, 0]])
    pairing = (sp.Matrix(square((a, b))).T * form * sp.Matrix(square((c, d))))[0]
    assert sp.expand(pairing-2*(a*d-b*c)**2) == 0

    v = np.array([.5, -.3])
    err = max(np.linalg.norm(direct(0., amp, "Q") @ square(v)-square(second(amp) @ v))
              for amp in (-5., 0., 3.))
    print(f"Symmetric square vs cubic transfer {err:.2e}")
    assert err < 1e-11

    left, right = np.random.default_rng(86).uniform(-6., 6., (2, 160))
    x, y = line(left, False), line(right, True)
    target = 1j*x[0]*y[0]/(y @ B0 @ x)
    for delta in (1.e-3, 1.e-5, 1.e-7, 1.e-9):
        psi, chi = weyl_lines(taylor(1j*delta, 'Q'), left[None, :], right[None, :])
        v, w = psi[0], chi[0]
        g = 1j*v[0]*w[0].conjugate()/(w.conj() @ B0 @ v)
        line_err = max(np.linalg.norm(np.cross(v, x))/np.linalg.norm(x),
                       np.linalg.norm(np.cross(w, y))/np.linalg.norm(y))
        rel = abs(g/target-1)
        print(f"height {delta:.0e}, line error {line_err:.2e}, relative Green error {rel:.2e}")
    assert line_err < 1e-5 and rel < 1e-5

    # For independent standard Cauchy slopes the difference has scale two.
    rng = np.random.default_rng(652)
    diff = np.diff(rng.standard_cauchy((2, 1000000)), axis=0)[0]
    for s in (1., 10., 100., 1000.):
        prob = np.mean(abs(diff) < 1/np.sqrt(2*s))
        exact = 2/np.pi*np.arctan(1/np.sqrt(8*s))
        print(f"s={s:g}, scaled tail {np.sqrt(s)*prob:.4f}, exact {np.sqrt(s)*exact:.4f}")
        assert abs(prob-exact) < 6*np.sqrt(exact*(1-exact)/len(diff))
    print("ALL PASS")


if __name__ == "__main__":
    main()
