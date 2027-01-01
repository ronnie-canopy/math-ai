"""Prepared for Lotfi Hermi. Numerical controls for the lifted phase proof.

Integer edge lengths allow an independent spectral computation by subdivision.
The growth paper is tex/graph-ratio-growth.tex and the cycle paper is tex/graph-cycle-cost.tex.
All other numbers are those of tex/tree-eigenvalue-ratios.tex.
Run python/check_tree_ratios.py from ashbaugh-hermi. No finite grid is a proof.
"""
from functools import cache
from itertools import pairwise, permutations, product
from math import asin, atan, atan2, ceil, cos, floor, gcd, pi, sin, sqrt, tan
from random import Random

import mpmath as mp
import numpy as np
import sympy as sp
from check_graph_ratios import along, elements, free_graph_spectrum, rho


def merge(a, b):
    """Phases in multiples of pi. Evaluate only away from poles."""
    x, y = pi*(a-floor(a)), pi*(b-floor(b))
    return floor(a)+floor(b)+atan2(1, cos(x)/sin(x)+cos(y)/sin(y))/pi


def phase(edges, t, neumann=()):
    # Vertex 0 is a leaf. Every new edge points away from 0.
    values = {}
    for i, j, length in reversed(edges):
        angle = t*length + values.get(j, 0.5 if j in neumann else 0)
        values[i] = merge(values[i], angle) if i in values else angle
    return values[0]+0.5*(0 in neumann)


def subdivided_spectrum(edges, periods, neumann=()):
    """For unit edges, interpolate the vertex data by sines off integer frequencies.

    With a Dirichlet leaf, at positive integers the vertex values are zero
    and the Kirchhoff equations on amplitudes have full free row rank.
    With all leaves Neumann the vertex values give one mode at each integer
    including zero. The amplitudes then vanish by pruning the tree.
    """
    vertex = len(edges)
    unit = []
    for i, j, length in edges:
        for _ in range(length-1):
            vertex += 1
            unit.append((i, vertex))
            i = vertex
        unit.append((i, j))
    adj = np.zeros((vertex+1, vertex+1))
    for i, j in unit:
        adj[i, j] = adj[j, i] = 1
    degrees = adj.sum(axis=1)
    interior = degrees > 1
    for i in neumann:
        assert degrees[i] == 1
        interior[i] = True
    d = degrees[interior]**-0.5
    cosine = np.linalg.eigvalsh(adj[np.ix_(interior, interior)]*np.outer(d, d))
    if interior.all():
        assert abs(cosine[0]+1) < 1e-12 and abs(cosine[-1]-1) < 1e-12
        cosine = cosine[1:-1]
    assert np.all(np.abs(cosine) < 1)
    angles = np.arccos(cosine)/pi
    spectrum = [0] if interior.all() else []
    for r in range(periods):
        spectrum.extend(r+(angles if r % 2 == 0 else 1-angles))
        spectrum.extend([r+1]*(len(unit)-len(angles)))
    return np.sort(spectrum)


