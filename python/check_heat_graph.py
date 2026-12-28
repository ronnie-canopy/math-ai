"""Check the graph identity in Section 6 of heat-trace-bound.tex, using exact integers."""
from collections import Counter
from itertools import combinations, product
from math import comb


def queue_polynomial(n):
    # (vertices waiting, accumulated area) -> labelled search trees
    states = Counter({(1, 0): 1})
    for i in range(n):
        out = Counter()
        for (q, area), count in states.items():
            unseen = n - i - q
            for children in range(unseen + 1):
                waiting = q - 1 + children
                if waiting or i == n - 1:
                    out[waiting, area + q - 1] += count * comb(unseen, children)
        states = out
    return Counter({area: count for (q, area), count in states.items() if q == 0})


def connected_counts(n):
    # Independent enumeration of every simple labelled graph, by edge count.
    edges = list(combinations(range(n), 2))
    counts = Counter()
    for size in range(n - 1, len(edges) + 1):
        for subset in combinations(edges, size):
            parts = list(range(n))
            for u, v in subset:
                a, b = parts[u], parts[v]
                if a != b:
                    parts = [a if i == b else i for i in parts]
            if len(set(parts)) == 1:
                counts[size - n + 1] += 1
    return counts


def small_models(n):
    """Enumerate parking preferences and use the burning test for recurrent heights."""
    parking, levels = Counter(), Counter()
    for vector in product(range(n - 1), repeat=n - 1):
        ordered = sorted(vector)
        if all(a <= i for i, a in enumerate(ordered)):  # zero-based preferences
            parking[comb(n - 1, 2) - sum(vector)] += 1
        if all(h >= i for i, h in enumerate(ordered)):  # burn tallest first
            levels[sum(vector) - comb(n - 1, 2)] += 1
    return parking, levels


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    for n in range(2, 13):
        c = queue_polynomial(n)
        assert sum(c.values()) == n**(n-2)
        if n <= 7:
            assert small_models(n) == (c, c)
        if n <= 6:
            assert connected_counts(n) == Counter({
                k: sum(v * comb(m, k) for m, v in c.items())
                for k in range(comb(n-1, 2) + 1)})
        if n == 4:
            assert c == {0: 6, 1: 6, 2: 3, 3: 1}
    print("PASS: all graphs through 6 vertices, parking and sandpiles through 7, trees through 12")
