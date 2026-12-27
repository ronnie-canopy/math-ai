"""#264. Construct every allowed real topology at minimum genus.

Check by actual sheet gluing (independent of the evolving permutation),
retaining simultaneous jump locations. Compare with exhaustive counts in
low orders and exercise long paths in larger orders.
"""
from itertools import pairwise, product
from random import Random

from check_profile_ovals import components, profile


def data(n, r):
    gaps = 0 if n % 2 else r[1:].count(n//2)
    var = sum(abs(a-b) for a, b in pairwise(r))
    genus = (var-n+1)//2
    return gaps, genus


def construct(n, r, handles):
    gaps, genus = data(n, r)
    assert 0 <= 2*handles <= genus-gaps
    k, size = n//2, (n+1)//2
    center = size-1
    perm = list(range(size))
    live = {center} if n % 2 else set()
    fresh = set(range(center))
    remaining = center+2*handles
    split = None

    def matching():
        return frozenset((a, k+perm[a]) for a in range(k) if a not in live)

    out = [matching()]
    for before, after in pairwise(r):
        for _ in range(before-after):
            if not live:
                live.add(center)
            elif fresh:
                live.add(fresh.pop())
            elif split is not None and len(live) == 1:
                live.add(split)
            else:
                live.add(next(i for i in range(center) if i not in live))
        for _ in range(after-before):
            if len(live) == 1:
                assert n % 2 == 0
                live.remove(center)
                continue
            other = live-{center}
            if remaining == 0:
                live.remove(min(other))
                continue
            if split is not None:
                # Pick a live label from the other cycle.
                i = split
                while i not in live and perm[i] != split:
                    i = perm[i]
                assert i in other
                split = None
            elif any(perm[i] == i for i in other):
                i = next(i for i in other if perm[i] == i)
            else:
                assert not fresh
                i = perm[center]
                while i != center:
                    if i in other:
                        split = i
                    i = perm[i]
                assert split is not None
                i = split
            perm[center], perm[i] = perm[i], perm[center]
            live.remove(i)
            remaining -= 1
        out.append(matching())
    assert not remaining and split is None
    return out


def test(n, r, exhaustive=False):
    gaps, g = data(n, r)
    if g < gaps:
        return 0
    want = set(range(g+1, gaps, -2))
    if exhaustive:
        assert set(profile(n, r)) == want
    for count in want:
        ms = construct(n, r, (g+1-count)//2)
        assert tuple(map(len, ms)) == r
        assert all(p < q or q < p for p, q in pairwise(ms))
        assert all(len(set().union(*m)) == 2*len(m) for m in ms)
        reached = {0}
        for _ in range(n):
            for a, b in ms[0] | ms[-1]:
                if a in reached or b in reached:
                    reached |= {a, b}
        assert reached == set(range(n))
        assert components(n, ms) == count, (n, r, count, ms)
    return len(want)


def main():
    total = small = 0
    for n in range(2, 10):
        k = n//2
        for length in range(1, 6):
            for mid in product(range(k+1), repeat=length):
                r = (k, *mid, (n-1)//2)
                if any(a == b for a, b in pairwise(r)):
                    continue
                brute = n <= 5 and length <= 4
                t = test(n, r, brute)
                total += t
                small += int(brute and t > 0)
    rng = Random(264)
    for _ in range(180):
        n = rng.randint(3, 18)
        k = n//2
        raw = [k]+[rng.randint(0, k) for _ in range(rng.randint(6, 24))]+[(n-1)//2]
        r = tuple(x for i, x in enumerate(raw) if i == 0 or x != raw[i-1])
        if len(r) > 1:
            total += test(n, r)
    print('ALL PASS', total, 'constructed topologies and', small, 'exhaustive profile comparisons')


if __name__ == '__main__':
    main()
