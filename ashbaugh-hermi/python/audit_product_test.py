"""Claude. Checks for notes/finner-product-test.md. Floating point diagnostics, not a proof."""
from itertools import product
from math import exp, log, sqrt

import numpy as np
from scipy.optimize import linprog

rng = np.random.default_rng(3)


def entropy(p):
    p = p[p > 0]
    return -(p * np.log(p)).sum()


def split(P, A):
    d = P.ndim

    def keep(S):
        return P.sum(tuple(i for i in range(d) if i not in S))
    B = [i for i in range(d) if i not in A]
    if not A or not B:
        return 0.0, 1.0
    M = np.sqrt(np.transpose(P, list(A) + B).reshape(int(np.prod([P.shape[i] for i in A])), -1))
    return entropy(keep(A)) + entropy(keep(B)) - entropy(P), (np.linalg.svd(M, compute_uv=False)**4).sum()


def overlap(P, tries=12):
    """Lower bound for the largest squared overlap of sqrt(P) with a product, by alternating maximization."""
    psi, best = np.sqrt(P), 0
    for _ in range(tries):
        v = [np.sqrt(rng.dirichlet(np.ones(n) * .5)) for n in P.shape]
        for _ in range(60):
            for i in range(P.ndim):
                w = psi
                for j in reversed(range(P.ndim)):
                    if j != i:
                        w = np.tensordot(w, v[j], axes=(j, 0))
                v[i] = w / np.linalg.norm(w)
        best = max(best, float(w @ v[P.ndim - 1])**2)
    return best


worst = 0
for trial in range(250):
    d = int(rng.integers(2, 6))
    q = rng.integers(2, 4, d)
    base = np.ones(q)
    for i in range(d):
        base = base * rng.dirichlet(np.ones(q[i])).reshape([-1 if j == i else 1 for j in range(d)])
    kind = trial % 4
    if kind == 0:
        P = rng.dirichlet(np.ones(base.size) * rng.choice([.05, .3, 3])).reshape(q)
    elif kind == 1:
        P = base * (1 + rng.choice([.1, .5]) * rng.uniform(-1, 1, q))
    elif kind == 2:                                     # a rare shared symbol
        P = base * (1 - (e := 10**rng.uniform(-3, 0)))
        P[(0,) * d] += e
    else:                                               # uniform on a random set
        P = (rng.random(q) < rng.choice([.5, .9])) + 0.
        P[(0,) * d] = 1
    P = P / P.sum()
    H = entropy(P)
    rest = [entropy(P.sum(i)) for i in range(d)]
    dtc = H - sum(H - r for r in rest)
    assert abs(sum(rest) / (d - 1) - H - dtc / (d - 1)) < 1e-10                 # Loomis-Whitney gap
    mean = test = 0
    for m in range(2**d):
        I, pur = split(P, [i for i in range(d) if m >> i & 1])
        assert I <= dtc + 1e-9 and pur >= exp(-2 * I) - 1e-9
        mean += I / 2**d
        test += pur / 2**d
    w = overlap(P)
    assert test >= exp(-2 * mean) - 1e-9
    assert test <= (w * w - w + 1 if w >= .5 else w * w / 3 + 2 / 3) + 1e-6     # theorem of Soleimanifar and Wright
    assert 2 * (1 - sqrt(w)) <= 10 * dtc + 1e-6
    if dtc > 1e-6:
        worst = max(worst, 2 * (1 - sqrt(w)) / dtc)
print("250 laws. Largest squared Hellinger distance / dual total correlation: %.3f (bound 10)" % worst)
s = np.linspace(0, 1, 100001)[1:-1]
P = np.where(s >= .5, s * s - s + 1, s * s / 3 + 2 / 3)
assert (2 * (1 - np.sqrt(s)) <= 9.87 * (-.5 * np.log(P)) + 1e-12).all()
u = np.linspace(-12, 12, 200001)
assert ((1 - np.exp(-u))**2 >= .25 * np.minimum(1, u * u) - 1e-12).all()
u = u[np.abs(u) > 1e-3]
assert (1 - np.sin(u) / u >= .158 * np.minimum(1, u * u)).all()
# two opposite cubes: gap log(2)/(d-1), distance |S|/2 to every box
for d in range(2, 40):
    b, g = np.meshgrid(np.linspace(0, 1, 301), np.linspace(0, 1, 301))
    assert (2 - 2 * (b**d + g**d) + (b + g)**d).min() >= 1 - 1e-12
print("scalar inequalities and the two cubes: passed")


