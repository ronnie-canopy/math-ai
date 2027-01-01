"""Claude. Checks for notes/cut-capacity-search.md: the dual pair game and the class of directed hyperedge cuts."""
import numpy as np
from scipy.optimize import linprog

rng = np.random.default_rng(11)


def tables(n):
    V = 2**n - 1
    pairs = [(i, j) for i in range(n) for j in range(i + 1, n)]
    inc = np.array([[A >> i & 1 for A in range(1, V + 1)] for i in range(n)], float)
    inside = np.array([[A >> i & A >> j & 1 for A in range(1, V + 1)] for i, j in pairs], float)
    sep = np.array([[A >> i & 1 and not A >> j & 1 for A in range(1, V + 1)] for i in range(n) for j in range(n) if i
                    != j], float)
    cut = np.array([[(A >> i ^ A >> j) & 1 for A in range(1, V)] for i, j in pairs], float)
    return V, pairs, inc, inside, sep, cut


def numbers(f, n):
    """Least G/sigma over covers, largest dominating pair game, and M. f is indexed by subsets, f(empty)=f(i)=0."""
    V, pairs, inc, inside, sep, cut = tables(n)
    g = f[1:]
    # covers scaled so that sigma = 1: minimize s f(V) - sum c f(e), incidences all s
    r = linprog(np.r_[-g, f[V]], A_ub=np.c_[-sep, np.zeros(len(sep))], b_ub=-np.ones(len(sep)),
                A_eq=np.c_[inc, -np.ones(n)], b_eq=np.zeros(n))
    # z(e) + lambda(pairs inside e) >= f(e), equality at V, maximize lambda
    q = linprog(np.r_[np.zeros(n), -np.ones(len(pairs))], A_ub=-np.r_[inc, inside].T, b_ub=-g,
                A_eq=np.ones((1, n + len(pairs))), b_eq=[f[V]])
    I = f[V] - f[1:V] - f[1:V][::-1]
    M = linprog(-np.ones(len(pairs)), A_ub=cut.T, b_ub=I)
    return r.fun, -q.fun, -M.fun


def entropy_f(n):
    P = rng.random((2,) * n)**int(rng.integers(1, 14)) * (rng.random((2,) * n) < rng.choice([.3, .6, 1]))
    P[(0,) * n] += .01
    P /= P.sum()

    def H(p):
        p = p[p > 0]
        return -(p * np.log(p)).sum()
    h = np.array([0.] + [H(P.sum(tuple(i for i in range(n) if not A >> i & 1)).ravel()) for A in range(1, 2**n)])
    return np.array([sum(h[1 << i] for i in range(n) if A >> i & 1) - h[A] for A in range(2**n)])


low = 9
for t in range(200):
    n = 4 + t % 2
    f = entropy_f(n)
    if f[-1] < 1e-4:
        continue
    a, b, M = numbers(f, n)
    assert abs(a - b) < 1e-6 * max(1, a) and b <= M + 1e-7
    low = min(low, a / M)
print("200 laws: least G/sigma equals the largest pair game; least ratio to M %.4f" % low)

low = 9
for t in range(200):
    n = 4 + t % 2
    D = np.zeros(2**n)
    W = 0
    fair = 0
    for _ in range(int(rng.integers(1, 7))):
        T, U = (int(x) for x in rng.integers(1, 2**n, 2))
        if T == U and bin(T).count("1") == 1:
            continue
        w = rng.random()
        W += w
        D += w * np.array([bool(A & T) and (A & U) != U for A in range(2**n)])
    if W == 0:
        continue
    f = np.array([sum(D[1 << i] for i in range(n) if A >> i & 1) for A in range(2**n)]) - D
    a, b, M = numbers(f, n)
    EI = np.mean(f[-1] - f - f[::-1])
    assert a >= W - 1e-7 and EI <= 2 * W + 1e-9 and M <= 2 * EI + 1e-7
    low = min(low, a / M)
print("200 hyperedge systems: G/sigma >= W, mean cut <= 2W, M <= 4W; least ratio to M %.4f" % low)
worst = 0
for t in range(200):                                    # the two identities of Section 4
    n = int(rng.integers(3, 6))
    V = 2**n - 1
    f = entropy_f(n)
    h = -f   # the identities ignore modular terms
    inc = np.array([[A >> i & 1 for A in range(1, V + 1)] for i in range(n)], float)
    c = sum(linprog(rng.random(V), A_eq=inc, b_eq=np.ones(n)).x for _ in range(3)) / 3
    G = c @ h[1:] - h[V]
    G2 = c @ h[::-1][1:] - (c.sum() - 1) * h[V]
    worst = max(worst, abs(c @ (h[1:] + h[::-1][1:] - h[V]) - G - G2))
    order = [int(k) for k in rng.permutation(n)]
    total = 0
    for b, i in enumerate(order):
        for a, j in enumerate(order[:b]):
            before = sum(1 << k for k in order[:a])
            between = sum(1 << k for k in order[a + 1:b])
            for e in range(1, V + 1):
                if c[e - 1] > 0 and e >> i & 1 and not e >> j & 1:
                    S = before | e & between
                    total += c[e - 1] * (h[S | 1 << i] + h[S | 1 << j] - h[S | 1 << i | 1 << j] - h[S])
    worst = max(worst, abs(G - total))
assert worst < 1e-9
print("two identities on 200 laws: passed, error %.1e" % worst)
print("ALL PASS")