def check_tree(edges, rng):
    length = sum(h for _, _, h in edges)
    spec = subdivided_spectrum(edges, 4)
    indices = np.arange(1, len(spec)+1)
    # No vertex of degree two in these inputs.
    step = length//gcd(*(h for _, _, h in edges))
    assert np.all(spec >= indices/length-1e-10)
    assert np.array_equal(abs(spec-indices/length) < 1e-10, indices % step == 0)
    for j in range(1, len(spec)+1):
        assert np.all(spec <= ((indices+j-1)//j)*spec[j-1]+1e-10)
        if j > 1:
            for k in range(j+1, len(spec)+1, j):
                assert spec[k-1] < ceil(k/j)*spec[j-1]-1e-10
    equal_star = len(edges) > 1 and all(i == 1 for i, _, _ in edges[1:]) and step == len(edges)
    for k in range(2, len(spec)+1):
        exact = len(edges) == 1 or (k == 2 and equal_star)
        assert (abs(spec[k-1]-k*spec[0]) < 1e-10) == exact
    for t in [rng.uniform(0.01, 3.99) for _ in range(25)]+[1-1e-7, 1+1e-7]:
        angle = phase(edges, t)
        assert floor(angle) == int(np.searchsorted(spec, t))
        assert angle <= length*t+1e-10
        for m in (2, 3, 5, 7):
            assert phase(edges, m*t) >= m*angle-1e-9


def consecutive_frequency(d):
    return 2 if d == 0 else pi/(2*atan(1/sqrt(2*d+1)))


@cache
def ground_factor(n, m):
    if n == 0 or m == 1:
        return m
    lo, hi = 0, .5/(m-1)
    for _ in range(56):
        q = (lo+hi)/2
        if 1/tan((m-1)*pi*q) > n*tan(pi*q/2):
            lo = q
        else:
            hi = q
    return 1/hi


@cache
def sharp_factor(n, j, k):
    """Maximize the least frequency factor over component allocations."""
    if j == 1:
        return ground_factor(n, k)
    if k == j:
        return 1
    return max(min(ground_factor(tips, m), sharp_factor(n-tips, j-1, k-m+1))
               for tips in range(n+1) for m in range(2, k-j+2))


def maximizing_parts(n, j, k):
    if j == 1:
        return [(n, k)]
    target = sharp_factor(n, j, k)
    for tips in range(n+1):
        for m in range(2, k-j+2):
            if min(ground_factor(tips, m), sharp_factor(n-tips, j-1, k-m+1)) == target:
                return [(tips, m), *maximizing_parts(n-tips, j-1, k-m+1)]
    raise AssertionError("missing maximizer")


def exact_ranks(max_tips, max_index):
    """Rank cos(pi/rho) by isolating largest roots over the rationals.

    The same irreducible factor always supplies the same largest root in [-1,1].
    Refine until distinct factors have disjoint isolating intervals.
    """
    x = sp.Symbol("x")
    candidates = {}
    for n in range(max_tips+1):
        for m in range(1, max_index+1):
            if m == 1:
                expr = x+1
            elif n == 0:
                expr = sp.chebyshevu(m-1, x)
            else:
                expr = sp.chebyshevt(m-1, x)-n*(1-x)*sp.chebyshevu(m-2, x)
            candidates[n, m] = [f for f, _ in sp.Poly(expr, x).factor_list()[1]]
    factors = set().union(*candidates.values())
    eps = sp.Rational(1, 10000)
    while True:
        boxes = []
        for factor in factors:
            roots = factor.intervals(inf=-1, sup=1, eps=eps)
            if roots:
                boxes.append((*roots[-1][0], factor))
        boxes.sort(key=lambda b: b[0])
        if all(a[1] < b[0] for a, b in pairwise(boxes)):
            break
        eps *= eps
    order = {box[2]: i for i, box in enumerate(boxes)}
    return {key: max(order[f] for f in fs if f in order) for key, fs in candidates.items()}


def attainment_checks():
    """At a plateau take the preceding optimizer. At a jump test the current one."""
    ranks = exact_ranks(12, 15)

    @cache
    def exact(n, j, k):
        if j == 1:
            return ranks[n, k]
        # Include allocations with m_i = 1, unlike the floating-point code.
        return max(min(ranks[t, m], exact(n-t, j-1, k-m+1))
                   for t in range(n+1) for m in range(1, k+1))

    counts = [0, 0]
    for j in range(2, 6):
        for n in range(13):
            for k in range(j+1, 3*j+1):
                value = sharp_factor(n, j, k)
                gap = value-sharp_factor(n, j, k-1)
                assert abs(gap) < 1e-12 or gap > 1e-6
                plateau = exact(n, j, k) == exact(n, j, k-1)
                assert plateau == (abs(gap) < 1e-12)
                parts = maximizing_parts(n, j, k-int(plateau))
                assert min(ranks[t, m] for t, m in parts) == exact(n, j, k)
                edges = [(0, 1, pi/(2*value))]
                free = []
                for tips, m in parts:
                    hub = len(edges)+1
                    scale = pi/ground_factor(tips, m)
                    edges.append((1, hub, (m-1)*scale if tips else pi))
                    for _ in range(tips):
                        free.append(len(edges)+1)
                        edges.append((hub, free[-1], scale/2))
                assert len(free) == n
                for w, index, equal in ((1, j, True), (value, k, plateau)):
                    below = floor(phase(edges, (w-1e-8)/pi, free))
                    above = floor(phase(edges, (w+1e-8)/pi, free))
                    assert above >= index and (below < index) == equal, (j, n, k, w)
                counts[plateau] += 1
    print(f"PASS: short pins at {counts[1]} plateaux and {counts[0]} strict jumps")


def band_bounds(j, r, n):
    """Lower and upper bounds on the supremum of frequency ratios, n >= j."""
    d = (n-r+1)//(j-r+1)
    upper = consecutive_frequency(d)
    if r == 1 or d <= 4:
        return upper, upper
    return 5, 5 if n < 5*j-3*(r-1) else upper


def check_band(spec, n):
    for j in range(1, min(n, len(spec)-1)+1):
        if spec[j-1] <= 0:
            continue
        for r in range(1, min(j, len(spec)-j)+1):
            _, upper = band_bounds(j, r, n)
            assert spec[j+r-1] <= upper*spec[j-1]+1e-9


@cache
def double_factor(r, s, k):
    """Candidate k-th to first positive frequency ratio with the stated split."""
    lo, hi = 0., 1.
    for _ in range(55):
        q = (lo+hi)/2
        t = tan(pi*q/2)
        if (k-2)*pi*q+atan(r*t)+atan(s*t) < pi:
            lo = q
        else:
            hi = q
    return 1/hi


def edge_factor(m, k):
    if m < 3:
        return k-1
    return max(double_factor(1, m-1, k), double_factor((m-1)//2, m//2, k))


def double_checks():
    cases = 0
    for n in range(2, 17):
        for r in range(1, n//2+1):
            s = n-r
            for k in range(3, 13):
                edges = [(0, 1, 2*(k-2))]+[(int(i >= r), i+2, 1) for i in range(n)]
                spec = subdivided_spectrum(edges, 1, range(2, n+2))
                factor = double_factor(r, s, k)
                assert abs(spec[k-1]/spec[1]-factor) < 1e-9
                assert spec[k-2] < .5-1e-8
                assert np.max(abs(spec[k-1:k+n-2]-.5)) < 1e-10
                assert spec[k+n-2] > .5+1e-8
                if r < n//2:
                    assert factor < double_factor(n//2, (n+1)//2, k)
                if k == 3:
                    assert abs(factor-pi/(2*atan(sqrt((n+2)/(2*r*s+n))))) < 1e-10
                cases += 1
    for m in range(5, 51):
        r, s = (m-1)//2, m//2
        switch = m*r*s-(m-1)**2
        first = []
        root = sqrt(switch)
        cross = 2+(pi-atan(r/root)-atan(s/root))/(2*atan(1/root))
        for k in range(3, ceil(cross)+2):
            balanced = double_factor(r, s, k)
            simple = double_factor(1, m-1, k)
            sign = switch*tan(pi/(2*balanced))**2-1
            assert sign*(balanced-simple) > 0
            assert (balanced > simple) == (k < cross)
            first.append(balanced > simple)
        assert first[0] and not first[-1] and first == sorted(first, reverse=True)
    # With M=5 the star eventually wins, so keeping the k=3 rule fails.
    assert double_factor(1, 4, 8) > double_factor(2, 2, 8)
    print(f"PASS: {cases} double stars and edge-budget switches for M=5,...,50")


def loop_phase(u):
    periods, rem = divmod(u, pi)
    return periods*pi+atan2(2*sin(rem), cos(rem))


def loop_bound(k):
    lo, hi = 0., pi/(2*(k-1))
    for _ in range(56):
        x = (lo+hi)/2
        if (k-1)*x+loop_phase(x) < pi/2:
            lo = x
        else:
            hi = x
    return pi/hi-1


def loop_checks():
    rng = Random(31415)
    for k in range(2, 32):
        q = 1/loop_bound(k)
        cap = pi/2-q*(k-.5)*pi
        for u in [pi/(1+q)]+[rng.uniform(0, 10*pi) for _ in range(300)]:
            diff = loop_phase(q*u)-q*(loop_phase(u)+pi*floor(u/pi))
            assert diff <= cap+1e-12
            if u == pi/(1+q):
                assert abs(diff-cap) < 1e-12
    for k in range(2, 13):
        spec = free_graph_spectrum([(0, 0), (0, 1)], 2, np.array([2., k-1.]), [], k)
        assert abs(sqrt(spec[-1]/spec[0])-loop_bound(k)) < 1e-7
    for _ in range(64):
        edges = [(0, 0), (0, 1)]
        for v in range(2, rng.randint(3, 10)):
            edges.append((rng.randrange(v), v))
        lengths = np.array([10**rng.uniform(-.7, .7) for _ in edges])
        spec = free_graph_spectrum(edges, len(edges), lengths, [], 9)
        for k in range(2, 10):
            assert sqrt(spec[k-1]/spec[0]) <= loop_bound(k)+1e-7
    print("PASS: 9000 loop phase tests, 11 sharp lollipops and 64 branched examples")


def distributed_checks():
    """Stress the three k=2 cases separately, then use graph inertia for k=2,...,10."""
    rng = Random(70431)
    buckets = [0]*3
    for size in range(2, 9):
        for case in range(3):
            for _ in range(240):
                # t=pi. Fractional data plus the single possible whole turn.
                arcs = np.array([rng.uniform(.01, .99) for _ in range(size)])
                arms = np.array([rng.uniform(.01, .99) for _ in range(size)])
                if case == 1:
                    arcs[0] += 1
                if case == 2:
                    arms[0] += 1
                if case and rng.random() < .5:
                    arcs[1:] *= .25
                    arms[1:] *= .25
                if case:
                    assert np.min(arms) > 0
                    high = cycle_matrix(arcs*pi, arms*pi)
                    if np.linalg.eigvalsh(high)[0] <= 0:
                        continue
                low = cycle_matrix(arcs*pi/4, arms*pi/4)
                assert np.linalg.eigvalsh(low)[0] > 0
                buckets[case] += 1
        for trial in range(15):
            # Size two is a pair of parallel edges. Add arbitrary branching at the tips.
            edges = [(i, (i+1) % size) for i in range(size)]+[(i, size+i) for i in range(size)]
            for _ in range(trial % 6):
                edges.append((rng.randrange(len(edges)), len(edges)))
            lengths = np.array([10**rng.uniform(-1., 1.) for _ in edges])
            spec = free_graph_spectrum(edges, len(edges), lengths, [], 10)
            for k in range(2, 11):
                bound = 32/5 if k == 3 else 2*k
                assert sqrt(spec[k-1]/spec[0]) < bound < loop_bound(k)
    assert min(buckets) > 50
    print(f"PASS: distributed loop forms {buckets}, 105 graph spectra and 945 ratios")


def cycle_matrix(arcs, arms):
    """Normalized form after pinning all cycle vertices and solving on each edge."""
    diag = 1/np.tan(arcs)
    matrix = np.diag(1/np.tan(arms)+diag+np.roll(diag, 1))
    for i, angle in enumerate(arcs):
        j = (i+1) % len(arcs)
        matrix[i, j] -= 1/sin(angle)
        matrix[j, i] -= 1/sin(angle)
    return matrix


def odd_arms(n, total, least=0):
    """Sorted odd lengths 2*p_i+1 with sum p_i=total."""
    if n == 1:
        if total >= least:
            yield (2*total+1,)
        return
    for p in range(least, total//n+1):
        for tail in odd_arms(n-1, total-p, p):
            yield (2*p+1, *tail)


@cache
def integer_star_spectrum(arms, k):
    edges = [(0, j, h) for j, h in enumerate(arms, 1)]
    return subdivided_spectrum(edges, ceil(k/sum(arms)), range(1, len(arms)+1))[:k]


def star_extrema(nmax, j, k):
    """First list entry represents the interval. Values are frequency ratios."""
    choices = [((k-1)/(j-1), (1, 1))]
    for n in range(3, nmax+1):
        candidates = []
        for index in (j, k):
            for total in range(max(0, index-n), index-1):
                for arms in odd_arms(n, total):
                    spec = integer_star_spectrum(arms, k)
                    assert abs(spec[index-1]-.5) < 1e-9
                    candidates.append((spec[-1]/spec[j-1], arms))
        choices.append(max(candidates))
    return choices


def neumann_star_checks():
    rng = Random(5415)
    bounds = {}
    for j in range(2, 8):
        for k in range(j+1, 11):
            choices = star_extrema(7, j, k)
            for n in range(3, 8):
                value = max(choices[:n-1])[0]
                if j == 2:
                    assert abs(value-double_factor(1, n-1, k)) < 1e-9
                bounds[n, j, k] = value
    for j in range(2, 11):
        for n, (exact_size, _) in enumerate(star_extrema(20, j, j+1), 2):
            if n < j:
                assert exact_size < 2-1e-9
            elif n == j:
                assert abs(exact_size-2) < 1e-9
            elif n < 2*(j-1):
                assert exact_size < 2-1e-9
            else:
                predicted = pi/(2*atan(sqrt((n+2*(j-1))/(3*n-2*(j-1)))))
                assert abs(exact_size-predicted) < 1e-9
    # A fifth short arm approaches the four-arm maximum strictly from below.
    previous = 0.
    for length in (2, 4, 8, 16, 32):
        spectrum = integer_star_spectrum((1, length, length, length, length), 5)
        ratio = spectrum[4]/spectrum[3]
        assert previous < ratio < 2
        previous = ratio
    for n in range(3, 8):
        for _ in range(70):
            edges = [(0, i, rng.randint(1, 14)) for i in range(1, n+1)]
            spec = subdivided_spectrum(edges, 4, range(1, n+1))
            for j in range(2, 8):
                for k in range(j+1, 11):
                    assert spec[k-1]/spec[j-1] <= bounds[n, j, k]+1e-9
    print(f"PASS: {len(bounds)} star bounds and 350 comparison stars")


def mixed_checks(edges, rng):
    leaves = sorted({0} | ({j for _, j, _ in edges} - {i for i, _, _ in edges}))
    rng.shuffle(leaves)
    for r in sorted({1, len(leaves)//2, len(leaves)-1, len(leaves)}):
        neumann = leaves[:r]
        spectrum = subdivided_spectrum(edges, 4, neumann)
        check_band(spectrum, r)
        if r == len(leaves):
            for k in range(3, min(len(spectrum), 30)+1):
                bound = double_factor(r//2, (r+1)//2, k)
                assert spectrum[k-1]/spectrum[1] <= min(bound, edge_factor(len(edges), k))+1e-9
        for _ in range(10):
            t = rng.uniform(0.01, 3.99)
            a = phase(edges, t, neumann)
            assert floor(a) == np.searchsorted(spectrum, t)
            for m in (2, 3, 4, 7):
                assert phase(edges, m*t, neumann) >= m*a-(m//2)*r-1e-9
        for j, t in enumerate(spectrum, 1):
            if t == 0:
                continue
            if j < len(spectrum):
                assert spectrum[j] <= consecutive_frequency(r//j)*t+1e-10
            for m in range(1, 10):
                k = m*j-(m//2)*r
                if 0 < k <= len(spectrum):
                    assert spectrum[k-1] <= m*t+1e-10


def mixed_stars():
    # One short Dirichlet arm. Long leaves are Dirichlet (length 2)
    # or Neumann (length 1), with common pinned frequency 1/2.
    for j in range(2, 9):
        for r in range(j+1):
            neumann = list(range(2, 2+r))
            earlier = {}
            for scale in (6, 24):
                edges = [(0, 1, 1)]+[(1, v, scale if v in neumann else 2*scale)
                                      for v in range(2, j+2)]
                spec = subdivided_spectrum(edges, 1, neumann)
                assert abs(2*scale*spec[j-1]-1) < 1e-9
                for m in range(1, 7):
                    first = (m-1)*j-((m-1)//2)*r
                    end = m*j-(m//2)*r
                    if first == end:
                        continue
                    block = spec[first:end]*(2*scale)
                    assert block[0] < m and np.all(abs(block[1:]-m) < 1e-9)
                    if scale == 6:
                        earlier[m] = block[0]
                    else:
                        assert earlier[m] < block[0]


def consecutive_stars():
    # The centered extremizer has simultaneous poles at frequency pi/2.
    for d in range(1, 81):
        edges = [(0, 1, 2)]+[(1, v, 1) for v in range(2, d+2)]
        spec = subdivided_spectrum(edges, 1, range(2, d+2))
        assert abs(spec[1]/spec[0]-consecutive_frequency(d)) < 1e-9
        assert np.max(abs(spec[1:d+1]-.5)) < 1e-10
        if d > 1:
            assert spec[1] > 3*spec[0]  # Using the one-Neumann bound would fail.

    # Vertex 1 is attached to the short Dirichlet pin and the spare Neumann tips.
    for j in range(2, 6):
        for d in range(7):
            for spare in sorted({0, j-1}):
                previous = 0
                for scale in (2, 5, 12):
                    edges = [(0, 1, 1)]
                    free = []
                    for _ in range(j):
                        hub = len(edges)+1
                        edges.append((1, hub, 2*scale))
                        for _ in range(d):
                            free.append(len(edges)+1)
                            edges.append((hub, free[-1], scale))
                    for _ in range(spare):
                        free.append(len(edges)+1)
                        edges.append((1, free[-1], 1))
                    spec = subdivided_spectrum(edges, 1, free)
                    ratio = spec[j]/spec[j-1]
                    limit = consecutive_frequency(len(free)//j)
                    pinned_second = 1 if d == 0 else .5
                    assert abs(scale*spec[j-1]*limit-pinned_second) < 1e-9
                    assert previous < ratio < limit, (j, d, spare, scale, ratio, limit)
                    previous = ratio


def comparison_checks(rng):
    # Scalar inequalities at a join and the differential barrier on a free branch.
    for budget in range(1, 41):
        s = 1/consecutive_frequency(budget)

        def transform(x, s=s):
            return 1/tan(s*atan2(1, x))

        def load(v, r, s=s):
            return r*tan(s*atan(v/r)) if v >= 0 else v/s

        assert abs(transform(-1e14)-budget*tan(s*pi/2)) < 1e-10
        for _ in range(500):
            x, y = (rng.uniform(-100, 100) for _ in range(2))
            assert transform(x+y) <= transform(x)+transform(y)+1e-10
            v, w = abs(x), abs(y)
            r, p = rng.randint(1, budget), rng.randint(1, budget)
            assert load(x+y, r+p) >= load(x, r)+load(y, p)-1e-10
            assert load(x-w, r) >= load(x, r)-w/s-1e-10
            assert transform(x+w) <= transform(x)+w/s+1e-10
            assert transform(x)-load(y, r) >= transform(x-y)-r*tan(s*pi/2)-1e-10
            assert load(v+w, r+p) >= load(v, r)+load(w, p)-1e-10
            h = load(v, r)
            assert (1+(h/r)**2)*(1+v*v) >= (1+h*h)*(1+(v/r)**2)-1e-10


def perturbed_count(w, edges, length, pot, delta, free):
    values = {}
    for e in reversed(range(len(edges))):
        i, j = edges[e]
        if j in values or j in free:
            turns, c = values.get(j, (0, 0))
            start = turns*pi+atan2(1, c+delta[j]/w)
        else:
            start = 0
        whole, a = divmod(along(start, w, length[e], pot[e]), pi)
        k, b = values.get(i, (0, 0))
        values[i] = k+int(whole), b+(1/tan(a) if a else 1e300)
    k, c = values[0]
    return k+int(0 in free and c+delta[0]/w <= 0)


def perturbed_checks(rng):
    """Use the edge propagator with positive potentials and Robin ends.

    Cross-check all eight frequencies against a separately assembled matrix.
    """
    for trial in range(48):
        edges = [(0, 1)]
        for i in range(2, 6+trial % 8):
            edges.append((1 if trial % 2 else rng.randrange(1, i), i))
        n = len(edges)+1
        leaves = sorted(set(range(1, n))-{i for i, _ in edges})
        free = set(rng.sample(leaves, trial % (len(leaves)+1)))
        if trial % 4 == 0:
            free = {0, *leaves}
        length = [rng.uniform(.45, 1.8) for _ in edges]
        pot = [rng.uniform(0, 4) for _ in edges]
        delta = [rng.uniform(0, 3) for _ in range(n)]

        matrix = np.sqrt(elements(edges, n, length, pot, delta, free, 8, 220))
        freqs = []
        for k in range(1, 9):
            lo, hi = 0, 2*matrix[-1]
            for _ in range(43):
                mid = (lo+hi)/2
                if perturbed_count(mid, edges, length, pot, delta, free) >= k:
                    hi = mid
                else:
                    lo = mid
            freqs.append(hi)
        error = matrix/freqs-1
        assert min(error) > -1e-8 and max(error) < .005, (trial, error)
        if 0 in free:
            freqs[0] = 0  # No bound claimed at index 1 without a Dirichlet anchor.
        check_band(freqs, len(free))
        for j, w in enumerate(freqs[:-1], 1):
            if w:
                assert freqs[j] <= consecutive_frequency(len(free)//j)*w+1e-9
                for k in range(j+1, len(freqs)+1):
                    assert freqs[k-1] <= sharp_factor(len(free), j, k)*w+1e-9
    # Constant potential on a Neumann interval of length pi.
    assert 1+1/.001 > consecutive_frequency(2)**2


def band_checks():
    for n in range(21):
        for m in range(2, 10):
            factor = ground_factor(n, m)
            if n == 1:
                assert abs(factor-(2*m-1)) < 1e-10
            if n:
                star = [(0, 1, 2*(m-1))]+[(1, i+2, 1) for i in range(n)]
                spec = subdivided_spectrum(star, 1, range(2, n+2))
                assert abs(spec[m-1]/spec[0]-factor) < 1e-9
        for j in range(1, 8):
            assert abs(sharp_factor(n, j, j+1)-consecutive_frequency(n//j)) < 1e-10
            for k in range(j+1, 2*j+1):
                result = sharp_factor(n, j, k)
                if n >= j:
                    lo, hi = band_bounds(j, k-j, n)
                    assert lo-1e-10 <= result <= hi+1e-10
                if n <= j:
                    m = next(m for m in range(1, 6) if m*j-(m//2)*n >= k)
                    assert abs(result-m) < 1e-10
    # Exhaust small tip allocations by dynamic programming, including zero-tip components.
    for d in (1, 2, 3, 4, 5):
        costs = {0: 0}
        for j in range(1, 13):
            new = {}
            for used, cost in costs.items():
                for n in range(7):
                    extra = (4 if n == 0 else 2 if n == 1 else int(n < 5)) if d == 5 else (
                        2 if n == 0 else int(n <= d))
                    new[used+n] = min(new.get(used+n, 1000), cost+extra)
            costs = new
            for r in range(1, j+1):
                threshold = 5*j-3*(r-1) if d == 5 else j+d*(j-r+1)
                assert all(cost >= r for used, cost in costs.items() if used < threshold)

    # The common ground frequency is normalized to one. The first excited
    # block of the d-star lies at R_d with multiplicity d.
    for j in range(2, 19):
        for r in range(2, j+1):
            for n in range(j, 5*j+1):
                d = (n-r+1)//(j-r+1)
                assert (j-r+1)*d+r-1 <= n
                cluster = [consecutive_frequency(d)]*((j-r+1)*d)+[3, 5]*(r-1)
                lower, upper = band_bounds(j, r, n)
                assert abs(sorted(cluster)[r-1]-lower) < 1e-12 and lower <= upper


def cluster_model(split, k):
    """Match the (k-j)-th frequency of the Dirichlet star of stems to 1."""
    def stems(q):
        return np.arctan(1/(np.array(split)*tan(pi*q/2)))/q

    lo, hi = 0., 1.
    for _ in range(48):
        q = (lo+hi)/2
        angles = stems(q)
        # Approach integral multiples from below. Away from poles the
        # pinned count gains one iff the sum of cotangents is negative.
        if np.min(abs(np.sin(angles))) < 1e-12:
            angles *= 1-1e-12
        count = np.floor(angles/pi).sum()+int(np.sum(1/np.tan(angles)) < 0)
        if count >= k-len(split):
            lo = q
        else:
            hi = q
    return hi, stems(hi)


def cluster_checks():
    tests = spectra = 0
    for j in range(2, 6):
        for n in range(j, j+7):
            options = [tuple((x+1)//2 for x in a) for a in odd_arms(j, n-j)]
            balanced = tuple(sorted((n+i)//j for i in range(j)))
            qs = [cluster_model(split, j+1)[0] for split in options]
            q = qs[options.index(balanced)]
            assert abs(min(qs)-q) < 1e-10
            if n % j == 0:
                assert abs(q-2*atan(sqrt(j/n))/pi) < 1e-10
            if j == 2:
                assert abs(1/q-double_factor(*balanced, 3)) < 1e-9
            tests += len(options)
            for split in sorted({balanced, options[0]}):
                edges = [(0, i) for i in range(1, j+1)]
                for i, r in enumerate(split, 1):
                    for _ in range(r):
                        edges.append((i, len(edges)+1))
                for k in (j+1, j+2, 2*j+1):
                    q, stems = cluster_model(split, k)
                    lengths = np.r_[stems, np.full(n, pi/2)]
                    spec = free_graph_spectrum(edges, j+n+1, lengths, range(j+1, j+n+1), k)
                    assert np.max(abs(spec[1:j]-q*q)) < 1e-7
                    assert abs(spec[-1]-1) < 1e-7
                    spectra += 1
    assert 1/cluster_model((2, 2, 2), 4)[0] > max(star_extrema(6, 3, 4))[0]+.2
    print(f"Cluster: {tests} splits, {spectra} independent spectral counts")


def distinct_cut_checks():
    """Reconstruct the two eigenfunctions and test the cut inequality locally."""
    rng = np.random.default_rng(107)
    count = multi = 0
    for j in range(2, 8):
        for trial in range(12):
            n = 3*j+trial % j
            edges = [(0, i) for i in range(1, j+1)]
            edges.extend((1+i % j, j+1+i) for i in range(n))
            size = len(edges)+1
            length = rng.uniform(.96, 1.04, len(edges))
            freq = np.sqrt(free_graph_spectrum(edges, size, length, range(j+1, size), j+1))
            q = freq[-2]/freq[-1]
            balanced = tuple((n+i)//j for i in range(j))
            assert cluster_model(balanced, j+1)[0] <= q < .5
            length *= freq[-1]
            assert max(length) < pi

            def mode(w, length=length, edges=edges, size=size):
                form = np.zeros((size, size))
                for (a, b), x in zip(edges, w*length, strict=True):
                    form[a, a] += 1/tan(x)
                    form[b, b] += 1/tan(x)
                    form[a, b] = form[b, a] = -1/sin(x)
                vals, vec = np.linalg.eigh(form)
                v = vec[:, np.argmin(abs(vals))]
                assert np.linalg.norm(form@v) < 1e-6 and min(abs(v)) > 1e-9
                return v

            low, high = mode(q), mode(1)
            labels = np.arange(size)
            for a, b in edges:
                if low[a]*low[b] > 0:
                    labels[b] = labels[a]
            domains = np.unique(labels)
            assert len(domains) == j
            sums = np.zeros(size)
            cuts = np.zeros(size)
            zeros = np.zeros(size)
            for (a, b), x in zip(edges, length, strict=True):
                left, right = labels[a], labels[b]
                cut = x
                if left != right:
                    cut = atan2(sin(q*x), cos(q*x)-low[b]/low[a])/q
                    u = high[a]
                    v = (high[b]-u*cos(x))/sin(x)
                    load = (u*sin(cut)-v*cos(cut))/(u*cos(cut)+v*sin(cut))
                    sums[left] += load
                    sums[right] -= load
                    cuts[left] += 1
                    cuts[right] += 1
                if high[a]*high[b] < 0:
                    z = atan2(sin(x), cos(x)-high[b]/high[a])
                    zeros[left if z < cut else right] += 1
            for i in domains:
                assert zeros[i] == 1
                r = np.count_nonzero(labels[j+1:] == i)
                assert r*tan(q*pi/2)+1e-7 >= 1/tan(q*atan2(1, -sums[i]))
                count += 1
                multi += int(cuts[i] >= 2)
    assert multi > 0
    print(f"Distinct cuts: {count} low domains, {multi} with multiple pins")


def attached_loop_checks():
    """The high-phase surplus and spectra for loops based at several sites."""
    rng = np.random.default_rng(421)
    for k in range(2, 42):
        m = k-1
        q = 1/rho(8*m, k)
        cap = m*pi*q
        assert cap < .5 and 2*sin(cap) < cos(q*pi/2)
        for u in rng.uniform(pi/2, k*pi/2, 250):
            excess = loop_phase(u)-pi/2+pi*floor(u/pi)
            if q*excess < cap:
                assert 2*(tan(q*u)-tan(q*pi/2)) <= 1/tan(cap-q*excess)-1/tan(cap)+1e-12
    # Without the threshold, the required differential bound can fail.
    q = 1/rho(2, 2)
    assert 2*sin(pi*q) > cos(q*pi/2)
    long_cases = 0
    for k in range(2, 6):
        for cycles in (1, 2, 3):
            leaves = 8*(k-1)-2*cycles
            for trial in range(4):
                # Two branching vertices, a Dirichlet end at each, irregular free arms.
                edges = [(0, 1), (0, 2), (1, 3)]
                edges += [(i % 2, i+4) for i in range(leaves)]
                edges += [(i % 2, i % 2) for i in range(cycles)]
                lengths = rng.uniform(.1, .8, len(edges))
                lengths[-cycles:] = rng.uniform(.9, 2.5, cycles)
                lengths[-1] += 2*trial
                spec = free_graph_spectrum(edges, leaves+4, lengths, range(4, leaves+4), k)
                long_cases += int(max(lengths[-cycles:])*sqrt(spec[-1]) > pi)
                assert spec[-1]/spec[0] <= rho(leaves+2*cycles, k)**2+1e-7
            edges = [(0, i+1) for i in range(leaves+1)]+[(0, 0)]*cycles
            lengths = np.array([k-1.]+[.5]*leaves+[1.]*cycles)
            spec = free_graph_spectrum(edges, leaves+2, lengths, range(2, leaves+2), k)
            assert abs(spec[-1]/spec[0]-rho(leaves+2*cycles, k)**2) < 1e-6
    assert long_cases > 0
    print(f"48 loop graphs ({long_cases} with a long loop), 12 equality models")


def separator_checks():
    """Test the pin count in (L12) on a chain of triangles with parallel edges and leaves."""
    rng = np.random.default_rng(12013)
    multiple = zero = 0
    for trial in range(80):
        size = 5+trial % 9
        edges = [(i, i+j) for j in (1, 2) for i in range(size-j)]
        edges += [(0, 1)]*(trial % 4)
        beta = len(edges)-size+1
        lengths = rng.uniform(.01, (.04 if trial % 5 == 0 else .86)*pi, len(edges))
        form = np.zeros((size, size))
        for (i, j), x in zip(edges, lengths, strict=True):
            form[i, i] += 1/tan(x)
            form[j, j] += 1/tan(x)
            form[i, j] -= 1/sin(x)
            form[j, i] -= 1/sin(x)
        # Eliminate the short free arms. Their pinned eigenvalues all exceed 1.
        fixed = 1+trial % 3
        free = trial % 5
        arms = rng.uniform(.05, .45, fixed+free)
        for j, x in enumerate(arms):
            form[j % size, j % size] += 1/tan(x) if j < fixed else -tan(x)
        values = np.linalg.eigvalsh(form)
        assert min(abs(values)) > 1e-8
        index = np.count_nonzero(values < 0)
        zero += index == 0
        # For the first negative suffix starting at i, pin i and its two
        # predecessors. This separates its witness from the next witness.
        pins = []
        stop = size
        for i in reversed(range(size)):
            if i < stop and np.linalg.eigvalsh(form[i:stop, i:stop])[0] < -1e-10:
                pins.extend(range(max(0, i-2), i+1))
                stop = max(0, i-2)
        keep = sorted(set(range(size))-set(pins))
        if keep:
            assert np.linalg.eigvalsh(form[np.ix_(keep, keep)])[0] >= -1e-9
        assert len(pins) <= 3*index
        multiple += len(pins) > 3
        assert sum(lengths)+sum(arms) <= pi*(beta+fixed-1+free/2+len(pins))+1e-9
    assert multiple and zero
    # A Dirichlet stem of length pi/2 and a loop of length 2 pi have
    # second frequency 1. Using the tree cost of one pin per mode fails.
    lengths = np.array([pi/2, 2*pi])
    freq = sqrt(free_graph_spectrum([(0, 1), (1, 1)], 2, lengths, [], 2)[-1])
    assert abs(freq-1) < 1e-8 and freq*sum(lengths) > 2*pi
    print(f"Separator: 80 graphs, {zero} nonnegative, {multiple} with multiple bags, lasso control")


def interval_constant(k, mass):
    """Optimal squared norm on length R with point mass at the free end."""
    radius = (k-1)*pi
    lo, hi = 0., pi/2
    for _ in range(60):
        mid = (lo+hi)/2
        if cos(mid) > (mass/radius)*mid*sin(mid):
            lo = mid
        else:
            hi = mid
    return (radius/hi)**2


def lasso_tests():
    """Independent vertex counts on Serio's lasso trees from (1.4) of the growth paper."""
    tests = pin_tests = 0
    for tips in (0, 1, 3, 7):
        for beta in (0, 1, 2, 4):
            if tips+beta == 0:
                continue
            for m in (beta+1, beta+4, beta+15, beta+31):
                # Origin fixed. Vertex 1 is the common centre, even at degree two.
                free = list(range(2, 2+tips))
                loops = list(range(2+tips, 2+tips+beta))
                edges = [(0, 1)]+[(1, i) for i in free+loops]+[(i, i) for i in loops]
                lengths = pi*np.array([m-beta]+[.5]*(tips+beta)+[2.]*beta)
                eig = free_graph_spectrum(edges, 2+tips+beta, lengths, free, m+1)
                assert eig[-2] < 1-1e-7 and abs(eig[-1]-1) < 2e-8
                L = pi*(m+(tips+3*beta)/2)
                H = pi*(tips+5*beta)/2
                assert abs(L-lengths.sum()) < 1e-10
                target = (2*m+tips+3*beta)**2
                ratio = eig[-1]/eig[0]
                lower = interval_constant(m-beta+1, H)
                assert target-4*H**3/(3*L) <= lower+1e-7*target
                assert lower <= ratio+1e-7*target
                s = tips+3*beta
                if s >= 2:
                    assert target-ratio >= s**3/(4*sqrt(target))-1e-7*target
                assert ratio <= target*(1+1e-7)
                tests += 1
                if m == beta+4:
                    size = 2+tips+beta
                    for pins in (2, 11):
                        extended = edges+[(0, size+i) for i in range(pins)]
                        prev = np.zeros_like(eig)
                        for eps in (1e-2, 1e-4, 1e-6):
                            trial = free_graph_spectrum(extended, size+pins,
                                np.r_[lengths, np.full(pins, eps)], free, m+1)
                            loss = eps+sqrt(L*eps/pins)
                            assert loss < 1
                            assert np.all(prev <= trial+1e-8)
                            assert np.all(trial <= eig+1e-8)
                            assert np.all(trial+1e-8 >= (1-loss)**2*eig)
                            assert trial[-1]/trial[0] >= (1-loss)**2*ratio-1e-7
                            prev = trial
                            pin_tests += 1
                        assert np.max(abs(prev/eig-1)) < 1e-5
    # Recover the nonzero first correction independently from the exact
    # one-cycle equation. Rearrange the difference of two large squares.
    for m in (100, 500, 2000):
        f = loop_bound(m+1)
        defect = m*(2*m+3-f)*(2*m+3+f)
        assert abs(defect-4*pi**2) < 100/m
        assert defect > 30
    print(f"{tests} lasso spectra, {pin_tests} fixed-end extensions and three high-index one-cycle corrections")


def deficit_checks():
    """Check both sides of (1.4) of the growth paper, including s=2 and M at or below beta."""
    h = pi/2
    cases = 0
    for tips, beta in ((2, 0), (3, 0), (0, 1), (1, 1), (0, 2), (0, 9),
                       (1000, 0), (10, 100), (1000, 500), (100000, 1000)):
        for m in sorted({1, 2, 3, max(1, beta-1), max(1, beta), beta+1, 10, 100, 1000}):
            s = tips+3*beta
            T = 2*m+s
            C = T*T-s**3/(4*T)
            r = sqrt(C)
            # Stable even when the correction is tiny relative to T.
            shift = 0. if s == 2 else 3/(C-3)
            eta = s**3/(4*T*(T+r))+shift
            x = h*(s-eta)/r
            assert C >= 12 and 0 < x < h
            assert eta <= s/6
            assert C*eta+s*C/(C-1) <= 17*s**3/40 <= h*h*(s-eta)**3/3
            assert r*tan(x) >= h*s*C/(C-1)
            assert rho(tips+2*beta, m+1)**2 <= C*(1+1e-10)
            if m > beta:
                H = h*(s+2*beta)
                lower = interval_constant(m-beta+1, H)
                assert T*T-lower <= 4*H**3/(3*h*T)+1e-12*T*T
                assert lower <= C*(1+1e-12)
            else:
                assert T**3 <= 16*s**3
            cases += 1
    # A single free end has zero deficit, so s >= 2 is necessary.
    assert abs(rho(1, 3)**2 - 25) < 1e-10
    # In the joint limit beta=o(s), s=o(M), bound the rescaled deficit
    # independently on both sides using interval roots.
    for j in (10, 30, 100, 300):
        m, s, beta = j**4, j**3, j
        T = 2*m+s
        A = interval_constant(m+1, h*s)
        low = interval_constant(m-beta+1, h*(s+2*beta))
        high = A+pi*m*h*s/(A-1)+pi**2/m
        scale = T/s**3
        a, b = (T*T-high)*scale, (T*T-low)*scale
        assert 0 < a <= b
        assert max(abs(a-pi**2/6), abs(b-pi**2/6)) < 15/j**2
    print(f"{cases} deficit bounds, single-end control and four joint limits")


def trace_checks():
    """Growth paper, Remark 2.1. Compare the interval root with a sum over Dirichlet modes."""
    import mpmath as mp

    # AGHKLT (2021), (4.10). Integrate six Green kernel diagonals exactly.
    x = sp.Symbol("x")
    for n in range(1, 7):
        diagonal = ((-1)**(n-1)*2**(2*n-1)*(sp.bernoulli(2*n)-sp.bernoulli(2*n, x))
                    / sp.factorial(2*n))
        assert sp.integrate(diagonal, (x, 0, 1))*sp.pi**(2*n) == sp.zeta(2*n)
    with mp.workdps(65):
        h = mp.pi/2

        def root(b):
            return mp.findroot(lambda q: h*(1-b)/q+mp.atan(h*b/q)-h,
                               (1-b/2, mp.mpf(1)))

        for b in map(mp.mpf, ("1e-6", ".02", ".2", ".6", ".9")):
            q = root(b)
            v = mp.atan(h*b/q)/mp.pi
            scaled = (1-q*q)/b**3
            trace = mp.nsum(lambda m: 1/(m**2-v**2), [1, mp.inf])
            assert abs(2*(1+q)*(v/b)**2*trace-scaled) < mp.mpf("1e-40")
            # Unit-interval log determinant, AGHKLT (2.35), rescaled to (0, pi).
            unit = -mp.diff(lambda z: mp.log(mp.sin(mp.sqrt(z))/mp.sqrt(z)), (mp.pi*v)**2)
            assert abs(mp.pi**2*unit-trace) < mp.mpf("1e-50")
            rest = trace-mp.zeta(2)-v**2*mp.zeta(4)
            assert 0 < rest <= 4*v**4*mp.zeta(6)/3
            assert trace > mp.zeta(2)  # a positive shift is essential
        # s=j^4, beta=1 so both errors are smaller than the second term.
        target = -9*mp.zeta(4)/4
        for j in (10, 100, 1000, 10000):
            m, s = j**5, j**4
            T = 2*m+s
            b = mp.mpf(s)/T
            A = (T*root(b))**2
            low = (T*root(mp.mpf(s+2)/T))**2
            high = A+mp.pi*m*h*s/(A-1)+mp.pi**2/m
            coeffs = [((T*T-x)*T/s**3-mp.zeta(2))/b**2 for x in (high, low)]
            assert coeffs[0] <= coeffs[1]
            assert max(abs(c-target) for c in coeffs) < 10/j
    print("Six exact Green traces, five resolvent identities and four second-order brackets")



def interval_checks():
    """Check the scalar bounds and the two endpoint regimes of Theorem 1.1 of the growth paper."""
    count = 0
    for k in (2, 3, 4, 10, 100, 10000):
        for tips in (0, 1, 5, 100, 10**5):
            for beta in (0, 1, 20, 1000):
                m = k-1
                radius = m*pi
                mass = (tips+3*beta)*pi/2
                A = interval_constant(k, mass)
                cost = radius*mass/(A-1)
                c = A + cost + pi**2/m
                assert cost < 1
                assert c <= 4*m**2+radius*mass+1+pi**2/m
                assert A >= max(4*m**2, radius**2/3+radius*mass)*(1-1e-13)
                p = 1 - pi**2/(2*c)
                d = pi/2*(1/p - 1)
                assert c*p*(1-p) >= (pi/2)**2*(1-1e-6)
                assert (1+d/radius)**2*(A+radius*mass/(c-1)) <= c*(1+1e-13)
                n = tips+2*beta
                if n:
                    star = rho(n, k)**2
                    assert interval_constant(k, n*pi/2) <= star*(1+1e-13)
                    assert star <= c*(1+1e-13)
                    assert c <= (star+pi*radius*beta/2+cost+pi**2/m)*(1+1e-13)
                count += 1
    # A direct test of the weighted interval estimate on powers x^b.
    # When b decreases to 1/2 the norm-to-energy ratio tends to pi^2.
    h = pi/2
    for k in (2, 3, 10):
        radius = (k-1)*pi
        for b in (.50001, .501, .6, 1., 1.5, 2.):
            r = h/radius
            norm = radius*(r**(2*b+1)/(2*b-1)+(1-r**(2*b+1))/(2*b+1))
            energy = b*b/((2*b-1)*radius)
            for mass in (0., h, 5*h, 200*h):
                A = interval_constant(k, mass)
                assert norm+mass <= (A+pi**2/(k-1))*energy
                if k == 2 and b == .50001 and mass == 0:
                    assert norm > A*energy  # dropping the weight cost would fail
    print(f"{count} interval comparisons, 72 weighted trials and a negative control")


def replacement(edges, lengths, free, k, mass, u, t):
    """Collapse each low component of the polygonal interpolant independently.

    Split each edge at its highest mesh point. Both pieces are monotone.
    Keep the upper portions, then add one Dirichlet interval per component.
    """
    size = int(np.max(edges))+1
    parent = list(range(size))

    def find(i):
        while parent[i] != i:
            i = parent[i]
        return i

    for (i, j), row in zip(edges, u, strict=True):
        if row.max() < t:
            parent[find(i)] = find(j)
    low, upper = {}, []
    mesh = u.shape[1]-1
    for (i, j), length, row in zip(edges, lengths, u, strict=True):
        peak = int(row.argmax())
        span = length
        for node, part in ((i, row[:peak+1]), (j, row[peak:][::-1])):
            assert np.all(np.diff(part) >= -1e-12)
            if part[0] < t:
                segments = low.setdefault(find(node), [])
                for a, b in pairwise(part):
                    if a >= t:
                        break
                    if b > a:
                        slope = (b-a)*mesh/length
                        segments.append((a, min(t, b), slope))
                        span -= (min(t, b)-a)/slope
                    else:
                        span -= length/mesh
        if row[peak] > t:
            assert span > 0
            upper.append((find(i), find(j), span))
    # Compute each reciprocal flux integral by a sweep of the breakpoints.
    def coordinate(pieces):
        events = {}
        for a, b, slope in pieces:
            events[a] = events.get(a, 0.)+slope
            events[b] = events.get(b, 0.)-slope
        assert min(events) == 0 and max(events) == t
        y = flux = 0.
        for a, b in pairwise(sorted(events)):
            flux += events[a]
            assert flux > 0
            y += (b-a)/flux
        return y

    y = coordinate([piece for pieces in low.values() for piece in pieces])
    arms = [(i, size+j, coordinate(pieces)) for j, (i, pieces) in enumerate(low.items())]
    l = len(arms)
    sub = sum(b for _, _, b in arms)
    top = sum(b for _, _, b in upper)
    radius = pi*(k-1)
    assert sub+1e-8 >= l*l*y
    assert top+sub <= radius+mass+pi*(l-1)+1e-7
    assert top <= radius+mass-y+max(0., pi/2-y)**2/y+1e-7
    graph = upper+arms
    # Keep only original surviving free tips. Newly attached ends are fixed.
    surviving = [i for i in free if i not in low and find(i) == i]
    spectrum = free_graph_spectrum([(i, j) for i, j, _ in graph], size+l,
                                   np.array([b for _, _, b in graph]), surviving, k)
    assert spectrum[-1] >= 1-2e-6
    return l


def spectral_coordinate(edges, size, length, free, w):
    """Compute the flux coordinate from the ground-state vertex values."""
    form = np.zeros((size, size))
    for (i, j), angle in zip(edges, w*length, strict=True):
        form[i, i] += 1/tan(angle)
        form[j, j] += 1/tan(angle)
        form[i, j] -= 1/sin(angle)
        form[j, i] -= 1/sin(angle)
    keep = [0, 1, 2]+free
    values = np.zeros(size)
    roots, modes = np.linalg.eigh(form[np.ix_(keep, keep)])
    assert abs(roots[0]) < 1e-7
    values[keep] = abs(modes[:, 0])
    assert np.linalg.norm((form@values)[keep]) < 1e-7
    left, right = values[np.array(edges)].T
    mesh = 256
    angle = w*length[:, None]
    grid = np.linspace(0, 1, mesh+1)*angle
    u = (left[:, None]*np.sin(angle-grid)+right[:, None]*np.sin(grid))/np.sin(angle)
    # For the polygonal interpolant the flux is constant between sample heights.
    levels, idx = np.unique(u, return_inverse=True)
    slope = abs(np.diff(u))*mesh/length[:, None]
    lo = np.minimum(idx[:, :-1], idx[:, 1:])
    hi = np.maximum(idx[:, :-1], idx[:, 1:])
    flux = np.zeros_like(levels)
    np.add.at(flux, lo, slope)
    np.add.at(flux, hi, -slope)
    flux = np.cumsum(flux)[:-1]
    assert min(flux) > 0
    y = np.r_[0, np.cumsum(np.diff(levels)/flux)]
    return u, levels, y


def loop_density_checks():
    """Test loop-to-arm counts, coordinate loss, and growing cycle density."""
    import mpmath as mp

    rng = np.random.default_rng(715)
    arcs = odd = shared = 0
    for j in range(48):
        fixed, tips, b = 1+j % 4, 2+j % 3, 1+j % 5
        size = 3+fixed+tips
        free = list(range(3+fixed, size))
        edges = [(0, 1), (1, 2)]+[(i % 3, i+3) for i in range(fixed+tips)]
        # A cycle through three distinct vertices tests the partial count b.
        if j % 2:
            edges.append((2, 0))
        bases = rng.integers(0, 3, b).tolist()
        shared += int(len(set(bases)) < b)
        edges.extend((i, i) for i in bases)
        length = rng.uniform(.3, 1.7, len(edges))
        length[-b:] *= rng.uniform(1., 8., b)
        k = 6+j % 10
        freq = np.sqrt(free_graph_spectrum(edges, size, length, free, k))
        length *= freq[-1]
        w = freq[0]/freq[-1]
        assert np.all(np.bincount(np.array(edges).ravel())[:3] >= 2)
        mass = pi*(tips+3*(b+j % 2))/2
        half = length[-b:]/2
        d = np.maximum(0., pi-half)
        loss = sum(2*x-loop_phase(x) for x in d)
        assert loss >= sum(d**3)/64-1e-10
        assert length.sum()+loss <= pi*(k+fixed-2)+mass+1e-7
        assert spectral_coordinate(edges, size, length, free, w)[-1][-1] <= (
            pi*(k-1-b)+2*pi+4*sum(d)+1e-4)
        arcs += int(np.sum(d < pi/4))
        arms = edges[:-b]+[(i, size+n) for n, i in enumerate(bases)]
        for t in (.57, .94):
            moved = length.copy()
            moved[-b:] = [loop_phase(t*x)/t for x in half]
            altered = free_graph_spectrum(arms, size+b, moved, free+list(range(size, size+b)), k)
            modes = sum(floor(t*x/pi) for x in half)
            odd += modes
            assert np.sum(freq < t*freq[-1]) == modes+np.sum(altered < t*t)
    assert arcs and odd and shared
    print(f"96 loop-to-arm counts ({odd} odd modes), 48 coordinates, {shared} shared bases")

    # Solve the ground-state equation on the extremizing family directly.
    with mp.workdps(55):
        h = mp.pi/2
        for n0, b0 in ((0, 1), (1, 1), (3, 1), (4, 0)):
            previous = mp.inf
            for j in (10, 100, 1000):
                n, beta, m = n0*j, b0*j, j*j
                s = n+3*beta
                T = 2*m+s

                def secular(q):
                    x = h*q/T
                    phase = x+mp.atan(2*mp.tan(2*x))
                    return mp.cot(2*(m-beta)*x)-n*mp.tan(x)-beta*mp.tan(phase)

                root = mp.findroot(secular, (1, 1+mp.mpf(1)/j))
                assert 1 < root < mp.mpf(T)/(2*(m-beta))
                gap = (1-1/root**2)*(mp.mpf(T)/s)**3
                expected = mp.zeta(2)*(1+mp.mpf(2)*beta/s)**3
                # Bound the exact family by two interval masses. The load
                # divided by frequency increases up to the first pole.
                stem = 2*h*(m-beta)
                H = h*(n+5*beta)
                a = mp.findroot(lambda r: stem/r+mp.atan(H/r)-h, T)
                t = h/a
                mass = a*(n*mp.tan(t)+beta*mp.tan(t+mp.atan(2*mp.tan(2*t))))
                assert a**2 <= (T/root)**2 <= a**2+stem*(mass-H)
                error = abs(gap/expected-1)
                assert error < previous
                previous = error
            assert previous < mp.mpf("0.00003")
    print("12 direct lasso roots at four limiting cycle proportions")



def rooted_cubic_graphs(free, rank):
    """Connected cubic multigraphs with one root leaf and the given numbers of free leaves and cycles, up to
    isomorphism, as (root vertex, vertices of the free leaves, inner edges)."""
    size = 2*(rank-1)+free+1
    found = set()

    def label(root, tips, inner):
        return min((q[root], tuple(sorted(q[v] for v in tips)),
                    tuple(sorted(tuple(sorted((q[a], q[b]))) for a, b in inner)))
                   for q in permutations(range(size)))

    def extend(half, root, tips, inner):
        if not half:
            reached = {0}
            for _ in range(size):
                reached |= {v for e in inner if set(e) & reached for v in e}
            if root is not None and len(tips) == free and len(reached) == size:
                found.add(label(root, tips, inner))
            return
        v, rest = half[0], half[1:]
        if root is None:
            extend(rest, v, tips, inner)
        if len(tips) < free:
            extend(rest, root, (*tips, v), inner)
        for w in set(rest):
            i = rest.index(w)
            extend(rest[:i]+rest[i+1:], root, tips, (*inner, (v, w)))

    extend([v for v in range(size) for _ in range(3)], None, (), ())
    return sorted(found)


def end_part(edges, t):
    """Phase at the root 0 at frequency t, total length and torsional rigidity J. Lengths in quarter waves.
    Edges of length zero are contracted."""
    parent = list(range(1+max(max(e[:2]) for e in edges)))

    def top(v):
        while parent[v] != v:
            v = parent[v]
        return v

    for a, b, length in edges:
        if not length:
            parent[max(top(a), top(b))] = min(top(a), top(b))
    kept = [(top(a), top(b), length) for a, b, length in edges if length]
    index = {v: i for i, v in enumerate(sorted({v for e in kept for v in e[:2]}))}
    form, laplace = np.zeros((2, len(index), len(index)))
    load, modes, rigidity, total = np.zeros(len(index)), 0, 0, 0
    for a, b, length in kept:
        i, j, angle = index[a], index[b], t*length*pi/2
        modes += floor(angle/pi)
        for matrix, diagonal, mixed in ((form, 1/tan(angle), -1/sin(angle)), (laplace, 1/length, -1/length)):
            matrix[i, i] += diagonal
            matrix[j, j] += diagonal
            matrix[i, j] += mixed
            matrix[j, i] += mixed
        load[[i, j]] += length/2 if i != j else 0
        load[i] += length if i == j else 0
        rigidity += length**3/12
        total += length
    inner = form[1:, 1:]
    modes += int((np.linalg.eigvalsh(inner) < 0).sum())
    flux = form[0, 0]-form[0, 1:]@np.linalg.solve(inner, form[1:, 0])
    rigidity += load[1:]@np.linalg.solve(laplace[1:, 1:], load[1:])
    return 2*modes+atan2(1, flux)*2/pi, total, rigidity


def random_cubic(rng, inner, leaves):
    """A connected multigraph. Inner vertices 0..inner-1 have degree three, the leaves follow."""
    while True:
        ends = [v for v in range(inner) for _ in range(3)]+list(range(inner, inner+leaves))
        rng.shuffle(ends)
        edges = [tuple(sorted(ends[i:i+2])) for i in range(0, len(ends), 2)]
        if not any(a >= inner for a, _ in edges) and connected(edges):
            return edges


def connected(edges):
    parent = {}

    def find(v):
        while parent.setdefault(v, v) != v:
            v = parent[v]
        return v
    for a, b in edges:
        parent[find(a)] = find(b)
    return len({find(v) for v in list(parent)}) == 1


def cut_trees(edges, inner, rank, cut=(), free=1000):
    """Detach one end of a cycle edge at a vertex of degree three until no cycle is left."""
    if len(cut) == rank:
        yield edges
        return
    for i, ends in enumerate(edges):
        for side, v in enumerate(ends):
            if v < inner and (not cut or v > cut[-1]):
                new = list(edges)
                new[i] = (free, ends[1]) if side == 0 else (ends[0], free)
                if connected(new):
                    yield from cut_trees(new, inner, rank, (*cut, v), free+1)


def join_loss(edges, length, inner, dirichlet):
    """Sum of pi+B(a,b)-a-b over the joins, in units of pi. The root is the first Dirichlet leaf."""
    near = {}
    for i, (a, b) in enumerate(edges):
        near.setdefault(a, []).append((b, i))
        near.setdefault(b, []).append((a, i))
    total = 0

    def above(v, back):
        nonlocal total
        inputs = [above(u, i)+length[i] for u, i in near[v] if i != back]
        if not inputs:
            return 0 if inner <= v < inner+dirichlet else .5
        value = inputs[0]
        for other in inputs[1:]:
            joined = merge(value, other)
            total += 1+joined-value-other
            value = joined
        return value
    above(*near[inner][0])
    return total


def count_below_one(edges, length, inner, dirichlet):
    """Negative directions of the energy minus the norm, by eliminating the edges. Lengths in units of pi."""
    form, count = np.zeros((inner, inner)), 0
    for (a, b), e in zip(edges, length, strict=True):
        x = pi*e
        if b >= inner+dirichlet:
            count += floor(e+.5)
            form[a, a] -= tan(x)
            continue
        count += floor(e)
        form[a, a] += cos(x)/sin(x)
        if b < inner:
            form[b, b] += cos(x)/sin(x)
            form[a, b] -= 1/sin(x)
            form[b, a] -= 1/sin(x)
    return count+int((np.linalg.eigvalsh(form) < 0).sum())


def cycle_cost_checks(graphs=500):
    """Cycle paper, (2.4): the loss at the joins of every cut tree is at most the length deficit."""
    rng, least, trees = Random(3105), {}, 0
    for _ in range(graphs):
        inner = rng.randint(2, 5)
        leaves = rng.choice([n for n in range(1, inner+3) if (inner+n) % 2 == 0])
        dirichlet = rng.randint(1, min(2, leaves))
        edges = random_cubic(rng, inner, leaves)
        rank = len(edges)-inner-leaves+1
        other = rank-sum(a == b for a, b in edges)
        if other == 0 or rank > 3:
            continue
        cuts = list(cut_trees(edges, inner, rank))
        for _ in range(12):
            length = [rng.randint(1, 4)/2+rng.gauss(0, rng.choice((.01, .1, .2))) for _ in edges]
            if min(length) < .01:
                continue
            deficit = (count_below_one(edges, length, inner, dirichlet)-1+dirichlet
                       + (leaves-dirichlet)/2+3*rank/2-sum(length))
            loss = max(join_loss(tree, length, inner, dirichlet) for tree in cuts)
            assert deficit > loss-1e-7 and loss > .1*other, (edges, length, deficit, loss)
            least[other] = min(least.get(other, 9), 2*loss)
            trees += len(cuts)
    print(f"{trees} cut trees, least cost in quarter waves by number of cycles that are not loops",
          {k: round(v, 3) for k, v in sorted(least.items())})


def simple_core(rng, size):
    """A random connected cubic graph without loops and parallel edges, as a list of edges."""
    while True:
        ends = [v for v in range(size) for _ in range(3)]
        rng.shuffle(ends)
        edges = [tuple(sorted(ends[i:i+2])) for i in range(0, 3*size, 2)]
        if len(set(edges)) == len(edges) and all(a < b for a, b in edges) and connected(edges):
            return edges


def intact_ring_checks(graphs=384, samples=512):
    """Cycle paper, Proposition 5.1. Leave the specified short rings uncut.

    Compute the outgoing phase from the pinned matrix on the entire cut graph,
    independently of the local mean estimates. The core has a single fixed arm.
    """
    rng, draw = Random(1403), np.random.default_rng(1403)
    used, least = [0, 0, 0], 100
    for _ in range(graphs):
        n = rng.choice((4, 6, 8, 10, 12, 14))
        edges = simple_core(rng, n)
        a, b = edges.pop()
        edges.extend([(a, n), (b, n)])
        parent, queue = {n: None}, [n]
        children = [[] for _ in range(n+1)]
        tree = set()
        for v in queue:
            for i, (j, k) in enumerate(edges):
                w = j+k-v
                if v in (j, k) and w not in parent:
                    parent[w] = v
                    children[v].append(w)
                    tree.add(i)
                    queue.append(w)
        rank = len(edges)-n
        off = set(range(len(edges)))-tree

        def path(v):
            out = [v]
            while len(children[v]) == 1:
                v = children[v][0]
                out.append(v)
            return out if not children[v] else []

        cut = off.copy()
        for pair in children:
            if len(pair) != 2:
                continue
            u, v = sorted(map(path, pair), key=len)
            if len(u) != 1 or not v or len(v) > 2:
                continue
            shared = [i for i in off if u[0] in edges[i] and sum(edges[i])-u[0] in v]
            # A random simple core need not be three-edge-connected.
            if len(shared) == 1:
                i = shared[0]
                cut.remove(i)
                used[0 if len(v) == 1 else 1+v.index(sum(edges[i])-u[0])] += 1
        x = draw.uniform(.02, 2*pi-.02, len(edges))
        stem = rng.uniform(.01, pi-.01)
        original = count_below_one(edges+[(n, n+1)], [*list(x/pi), stem/pi], n+1, 1)
        M = np.zeros((samples, n+1, n+1))
        poles = np.zeros(samples)
        for i, (u, v) in enumerate(edges):
            if i in cut:
                tip = pi*draw.random(samples)
                ends = (tip, pi-tip+x[i])
            else:
                ends = (x[i], x[i])
                M[:, u, v] -= 1/np.sin(x[i])
                M[:, v, u] -= 1/np.sin(x[i])
            M[:, u, u] += 1/np.tan(ends[0])
            M[:, v, v] += 1/np.tan(ends[1])
            poles += np.floor(ends[1]/pi)
        pinned, coupling = M[:, :n, :n], M[:, :n, n]
        sol = np.linalg.solve(pinned, coupling[..., None])[..., 0]
        residual = M[:, n, n]-(coupling*sol).sum(axis=1)
        phase = pi*(poles+(np.linalg.eigvalsh(pinned) < 0).sum(axis=1))+np.arctan2(1, residual)
        assert np.max(np.floor((phase+stem)/pi)) <= original+len(cut)
        saving = phase-x.sum()-pi*(1+len(cut)-1.5*rank)
        assert saving.max() <= pi*(original+1.5*rank)-x.sum()-stem+1e-7
        least = min(least, saving.mean()/rank)
    assert least > 3*pi/14
    print(f"PASS {graphs} partially cut cores, retained rings {used}, least mean per cycle {least:.4f}")



def random_cut_checks(graphs=2000, samples=1500):
    """Earlier all-cut comparison: cut outside a breadth-first tree at random phases.

    Every sample must respect the all-cut inequality. Test a mean saving per cycle of at
    least pi/5. Attached trees are single arms of length below pi with a Dirichlet end.
    """
    grid = (np.arange(20000)+.5)*pi/20000
    for psi in (.3, 1.2, 2.2, pi/2+np.arctan(2**.5)):
        c = 1/np.tan(psi)
        gain = pi+np.arctan2(1, 1/np.tan(grid)+c)-grid-psi
        assert abs(gain.mean()-pi/2-np.arctan(c)+np.arctan(c/2)) < 1e-4
    joined = np.arctan2(1, 2/np.tan(grid))
    for x in np.linspace(0, pi, 41):
        y = (joined+x) % pi
        assert np.minimum(y, pi-y).mean() > pi/6

    rng, draw, least = Random(811), np.random.default_rng(811), {}
    for _ in range(graphs):
        size = rng.choice((4, 4, 6, 6, 8, 10))
        core = simple_core(rng, size)
        marks = [rng.randrange(len(core)) for _ in range(1+rng.randrange(3))]
        rank, inner = len(core)-size+1, size+len(marks)
        root, a, b = size, *core[marks[0]]          # the first arm is the root
        links = [(u, v, []) for i, (u, v) in enumerate(core) if i != marks[0]]+[(a, root, []), (root, b, [])]
        for i, mark in enumerate(marks[1:], 1):     # further arms, possibly several on one edge
            u, v = core[mark]
            path = next(p for p in links if p[:2] == ((a, root) if mark == marks[0] else (u, v)))
            path[2].append(size+i)
        parent, queue = {root: None}, [root]
        for v in queue:
            for i, (p, q, _) in enumerate(links):
                if v in (p, q) and p+q-v not in parent:
                    parent[p+q-v] = (v, i)
                    queue.append(p+q-v)
        tree = {up[1] for up in parent.values() if up}

        edges, length, loss = [], [], np.zeros(samples)
        arm = {size+i: rng.choice((rng.uniform(.05, 3.1), 2.53)) for i in range(len(marks))}

        def along(z, start, stop, contacts):
            """Carry the variable exp(2i phase) from start to stop, joining the arms on the way."""
            nonlocal loss
            for v in [*contacts, stop]:
                x = rng.choice((rng.uniform(.05, 6.2), rng.randint(1, 3)*pi/2+rng.gauss(0, .1)))
                edges.append((start, v))
                length.append(x/pi)
                z, start = z*np.exp(2j*x), v
                if v != stop:
                    z, more = meet(z, np.exp(2j*arm[v]))
                    loss = loss+more
            return z

        incoming = {v: [] for v in parent}
        for i, (u, v, contacts) in enumerate(links):
            if i not in tree:
                tip = np.exp(2j*pi*draw.random(samples))
                incoming[u].append(tip)
                incoming[v].append(along(tip.conj(), u, v, contacts))
        for v in reversed(queue):
            z, more = meet(*incoming[v])
            loss = loss+more
            if parent[v]:
                up, i = parent[v]
                contacts = links[i][2] if links[i][0] == v else links[i][2][::-1]
                incoming[up].append(along(z, v, up, contacts))
        for i, v in enumerate(sorted(arm)):
            edges.append((v, inner+i))
            length.append(arm[v]/pi)
        count = count_below_one(edges, length, inner, len(marks))
        deficit = pi*(count-1+len(marks)+3*rank/2-sum(length))
        saving = loss-rank*pi/2
        assert deficit > saving.max()-1e-6, (edges, length, deficit, saving.max())
        assert saving.mean() > pi*rank/5
        least[rank] = min(least.get(rank, 99), float(saving.mean())/rank)
    print(f"{graphs} cores cut at random phases, least mean saving per cycle by rank",
          {k: round(v, 3) for k, v in sorted(least.items())})


def meet(first, second):
    """Join two branches given by exp(2i phase). Returns the same for the result, and the loss."""
    d = 3-first-second-first*second
    return (1+first+second-3*first*second)/d, pi/2-np.angle(d)


def fixed_count_checks():
    """Growth paper, Remark 3.2 and Corollary 1.4: the defect in the length bound and 3K over all end parts of a small size, and the lasso roots."""
    graphs = sharp = 0
    for free, rank in ((2, 0), (3, 0), (4, 0), (0, 1), (1, 1), (2, 1), (0, 2)):
        kappa = (free+5*rank)**3-free-77*rank
        least = None
        for root, tips, inner in rooted_cubic_graphs(free, rank):
            size = 2+max((root, *tips, *(v for e in inner for v in e)))
            ends = [(v+1, size+i) for i, v in enumerate(tips)]
            links = [(a+1, b+1) for a, b in inner]+ends
            for lengths in product(range(5), repeat=len(links)):
                edges = [(0, root+1, 1)]+[(a, b, x) for (a, b), x in zip(links, lengths, strict=True)]
                phase_end, total, rigidity = end_part(edges, 1-1e-5)
                defect = phase_end-total-2+free+3*rank
                assert defect > -1e-3
                graphs += 1
                if defect < 0.05:
                    sharp += 1
                    value = total**3-3*rigidity
                    assert value > kappa-1e-6
                    least = value if least is None else min(least, value)
        assert abs(least-kappa) < 1e-6
    for free, rank in ((2, 0), (0, 1), (1, 1), (0, 2), (1, 2), (0, 3)):
        kappa = (free+5*rank)**3-free-77*rank
        errors = []
        for m in (100, 400):
            t = 2*m+free+3*rank

            def residual(q, m=m, free=free, rank=rank):
                end = atan(2*tan(pi*q))+pi*q/2
                return cos(pi*(m-rank)*q)/sin(pi*(m-rank)*q)-free*tan(pi*q/2)-rank*tan(end)

            low, high = 0.9/t, 1.1/t
            for _ in range(60):
                middle = (low+high)/2
                low, high = (middle, high) if residual(middle) > 0 else (low, middle)
            errors.append(abs(t*(t*t-1/low**2)*6/pi**2-kappa)/kappa)
        assert errors[1] < errors[0]/3 and errors[1] < 0.02
    print(f"{graphs} end parts, {sharp} of them sharp, least torsional deficits and 12 lasso roots as in Corollary 1.4 of the growth paper")


def ring_checks(samples=40000):
    """Cycle paper, Lemma 3.1 and Proposition 3.2, and growth paper, Proposition 3.5: points on a circle, the sharp graph and the order of the threshold."""
    rng, angle, worst = np.random.default_rng(79), atan(sqrt(2)), [-9, -9]
    for _ in range(samples):
        m = int(rng.integers(2, 6))
        arcs, psi = rng.uniform(.01, 2.2*pi, m), rng.uniform(.01, pi-.01, m)
        if rng.random() < .25:
            arcs[:2], psi[:2] = (angle, pi+angle), pi/2+angle
            arcs, psi = arcs+rng.normal(0, .02, m), np.clip(psi+rng.normal(0, .02, m), .01, pi-.01)
            arcs[2:] = rng.uniform(.001, .1, m-2)
        form = np.diag(1/np.tan(psi))
        for i, x in enumerate(arcs):
            j = (i+1) % m
            form[i, i] += 1/tan(x)
            form[j, j] += 1/tan(x)
            form[i, j] -= 1/sin(x)
            form[j, i] -= 1/sin(x)
        count = int(np.floor(arcs/pi).sum()+(np.linalg.eigvalsh(form) < 0).sum())
        excess = arcs.sum()+psi.sum()-pi*(m+count)
        worst[count % 2] = max(worst[count % 2], excess)
    limit = 2*asin(1/3)
    assert worst[0] < 1e-9 and limit-.1 < worst[1] < limit+1e-9
    for j in range(3):
        length = np.array([j+.5+angle/pi, angle/pi, 1+angle/pi, angle/pi])
        roots = np.sqrt(free_graph_spectrum([(0, 1), (1, 2), (1, 2), (2, 3)], 4, length, [3], j+4))/pi
        assert roots[j] < .99 and abs(roots[j+1]-1) < 1e-8 and abs(roots[j+2]-1) < 1e-8
        # k = j+2, D = N = beta = 1: the bound is pi*(k+1) minus the cost
        assert abs(pi*(j+3-length.sum())-asin(7/9)) < 1e-12

    def ratio(m, free, lasso):
        def residual(q):
            end = tan(pi*q/2+(1+q)*atan(2*tan(pi*q/(1+q)))) if lasso else 2*tan(pi*q/2)
            return (m-lasso)*pi*q+atan(free*tan(pi*q/2)+end)-pi/2
        low, high = 0., .9/(2*m)
        for _ in range(80):
            middle = (low+high)/2
            low, high = (middle, high) if residual(middle) < 0 else (low, middle)
        return low**-2

    critical = angle/sqrt(2)
    for shift in (-.02, .02):
        m = round((critical+shift)*20000)
        assert (ratio(m, 20000, 1)-ratio(m, 20000, 0))*shift > 0
    print(f"{samples} circles with 2 to 5 points, largest excess {worst[1]:.4f} of {limit:.4f}, 3 sharp graphs, lasso crossover at M/N={critical:.4f}")


def reflection_checks(samples=150):
    """Cycle paper, Corollaries 7.1 and 4.1: reflected lengths, the lower bound with one costly cycle and small blocks."""
    rng, angle, tested = np.random.default_rng(83), atan(sqrt(2))/pi, 0
    roots = np.sqrt(free_graph_spectrum([(0, 1), (1, 2), (1, 2), (2, 3)], 4,
                                        np.array([.5-angle, 1-angle, 2-angle, 1-angle]), [3], 5))/pi
    assert roots[1] < .99 and abs(roots[2:4]-1).max() < 1e-8 and abs(pi*(4.5-4*angle)-(3*pi+asin(7/9))) < 1e-12
    graphs = (([(0, 1), (1, 2), (1, 2), (2, 3)], 1, 1), ([(0, 1), (1, 2), (2, 3), (3, 1), (2, 4), (3, 5)], 1, 1),
              ([(0, 1), (1, 2), (1, 3), (2, 3), (2, 3)], 2, 2), ([(0, 1), (1, 2), (1, 2), (2, 3), (3, 3)], 2, 1))
    for _ in range(samples):
        edges, rank, costly = graphs[rng.integers(len(graphs))]
        vertices = max(max(e) for e in edges)+1
        leaves = [v for v in range(vertices) if sum(v in e for e in edges) == 1]
        fixed = int(rng.integers(1, len(leaves)+1))
        free = leaves[fixed:]
        length = 10**(-rng.random(len(edges))*rng.choice([.2, 2]))
        roots = np.sqrt(free_graph_spectrum(edges, vertices, length, free, 8))
        saving = asin(7/9) if costly == 1 else pi/2
        assert (roots*length.sum()-pi*(np.arange(1, 9)-(len(free)+rank)/2) > saving-1e-7).all()
        k = int(rng.integers(1, 8))
        if roots[k]-roots[k-1] < .05*roots[k]:
            continue
        x = length*(roots[k]+roots[k-1])/2
        turns = np.ceil((x+.2)/(2*pi))
        mirror = np.sqrt(free_graph_spectrum(edges, vertices, 2*turns-x/pi, free, int(2*turns.sum())+5))/pi
        assert (mirror < 1).sum()+k == 2*turns.sum()+1-rank-fixed
        tested += 1
    for rank, edges in ((2, [(0, 1), (1, 2), (1, 3), (2, 3), (2, 3)]), (3, [(0, 1), (1, 2), (1, 3), (2, 3), (2, 4), (3, 4), (4, 1)])):
        length = np.r_[.5, np.full(len(edges)-1, 1e-4)]
        root = sqrt(free_graph_spectrum(edges, 1+max(max(e) for e in edges), length, [], 1)[0])
        assert abs(root*length.sum()-pi*(1-rank/2)-pi*(rank-1)/2) < 1e-2
    print(f"{tested} reflected graphs, one sharp lower bound, small blocks of rank 2 and 3")


def uniform_expansion_checks():
    """Growth paper, Corollary 1.3: S - r_a^2 = O(a/T) and the two-term law, with up to 400 free ends or cycles."""
    half, worst = mp.pi/2, [0, 0]
    with mp.workdps(40):
        for free, rank in ((40, 0), (0, 40), (30, 30), (400, 0), (0, 400), (200, 300)):
            s, a = free+3*rank, free+5*rank
            for m in (20*s, 100*s, 400*s):
                t = mp.mpf(2*m+s)

                def frequency(q, m=m, free=free, rank=rank):
                    d = mp.pi*q/(1+q)
                    angle = half*q+(1+q)*mp.atan(2*mp.tan(d))
                    return (m-rank)*mp.pi*q+mp.atan(free*mp.tan(half*q)+rank*mp.tan(angle))-half

                best = mp.findroot(frequency, 1/t)**-2
                interval = mp.findroot(lambda q, t=t, a=a: (t-a)*half*q+mp.atan(half*a*q)-half, 1/t)**-2
                law = mp.zeta(2)-mp.mpf(9)/4*mp.zeta(4)*(a/t)**2
                errors = (abs(best-interval)*t/a, abs(t*(t*t-best)/mp.mpf(a)**3-law)/((a/t)**3+mp.mpf(a)**-2))
                worst = [max(x, float(y)) for x, y in zip(worst, errors, strict=True)]
    assert worst[0] < 30 and worst[1] < 60
    print("18 uniform expansions, largest scaled errors", [round(x, 2) for x in worst])


def many_leaf_checks():
    """Check Theorem 1.1 of the growth paper, including the cutoff and the replacement spectra."""
    rng = np.random.default_rng(514)
    tails = multiple = 0
    for trial in range(36):
        beta, k = trial % 3, 2+(trial//3) % 4
        edges = [(0, 1), (1, 2)]+[(0, 2), (1, 1)][:beta]
        tips, fixed = 5+trial % 9, 1+trial % 4
        edges.extend((i % 3, i+3) for i in range(fixed+tips))
        length = rng.uniform(.25, 2, len(edges))
        if trial >= 24:
            length[2+beta] *= 12
        free = list(range(3+fixed, 3+fixed+tips))
        size = 3+fixed+tips
        freq = np.sqrt(free_graph_spectrum(edges, size, length, free, k))
        length *= freq[-1]
        w = freq[0]/freq[-1]
        cap = pi*(k-1)
        s = tips+3*beta
        T = 2*(k-1)+s
        assert T*T-w**-2 >= s**3/(4*T)-1e-8
        mass = pi*s/2
        A = interval_constant(k, mass)
        assert w**-2 <= A + cap*mass/(A-1) + (pi**2/(k-1) if fixed > 1 else 0)
        u, levels, y = spectral_coordinate(edges, size, length, free, w)
        mesh = u.shape[1]-1
        assert y[-1] <= k*pi+1e-4
        a = np.interp(cap, y, levels)
        for frac in (.11, .41, .73, .94):
            count = replacement(edges, length, free, k, mass, u, frac*a)
            assert 1 <= count <= fixed
            multiple += int(count > 1)
        v, z = np.minimum(u, a), np.maximum(u-a, 0)
        step = length[:, None]/mesh
        assert a*a <= cap*np.sum(np.diff(v)**2/step)+2e-4
        assert np.sum(step*((z[:, 1:]+z[:, :-1])/2)**2) <= np.sum(np.diff(z)**2/step)+2e-4
        tails += int(a < levels[-1]-1e-5)
    assert tails > 0 and multiple > 0
    print(f"144 replacement spectra ({multiple} disconnected sublevels)")
    for k in range(2, 10):
        for n in (10000, 1000000):
            main_term = pi**2*(k-1)*n/2
            correction = pi**2*((k-1)**2/3+1/12)
            assert abs(rho(n, k)**2-main_term-correction) < 2*k**3/n
    print(f"36 multi-junction level tests ({tails} nonzero tails), 16 large-star expansions")


def main():
    rng = Random(20261231)
    for m in range(2, 26):
        for _ in range(2000):
            a, b = rng.random(), rng.random()
            assert merge(m*a, m*b) >= m*merge(a, b)-1e-10
    trees = [[(0, 1, 3)], [(0, 1, 2), (1, 2, 2), (1, 3, 2)]]
    for j in (2, 3, 4, 6):
        star = [(0, 1, 1)]+[(1, i+2, 12) for i in range(j)]
        trees.append(star)
        spec = subdivided_spectrum(star, 1)
        assert abs(spec[j-1]-1/12) < 1e-10
        for k in range(j+1, 5*j+1):
            if k % j != 1:
                assert abs(spec[k-1]-ceil(k/j)/12) < 1e-10
    for _ in range(100):
        edges = [(0, 1, rng.randint(1, 4))]
        leaves = [1]
        for _ in range(rng.randint(1, 6)):
            parent = leaves.pop(rng.randrange(len(leaves)))
            for _ in range(rng.randint(2, 4)):
                child = len(edges)+1
                edges.append((parent, child, rng.randint(1, 4)))
                leaves.append(child)
        trees.append(edges)
    for edges in trees:
        check_tree(edges, rng)
        mixed_checks(edges, rng)
    mixed_stars()
    consecutive_stars()
    comparison_checks(rng)
    perturbed_checks(rng)
    band_checks()
    attainment_checks()
    double_checks()
    loop_checks()
    distributed_checks()
    neumann_star_checks()
    separator_checks()
    interval_checks()
    deficit_checks()
    trace_checks()
    loop_density_checks()
    fixed_count_checks()
    cycle_cost_checks()
    intact_ring_checks()
    random_cut_checks()
    ring_checks()
    reflection_checks()
    uniform_expansion_checks()
    lasso_tests()
    many_leaf_checks()
    cluster_checks()
    distinct_cut_checks()
    attached_loop_checks()
    print("PASS: 384 perturbed frequencies, band budgets and limiting clusters")
    print(f"PASS: 48000 phase tests, {len(trees)} trees with mixed controls, 42 star families")
    print("PASS: consecutive ratios on 80 stars, 56 pinning families and 20000 comparison tests")


if __name__ == "__main__":
    main()
