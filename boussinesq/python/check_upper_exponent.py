"""#234. Fixed smooth all-order example for both Gramians of #228.

Symbolic reduction of order and flux generator. Cubic means computed by
integrating in quasi-derivatives then transforming the input to ordinary jets.
The bounded ratios are finite-window diagnostics, not asymptotic proofs.
"""

import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp


def symbolic():
    x = sp.Symbol("x", real=True)
    a, j = (sp.Function(s)(x) for s in ("A", "J"))
    y, v = a*sp.cos(x), sp.sin(x)/a + j*a*sp.cos(x)
    q = 1 - a.diff(x, 2)/a + 2*a.diff(x)*sp.tan(x)/a
    assert sp.trigsimp(y.diff(x, 2)+q*y) == 0
    w = y*v.diff(x) - v*y.diff(x)
    assert sp.trigsimp(w.subs(j.diff(x), 2*a.diff(x)*sp.tan(x)/a**3)-1) == 0
    h = x+sp.sin(2*x)/2
    assert sp.trigsimp(h.diff(x)*sp.tan(x)-sp.sin(2*x)) == 0
    # The anti-diagonal invariant in the scaled symmetric power frame.
    u = sp.Symbol("Q", real=True)
    for m in range(2, 18, 2):
        gen = sp.zeros(m+1)
        b = sp.zeros(m+1)
        for i in range(m+1):
            b[i, m-i] = (-1)**i*sp.binomial(m, i)
            if i < m:
                gen[i, i+1] = m-i
                gen[i+1, i] = -(i+1)*u
        assert (gen.T*b+b*gen).is_zero_matrix
        assert sp.prod(m-i for i in range(m)) == sp.factorial(m)


def potential(x, d):
    h = x + np.sin(2*x)/2
    hp = 2*np.cos(x)**2
    r = h/(1+h*h)
    logprime = -d*r*hp
    logsecond = -d*((1-h*h)*hp**2/(1+h*h)**2-2*r*np.sin(2*x))
    return 1-logsecond-logprime**2-2*d*r*np.sin(2*x)


def gram(length, eta, side, d):
    def rhs(x, state):
        y = state[:9].reshape(3, 3)
        q = potential(x, d)
        a = np.array([[0, 1, 0], [-2*q, 0, 1], [eta, -2*q, 0]])
        return np.r_[(a@y).ravel(), side*np.outer(y[0], y[0]).ravel()/length]

    init = np.eye(3)
    init[2, 0] = 2*potential(0, d)
    sol = solve_ivp(rhs, (0, side*length), np.r_[init.ravel(), np.zeros(9)],
                    method="DOP853", rtol=3e-10, atol=2e-12)
    assert sol.success
    if eta == 0:
        t = side*length
        h = t+np.sin(2*t)/2
        predicted = (1+h*h)**(-d)*np.cos(t)**2
        assert abs(sol.y[:3, -1]@[1, 0, -2*potential(0, d)]-predicted) < 1e-7
    return sol.y[9:, -1].reshape(3, 3)


def projection(length, alpha, factor):
    """Truncate to Q=1 beyond |x|=factor*L. In modified jets the flux
    is constant, so reflection gives the other annihilator at the origin.
    """
    eta = 1/length
    t = np.roots([1, 0, 4, -eta])
    rate, = t.real[t.real > 0]

    def rhs(x, state):
        a, b, c = state
        q = potential(x, alpha/4)
        return (b, c-2*q*a, eta*a-2*q*b)

    sol = solve_ivp(rhs, (-factor*length, 0), [1, rate, rate**2+2],
                    method="DOP853", rtol=1e-9, atol=1e-11)
    assert sol.success
    w = sol.y[:, -1]
    flux = np.array([[0, 0, 1], [0, -1, 0], [1, 0, 0]])
    row = (w*[1, -1, 1])@flux
    p = np.outer(w, row)/(row@w)
    assert np.linalg.norm(p@p-p) < 1e-8
    k = (p@flux+flux@p.T-flux)/2
    norm = np.diag([length**(-alpha/2), 1, length**(alpha/2)/2])
    return np.linalg.norm(p, 2), np.linalg.eigvalsh(norm@k@norm)


def truncation_test():
    alpha = .6
    for length in (8, 32, 128):
        p, eig = projection(length, alpha, 16)
        other, vals = projection(length, alpha, 24)
        print("truncated", length, p/length**alpha, eig, abs(p/other-1))
        assert abs(p/other-1) < .02
        assert np.allclose(eig, vals, rtol=.02, atol=1e-6)
        assert .01 < p/length**alpha < 20 and eig[0] > .001 and eig[-1] < 20


def main():
    symbolic()
    truncation_test()
    for alpha in (.35, .75):
        for length in (12, 48, 192):
            for eta in (0, 1/length):
                pair = [gram(length, eta, s, alpha/4) for s in (-1, 1)]
                carrier = sum(np.linalg.inv(np.eye(3)+g) for g in pair)
                gap = np.linalg.eigvalsh(carrier)[0]
                lo, _, hi = np.linalg.eigvalsh(sum(pair))
                scale = length**alpha
                ratios = np.array([gap*scale, lo*scale, hi/scale])
                print(alpha, length, eta, ratios)
                assert np.all((ratios > .001) & (ratios < 100))
    print("ALL PASS")


if __name__ == "__main__":
    main()
