"""Codex. Exact rank checks for notes/two-block.md, using integer bit sets."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from math import comb

if not __debug__:
    raise RuntimeError("Assertions required")


weight = getattr(int, "bit_count", lambda x: bin(x).count("1"))


def rank(vectors):
    pivots = {}
    for v in vectors:
        while v:
            i = v.bit_length()-1
            if i not in pivots:
                pivots[i] = v
                break
            v ^= pivots[i]
    return len(pivots)


def check(s):
    m = 2*s+1
    N = 2**m
    V = set(range(N))
    A = {x for x in V if weight(x) <= s}
    B = V-A
    k = len(A)
    assert 2*k == N
    planes = [frozenset(x for x in V if weight(x&a) % 2 == t)
              for a in range(1, N) for t in range(2)]
    assert len(set(planes)) == 2*(N-1)
    assert all(sum(x in H for H in planes) == N-1 for x in V)
    incidence = [sum(1<<t for t, H in enumerate(planes) if x in H) for x in range(N)]
    assert all(weight(incidence[i]&incidence[j]) == k-1
               for i, j in combinations(V, 2))
    vec = {x: sum(1<<a for a in A if x&a == a) for x in V}

    def entropy(S):
        return rank(vec[x] for x in S)
    assert entropy(A) == entropy(B) == entropy(V) == k
    h = sum(comb(m-1, i) for i in range(s+1))
    assert all(entropy(H) == h for H in planes)
    G = F(sum(entropy(H) for H in planes), N-1)-k
    sigma = F(k, N-1)
    assert G == comb(2*s, s) and G < sigma*k
    # Coordinate restrictions: each high degree monomial coefficient in
    # the restricted polynomial must vanish on both parallel faces.
    constraints = []
    for i in range(m):
        for mask in V:
            if weight(mask) <= s or mask&(1<<i):
                continue
            constraints.extend([1<<mask, (1<<mask)|(1<<(mask|(1<<i)))])
    assert rank(constraints) == N-k
    if N == 8:
        # Independent enumeration of the full joint law and all cuts.
        states = [sum((weight(vec[x]&r) % 2)<<x for x in V)
                for r in range(1<<N) if r & sum(1<<j for j in B) == 0]

        def bits(S):
            mask = sum(1<<i for i in S)
            counts = Counter(x&mask for x in states)
            assert len(set(counts.values())) == 1
            return len(counts).bit_length()-1
        cuts = Counter()
        for mask in range(1<<N):
            U = {i for i in V if mask>>i&1}
            assert bits(U) == entropy(U)
            cuts[bits(U)+bits(V-U)-k] += 1
        assert all(bits(H) == 3 for H in planes)
        assert sum(cuts.values()) == 256 and cuts[4] == 56
        print("All 256 cuts by mutual information (bits):", sorted(cuts.items()))
    print(f"m={m}, N={N}, G={G}, sigma*I={sigma*k}, ratio={G/(sigma*k)}")


if __name__ == "__main__":
    for s in (1, 2, 3, 4):
        check(s)


def swap_test():
    """Exact counts for the sign splitting, floating checks of the identities."""
    from itertools import product
    from math import log2, sqrt
    V = range(3)
    words = list(product(range(3), repeat=3))
    edges = list(combinations(V, 2))
    prob = {x: 1+(x[0]+2*x[1]+x[2]**2)**2 for x in words}
    total = sum(prob.values())
    prob = {x: F(p, total) for x, p in prob.items()}

    def project(law, indices):
        res = Counter()
        for x, p in law.items():
            res[tuple(x[i] for i in indices)] += p
        return res

    def ent(law):
        return -sum(float(p)*log2(p) for p in law.values())

    def gap(law):
        return sum(ent(project(law, e)) for e in edges)/2-ent(law)
    blocks = {}
    for x, y in product(words, repeat=2):
        u = tuple(tuple(sorted(pair)) for pair in zip(x, y))
        options = [(0, 1) if a == b else (int(a > b),) for a, b in zip(x, y)]
        signs = list(product(*options))
        Q = blocks.setdefault(u, Counter())
        for s in signs:
            Q[s] += prob[x]*prob[y]/len(signs)
    U = {u: sum(law.values()) for u, law in blocks.items()}
    assert sum(U.values()) == 1
    avg_gap = purity = conditional = 0
    joint = Counter()
    for u, law in blocks.items():
        Q = {s: p/U[u] for s, p in law.items()}
        assert all(Q[tuple(1-i for i in s)] == p for s, p in Q.items())
        avg_gap += float(U[u])*gap(Q)
        purity += float(U[u])*sum(sqrt(float(p)/8) for p in Q.values())**2
        conditional += float(U[u])*sum(ent(project(Q, e)) for e in edges)/2
        for s, p in law.items():
            joint[tuple(zip(u, s))] = p
    info = sum(ent(project(joint, e))-ent(project(U, e)) for e in edges)/2-conditional
    assert info >= -1e-12
    assert abs(2*gap(prob)-gap(U)-avg_gap-info) < 1e-11
    actual = 0
    for x, y in product(words, repeat=2):
        for mask in range(8):
            xx = tuple(y[i] if mask>>i&1 else x[i] for i in V)
            yy = tuple(x[i] if mask>>i&1 else y[i] for i in V)
            actual += sqrt(float(prob[x]*prob[y]*prob[xx]*prob[yy]))/8
    assert abs(actual-purity) < 1e-11
    print("Swap and gap identities passed. Mean purity", round(purity, 8))


if __name__ == "__main__":
    swap_test()
