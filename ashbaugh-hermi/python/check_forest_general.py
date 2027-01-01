"""Exact forest checks and floating-point oscillator loop diagnostics for heat-trace-bound.tex."""
from itertools import combinations, product
from math import cosh, pi, tanh

import numpy as np
import sympy as sp


def forest_counts(n, edges, masses):
    """Every vertex chooses a parent or declares itself a root."""
    options = [[i] for i in range(n)]
    for i, j in edges:
        options[i].append(j)
        options[j].append(i)
    total, marginals = 0, [0]*n
    for parents in product(*options):
        roots = [i for i in range(n) if parents[i] == i]
        reached = set(roots)
        for _ in range(n):
            reached.update(i for i in range(n) if parents[i] in reached)
        if len(reached) != n:
            continue
        weight = sp.prod(masses[i] for i in roots)
        total += weight
        for i in roots:
            marginals[i] += weight
    return total, marginals


def check_graph(n, edges, masses):
    L = sp.zeros(n)
    for i, j in edges:
        L[i, i] += 1
        L[j, j] += 1
        L[i, j] -= 1
        L[j, i] -= 1
    if len(L.nullspace()) != 1:
        return False
    X = sp.diag(*masses)
    P = L + X
    total, counts = forest_counts(n, edges, masses)
    assert P.det() == total
    R = P.inv()
    theta = [masses[i]*R[i, i] for i in range(n)]
    assert [t*total for t in theta] == counts
    assert all(0 < t < 1 for t in theta) and sum(theta) > 1
    # Common translation is a null direction of the Holder comparison.
    assert (X.inv() - R).nullspace() == [sp.Matrix(masses)/masses[-1]]
    if edges == [(0, 1), (1, 2)] and masses == [1]*3:
        assert counts == [5, 4, 5] and total == 8
    return True


def check_loop():
    for u in (.1, .7, 2, 6):
        for m in (3, 4, 9, 32, 127):
            rho = np.array([cosh(u*(1-2*j/m))/cosh(u) for j in range(m)])
            spectrum = np.fft.rfft(rho).real
            beta = m*tanh(u/m)/tanh(u)
            assert abs(spectrum[0]*beta/m-1) < 1e-12
            assert np.all(spectrum[1:] < spectrum[0])
            ratio = 1/(1+(np.sin(pi/m)/np.sinh(u/m))**2)
            assert abs(spectrum[1]/spectrum[0]-ratio) < 1e-12


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions required")
    count = 0
    for n in range(2, 6):
        pairs = list(combinations(range(n), 2))
        for m in range(n-1, len(pairs)+1):
            for edges in combinations(pairs, m):
                count += check_graph(n, list(edges), list(range(1, n+1)))
    assert count == 1+4+38+728
    check_graph(3, [(0, 1), (1, 2)], [1]*3)
    print(count, "connected labelled graphs with unequal root weights passed")
    check_loop()
    print("20 loop covariance diagnostics passed")
