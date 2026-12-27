"""Compare the weighted path recurrence to exhaustive design and exact Hamming distances.

The distances use paired shear orbits, not every divisor half. Site zero is trusted.
"""

from itertools import combinations
from math import gcd
from random import Random

from check_span_measurements import orbit, reflect


def distance(n, h, sites):
    counts = [0]*h
    for j in sites:
        counts[j % h] += 1
    return min([sum(2*j != n for j in sites)]
               + [counts[i]+counts[i+1] for i in range(1, h-1)])


def design(n, h, costs, target):
    # State: last residue count and number off the antipode, both capped.
    table = {(0, 0): (0, ())}
    for i in range(h):
        group = [j for j in costs if j % h == i]
        regular = sorted((j for j in group if 2*j != n), key=costs.get)
        special = tuple(j for j in group if 2*j == n)
        updated = {}
        for (prev, good), (cost, sites) in table.items():
            for s in range(len(special)+1):
                for k in range(min(target, len(regular))+1):
                    choice = tuple(regular[:k])+special[:s]
                    if i >= 2 and prev+len(choice) < target:
                        continue
                    state = min(target, len(choice)), min(target, good+k)
                    candidate = cost+sum(costs[j] for j in choice), sites+choice
                    if state not in updated or candidate < updated[state]:
                        updated[state] = candidate
        table = updated
    return min((value for (_, good), value in table.items() if good == target), default=None)


def minimum(n, h, target):
    if h <= 2:
        return target if target <= n-1-int(n % 2 == 0) else None
    m = n//h
    if target > 2*m:
        return None
    extra = max(0, target-m) if h % 2 == 0 else 0
    return (h-1)//2*target+extra+int(h == 4 and m % 2 == 1 and target == m)


def test(n, r, rng):
    h = gcd(n, r)
    rows = tuple(tuple(rng.randrange(1, 10000) for _ in range(r+1)) for _ in range(n))
    arrays = list(orbit(rows).values())+list(orbit(reflect(rows)).values())
    masks = {sum(1 << (j-1) for j in range(1, n) if a[j][0] != b[j][0])
             for a, b in combinations(arrays, 2)}
    costs = {j: rng.randrange(1, 40) for j in range(1, n)}
    best = {}
    for mask in range(1 << (n-1)):
        sites = [j for j in costs if mask & (1 << (j-1))]
        measured = min((mask & m).bit_count() for m in masks)
        assert measured == distance(n, h, sites)
        cost = sum(costs[j] for j in sites)
        for target in range(1, measured+1):
            best[target] = min(cost, best.get(target, cost))
    for target in range(1, n+1):
        solution = design(n, h, costs, target)
        if solution is None:
            assert target not in best
        else:
            value, sites = solution
            assert value == best[target] and distance(n, h, sites) >= target
    print(f"N={n}, r={r}: {2**(n-1)} subsets, max distance {max(best)}")


def main():
    rng = Random(88)
    for n, r in ((3, 3), (4, 8), (5, 5), (6, 6), (8, 4), (10, 5), (6, 9), (5, 3),
                 (6, 4), (12, 6)):
        test(n, r, rng)
    for n in range(3, 25):
        for h in range(1, n+1):
            if n % h:
                continue
            for target in range(1, n+1):
                solution = design(n, h, dict.fromkeys(range(1, n), 1), target)
                assert (solution[0] if solution else None) == minimum(n, h, target), (n, h, target)
    for target in range(1, 6):
        print("N=12, h=6", target, design(12, 6, dict.fromkeys(range(1, 12), 1), target))
    print("ALL PASS")


if __name__ == "__main__":
    main()
