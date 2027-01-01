"""Regression checks for the sharp cycle coefficient in notes/graph-cycle-cost.md.

The local proof uses only the number of tips and contacts. Independently generate
the small configurations, check the core shapes and compare their exact budgets.
No breadth-first depth restriction is needed for this enumeration. The constants
come from check_cycle_blocks.py and its independent check_cycle_blocks.jl.
Run with assertions enabled from ashbaugh-hermi.
"""
from itertools import combinations, combinations_with_replacement

from flint import arb, ctx


# Types of unpaid subtree, with (number of tips, radius, request, one-input lower bound).
# Keep pi and decimal constants in Arb throughout.
def local_bounds():
    with ctx.workprec(80):
        pi = arb.pi()
        h = pi/2
        d = pi/4
        a, b, c = arb(505)/1000, arb(244)/1000, arb(37)/1000
        extra = (arb(7)/9).asin()-d
        assert 0 < extra < arb(106)/1000
        assert extra+9*h/64 < (arb(1)/3).asin()
        assert 5*h/4-73*h/64 > extra and 3*h/32 > extra
        assert h/4-(arb(2)/9).asin()-c > extra
        assert h-(arb(11)/27).asin() > d+extra

        def loss(r):
            tail = 4/pi*(r**3/9+r**4/16+r**5/(25*(1-r)))
            return 1-arb(677)/1000*r-arb(144)/1000*r**2-tail

        assert pi/8+(arb(1)/9).asin() < a
        assert pi/8-(arb(1)/3).asin() > c
        # Check (6.6) by the secant line and exact cubic.
        import sympy as sp
        for r in (arb(1)/5, arb(1)/2):
            assert loss(r) > (103-88*r)/100
        assert pi/8+arb(143+494)/1000 < arb(103)/100
        z = sp.Symbol("z")
        r = sp.Rational(1, 2)-z
        diff = (494-880*r)*(8+10*r*r)/1000-((25*r*r-1)/5+5*(1-4*r*r))/2
        assert sp.expand(500*diff) == 4400*z**3-380*z**2+600*z+21
        assert loss(arb(2)/3) > b+extra
        assert arb(143)/1000 > c+extra
        # Inputs from the one- and two-input estimates in check_ratio_traces.py.
        types = {"T0": (2, arb(1)/3, d, arb(79)/100),
                 "T1": (3, arb(1)/2, a, loss(arb(1)/2)),
                 "T2": (4, arb(3)/5, b, loss(arb(3)/5)),
                 "P0": (4, arb(3)/5, b, loss(arb(3)/5)),
                 "P1": (5, arb(2)/3, c, loss(arb(2)/3))}
        small = set()
        for u, v in combinations_with_replacement(types, 2):
            i, r, x, f = types[u]
            j, s, y, g = types[v]
            assert f > x and g > y
            if i+j > 7:
                if i == j == 4:
                    assert arb(597)/1000 > x+y+extra
                elif u == "T1":
                    assert v == "P1" and arb(143)/1000 > y+extra
                else:
                    assert f > x+y+extra or g > x+y+extra
            else:
                small.add(tuple(sorted((u, v))))
                if (u, v) not in (("T0", "T0"), ("T0", "T1")):
                    assert h-((r+s+r*s)/3).asin() > x+y+extra
        assert small == {tuple(sorted(("T"+str(i) if k=="paths" else "P"+str(i),
                                       "T"+str(j)))) for k, i, j in CASES}

        # Hanging trees. Each excess leaf costs at most h/4.
        assert (arb(1)/3).asin() < h/4
        assert (arb(1)/9).asin()+(arb(1)/2).asin() < h/2-extra
        for error in ((arb(1)/9).asin()+(arb(1)/6).asin(), (arb(7)/27).asin()):
            assert error+(arb(3)/5).asin() < 3*h/4-extra
        print("PASS five unpaid types, fifteen pairings and all hanging tree budgets")


# Bounds in units h/64. Rings with three or four contacts use the analytic proof.
RING = {3: 64, 4: 64, 5: 88, 6: 104}
THETA = {(1, 1, 1): 218, (0, 1, 2): 218, (1, 1, 2): 234, (0, 2, 2): 234, (0, 1, 3): 234}


