"""#263. Count saturated profiles with normalized exterior path.

Track actual real arcs, quotient path reversal only in even degree,
and compare odd totals with the independent Hurwitz recurrence.
"""
from collections import Counter
from itertools import combinations, pairwise, permutations
from math import factorial

from check_multiplicity_functions import hurwitz


def exterior(n):
    k = n//2
    return (frozenset((i, k+i) for i in range(k)),
            frozenset((i, k+i+1) for i in range(n-k-1)))


def words(n, sizes):
    start, end = exterior(n)

    def extend(seq):
        old = seq[-1]
        new = sizes[len(seq)]
        if len(seq) == len(sizes)-1:
            if old < end or end < old:
                yield (*seq, end)
            return
        if new < len(old):
            for m in combinations(sorted(old), new):
                yield from extend((*seq, frozenset(m)))
        else:
            free = set(range(n)).difference(*old)
            for a in combinations(sorted(free.intersection(range(n//2))), new-len(old)):
                for b in permutations(sorted(free.difference(range(n//2))), len(a)):
                    yield from extend((*seq, old.union(zip(a, b, strict=True))))
    yield from extend((start,))


def reflect(n, seq):
    return tuple(frozenset((n-1-j, n-1-i) for i, j in m) for m in seq)


def components(n, seq):
    parent = {}

    def root(x):
        parent.setdefault(x, x)
        while parent[x] != x:
            x = parent[x]
        return x

    def join(a, b):
        parent[root(a)] = root(b)

    free = [set(range(n)).difference(*m) for m in seq]
    for j, (p, q) in enumerate(pairwise(seq)):
        for a in free[j] & free[j+1]:
            join((j, a), (j+1, a))
        side = j if len(p) < len(q) else j+1
        for a, b in p ^ q:
            join((side, a), (side, b))
    infinity = [(j, a) for j in (0, len(seq)-1) for a in free[j]]
    assert len(infinity) == 2
    join(*infinity)
    return len({root(v) for v in parent})


def profile(n, sizes):
    cnt = Counter()
    seen = set()
    for seq in words(n, sizes):
        if seq in seen:
            continue
        c = components(n, seq)
        if n % 2 == 0:
            rev = reflect(n, seq)
            assert exterior(n) == (rev[0], rev[-1]) and components(n, rev) == c
            seen.add(rev)
        cnt[c] += 1
    return cnt


def counts(n, g):
    start, end = exterior(n)
    paths = Counter()

    def visit(seq, left):
        if left == 0:
            if seq[-1] == end:
                paths[tuple(map(len, seq))] += 1
            return
        m = seq[-1]
        if len(m ^ end) > left:
            return
        for e in m:
            visit((*seq, m-{e}), left-1)
        free = set(range(n)).difference(*m)
        for a in free.intersection(range(n//2)):
            for b in free.difference(range(n//2)):
                visit((*seq, m.union([(a, b)])), left-1)
    visit((start,), 2*g+n-1)
    for sizes, framed in paths.items():
        cnt = profile(n, sizes)
        assert max(cnt) == g+1
        assert all((g+1-c) % 2 == 0 for c in cnt)
        if n % 2:
            assert sum(cnt.values()) == framed
    return sum(paths.values())


def main():
    for n in (3, 5):
        expected = hurwitz(n, n+3)
        for g in range(3):
            assert counts(n, g) == expected[2*g+n-1][(('-', n),)]
    for g in range(3):
        counts(4, g)
    for n in (3, 4, 5, 6):
        k = n//2
        sizes = (k, 0, k, 0, (n-1)//2)
        cnt = profile(n, sizes)
        total = factorial(n-k)//factorial(n-2*k)
        if n % 2:
            assert sum(cnt.values()) == total
        assert max(cnt) == k+1
        if n == 5:
            assert cnt == {1: 1, 3: 5}
        if n == 6:
            assert cnt == {2: 1, 4: 4}
        print(n, sizes, sorted(cnt.items()))
    print('ALL PASS normalized path counts, real components and comparison with Hurwitz recurrence')


if __name__ == '__main__':
    main()
