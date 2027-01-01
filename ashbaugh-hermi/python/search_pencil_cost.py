"""Claude. Largest cost of pencil partitions and cuts relative to G, planes of order 2, 3, 4. Floating point LP. Usage:
search_pencil_cost.py q"""

import sys

sys.path.insert(0, 'python')
from itertools import combinations

import numpy as np
import search_cut_orbits as sc
from scipy.optimize import linprog
from scipy.sparse import coo_matrix

q = int(sys.argv[1])
if q == 2:
    n, key = sc.linear(3)
    first = 0b111
else:
    n, key, first = sc.plane(q)
full = 2**n-1
reps = {key(0): 0}
layer = [0]
for k in range(n):
    new = {}
    for S in layer:
        for i in range(n):
            if not S>>i&1:
                new.setdefault(key(S|1<<i), S|1<<i)
    reps.update(new)
    layer = list(new.values())
idx = {k: a for a, k in enumerate(reps)}
K = len(idx)
rows = set()
for k, S in reps.items():
    out = [i for i in range(n) if not S>>i&1]
    one = {i: idx[key(S|1<<i)] for i in out}
    for a, b in combinations(out, 2):
        rows.add((idx[k], min(one[a], one[b]), max(one[a], one[b]), idx[key(S|1<<a|1<<b)]))
rows = np.array(sorted(rows))
R = len(rows)
r = np.arange(R)
A = coo_matrix((np.r_[np.ones(R), -np.ones(R), -np.ones(R), np.ones(R)],
                (np.r_[r, r, r, r], np.r_[rows[:, 0], rows[:, 1], rows[:, 2], rows[:, 3]])), (R, K)).tocsr()


def f(S):
    return idx[key(S)]


# lines
lines = set()
if q == 2:
    lines = {frozenset((x-1, y-1, (x^y)-1)) for x in range(1, 8) for y in range(1, 8) if x != y}
else:
    # orbit of first
    k = bin(first).count('1')
    kk = key(first)
    pts = range(n)
    lines = {frozenset(c) for c in combinations(pts, k) if key(sum(1<<i for i in c)) == kk}
lines = [sum(1<<i for i in l) for l in lines]
assert len(lines) == n
p = 0
pen = [l for l in lines if l&1]
m = len(pen)
Cn = n/bin(first).count('1')
g = np.zeros(K)
g[f(first)] += Cn
g[f(full)] -= 1


def solve(c, name):
    s = linprog(-c, A_ub=A, b_ub=np.zeros(R), A_eq=g[None], b_eq=[1],
                bounds=[(0, 0) if a in (f(0), f(1)) else (None, None) for a in range(K)], method='highs')
    print('q', q, name, 'max/G =', round(-s.fun, 5) if s.status == 0 else s.message, flush=True)


c = np.zeros(K)
for l in pen:
    c[f(l&~1)] += 1
c[f(1)] += 1
c[f(full)] -= 1
solve(c, 'pencil partition J')
for j in range(1, m//2+1):
    for z in (0, 1):
        B = 0
        for l in pen[:j]:
            B |= l
        if not z:
            B &= ~1
        c = np.zeros(K)
        c[f(B)] += 1
        c[f(full^B)] += 1
        c[f(full)] -= 1
        solve(c, 'cut by %d lines, point %s, separation x G/sigma: pairs %d of %d'
              % (j, 'in' if z else 'out', bin(B).count('1')*(n-bin(B).count('1')), n*(n-1)//2))
c = np.zeros(K)
c[f(full&~1)] += 1
c[f(1)] += 1
c[f(full)] -= 1
solve(c, 'one point')
