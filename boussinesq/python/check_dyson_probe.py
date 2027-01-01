"""Single free-seam probe. Check the observation matrix over a stretch run,
the corrected variance on its expanded Markov path and the sign of the
multipliers for a smooth ODE cell. These tests do not integrate spectral mass.
"""
from itertools import product

import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp


def exact_run(m):
    # Positive local profile 1-t^2 on [0,1/4], tested as a polynomial
    # weight only. The proof uses a compactly supported smooth bump instead.
    t = sp.Symbol("t")
    weights = list(range(m, -m-1, -2))
    b = [sp.integrate((1-t**2)*(1+t)**(m-j)*(1-t)**j, (t, 0, sp.Rational(1, 4)))
         for j in range(m+1)]
    nodes = [sp.Integer(2)**p for p in weights]
    obs = sp.Matrix(m+1, m+1, lambda i, j: b[j]*nodes[j]**i)
    expected = sp.prod(b) * sp.prod(nodes[j]-nodes[i] for j in range(m+1) for i in range(j))
    assert obs.det() == expected != 0


def renewal(M):
    # Place the random edge at the start of the run, not at its end.
    q = sp.Symbol("q", positive=True)
    root = M/(2*q)
    drift = variance = 0
    for r in (3, 4):
        for tail in product((1, -1), repeat=r):
            odd = sp.prod(tail) == -1
            prob = (q if odd else 1-q)/2**r
            c = root
            for sign in reversed(tail):
                c *= sign
            c += M-1
            delta = 1+c-root
            drift += prob*delta
            variance += prob*delta**2
    assert sp.simplify(drift) == 0
    assert sp.simplify(variance - M**2*(1-q)/q) == 0


def smooth_run():
    def ode(x, y):
        t = (x-0.5)/0.35
        a = 12*np.exp(-1/(1-t*t)) if abs(t) < 1 else 0.
        return (y[1], a*y[0], y[3], a*y[2])
    sol = solve_ivp(ode, (0, 1), [1, 0, 0, 1], method="DOP853", rtol=1e-12, atol=1e-14, max_step=0.01)
    assert sol.success
    T = sol.y[:, -1].reshape(2, 2).T
    mu, v = np.linalg.eig(T)
    assert min(mu) > 0 and max(mu) > 1.1 and abs(mu.prod()-1) < 1e-10
    v /= v[0]
    assert min(1+0.05*v[1]) > 0
    # Direct propagation compared with the predicted readout at t=0.05.
    for j in range(7):
        val = np.array([1., 0.05]) @ np.linalg.matrix_power(T, j) @ v
        assert np.max(np.abs(val - (1+0.05*v[1])*mu**j)) < 1e-9


def main():
    for m in (1, 2, 4, 6):
        exact_run(m)
        renewal(m+1)
    smooth_run()
    print("ALL PASS")


if __name__ == "__main__":
    main()
