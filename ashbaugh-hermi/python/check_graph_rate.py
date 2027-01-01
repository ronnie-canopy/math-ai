"""Finite graph checks of the cyclic shift identity and transform diagnostics."""
from collections import Counter
from itertools import product
from math import exp, perm, sqrt

from check_heat_graph import queue_polynomial


def rotated_area(words, n):
    counts = Counter(words)
    path = [0]
    for i in range(n):
        path.append(path[-1] + counts[i] - 1)
    r = min(range(n), key=path.__getitem__)
    rotated = path[r:n] + [x - 1 for x in path[:r]]
    assert min(rotated) == path[r] and path[-1] == -1
    return sum(path[:-1]) - n * path[r] - r


def transform(n, tau):
    # Dynamic programming for the queue with labelled choices. Scale by
    # factorials using a Poisson offspring distribution conditioned on size.
    import numpy as np
    from scipy.signal import convolve
    from scipy.special import gammaln
    idx = np.arange(n, dtype=float)
    weights = np.exp(-1 - gammaln(idx + 1))
    tilt = np.exp(-2 * sqrt(tau) * idx / n**1.5)
    p = np.zeros(n)
    p[0] = 1
    for left in range(n, 1, -1):
        # p[q-1] before processing a vertex, q>=1. Keep live queues only.
        p = convolve(p * tilt[:left], weights[:left], method="auto")[1:left]
    return p[0] * exp(-1 + n - (n-1)*np.log(n) + gammaln(n+1))


if __name__ == "__main__":
    from math import pi

    from scipy.special import ai_zeros
    if not __debug__:
        raise SystemExit("Enable assertions")
    for n in range(2, 8):
        c = queue_polynomial(n)
        assert 2*sum(m*v for m, v in c.items()) == sum(
            perm(n, j)*n**(n-1-j) if j < n else perm(n, j)//n
            for j in range(3, n+1))
        assert Counter(rotated_area(w, n) for w in product(range(n), repeat=n-1)) == Counter(
            {m: n*v for m, v in c.items()})
        for tau in (0, .1, 1, 4):
            direct = sum(v*exp(-2*sqrt(tau)*m/n**1.5) for m, v in c.items())/n**(n-2)
            assert abs(direct - transform(n, tau)) < 1e-12
    print("PASS exact rotations through n=7. Floating diagnostics follow.")
    zeros = ai_zeros(100)[0]
    for tau in (.1, 1, 4):
        limit = sqrt(8*pi*tau)*sum(exp((2*tau)**(1/3)*x) for x in zeros)
        print("tau, limit", tau, limit)
        for n in (32, 128, 512, 2048):
            value = transform(n, tau)
            print(n, value, "scaled difference", (value-limit)*sqrt(n))