def sharp_assemblies():
    """Direct vertex counts across the sharp upper and reflected lower clusters."""
    from math import asin, atan, pi, sqrt

    import numpy as np

    def count(w, edges, lengths, size):
        angle = lengths*w
        mat = np.zeros((size, size))
        for (a, b), x in zip(edges, angle, strict=True):
            mat[a, a] += 1/np.tan(x)
            mat[b, b] += 1/np.tan(x)
            mat[a, b] = mat[b, a] = mat[a, b]-1/np.sin(x)
        # Only vertex zero is Dirichlet.
        return int(np.sum(np.floor(angle/pi)))+int((np.linalg.eigvalsh(mat[1:, 1:]) < 0).sum())

    angle = atan(sqrt(2))
    for rank in range(1, 26):
        q, p = divmod(rank, 2)
        edges, lengths, size = [(0, 1)], [pi], 2
        if p:
            edges.extend([(1, 2), (2, 3), (2, 3), (3, 4)])
            lengths.extend([pi/2+angle, angle, pi+angle, angle])
            size += 3
        for _ in range(q):
            a, b, c = range(size, size+3)
            edges.extend([(1, a), (a, b), (a, c), (b, c), (b, c)])
            lengths.extend([pi/2, pi/2, pi/2, pi, pi])
            size += 3
        assert len(edges)-size+1 == rank
        saving = q*pi/2+p*asin(7/9)
        k = p+q+2
        dual = 2*len(edges)+1-rank-k
        for reflected, index in ((False, k), (True, dual)):
            x = np.array(lengths)
            target = pi*(k-1+p/2+1.5*rank)-saving
            if reflected:
                x = 2*pi-x
                target = pi*(dual-(p+rank)/2)+saving
            assert abs(x.sum()-target) < 1e-11
            assert count(1-1e-6, edges, x, size) < index <= count(1+1e-6, edges, x, size)
    print("PASS 25 sharp assemblies and 25 reflections, ranks 1 to 25")


def random_core(rng, rank, free, fixed):
    """Random trivalent graph. All Dirichlet ends are vertex 0, free leaves follow, then inner vertices."""
    import numpy as np

    size = 2*rank+2*free+fixed-1
    ends = np.array([*[0]*fixed, *range(1, free+1), *np.repeat(np.arange(free+1, size), 3)])
    while True:
        edges = rng.permutation(ends).reshape(-1, 2).tolist()
        seen = {size-1}
        for _ in range(size):
            seen |= {v for e in edges if seen & set(e) for v in e if v}
        # An edge between two Dirichlet ends would be a separate component.
        if len(seen) == size-1 and [0, 0] not in edges:
            return edges, size


def cover_phases(counts):
    """Phases of finite branches in the universal cover at the first frequency, and the sum at one vertex."""
    import numpy as np

    rng = np.random.default_rng(11)
    c = rng.standard_cauchy((3, 1000000))*10**rng.uniform(-2, 2, 1000000)
    assert np.all(np.arctan(c.sum(0)-c).sum(0)-np.arctan(c).sum(0) < np.pi)
    for _ in range(100):
        rank, free, fixed = (int(rng.integers(*r)) for r in ((1, 8), (0, 4), (1, 4)))
        edges, size = random_core(rng, rank, free, fixed)
        x = rng.exponential(1, len(edges))+.02
        low, high = 1e-4, 50
        for _ in range(60):
            mid = (low+high)/2
            low, high = (low, mid) if counts(edges, mid*x[None], size)[0] else (mid, high)
        x *= low*np.pi/2
        # Direction j looks from its vertex into an edge. Its reverse is j plus or minus the number of edges.
        m = len(edges)
        vertex = np.array([a for a, _ in edges]+[b for _, b in edges])
        reverse = (np.arange(2*m)+m) % (2*m)
        out = np.where((vertex > 0) & (vertex <= free), np.pi/2, 0.)
        inner = [np.flatnonzero(vertex == v) for v in range(free+1, size)]
        for _ in range(12):
            phase = np.tile(x, 2)+out[reverse]
            assert 0 < phase.min() and phase.max() < np.pi+1e-9
            new = out.copy()
            for j in inner:
                cot = 1/np.tan(phase[j])
                new[j] = np.pi/2-np.arctan(cot.sum()-cot)
            assert np.all(new >= out-1e-9)
            assert abs((phase-out).sum()-2*x.sum()) < 1e-8
            assert (phase-new).sum() <= np.pi*(2*rank-2+2*fixed+free)+1e-8
            out = new
    print("PASS sum at one vertex on 1000000 triples and cover phases on 100 random graphs")


