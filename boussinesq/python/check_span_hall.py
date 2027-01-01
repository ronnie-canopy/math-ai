"""Hall's interval form of the one-reading stability rank at a full collision (notes/span-graph-bridges.md).

At a full free-label collision of a monic N-periodic array of span [-r,1] (notes/span-stability.md, §2), the first
diagonal reading b_s at site s sees the transverse shear directions V_i of the two path edges incident to the residue
of s, with entries -theta_{s-1} and theta_s. Claim: for distinct reading sites with possibly repeated residues the generic rank of these rows is

    (d-1) - max over pairwise disjoint vertex intervals I = [i, j] of {1..d} with j > i
            of sum_I ( (j - i) - #{selected sites with residue in I} )_+ ,

that is, the number of path edges minus the largest Hall deficiency, computed on intervals only. Uniqueness in
span-sparse needs only the singleton case (every edge has a reading at an endpoint).

Independent of check_span_stability.py: theta is built from the kernel recurrence kappa_j = kappa_{j-r} a_j / a_{j+1}
of the cyclic system, not from adjugate minors, and the rank is compared with the interval formula, not with a brute
force matching. Exact arithmetic modulo a large prime at random points.
"""

from itertools import combinations
from math import gcd, prod
from random import Random

from flint import nmod_mat

P = 1000003


def collision_point(n, r, rng):
    """Random bottom coefficients with equal products on the free classes 1..h-1."""
    h = gcd(n, r)
    a = [rng.randrange(1, P) for _ in range(n)]
    target = prod(a[1::h]) % P
    for i in range(2, h):
        rest = prod(a[j] for j in range(i, n, h) if j != i) % P
        a[i] = target * pow(rest, -1, P) % P
    for i in range(1, h):
        assert prod(a[i::h]) % P == target
    return a


def thetas(n, r, a):
    """theta_j = 1/kappa_j on each edge class i = 1..h-2, kappa the kernel of a_{j+1} x_j - a_j x_{j-r}."""
    h = gcd(n, r)
    theta = {}
    for i in range(1, h - 1):
        kappa = {i: 1}
        j = i
        for _ in range(n // h - 1):
            j = (j + r) % n
            kappa[j] = kappa[(j - r) % n] * a[j] * pow(a[(j + 1) % n], -1, P) % P
        # closing the cycle is the equality of products
        jn = (j + r) % n
        assert jn == i and kappa[j] * a[jn] * pow(a[(jn + 1) % n], -1, P) % P == 1
        for j, k in kappa.items():
            assert (a[(j + 1) % n] * k - a[j] * kappa[(j - r) % n]) % P == 0
            theta[j] = pow(k, -1, P)
    return theta


def row(n, h, theta, s):
    """Derivative of b_s along V_1..V_{h-2}: theta_s on edge s mod h, -theta_{s-1} on edge (s-1) mod h."""
    out = [0] * (h - 2)
    i = s % h
    if 1 <= i <= h - 2:
        out[i - 1] = theta[s]
    if 2 <= i <= h - 1:
        out[i - 2] = (-theta[(s - 1) % n]) % P
    return out


def hall_rank(h, residues):
    """(d-1) minus the largest interval Hall deficiency, by dynamic programming over vertices 1..d."""
    d = h - 1
    count = [0] * (d + 2)
    for res in residues:
        if res:
            count[res] += 1
    best = [0] * (d + 1)  # best[v] = largest deficiency using vertices 1..v
    for v in range(1, d + 1):
        best[v] = best[v - 1]
        for i in range(1, v):
            deficiency = (v - i) - sum(count[i:v + 1])
            best[v] = max(best[v], best[i - 1] + max(0, deficiency))
    return (d - 1) - best[d]


def test(n, r, seed, max_size):
    h = gcd(n, r)
    rng = Random(seed)
    a = collision_point(n, r, rng)
    theta = thetas(n, r, a)
    sites = [s for s in range(1, n) if s % h]
    tested = 0
    for k in range(1, min(max_size, len(sites)) + 1):
        for selected in combinations(sites, k):
            rows = [row(n, h, theta, s) for s in selected]
            rank = nmod_mat(rows, P).rank() if h > 2 else 0
            expected = hall_rank(h, [s % h for s in selected])
            assert rank == expected, (n, r, selected, rank, expected)
            # the singleton (uniqueness) condition is weaker: full rank implies every edge is touched
            if rank == h - 2:
                touched = {e for s in selected for e in (s % h - 1, s % h) if 1 <= e <= h - 2}
                assert len(touched) == h - 2
            tested += 1
    print(f"N={n} r={r} h={h}: {tested} site sets, rank = edges - interval Hall deficiency")
    return tested


def erasure_check():
    """Compare interval slack to actual loss of matrix rank over all submasks."""
    total = 0
    for n, r in ((10, 5), (12, 8), (8, 8)):
        h = gcd(n, r)
        theta = thetas(n, r, collision_point(n, r, Random(n+r)))
        sites = [s for s in range(n) if s % h]
        losses = [0]
        for mask in range(1, 1 << len(sites)):
            bits = [i for i in range(len(sites)) if mask & (1 << i)]
            rows = [row(n, h, theta, sites[i]) for i in bits]
            full = nmod_mat(rows, P).rank() == h-2
            loss = 1+min(losses[mask ^ (1 << i)] for i in bits) if full else 0
            losses.append(loss)
            slack = min(sum(a <= sites[i] % h <= b for i in bits)-(b-a)+1
                        for a in range(1, h-1) for b in range(a+1, h))
            assert loss == max(0, slack)
            total += 1
    print(f"Local erasure distances verified on {total} nonempty site sets")


def main():
    erasure_check()
    total = 0
    for n, r, size in ((10, 5, 8), (12, 8, 8), (12, 4, 6), (15, 10, 5), (14, 7, 5), (18, 12, 4), (12, 6, 5), (8, 8, 7)):
        total += test(n, r, 7 * n + r, size)
    # The first example misses an edge. The second covers every edge but fails Hall.
    h = 5
    assert hall_rank(h, [2, 2]) == 2  # edges 1-2, 2-3 seen; edge 3-4 unseen
    assert hall_rank(h, [2, 4]) == 2  # covers every edge (uniqueness) but only rank 2 < 3: Hall fails on [1,4]
    print(f"{total} site sets in all")
    print("ALL PASS")


if __name__ == "__main__":
    main()
