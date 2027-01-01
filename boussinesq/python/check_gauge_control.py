"""IX.6.1. Full matrix averaging for a compactly supported primitive.

The finite-frequency test uses a polynomial envelope flat to order k
at both ends. Compare the untransformed equation with the bounded gauge
system at modest frequencies, and measure second-order convergence in
the latter system, including a first derivative at complex energy.
"""
from math import comb, factorial

import numpy as np
from scipy.integrate import solve_ivp


def matrices(k):
    n = 2*k+1
    a = np.eye(n, k=1, dtype=complex)
    x = np.eye(n, k=2-n, dtype=complex)
    y = 1j*np.eye(n, k=1-n, dtype=complex)
    p = y.copy()
    for _ in range(k):
        q = a@p-p@a
        assert not np.any(q@p-p@q)
        assert not np.any(y@p-p@y)
        p = q
    b = a@p-p@a
    d = b@p-p@b
    c = d@p-p@d
    assert not np.any(y@p-p@y)
    assert np.array_equal(d, -(-1)**k*n*x)
    assert np.any(c) == (k == 1)
    assert not np.any(c@p-p@c)
    return a, x, y, b, d, c


def example(k, z):
    a, x, y, b, d, c = matrices(k)
    n = 2*k+1
    # On [0,1] use t^(k+2)(1-t)^(k+2) with an explicit Leibniz rule.
    deg = k+2

    def primitive(t, m):
        return (4*t*(1-t))**deg*np.cos(m*t)

    def raw(t, m):
        order = k+1
        s = 0.
        for i in range(order+1):
            for j in range(order-i+1):
                q = order-i-j
                s += (comb(order, i)*comb(order-i, j)*factorial(deg)**2
                      / (factorial(deg-i)*factorial(deg-j))*t**(deg-i)
                      * (1-t)**(deg-j)*(-1)**j*m**q*np.cos(m*t+q*np.pi/2))
        return s*4**deg

    def solve(kind, m):
        def ode(t, v):
            base = a+(t-z)*y
            if kind == "raw":
                g = base+raw(t, m)*y
            elif kind == "gauge":
                w = primitive(t, m)
                g = base+w*b+w*w*d/2+w**3*c/6
            else:
                g = base-(-1)**k*n/4*primitive(t, 0)**2*x
            # Propagate the energy derivative with zero initial condition.
            t, tz = v.reshape(2, n, n)
            return np.stack([g@t, g@tz-y@t]).reshape(-1)

        initial = np.stack([np.eye(n, dtype=complex), np.zeros((n, n))])
        sol = solve_ivp(ode, (0., 1.), initial.reshape(-1), method="DOP853",
                        rtol=1e-12, atol=2e-14, max_step=.01 if not m else .8/m)
        assert sol.success
        return sol.y[:, -1].reshape(2, n*n)

    raw_err = np.linalg.norm(solve("raw", 12)-solve("gauge", 12))
    mean = solve("mean", 0)
    errors = np.array([np.linalg.norm(solve("gauge", m)-mean, axis=1) for m in [100, 200, 400]])
    ratios = errors[:-1]/errors[1:]
    print(n, z, raw_err, ratios, errors[-1])
    assert raw_err < 1e-6 and np.all((ratios > 3.7) & (ratios < 4.3))


if __name__ == "__main__":
    for k in range(1, 11):
        matrices(k)
    for k in (1, 2, 3):
        example(k, .7+.2j)
    print("ALL PASS")
