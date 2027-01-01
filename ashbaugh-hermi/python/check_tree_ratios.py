"""Prepared for Lotfi Hermi. Numerical controls for the lifted phase proof.

Integer edge lengths allow an independent spectral computation by subdivision.
Run python/check_tree_ratios.py from ashbaugh-hermi. No finite grid is a proof.
"""
from functools import cache
from itertools import pairwise
from math import atan, atan2, ceil, cos, floor, gcd, pi, sin, sqrt, tan
from random import Random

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


def many_leaf_checks():
    """Test (L1) and the level cutoff (L3) by independent vertex interpolation."""
    rng = np.random.default_rng(514)
    tails = 0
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
        assert w**-2 <= cap*pi*(tips/2+k-1+2*beta)+40*pi**2*k*np.log(2)+1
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
        assert y[-1] <= k*pi+1e-4
        a = np.interp(cap, y, levels)
        v, z = np.minimum(u, a), np.maximum(u-a, 0)
        step = length[:, None]/mesh
        assert a*a <= cap*np.sum(np.diff(v)**2/step)+2e-4
        assert np.sum(step*((z[:, 1:]+z[:, :-1])/2)**2) <= np.sum(np.diff(z)**2/step)+2e-4
        tails += int(a < levels[-1]-1e-5)
    assert tails > 0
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
    many_leaf_checks()
    cluster_checks()
    distinct_cut_checks()
    attached_loop_checks()
    print("PASS: 384 perturbed frequencies, band budgets and limiting clusters")
    print(f"PASS: 48000 phase tests, {len(trees)} trees with mixed controls, 42 star families")
    print("PASS: consecutive ratios on 80 stars, 56 pinning families and 20000 comparison tests")


if __name__ == "__main__":
    main()
