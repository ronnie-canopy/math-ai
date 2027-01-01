"""Claude. Candidate counterexample to the cut conjecture: hyperplanes over F_q, q = 2^c, with binary
polynomial ranks on cones. Exact integer ranks, floating point weights, local search for cuts.
Every cut found gives a valid lower estimate of G/(sigma M) in the limit of large dimension.
Usage: search_cone_cuts.py c j SECONDS, for example 3 2 30
"""

import itertools
import random
import sys
import time

import numpy as np

c, j, sec = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3])
q = 2**c
poly = {1: 3, 2: 7, 3: 11, 4: 19}[c]
random.seed(1)


def mul(a, b):
    r = 0
    while b:
        if b&1:
            r ^= a
        a <<= 1
        if a&q:
            a ^= poly
        b >>= 1
    return r


N = c*j
pts = []
seen = set()
for v in itertools.product(range(q), repeat=j):
    if any(v) and v not in seen:
        orb = [tuple(mul(t, a) for a in v) for t in range(1, q)]
        seen.update(orb)
        pts.append([sum(a<<(c*i) for i, a in enumerate(w)) for w in orb])
n = len(pts)
mons = sorted(range(2**N), key=lambda a: (bin(a).count('1'), a))
deg = [bin(a).count('1') for a in mons]
# columns: for point x, vector over monomials (bit t = monomial t value). rank of monomials order:
# use rows=monomials restricted to S, greedy


def std(S):
    """number of standard monomials by degree for the point set S"""
    piv = {}
    cnt = [0]*(N+1)
    left = len(S)
    for m, d in zip(mons, deg):
        r = 0
        for i, x in enumerate(S):
            if x&m == m:
                r |= 1<<i
        while r:
            h = r.bit_length()-1
            if h in piv:
                r ^= piv[h]
            else:
                piv[h] = r
                cnt[d] += 1
                left -= 1
                break
        if not left:
            break
    return np.array(cnt)


memo = {}
ths = np.array([.2, .25, .3, .33, .36, .4, .43, .46])
W = np.array([[t**d*(1-t)**(N-d) for d in range(N+1)] for t in ths])


def I(Y):
    if Y not in memo:
        A = [x for i in range(n) if Y>>i&1 for x in pts[i]]
        B = [x for i in range(n) if not Y>>i&1 for x in pts[i]]
        best = None
        for A1, B1 in ((A+[0], B), (A, B+[0])):
            mu = len(A1)/2**N
            v = (W@(std(A1)+std(B1))-1)/(2*mu*(1-mu))
            best = v if best is None else np.minimum(best, v)
        memo[Y] = best
    return memo[Y]


target = (1-(2*ths)**c)/(1-1/q)
t0 = time.time()
best = np.full(len(ths), 9.)
arg = [0]*len(ths)


def upd(Y):
    v = I(Y)
    for a in range(len(ths)):
        if v[a] < best[a]-1e-12:
            best[a] = v[a]
            arg[a] = Y


if n <= 9:
    for Y in range(1, 2**n-1):
        upd(Y)
else:
    while time.time()-t0 < sec:
        a = random.randrange(len(ths))
        Y = random.choice([arg[a] or 1, random.getrandbits(n), random.getrandbits(n)&random.getrandbits(n)])
        if Y in (0, 2**n-1):
            continue
        upd(Y)
        cur = I(Y)[a]
        for i in random.sample(range(n), n):
            if time.time()-t0 > sec:
                break
            Z = Y^(1<<i)
            if Z in (0, 2**n-1):
                continue
            upd(Z)
            if I(Z)[a] < cur-1e-12:
                Y, cur = Z, I(Z)[a]
print("q", q, "dim", j, "points", n, "evaluated", len(memo))
u = (1-ths)**c
w = ths**c
print(" theta        ", ths)
print(" G/sigma      ", target.round(4))
print(" best cut     ", best.round(4), " sizes", [bin(a).count('1') for a in arg])
print(" ratio         ", (target/best).round(4))
tr = np.min([((1-w)**l-(1-u)**l)/(2*(1-1/q)**l*(1-(1-1/q)**l)) for l in range(1, 60)], 0)
print(" transversal   ", (target/tr).round(4))
