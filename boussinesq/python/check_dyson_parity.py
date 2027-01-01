"""XII.5.2. Enumerate all proper marginals and the expanded Markov edges
exactly. Check the compressed smooth cell independently by ODE integration.
Only the transfer identities are tested here, not spectral asymptotics.
"""
from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations, product

import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq


def check_law(d, q):
    # The common renewal vertex has weight 1/E(length). Take kappa=1.
    mean = F(2*d+5, 2)
    root = 1/(2*q)
    mass = variance = drift = 0
    for r in (d+1, d+2):
        words = list(product((0, 1), repeat=r))
        weights = [(q if sum(w) % 2 else 1-q)/2**(r-1) for w in words]
        for sites in combinations(range(r), d):
            marginal = defaultdict(F)
            for word, weight in zip(words, weights, strict=True):
                marginal[tuple(word[i] for i in sites)] += weight
            assert len(marginal) == 2**d and set(marginal.values()) == {F(1, 2**d)}
        for word, weight in zip(words, weights, strict=True):
            flow = weight/(2*mean)
            # Potential at the start of each tail edge, computed backwards.
            c = [root]
            for bit in reversed(word):
                c.append((-1)**bit*c[-1])
            c.reverse()
            for j, bit in enumerate(word):
                assert (-1)**bit*c[j+1]-c[j] == 0
            delta = 1+c[0]-root
            drift += flow*delta
            variance += flow*delta**2
            mass += (r+1)*flow
    assert mass == 1 and drift == 0
    assert variance == (1-q)/(mean*q)


def smooth():
    def profile(x):
        t = (x-0.5)/0.4
        return np.exp(-1/(1-t*t)) if abs(t) < 1 else 0.

    def transfer(b, copies):
        def ode(x, y):
            z = copies*x
            q = b*copies**2*profile(z-int(z))
            return (y[1], -q*y[0], y[3], -q*y[2])
        sol = solve_ivp(ode, (0, 1), [1, 0, 0, 1], method="DOP853",
                        rtol=2e-12, atol=1e-14, max_step=0.01)
        assert sol.success
        return sol.y[:, -1].reshape(2, 2).T

    b = brentq(lambda x: np.trace(transfer(x, 1)), 0, 25, xtol=1e-12)
    B = transfer(b, 1)
    C = transfer(b, 2)
    assert np.linalg.norm(C+np.eye(2)) < 1e-9
    assert np.linalg.norm(B@B-C) < 1e-9


def main():
    for d in range(1, 6):
        for q in (F(1), F(1, 2), F(1, 7), F(4, 5)):
            check_law(d, q)
    smooth()
    print("ALL PASS")


if __name__ == "__main__":
    main()
