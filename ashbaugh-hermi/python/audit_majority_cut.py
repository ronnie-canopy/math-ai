"""Exact checks of the ordering proof in cut-capacity.md, Section 5."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, permutations
from math import comb, factorial


def constants(n):
    scores = range(1-n, n, 2)
    b = {}
    for k in range(1, n):
        sums = [sum(e) for e in combinations(scores, k)]
        assert sum(sums) == 0
        assert 3*sum(x*x for x in sums) == comb(n, k)*k*(n-k)*(n+1)
        b[k] = Q(sum(map(abs, sums)), comb(n, k)*k*(n-k))
        assert 8*min(k, n-k)*b[k]**2 >= 1
    return b


def audit(n, edges, b, symmetric):
    vertices = range(n)
    pairs = list(combinations(vertices, 2))
    assert len({sum(w for e, w in edges.items() if i in e) for i in vertices}) == 1
    signed, absolute = Counter(), Counter()
    # Use half-red for ties. This is the conditional mean given the scores.
    for scores in permutations(range(1-n, n, 2)):
        x = [0]*n
        for edge, w in edges.items():
            z = sum(scores[i] for i in edge)
            for i in edge:
                x[i] += w*((z > 0) + (z >= 0))
        for i, j in pairs:
            signed[i, j] += (x[i]-x[j])*(1 if scores[i] > scores[j] else -1)
            absolute[i, j] += abs(x[i]-x[j])
    for i, j in pairs:
        target = sum(w*b[len(e)] for e, w in edges.items() if (i in e) != (j in e))
        assert absolute[i, j] >= signed[i, j] == factorial(n)*target
        if symmetric:
            assert absolute[i, j] == signed[i, j]


def flow_check(n):
    # Compare both finite maxima at a fixed, nonuniform graph.
    sites = range(n)
    graph = {(i, j): (3*i+7*j) % 5+1 for i, j in combinations(sites, 2)}
    edges = [e for k in range(1, n) for e in (tuple(range(k)), tuple(range(k, n)))]
    best = 0
    for mask in range(1 << len(edges)):
        x = [sum((mask >> k)&1 for k, e in enumerate(edges) if i in e) for i in sites]
        best = max(best, sum(w*abs(x[i]-x[j]) for (i, j), w in graph.items()))
    flow = 0
    for scores in permutations(sites):
        d = [0]*n
        for (i, j), w in graph.items():
            v = w if scores[i] > scores[j] else -w
            d[i] += v
            d[j] -= v
        flow = max(flow, sum(abs(sum(d[i] for i in e)) for e in edges))
    assert flow == 2*best


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    for n in range(2, 19):
        b = constants(n)
        assert all(b[k] == b[n-k] for k in b)
        if n <= 7:
            flow_check(n)
            layer = {e: 1 for e in combinations(range(n), n//2)}
            audit(n, layer, b, True)
            irregular = Counter({(i,): 1 for i in range(n)})
            for k in range(1, n):
                irregular[tuple(range(k))] += k
                irregular[tuple(range(k, n))] += k
            audit(n, irregular, b, False)
        if n % 2 == 0:
            print(n, "middle layer b =", b[n//2])
    print('PASS')
