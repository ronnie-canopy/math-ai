"""Claude. Adversarial search for a violation of G >= gamma_n sigma M, notes/cut-capacity.md. Floating point,
not a proof.

Alternates two linear programs until the ratio stops falling.
  Fixed cover c: least G over supermodular f and graphs y of total weight one below every cut of f.
  Fixed f, y:    least G - r sigma over exact covers c, r the current ratio (Dinkelbach step).
Usage: search_cut_capacity.py n starts seed
"""
import sys

import numpy as np
from scipy.optimize import linprog
from scipy.sparse import lil_matrix

n, starts, seed = (int(a) for a in (sys.argv[1:] + ["5", "20", "0"][len(sys.argv) - 1:]))
rng = np.random.default_rng(seed)
N, V = 1 << n, (1 << n) - 1
pairs = [(i, j) for i in range(n) for j in range(i + 1, n)]
edges = [e for e in range(1, V)]                        # the full set changes neither side
gamma = (n * n // 4) / len(pairs)

rows = []
for i, j in pairs:                                      # f(S+i)+f(S+j) <= f(S+i+j)+f(S)
    for S in range(N):
        if not S >> i & 1 and not S >> j & 1:
            rows.append({S | 1 << i: 1, S | 1 << j: 1, S | 1 << i | 1 << j: -1, S: -1})
for A in range(1, V):                                   # y(cut A) + f(A) + f(V-A) <= f(V)
    if A < V ^ A:
        r = {A: 1, V ^ A: 1, V: -1}
        r.update({N + k: 1 for k, (i, j) in enumerate(pairs) if (A >> i ^ A >> j) & 1})
        rows.append(r)
F = lil_matrix((len(rows), N + len(pairs)))
for k, r in enumerate(rows):
    for a, b in r.items():
        F[k, a] = b
F = F.tocsr()
norm = np.r_[np.zeros(N), np.ones(len(pairs))][None]
box = [(0, 0) if bin(S).count("1") < 2 else (0, None) for S in range(N)] + [(0, None)] * len(pairs)

inc = np.array([[e >> i & 1 for e in edges] + [0] for i in range(n)], float)
sep = np.array([[-(e >> i & 1 and not e >> j & 1) for e in edges] + [1] for i in range(n) for j in range(n) if i != j],
               float)


def best_f(c):
    obj = np.zeros(N + len(pairs))
    obj[V] = 1
    obj[edges] -= c
    r = linprog(obj, A_ub=F, b_ub=np.zeros(F.shape[0]), A_eq=norm, b_eq=[1], bounds=box)
    return r.x, r.fun


def best_c(f, ratio):
    r = linprog(np.r_[-f[edges], -ratio], A_ub=sep, b_ub=np.zeros(len(sep)), A_eq=inc, b_eq=np.ones(n))
    return r.x[:-1], r.x[-1]


low, found = 9, {}
for s in range(starts):
    f = np.r_[-rng.random(len(edges))**rng.integers(1, 6), -rng.random() * 2]
    c = linprog(f, A_ub=sep, b_ub=np.zeros(len(sep)), A_eq=inc, b_eq=np.ones(n)).x
    if s % 2:
        c = (c + linprog(np.r_[rng.random(len(edges)), -1], A_ub=sep, b_ub=np.zeros(len(sep)), A_eq=inc,
                         b_eq=np.ones(n)).x) / 2
    c, sig, last = c[:-1], c[-1], 9
    if sig < 1e-7:
        continue
    while True:
        x, G = best_f(c)
        ratio = G / sig
        if ratio > last - 1e-7:
            break
        last = ratio
        c2, sig2 = best_c(x[:N], ratio)
        if sig2 < 1e-7:
            break
        c, sig = c2, sig2
    key = round(last, 5)
    found[key] = found.get(key, 0) + 1
    if last < low:
        low, keep = last, (c, sig, x)
print("n=%d starts=%d conjectured %.6f least %.6f" % (n, starts, gamma, low), sorted(found.items())[:6], flush=True)
c, sig, x = keep
print("  sigma %.4f cover" % sig, [(format(e, "0%db" % n), round(w, 4)) for e, w in zip(edges, c) if w > 1e-7][:14])
assert low > gamma - 1e-6, "candidate violation"
