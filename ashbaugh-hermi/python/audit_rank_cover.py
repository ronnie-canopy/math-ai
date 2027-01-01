"""Codex. Exact subset tests for Section 4 of notes/cut-capacity.md."""
from collections import Counter
from fractions import Fraction as Q
from random import Random


def check(n, c, p, remove):
    # Integer weights before division by common incidence p.
    v = (1 << n) - 1
    sites = [1 << i for i in range(n)]
    assert sum(remove.values()) <= p and all(0 <= t <= c[e] for e, t in remove.items())
    assert all(sum(t for e, t in c.items() if e & i) == p for i in sites)
    w = c - remove
    sigma = min(sum(t for e, t in c.items() if e & i and not e & j)
                for i in sites for j in sites if i != j)
    assert sigma > 0
    inc = {i: sum(t for e, t in w.items() if e & i) for i in sites}
    R = max(Q(sum(t * bin(e).count("1") for e, t in w.items() if e & i), inc[i])
            for i in sites if inc[i])
    for A in range(1, v + 1):
        m = bin(A).count("1")
        if m < 2:
            continue
        H = sum(t for e, t in w.items() if e & A)
        L = sum(t for e, t in remove.items() if e & A)
        a = Q(sum(inc[i] for i in sites if A & i), m)
        assert sigma <= 2*a + L - p
        assert H*R >= m*a
        assert (H+L-p)*2*R >= (m-1)*sigma
    return R


def run():
    rng = Random(719)
    total = 0
    for n in range(5, 10):
        sites = [1 << i for i in range(n)]
        v = (1 << n) - 1
        for _ in range(12):
            c = Counter()
            for k in range(2*n):
                edge = sum(rng.sample(sites, 2))
                c[edge if k % 3 else v ^ edge] += rng.randrange(1, 6)
            degrees = [sum(t for e, t in c.items() if e & i) for i in sites]
            p = max(degrees) + 1
            for i, d in zip(sites, degrees):
                c[i] += p-d
            large = Counter({e: t for e, t in c.items() if bin(e).count("1") > 2})
            assert check(n, c, p, large) <= 2
            assert check(n, c, p, Counter()) < n-2
            dual = Counter({v ^ e: t for e, t in c.items()})
            q = sum(c.values()) - p
            assert sum(t for e, t in dual.items() if bin(e).count("1") > 2) > q
            assert Counter({v ^ e: t for e, t in dual.items()}) == c
            assert sum(dual.values()) - q == p
            total += 1
    for n in range(5, 10):
        v = (1 << n) - 1
        small = Counter(e for e in range(1, v) if bin(e).count("1") == 2)
        large = Counter(v ^ e for e in small)
        assert check(n, small+large, len(small), large) == 2
    print(total, "irregular covers and duals, 5 symmetric covers: PASS")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    run()
