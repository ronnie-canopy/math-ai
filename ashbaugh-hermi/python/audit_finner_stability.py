"""Claude. Checks for notes/finner-stability.md. Diagnostics, not a proof.

1. Linear programs: the largest total correlation of a supermodular function with
   deficit one equals K = max (|A|-1)/(c(A)-1) over sets A of at least two vertices.
2. Random laws and random densities on small product spaces: the entropy bound,
   the identity for -log Z and the bound for the distance to a product density.
"""
import numpy as np
from scipy.optimize import linprog

rng = np.random.default_rng(1)


def size(S):
    return bin(S).count("1")


def cover(d, k):
    """Random edges with weights that sum to one at every vertex, or None."""
    E = sorted({int(rng.integers(1, 2**d)) for _ in range(k)})
    M = np.array([[e >> i & 1 for e in E] for i in range(d)], float)
    r = linprog(rng.normal(size=len(E)), A_eq=M, b_eq=np.ones(d), bounds=[(0.02, None)] * len(E))
    return (E, r.x) if r.success else None


def constant(d, E, c):
    def meet(A):
        return sum(x for x, e in zip(c, E) if e & A)
    q = [(size(A) - 1, meet(A) - 1) for A in range(2**d) if size(A) > 1]
    return None if min(b for _, b in q) < 1e-6 else max(a / b for a, b in q)


def program(d, E, c):
    N, rows = 2**d, []
    for i in range(d):
        for j in range(i):
            for S in range(N):
                if not (S >> i & 1 or S >> j & 1):
                    r = np.zeros(N)
                    r[S | 1 << i] += 1
                    r[S | 1 << j] += 1
                    r[S] -= 1
                    r[S | 1 << i | 1 << j] -= 1
                    rows.append(r)
    last = np.zeros(N)
    last[N - 1] = 1
    for e, x in zip(E, c):
        last[e] -= x
    cost = np.zeros(N)
    cost[N - 1] = -1
    s = linprog(cost, A_ub=np.array(rows + [last]), b_ub=[0] * len(rows) + [1],
                bounds=[(0, 0) if size(S) < 2 else (0, None) for S in range(N)])
    return -s.fun


count = 0
while count < 150:
    d = int(rng.integers(2, 6))
    h = cover(d, int(rng.integers(2, 9)))
    K = h and constant(d, *h)
    if K:
        assert abs(program(d, *h) / K - 1) < 1e-6, (d, h)
        count += 1
print("linear programs:", count, "agree with the formula")

for d in range(2, 8):                       # Loomis-Whitney: K = (d-1)^2
    E = [2**d - 1 - 2**i for i in range(d)]
    assert abs(constant(d, E, [1 / (d - 1)] * d) - (d - 1) ** 2) < 1e-9

count, worst, tight = 0, 9, 9
while count < 3000:
    d = int(rng.integers(2, 5))
    h = cover(d, int(rng.integers(2, 7)))
    K = h and constant(d, *h)
    if not K:
        continue
    E, c = h
    q = rng.integers(2, 4, d)
    mu = np.ones(q)
    for i in range(d):
        mu = mu * rng.dirichlet(np.ones(q[i])).reshape([-1 if j == i else 1 for j in range(d)])

    def marg(a, S):
        return a.sum(tuple(i for i in range(d) if not S >> i & 1), keepdims=True)

    def div(p, r):
        return float((p * np.log(p / r)).sum())
    base = rng.gamma(1, size=q) if rng.random() < .5 else np.ones(q)
    Q, P = [], np.ones(q)
    for e, x in zip(E, c):                  # laws near a common product, or arbitrary
        g = marg(mu, e) * (1 + rng.random() * (rng.gamma(rng.choice([.2, 1, 9]), size=marg(mu, e).shape) + 1e-9))
        g = g * marg(base, e)
        g /= g.sum()
        Q.append(g)
        P = P * (g / marg(mu, e)) ** x
    P = P * mu
    Z = P.sum()
    P /= Z
    L = -np.log(Z)

    def prod(S):
        return np.prod(np.broadcast_arrays(*[marg(P, 1 << i) for i in range(d) if S >> i & 1]), axis=0)
    V = 2**d - 1
    TC = {S: div(marg(P, S), prod(S)) for S in E + [V]}
    delta = TC[V] - sum(x * TC[e] for e, x in zip(E, c))
    assert abs(L - delta - sum(x * div(marg(P, e), g) for e, x, g in zip(E, c, Q))) < 1e-10
    assert TC[V] <= K * delta + 1e-10
    if delta > 1e-6:
        tight = min(tight, K * delta / TC[V])
    for e, x, g in zip(E, c, Q):
        gap = ((np.sqrt(g) - np.sqrt(prod(e))) ** 2).sum()
        assert gap <= (1 / x + K) * L + 1e-10
        if min(L, gap) > 1e-6:
            worst = min(worst, (1 / x + K) * L / gap)
    count += 1
print("random laws:", count, " least K*deficit/TC %.3f, least bound/distance %.3f" % (tight, worst))
print("ALL PASS")
