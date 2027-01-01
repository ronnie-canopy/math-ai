"""Codex. Explore the cut-capacity criterion in notes/sign-stability.md."""
from itertools import combinations

import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix


def matrices(n):
    # Variables: supermodular total correlations f(S) followed by graph weights.
    V = (1<<n)-1
    pairs = [(1<<i, 1<<j) for i, j in combinations(range(n), 2)]
    m = len(pairs)
    N = V+1+m
    rows = []
    for i, j in pairs:
        for S in range(V+1):
            if S&(i|j):
                continue
            r = np.zeros(N)
            r[S|i] = r[S|j] = 1
            r[S] = r[S|i|j] = -1
            rows.append(r)
    for S in range(1, 1<<(n-1)):
        r = np.zeros(N)
        r[S] = r[V^S] = 1
        r[V] = -1
        r[V+1:] = [bool(S&i) != bool(S&j) for i, j in pairs]
        rows.append(r)
    eq = np.zeros((n+2, N))
    for i in range(n):
        eq[i, 1<<i] = 1
    eq[n, 0] = 1
    eq[n+1, V+1:] = 1
    rhs = np.zeros(n+2)
    rhs[-1] = 1
    M = csr_matrix(np.array(rows))
    incidence = np.array([[int(bool(S&(1<<i))) for S in range(1, V)] for i in range(n)])
    return M, eq, rhs, incidence, pairs


def scan(n, trials=30):
    M, E, rhs, H, pairs = matrices(n)
    V = 2**n-1
    rng = np.random.default_rng(n)
    worst = (1, None)
    # Optimize both sparse covers and balanced pair designs.
    sep = np.array([[int(bool(S&i) and not bool(S&j)) for S in range(1, V)]
                  for i, j in pairs])
    for it in range(trials):
        b = rng.choice([.2, .35, .5, .65, .8])
        lp = linprog(rng.normal(size=V-1), A_eq=H, b_eq=np.ones(n),
                   A_ub=-sep, b_ub=-b*np.ones(len(pairs)), method="highs")
        assert lp.success
        c = lp.x
        sigma = min(sep@c)
        obj = np.zeros(M.shape[1])
        obj[V] = 1
        obj[1:V] = -c
        ans = linprog(obj, A_ub=M, b_ub=np.zeros(M.shape[0]), A_eq=E, b_eq=rhs, method="highs")
        assert ans.success
        ratio = ans.fun/sigma
        if ratio < worst[0]:
            worst = ratio, [(i+1, round(v, 3)) for i, v in enumerate(c) if v > 1e-6]
    print(n, trials, worst, flush=True)


if __name__ == "__main__":
    for n in (3, 4, 5, 6, 7):
        scan(n)