# Section 3: scalar inequalities in the lemma from product laws to boxes
t = np.exp(np.linspace(-15, 15, 600001))
t = t[np.abs(t - 1) > 1e-6]
assert (t**2 * np.minimum(1, 4 * np.log(t)**2) <= 6.5 * (t - 1)**2).all()
assert (1 - np.sin(u) / u <= 1.22 * np.minimum(1, u * u)).all()
v = np.linspace(-1, 1, 20001)
assert ((1 - np.exp(-v / 2))**2 <= .43 * v * v + 1e-15).all()
f = np.linspace(.5, 1, 10001)
assert (-np.log(f) <= 1.39 * (1 - f) + 1e-12).all()
assert (1.39 / .158) * 1.22 * 26 < 280 and 2.86 * 280 < 802 and (1 + sqrt(802))**2 < 860
assert 2580 * 2 * 4 / (3 - 2 * sqrt(2)) < 1.3e5
# Codex's constant 160, notes/product-rounding-review.md
K = 1 - np.sinc(u)
assert (.84 * np.minimum(1, u * u) <= K + 1e-12).all() and (K <= 1.65 * np.minimum(1, u * u)).all()
assert np.pi**2 * 6.5 / 160 < .41 and -log(.59) / .41 < 1.3 and 1.3 * 2 * 1.65 * 6.5 / .84 < 34
q = 86 / 160
assert (1 + sqrt(68))**2 < 86 and 86 * (q / (4 * (1 - q / 2)**2) + 1 / (1 - q / 2)) < 160
assert 160 * 1.04 / (1 - 1 / sqrt(2)) < 570 and 570 * (3 - 2 * sqrt(2)) / 4 > 1
print("scalar inequalities for the box lemma: passed")


# Section 5: gap >= integral of cut information over the levels of a random splitting
def cover(d):
    while True:
        F = rng.choice(np.arange(1, 2**d), size=min(2**d - 1, int(rng.integers(d, 3 * d + 1))), replace=False)
        A = [[int(e) >> i & 1 for e in F] for i in range(d)]
        r = [linprog(rng.random(len(F)), A_eq=A, b_eq=[1] * d, bounds=[(0, 1)] * len(F)) for _ in range(2)]
        if all(k.status == 0 for k in r):
            return [int(e) for e in F], (r[0].x + r[1].x) / 2


least = 9
for trial in range(3000):
    d = int(rng.integers(3, 6))
    V = 2**d - 1
    P = rng.random((2,) * d)**int(rng.integers(1, 12)) * (rng.random((2,) * d) < rng.choice([.3, .6, 1]))
    P[(0,) * d] += .01
    P /= P.sum()
    h = [0.] + [entropy(P.sum(tuple(i for i in range(d) if not A >> i & 1))) for A in range(1, V + 1)]
    F, c = cover(d)
    s = rng.random(len(F)) if trial % 2 else rng.integers(0, 2, len(F))
    x = [sum(a * b for a, b, e in zip(c, s, F) if e >> i & 1) for i in range(d)]
    cuts = sorted({0., 1., *x})
    total = 0
    for a, b in zip(cuts, cuts[1:]):
        L = sum(1 << i for i in range(d) if x[i] > (a + b) / 2)
        total += (b - a) * (h[L] + h[V ^ L] - h[V])
    least = min(least, sum(a * h[e] for a, e in zip(c, F)) - h[V] - total)
assert least > -1e-9
print("random splitting on 3000 laws and covers: passed, least margin %.1e" % least)

# Section 4: S = {sum of x_i nonzero mod M}
for d, M in ((3, 4), (4, 3), (5, 3)):
    P = np.fromiter((sum(x) % M != 0 for x in product(range(M), repeat=d)), float).reshape((M,) * d)
    P /= P.sum()
    for m in range(1, 2**d - 1):
        assert abs(split(P, [i for i in range(d) if m >> i & 1])[0] - log(M / (M - 1))) < 1e-10
print("one excluded residue: passed")

# Section 1: S = [p]^(d/2) x [p+1]^(d/2), p = d/2, exact integers. Distance to the best cube against sqrt(d eps)
from fractions import Fraction

from mpmath import mp, mpf

mp.dps = 60
last = 0
for d in (4, 10, 40, 100, 400, 1000):
    p = k = d // 2
    n = p**k * (p + 1)**k
    dist = min(Fraction(n + s**d - 2 * min(p, s)**k * min(p + 1, s)**k, n) for s in range(1, 2 * p + 3))
    assert dist == 1 - Fraction(p, p + 1)**k                                    # the side p is best
    eps = mpf(2 * p + 1) / (2 * mp.sqrt(p * (p + 1))) - 1
    ratio = mpf(dist.numerator) / dist.denominator / mp.sqrt(d * eps)
    assert ratio > last
    last = ratio
    print("d=%d eps=%s distance/|S|=%.4f distance/sqrt(d eps)=%s" % (d, mp.nstr(eps, 4), float(dist),
                                                                     mp.nstr(ratio, 5)))
S = set(product(range(2), range(2), range(3), range(3)))
steps = [tuple(e * (i == j) for j in range(4)) for i in range(4) for e in (1, -1)]
edge = sum(tuple(a + b for a, b in zip(x, e)) not in S for x in S for e in steps)
near = min(len(S ^ set(product(*[range(o, o + s) for o in off]))) for s in range(1, 5)
           for off in product(range(-1, 3), repeat=4))
assert edge == 2 * 36 * (Fraction(2, 2) + Fraction(2, 3)) and near == 20
print("brute force in dimension 4: boundary", edge, "nearest cube", near)
print("ALL PASS")
