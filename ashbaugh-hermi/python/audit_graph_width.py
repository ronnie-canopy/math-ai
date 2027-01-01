"""Floating point cross-checks for notes/graph-width-referee.md. Run with numpy and scipy."""
from itertools import product

import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import logsumexp


def bounds(value, var, span):
    if span == 0:
        low = high = var / 2
    else:
        low = var * (np.expm1(-span) + span) / span**2
        high = var * (np.expm1(span) - span) / span**2
    if not low - 1e-9 <= value <= high + 1e-9:
        raise AssertionError((low, value, high))


def graph_tests():
    rng = np.random.default_rng(7353)
    count = 0
    for n in range(2, 9):
        subsets = np.array(list(product([False, True], repeat=n))[1:])
        for _ in range(8):
            edges = np.triu(rng.uniform(.1, 2, (n, n)), 1)
            edges += edges.T
            lap = np.diag(edges.sum(axis=1)) - edges
            x = np.exp(rng.uniform(-3, 3, n))
            logw = subsets @ np.log(x) + np.array([
                np.linalg.slogdet(lap[np.ix_(~s, ~s)])[1] for s in subsets])
            logw -= logsumexp(logw)
            kernel = np.sqrt(np.outer(x, x)) * np.linalg.inv(lap + np.diag(x))
            for a in (rng.uniform(-2, 2, n), rng.uniform(0, 2, n),
                      np.full(n, -1.2), np.zeros(n)):
                y = subsets @ a
                yc = y - np.exp(logw) @ y
                var = np.exp(logw) @ yc**2
                check = kernel.diagonal() @ (a*a) - a @ (kernel**2) @ a
                np.testing.assert_allclose(var, check, rtol=1e-10, atol=1e-12)
                bounds(logsumexp(logw + yc), var, np.ptp(np.r_[0., a]))
                count += 1
    return count


def loop_tests():
    count = 0
    for w, j, amplitude in product((.15, 1., 3., 8.), (1, 2, 5), (.1, .7, 1.5)):
        p_star = 2.5 if j == 2 else .4 if j == 5 else 1.
        u = w / np.sqrt(p_star)

        def ode(s, y):
            p = p_star*np.exp(amplitude*np.cos(2*np.pi*j*s))
            return 2*u*np.array([y[2], y[3], p*y[0], p*y[1]])
        sol = solve_ivp(ode, (0., 1.), [1., 0., 0., 1.], method="DOP853",
                        rtol=1e-12, atol=1e-14, max_step=1/(20*j))
        if not sol.success:
            raise RuntimeError(sol.message)
        trace = sol.y[0, -1] + sol.y[3, -1]
        value = np.log((trace-2)/(4*np.sinh(w)**2))
        beta = w/np.tanh(w)
        var = beta*(1-2*w*w/(4*w*w+(np.pi*j)**2))*amplitude**2/2
        bounds(value, var, 2*amplitude)
        count += 1
    return count


if __name__ == '__main__':
    print("Finite graph cases", graph_tests())
    print("Periodic ODE cases", loop_tests())
