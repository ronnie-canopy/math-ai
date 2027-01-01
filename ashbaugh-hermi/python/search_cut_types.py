"""Claude. Least G/(sigma M) for laws and covers symmetric within each of a few classes of sites.

Alternates two linear programs: best submodular function and graph for a fixed cover, then best cover
for that function. Floating point search for a counterexample, not a proof.
Usage: search_cut_types.py SIZES SEED SECONDS, for example 8,8,8 1 40
"""
import sys
import time
from itertools import product

import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix


def build(sizes):
    t = len(sizes)
    K = list(product(*(range(s + 1) for s in sizes)))
    idx = {k: a for a, k in enumerate(K)}
    n = sum(sizes)
    types = [(i, j) for i in range(t) for j in range(i, t) if i != j or sizes[i] > 1]
    pairs = np.array([sizes[i] * sizes[j] if i != j else sizes[i] * (sizes[i] - 1) / 2 for i, j in types])
    r, c, v = [], [], []
    R = 0

    def up(k, *I):
        return tuple(k[a] + sum(i == a for i in I) for a in range(t))
    for k in K:
        for i, j in types:
            q = up(k, i, j)
            if q in idx:                                # h(S)+h(S+i+j) <= h(S+i)+h(S+j)
                for col, val in ((idx[k], 1), (idx[q], 1), (idx[up(k, i)], -1), (idx[up(k, j)], -1)):
                    r.append(R)
                    c.append(col)
                    v.append(val)
                R += 1
    full = tuple(sizes)
    nv = len(K)

    def cutrow(k):
        return [k[i] * (sizes[j] - k[j]) + k[j] * (sizes[i] - k[i]) if i != j else k[i] * (sizes[i] - k[i])
                for i, j in types]
    for k in K:
        o = tuple(s - a for s, a in zip(sizes, k))
        if 0 < sum(k) and k <= o and sum(o):            # y(cut) <= I(A), y per pair of each type
            for col, val in [(idx[k], -1), (idx[o], -1),
                             (idx[full], 1)] + [(nv + a, x) for a, x in enumerate(cutrow(k))]:
                r.append(R)
                c.append(col)
                v.append(val)
            R += 1
    A = coo_matrix((v, (r, c)), (R, nv + len(types))).tocsr()
    zero = [idx[tuple([0] * t)]] + [idx[tuple(int(a == b) for a in range(t))] for b in range(t)]
    bounds = [(0, 0) if a in zero else (None, 0) for a in range(nv)] + [(0, None)] * len(types)
    # cover: columns orbits, coverage of each class, separation of each ordered type
    C = np.array(K, float)
    cov = C / np.array(sizes)
    sep = []
    for i in range(t):
        for j in range(t):
            if i != j:
                sep.append(C[:, i] * (sizes[j] - C[:, j]) / (sizes[i] * sizes[j]))
            elif sizes[i] > 1:
                sep.append(C[:, i] * (sizes[i] - C[:, i]) / (sizes[i] * (sizes[i] - 1)))
    return dict(K=K, n=n, A=A, bounds=bounds, pairs=pairs, cov=cov.T, sep=np.array(sep), full=idx[full], nv=nv,
                types=types)


def cover(P, h):
    """Least gap at separation one, total coverage free."""
    m = P["nv"]
    cost = np.r_[h, -h[P["full"]]]
    Aeq = np.c_[P["cov"], -np.ones(len(P["cov"]))]
    cost[P["full"]] = 0
    s = linprog(cost, A_ub=-np.c_[P["sep"], np.zeros(len(P["sep"]))], b_ub=-np.ones(len(P["sep"])), A_eq=Aeq,
                b_eq=np.zeros(len(Aeq)),
                bounds=[(0, 50)] * (m + 1), method="highs")
    return (s.x[:m], s.x[m], s.fun) if s.status == 0 else None


def law(P, w, p):
    c = np.r_[w, np.zeros(len(P["types"]))]
    c[P["full"]] -= p
    s = linprog(c, A_ub=P["A"], b_ub=np.zeros(P["A"].shape[0]), A_eq=np.r_[np.zeros(P["nv"]), P["pairs"]][None],
                b_eq=[1], bounds=P["bounds"], method="highs")
    return (s.x[:P["nv"]], s.x[P["nv"]:], s.fun) if s.status == 0 else None


def main(sizes, seed, seconds):
    rng = np.random.default_rng(seed)
    P = build(sizes)
    n = P["n"]
    g = (n * n // 4) / (n * (n - 1) / 2)
    start = time.time()
    best = (9, None)
    runs = 0
    while time.time() - start < seconds:
        h = rng.exponential(size=P["nv"]) ** 3
        h[P["full"]] = 0
        h[0] = 0       # random cover: random prices
        got = cover(P, h)
        last = 9
        while got and time.time() - start < seconds:
            f = law(P, got[0], got[1])
            if not f or f[2] > last - 1e-7:
                break
            last = f[2]
            got = cover(P, f[0])
            if last < best[0]:
                best = (last, [(P["K"][a], round(x, 4)) for a, x in enumerate(got[0]) if x > 1e-6][:8] if got else None)
        runs += 1
    print("classes", sizes, "sites", n, "starts", runs,
          "least %.6f gamma %.6f quotient %.6f" % (best[0], g, best[0] / g), best[1], flush=True)


if __name__ == "__main__":
    main(tuple(int(x) for x in sys.argv[1].split(",")), int(sys.argv[2]), float(sys.argv[3]))