def few_modes():
    """Compare |G| <= h (2(D-1)+N+min(3n+2c, 2n+3c)) with direct counts, n modes below one.

    The first term is proved for n = 0 or at most two cycles besides the loops. It is a conjecture otherwise.
    """
    import numpy as np

    rng = np.random.default_rng(7)

    def counts(edges, lengths, size):
        """Modes below one for each row of lengths in quarter waves. All Dirichlet ends are vertex 0."""
        x = lengths*np.pi/2
        mat = np.zeros((len(x), size, size))
        for (a, b), y in zip(edges, x.T, strict=True):
            mat[:, a, a] += 1/np.tan(y)
            mat[:, b, b] += 1/np.tan(y)
            mat[:, a, b] -= 1/np.sin(y)
            mat[:, b, a] -= 1/np.sin(y)
        return np.floor(x/np.pi).astype(int).sum(1)+(np.linalg.eigvalsh(mat[:, 1:, 1:]) < 0).sum(1)

    def bound(n, free, rank):
        return free+np.minimum(3*n+2*rank, 2*n+3*rank)

    tested = tight = 0
    for _ in range(8000):
        rank, free, fixed = int(rng.integers(1, 6)), int(rng.integers(0, 3)), int(rng.integers(1, 4))
        edges, size = random_core(rng, rank, free, fixed)
        x = rng.choice([1e-3, 1, 2, 4], size=(500, len(edges)))*(1-rng.uniform(1e-5, 1e-3, (500, 1)))
        x[250:] = rng.uniform(0.01, 2.5, (250, len(edges)))
        n = counts(edges, x, size)
        low = n < rank
        top = 2*(fixed-1)+bound(n, free, rank)
        assert np.all(x.sum(1) <= top+1e-9)
        tested += low.sum()
        tight += (x.sum(1)[low] > 0.9*top[low]).sum()
    assert tested > 50000 and tight > 20
    cover_phases(counts)
    # Charges at the first join of two terminals, loops on handles or free arms.
    h, rows, inputs = np.pi/2, 1000000, []
    for _ in range(2):
        z, v = rng.uniform(0, np.pi, rows), rng.exponential(1, rows)*rng.integers(0, 2, rows)
        loop = rng.random(rows) < .75
        a = v+loop*np.arctan2(2*np.sin(z), np.cos(z))
        deficit = (1+2*loop)*h-a
        rest = (1+4*loop)*h-v-2*loop*z-deficit
        assert rest.min() > -1e-12
        inputs.append(((h+a) % np.pi, np.maximum(deficit/2-rest, 0)))
    (a, s), (b, t) = inputs
    loss = np.pi+np.arctan2(1, 1/np.tan(a)+1/np.tan(b))-a-b
    assert np.all(s+t <= 1.5*loss+1e-9)
    # Pieces on a pinned vertex: lassos, loops of length two and free arms, in quarter waves.
    for rank in range(1, 7):
        for low in range(rank+1):
            for free in range(3):
                edges, x = [], []
                size = 1
                for i in range(rank):
                    if i < low:
                        edges.append((0, size))
                        x.append(1)
                    for _ in range(2):
                        edges.append((size if i < low else 0, size+1))
                        x.append(2 if i < low else 1)
                    size += 2
                for _ in range(free):
                    edges.append((0, size))
                    x.append(1)
                    size += 1
                # Skipped numbers belong to loops without an arm.
                used = sorted({0, *(v for e in edges for v in e)})
                edges = [tuple(used.index(v) for v in e) for e in edges]
                assert sum(x) == bound(low, free, rank)
                assert counts(edges, np.array([x])*(1-1e-6), len(used))[0] == low
    print(f"PASS length bound on {tested} random graphs with fewer modes than cycles, {tight} within a tenth of it")


def hang(parent, tips, top, singles):
    """Add a path of single-tip vertices below top, ending at a vertex with two tips."""
    for i in range(singles+1):
        v = len(parent)
        parent[v], tips[v] = top, 2 if i == singles else 1
        top = v


