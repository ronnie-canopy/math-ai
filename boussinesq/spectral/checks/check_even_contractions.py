"""Check actual gluing after collapsing artificial levels of zero length.

Verify that original levels survive, finite ramification is correct,
and every inserted point has one 3-cycle. Independent of the artificial
levels' two individual transition costs.
"""
from itertools import pairwise, product

from check_multiplicity_even import glue, least_genus, perm


def cycles(p, q):
    live = set(range(len(p)))
    lengths = []
    while live:
        a = min(live)
        j, length = a, 0
        while j in live:
            live.remove(j)
            j = p[q[j]]
            length += 1
        assert j == a
        if length > 1:
            lengths.append(length)
    return sorted(lengths)


def check(k, r):
    _, ms = glue(r, k)
    extra = len(ms)-len(r)
    assert extra >= 0 and extra % 2 == 0
    actual = [ms[0], *ms[1:extra+2:2], *ms[extra+2:]]
    sizes = list(map(len, actual))
    assert sizes == [k]+[r[1]]*(1+extra//2)+list(r[2:])
    ps = [perm(m, 2*k) for m in actual]
    assert cycles(ps[0], ps[-1]) == [2*k]
    ram = 0
    for i, (p, q) in enumerate(pairwise(ps)):
        lens = cycles(p, q)
        jump = abs(sizes[i]-sizes[i+1])
        assert lens == ([2]*jump if jump else [3]), (r, i, lens, ms)
        ram += sum(n-1 for n in lens)
    assert ram == 2*k-1+2*least_genus(r, k)
    return extra//2


def main():
    tests = inserted = 0
    for k in range(1, 8):
        for length in range(6):
            for mid in product(range(k+1), repeat=length):
                r = (k, *mid, k-1)
                if any(a == b for a, b in pairwise(r)):
                    continue
                inserted += check(k, r)
                tests += 1
    print('ALL PASS', tests, 'profiles and', inserted, 'triple points')


if __name__ == '__main__':
    main()