def configuration(kind, a, b):
    """Two paths with a and b single tips, or a pair with a tips above it beside a path with b."""
    parent, tips = {0: None}, {0: 0}
    if kind == "fork":
        # A double tip beside the five-tip independent join T0+T1.
        parent[1], tips[1] = 0, 0
        hang(parent, tips, 1, 0)
        hang(parent, tips, 1, 1)
        hang(parent, tips, 0, 0)
        return parent, tips
    if kind == "paths":
        hang(parent, tips, 0, a)
        hang(parent, tips, 0, b)
        return parent, tips
    top = 0
    for _ in range(a):
        v = len(parent)
        parent[v], tips[v], top = top, 1, v
    v = len(parent)
    parent[v], tips[v] = top, 0
    hang(parent, tips, v, 0)
    hang(parent, tips, v, 0)
    hang(parent, tips, 0, b)
    return parent, tips


def side(parent, v):
    while parent[v]:
        v = parent[v]
    return v


def admissible(edges, tips):
    """At least three edges leave every set of vertices. Vertex 0 has an edge to its parent."""
    vertices = list(tips)
    return all(sum((a in s) != (b in s) for a, b in edges)+sum(tips[v] for v in s)+(0 in s) >= 3
               for r in range(1, len(vertices)+1) for s in map(set, combinations(vertices, r)))


def core(edges):
    """Remove hanging trees."""
    while True:
        degree = {}
        for v in (v for e in edges for v in e):
            degree[v] = degree.get(v, 0)+1
        kept = [e for e in edges if min(degree[e[0]], degree[e[1]]) > 1]
        if len(kept) == len(edges):
            return edges, degree
        edges = kept


def contacts(edges, degree):
    """Numbers of inner vertices on the three paths of a theta graph."""
    rest, counts = {v for v in degree if degree[v] == 2}, []
    assert len(degree)-len(rest) == 2
    while rest:
        part = [rest.pop()]
        for v in part:
            for e in edges:
                if v in e:
                    w = e[0]+e[1]-v
                    if w in rest:
                        rest.discard(w)
                        part.append(w)
        counts.append(len(part))
    return tuple(sorted([0]*(3-len(counts))+counts))


CASES = [("paths", 0, 0), ("paths", 0, 1), ("paths", 0, 2), ("paths", 1, 1), ("paths", 1, 2),
         ("pair", 0, 0), ("pair", 0, 1), ("pair", 1, 0)]

if __name__ == "__main__":
    local_bounds()
    sharp_assemblies()
    few_modes()
    totals = [0, 0]
    more = [("paths", 0, 3), ("fork", 0, 0), ("triangle", 0, 0)]
    for case in CASES+more:
        parent, full = configuration(*case)
        tree = [(v, parent[v]) for v in parent if v]
        existing = int(case[0] == "triangle")
        if existing:
            # In the left P0 shape keep the link between the two bottom vertices.
            tree.append((2, 3))
            full[2] -= 1
            full[3] -= 1
        pairs = [(a, b) for a, b in combinations(parent, 2) if a and side(parent, a) != side(parent, b)]
        count = [0, 0]
        for shared in (1, 2):
            for cuts in combinations(pairs, shared):
                tips = dict(full)
                for v in (v for e in cuts for v in e):
                    tips[v] -= 1
                if min(tips.values()) < 0 or not admissible(tree+list(cuts), tips):
                    continue
                edges, degree = core(tree+list(cuts))
                m = sum(d == 2 for d in degree.values())
                assert m >= 3 and m <= sum(tips.values())+1
                assert 0 in degree and degree[0] == 2
                rank = shared+existing
                if rank == 1:
                    assert m == len(degree)
                    needed = RING[m]
                else:
                    needed = THETA[contacts(edges, degree)]
                extra = sum(tips.values())+1-m
                allowed = 16*(10*rank-8+sum(tips.values())-extra)
                assert 0 <= extra <= 3 and needed <= allowed
                if m == 3 and rank == 1:
                    if extra == 0:
                        assert case == ("paths", 0, 0)
                    elif extra == 1:
                        assert 80-73 >= 5  # auxiliary triangle
                    # Two or more extra tips give the surplus by the tree estimates.
                else:
                    assert allowed-needed >= 5  # 5 h/64 exceeds the required surplus
                count[shared-1] += 1
        if case in CASES:
            totals = [x+y for x, y in zip(totals, count)]
        else:
            assert sum(count) > 0
        print(f"PASS {case}: {count[0]} cases with one shared cut, {count[1]} with two")
    assert totals == [25, 25]
