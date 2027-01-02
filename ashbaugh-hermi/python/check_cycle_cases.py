"""Regression checks for the sharp cycle coefficient in notes/graph-cycle-cost.md.

The local proof uses only the number of tips and contacts. Independently generate
the small configurations, check the core shapes and compare their exact budgets.
No breadth-first depth restriction is needed for this enumeration. The constants
come from check_cycle_blocks.py and its independent check_cycle_blocks.jl.
Run with assertions enabled from ashbaugh-hermi.
"""
from functools import lru_cache
from itertools import combinations, combinations_with_replacement, product
from multiprocessing import Pool, cpu_count

from flint import acb, arb, ctx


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


def zeros():
    """Compare |G| <= h (N+2(beta+D-1)+2m-s) with eigenfunctions that have m zeros and savings s.

    An inner vertex with o edges along which |f| falls saves o-1, or o-2 if |f| falls along all of them.
    """
    import numpy as np

    rng = np.random.default_rng(5)

    def matrix(edges, x, size):
        mat = np.zeros((size, size))
        for (a, b), y in zip(edges, x, strict=True):
            mat[a, a] += 1/np.tan(y)
            mat[b, b] += 1/np.tan(y)
            mat[a, b] -= 1/np.sin(y)
            mat[b, a] -= 1/np.sin(y)
        return mat

    tested = extra = 0
    for _ in range(3000):
        rank, free, fixed = int(rng.integers(1, 6)), int(rng.integers(0, 3)), int(rng.integers(0, 4))
        if fixed:
            edges, size = random_core(rng, rank, free, fixed)
        elif rank == 1:
            continue
        else:
            # No Dirichlet end: free one end of a graph with one Dirichlet leaf.
            edges, size = random_core(rng, rank, free, 1)
            free += 1
        pin = int(fixed > 0)
        x = rng.choice([.01, 1, 2, 4], len(edges))*rng.uniform(.8, 1.2, len(edges))
        n = int(rng.choice([1, 1, 2, 3, 5]))

        def count(t):
            low = np.linalg.eigvalsh(matrix(edges, t*x, size)[pin:, pin:]) < 0
            return int(np.floor(t*x/np.pi).sum()+low.sum())

        low, high = 1e-4, 1
        while count(high) <= n:
            high *= 1.5
        for _ in range(60):
            mid = (low+high)/2
            low, high = (mid, high) if count(mid) <= n else (low, mid)
        y = low*x
        w, vectors = np.linalg.eigh(matrix(edges, y, size)[pin:, pin:])
        i = abs(w).argmin()
        f = np.r_[np.zeros(pin), vectors[:, i]]
        slopes = [[] for _ in range(size)]
        m = 0
        for (a, b), t in zip(edges, y, strict=True):
            slopes[a].append((f[b]-f[a]*np.cos(t))/np.sin(t))
            slopes[b].append((f[a]-f[b]*np.cos(t))/np.sin(t))
            j = int(t/np.pi)
            m += j+int(f[a]*f[b] != 0 and (f[a]*f[b] > 0) != (j % 2 == 0))
        error = max(abs(sum(v)) for v in slopes[pin:])
        # Skip eigenfunctions that are not simple or nearly vanish at a vertex.
        if count(low*(1-1e-7)) != n or count(high*(1+1e-7)) != n+1 or error > 1e-7 or abs(f[pin:]).min() < 1e-5:
            continue
        save = 0
        for v in range(pin, size):
            if len(slopes[v]) > 1:
                out = sum(d*f[v] < 0 for d in slopes[v])
                assert out > 0
                save += out-1-(out == len(slopes[v]))
        assert 0 <= m-n <= rank
        assert 2*y.sum()/np.pi <= free+2*(rank+fixed-1)+2*m-save+1e-6
        tested += 1
        extra += m > n
    assert tested > 1500 and extra > 300
    print(f"PASS length bound by zeros on {tested} eigenfunctions, {extra} with more zeros than lower modes")


def three_cycles():
    """Cubic graphs with four vertices, no leaves and no loops. At most one mode below one gives length 4 pi at the most."""
    import numpy as np

    rng = np.random.default_rng(23)
    complete = [(0, 1), (2, 3), (0, 2), (1, 3), (0, 3), (1, 2)]
    ring = [(0, 1), (0, 1), (2, 3), (2, 3), (1, 2), (0, 3)]

    def parallel(a, b):
        return np.arctan2(np.sin(a)*np.sin(b), np.sin(a+b)) % np.pi

    # Complements of the lengths to pi, total below 2 pi: some pair of vertices is positive.
    low = np.inf
    for weight in (.15, .3, 1, 3):
        x = 2*np.pi*(1-1e-9)*rng.dirichlet([weight]*6, 400000)
        x = x[(x.max(1) < np.pi-1e-9) & (x.min(1) > 1e-9)]
        best = np.full(len(x), np.inf)
        for i, (p, q) in enumerate(complete):
            arms = [[x[:, j] for j, e in enumerate(complete) if v in e and j != i] for v in (p, q)]
            best = np.minimum(best, x[:, i]+parallel(*arms[0])+parallel(*arms[1]))
        assert best.max() < np.pi
        low = min(low, len(x))
    tested = tight = 0
    for edges in (complete, ring):
        for _ in range(40):
            y = rng.choice([1e-3, 1, 2, 2, 3], (20000, 6))*rng.uniform(.7, 1.1, (20000, 1))
            y = y*(1+rng.choice([1e-4, .1])*rng.uniform(-1, 1, y.shape))*np.pi/2
            mat = np.zeros((len(y), 4, 4))
            for (a, b), t in zip(edges, y.T, strict=True):
                mat[:, a, a] += 1/np.tan(t)
                mat[:, b, b] += 1/np.tan(t)
                mat[:, a, b] -= 1/np.sin(t)
                mat[:, b, a] -= 1/np.sin(t)
            n = np.floor(y/np.pi).astype(int).sum(1)+(np.linalg.eigvalsh(mat) < 0).sum(1)
            size = y[n <= 1].sum(1)
            assert size.max() <= 4*np.pi+1e-9
            tested += len(size)
            tight += (size > 3.9*np.pi).sum()
    assert low > 30000 and tested > 100000 and tight > 50, (low, tested, tight)
    print(f"PASS three cycles without leaves on {tested} graphs, {tight} within 0.1 pi of the bound")


def trails():
    """Graphs covered by t trails: |G|/pi-beta-t+1 <= n <= |G|/pi+t for n modes below one. Signs and loops allowed.

    The second part has cubic graphs without a bridge and up to five cycles, where t = 1 was never violated.
    """
    import numpy as np

    rng = np.random.default_rng(4)

    def slack(edges, size, rows, t):
        m = len(edges)
        signs = rng.choice([-1, 1], m)
        special = rng.choice([.001, .5, .999, 1.001, 1.5, 2], (rows, m))
        y = np.pi*np.where(rng.random((rows, m)) < .5, special, rng.uniform(0, 2.5, (rows, m)))
        y *= 1+1e-5*rng.normal(size=y.shape)
        mat = np.zeros((rows, size, size))
        for (a, b), sign, x in zip(edges, signs, y.T, strict=True):
            mat[:, a, a] += 1/np.tan(x)
            mat[:, b, b] += 1/np.tan(x)
            mat[:, a, b] -= sign/np.sin(x)
            mat[:, b, a] -= sign/np.sin(x)
        n = np.floor(y/np.pi).astype(int).sum(1)+(np.linalg.eigvalsh(mat) < 0).sum(1)
        length = y.sum(1)/np.pi
        return min((length+t-n).min(), (n+m-size+t-length).min())

    def connected(edges, size):
        seen = {0}
        for _ in range(size):
            seen |= {v for e in edges if seen & set(e) for v in e}
        return len(seen) == size

    least = {}
    for _ in range(4000):
        size = int(rng.integers(1, 8))
        edges = [(i, int(rng.integers(0, i))) for i in range(1, size)]
        edges += [tuple(e) for e in rng.integers(0, size, (int(rng.integers(0, 8)), 2)).tolist()]
        if edges:
            degree = np.bincount(np.array(edges).ravel(), minlength=size)
            t = max(1, int((degree % 2).sum())//2)
            least[t] = min(least.get(t, 9), slack(edges, size, 200, t))
    assert min(least.values()) > -1e-9 and least[1] < 1e-3
    cubic = 0
    while cubic < 300:
        size = 2*int(rng.integers(2, 6))
        edges = rng.permutation(np.repeat(np.arange(size), 3)).reshape(-1, 2).tolist()
        if all(connected(edges[:i]+edges[i+1:], size) for i in range(len(edges))):
            assert slack(edges, size, 500, 1) > -1e-9
            cubic += 1
    print(f"PASS two-sided length bound by trails, least slack {least[1]:.1e} for one trail, and {cubic} cubic graphs")


def zeros_and_length():
    """| |G|/pi-zeros | <= beta-1 for an eigenfunction of frequency one, and c_+ <= |G|/pi <= E-c_- without bridges.

    The components c_+ and c_- use the edges without a zero and the edges with one. All edges are shorter than pi.
    """
    import numpy as np

    rng = np.random.default_rng(5)

    def components(edges, size):
        label = list(range(size))
        for a, b in edges:
            old, new = label[a], label[b]
            label = [new if v == old else v for v in label]
        return len(set(label))

    tested, bridged, least = 0, 0, 9.
    while tested < 1500:
        size = 2*int(rng.integers(1, 6))
        edges = rng.permutation(np.repeat(np.arange(size), 3)).reshape(-1, 2).tolist()
        m = len(edges)
        if components(edges, size) > 1:
            continue
        bridge = any(components(edges[:i]+edges[i+1:], size) > 1 for i in range(m))
        signs = rng.choice([-1, 1], m)
        lengths = rng.choice([1, 3, .1], m)*rng.random(m)+1e-3

        def form(kappa):
            mat = np.zeros((size, size))
            for (a, b), sign, x in zip(edges, signs, kappa*lengths, strict=True):
                mat[a, a] += 1/np.tan(x)
                mat[b, b] += 1/np.tan(x)
                mat[a, b] -= sign/np.sin(x)
                mat[b, a] -= sign/np.sin(x)
            return mat

        def count(kappa):
            return int((np.linalg.eigvalsh(form(kappa)) < 0).sum())

        high = np.pi/lengths.max()*(1-1e-9)
        low = high/50
        first, last = count(low), count(high)
        if first >= last:
            continue
        level = int(rng.integers(first, last))
        for _ in range(55):
            middle = (low+high)/2
            low, high = (low, middle) if count(middle) > level else (middle, high)
        values, vectors = np.linalg.eigh(form(high))
        i = np.argmin(abs(values))
        f = vectors[:, i]
        if abs(values[i]) > 1e-6 or min(abs(f)) < 1e-6:
            continue
        zero = [sign*f[a]*f[b] < 0 for (a, b), sign in zip(edges, signs, strict=True)]
        length = high*lengths.sum()/np.pi
        assert abs(length-sum(zero)) < m-size+1e-6
        if bridge:
            bridged += 1
            continue
        lower = components([e for e, z in zip(edges, zero, strict=True) if not z], size)
        upper = m-components([e for e, z in zip(edges, zero, strict=True) if z], size)
        assert lower-1e-6 < length < upper+1e-6
        least = min(least, length-lower, upper-length)
        tested += 1
    print(f"PASS length against zeros for {bridged} eigenfunctions with and {tested} without bridges, slack {least:.1e}")


def three_cycles_with_phases():
    """K4 and the ring with two double edges: n-1 <= |G|/pi <= n+3 with any phases, and sum arctan c >= 0 for n = 4."""
    import numpy as np

    rng = np.random.default_rng(6)
    rows, definite = 20000, 0
    for edges in ([(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)], [(0, 1), (0, 1), (2, 3), (2, 3), (1, 2), (3, 0)]):
        for _ in range(25):
            special = rng.choice([.01, .1, .25, 1/3, .5, 2/3, .75, .9, .99], (rows, 6))
            y = np.pi*np.clip(special+.02*rng.normal(size=(rows, 6)), 1e-3, 1-1e-3)
            phase = np.exp(1j*rng.choice([0, 1], (rows, 1))*rng.uniform(0, 2*np.pi, (rows, 6)))
            phase *= rng.choice([-1, 1], (rows, 6))
            mat = np.zeros((rows, 4, 4), complex)
            for (a, b), p, x in zip(edges, phase.T, y.T, strict=True):
                mat[:, a, a] += 1/np.tan(x)
                mat[:, b, b] += 1/np.tan(x)
                mat[:, a, b] -= p/np.sin(x)
                mat[:, b, a] -= p.conj()/np.sin(x)
            n, length = (np.linalg.eigvalsh(mat) < 0).sum(1), y.sum(1)/np.pi
            assert (length > n-1-1e-9).all() and (length < n+3+1e-9).all()
            full = n == 4
            assert (np.arctan(-1/np.tan(y[full])).sum(1) > -1e-9).all()
            definite += int(full.sum())
    print(f"PASS both bounds for three cycles on {100*rows//2} graphs with phases, {definite} with four modes")


def chains_of_rings():
    """Closed chains of r rings, rank r+1, no bridges: 3r modes up to one on length r(3 pi-arccos(7/9))."""
    import numpy as np

    p, tau = np.pi-np.arctan(np.sqrt(2)), np.arctan(1/np.sqrt(2))
    assert abs(2*(p+tau)+np.pi-(3*np.pi-np.arccos(7/9))) < 1e-12
    for r in (4, 5, 6, 20):
        mat, scale = np.zeros((2*r, 2*r)), 1+1e-9
        pinned = length = 0
        for i in range(r):
            v, w, u = 2*i, 2*i+1, (2*i+2) % (2*r)
            for a, b, x in ((v, w, scale*p), (v, w, scale*(p+np.pi)), (w, u, 2*scale*tau)):
                mat[a, a] += 1/np.tan(x)
                mat[b, b] += 1/np.tan(x)
                mat[a, b] -= 1/np.sin(x)
                mat[b, a] -= 1/np.sin(x)
                pinned += int(x/np.pi)
                length += x/scale/np.pi
        n = pinned+int((np.linalg.eigvalsh(mat) < 0).sum())
        assert n >= 3*r and (n-1 > length) == (r >= 5) and n-1-r/4 <= length
    print("PASS closed chains of rings violate the window k-1 <= length for five or more rings")


def rings_in_a_chain():
    """Closed chains of r double edges with any phases: |G|/pi >= k-1-max(0, r arccos(7/9)/pi-1)."""
    import numpy as np

    rng, gamma = np.random.default_rng(14), np.arccos(7/9)
    # One ring: phase excess L and reflection angle u satisfy L <= -(1-2 gamma/pi) u.
    p, q, phase = rng.uniform(1e-3, np.pi-1e-3, (3, 10**6))
    c, s = 1/np.tan(p)+1/np.tan(q), abs(1/np.sin(p)+np.exp(2j*phase)/np.sin(q))
    x, y = np.arctan2(1, c+s), np.arctan2(1, c-s)
    u = np.arccos(np.minimum(1, np.sin(y-x)))
    assert (x+y-np.pi/2-p-q+(1-2*gamma/np.pi)*u < 1e-9).all()
    # A parallel edge of length c raises the total phase of a piece by at most 2 arctan(tan(c/2)/2) <= c.
    form = 10**rng.uniform(-2, 2, (10**5, 1, 1))*rng.normal(size=(10**5, 2, 2))
    form += form.transpose(0, 2, 1).copy()
    edge, sign = rng.uniform(1e-3, np.pi-1e-3, 10**5), rng.choice([-1, 1], 10**5)
    more = form.copy()
    more[:, [0, 1], [0, 1]] += 1/np.tan(edge)[:, None]
    more[:, [0, 1], [1, 0]] -= (sign/np.sin(edge))[:, None]
    rise = np.arctan2(1, np.linalg.eigvalsh(more)).sum(1)-np.arctan2(1, np.linalg.eigvalsh(form)).sum(1)
    assert (rise <= 2*np.arctan(np.tan(edge/2)/2)+1e-7).all()
    # Direct counts with a local search from random points and, for r >= 5, near the extremal chain.
    rows, least = 4000, []
    p, tau = np.pi-np.arctan(np.sqrt(2)), np.arctan(1/np.sqrt(2))
    for r in range(2, 8):
        edges = [e for i in range(r) for e in ((2*i, 2*i+1), (2*i, 2*i+1), (2*i+1, (2*i+2) % (2*r)))]
        bound, best = min(0, 1-r*gamma/np.pi), 9.
        for start in range(12):
            turn = np.exp(1j*(rng.uniform(0, 2*np.pi, 3*r) if start % 3 == 0 else np.pi*rng.integers(0, 2, 3*r)))
            if start >= 8:
                turn = np.tile([1, -1, 1+0j], r)
                turn[-1] = (-1)**r if start % 2 else 1

            def slack(y, edges=edges, turn=turn, r=r):
                mat = np.zeros((len(y), 2*r, 2*r), complex)
                for (a, b), z, x in zip(edges, turn, y.T, strict=True):
                    mat[:, a, a] += 1/np.tan(x)
                    mat[:, b, b] += 1/np.tan(x)
                    mat[:, a, b] -= z/np.sin(x)
                    mat[:, b, a] -= z.conjugate()/np.sin(x)
                return y.sum(1)/np.pi-(np.linalg.eigvalsh(mat) < 0).sum(1)+1

            if start >= 8:
                y = np.tile([p, p, 2*tau], r)+10**rng.uniform(-5, -1, (rows, 1))*rng.normal(size=(rows, 3*r))
            else:
                y = np.pi*rng.random((rows, 3*r))
            y = np.clip(y, 1e-3, np.pi-1e-3)
            value = slack(y)
            for step in .3*.7**np.arange(14):
                near = np.repeat(y[np.argsort(value)[:40]], 40, axis=0)
                y = np.clip(near+step*rng.normal(size=near.shape)*(rng.random(near.shape) < .5), 1e-3, np.pi-1e-3)
                y[::40] = near[::40]
                value = slack(y)
            best = min(best, value.min())
        assert best > bound-1e-9 and (r < 5 or best < bound+.01)
        least.append(best-bound)
    edges = [(0, 1), (0, 2), (2, 3), (2, 3), (3, 1), (0, 4), (4, 5), (4, 5), (5, 1)]
    low = 9.
    for _ in range(12):
        turn = rng.choice([-1, 1], 9)
        y = np.pi*np.clip(rng.random((rows, 9)), 1e-3, 1-1e-3)
        for step in .3*.7**np.arange(14):
            mat = np.zeros((len(y), 6, 6))
            for (a, b), z, x in zip(edges, turn, y.T, strict=True):
                mat[:, a, a] += 1/np.tan(x)
                mat[:, b, b] += 1/np.tan(x)
                mat[:, a, b] -= z/np.sin(x)
                mat[:, b, a] -= z/np.sin(x)
            value = y.sum(1)/np.pi-(np.linalg.eigvalsh(mat) < 0).sum(1)+1
            low = min(low, value.min())
            near = np.repeat(y[np.argsort(value)[:40]], 40, axis=0)
            y = np.clip(near+step*rng.normal(size=near.shape)*(rng.random(near.shape) < .5), 1e-3, np.pi-1e-3)
    assert -1e-9 < low < .1
    print("PASS closed chains of two to seven double edges, distance to the bound", " ".join(f"{x:.1e}" for x in least))


def two_contact_matrix(edges, lengths, phases):
    """Pinned count and residual matrix at the contacts 0 and 1 for one piece, edges of any length."""
    import numpy as np

    size = 1+max(max(e) for e in edges)
    mat, count = np.zeros((size, size), complex), 0
    for (a, b), x, z in zip(edges, lengths, phases, strict=True):
        count += int(x//np.pi)
        mat[a, a] += 1/np.tan(x)
        mat[b, b] += 1/np.tan(x)
        mat[a, b] -= z/np.sin(x)
        mat[b, a] -= z.conjugate()/np.sin(x)
    inner = mat[2:, 2:]
    if size > 2:
        count += int((np.linalg.eigvalsh(inner) < 0).sum())
        mat = mat[:2, :2]-mat[:2, 2:]@np.linalg.solve(inner, mat[2:, :2])
    return count, mat


def chains_of_pieces():
    """Window paper. Shapes with four cycles, and pi (N-1) <= sum (phi+u) - 2 max u for closed chains of mixed pieces."""
    from itertools import combinations, permutations, product

    import numpy as np

    # Connected cubic graphs on six vertices without loops and bridges, up to isomorphism.
    pairs, shapes = list(combinations(range(6), 2)), set()

    def parts(edges):
        label = list(range(6))
        for a, b in edges:
            label = [label[a] if x == label[b] else x for x in label]
        return len(set(label))

    def extend(i, degree, mult):
        if i == len(pairs):
            if degree == [3]*6:
                yield mult
            return
        a, b = pairs[i]
        for m in range(4-max(degree[a], degree[b])):
            new = degree.copy()
            new[a] += m
            new[b] += m
            yield from extend(i+1, new, [*mult, m])

    for mult in extend(0, [0]*6, []):
        edges = [e for e, m in zip(pairs, mult, strict=True) for _ in range(m)]
        if parts(edges) == 1 and all(parts(edges[:i]+edges[i+1:]) == 1 for i in range(9)):
            table = dict(zip(pairs, mult, strict=True))
            shapes.add(min(tuple(table[min(s[a], s[b]), max(s[a], s[b])] for a, b in pairs) for s in permutations(range(6))))
    assert sorted(sum(m > 1 for m in s) for s in shapes) == [0, 0, 1, 2, 3]

    rng, gamma = np.random.default_rng(5), np.arccos(7/9)
    ring, piece = [(0, 1), (0, 1)], [(0, 2), (0, 3), (2, 1), (3, 1), (2, 3)]
    special = np.array([.05, np.pi-.05, np.pi+.05, np.pi-np.arctan(np.sqrt(2)), 2*np.pi-np.arctan(np.sqrt(2)), .9553])
    worst, low = -9., 9.
    for _, kinds in product(range(2500), ("rrh", "hh", "rh", "rrr", "rrrrr")):
        total = turn = top = size = pinned = 0.
        edges, lengths, phases = [], [], []
        for kind in kinds:
            shape = ring if kind == "r" else piece
            x = np.where(rng.random(len(shape)) < .7, rng.uniform(.01, 2*np.pi-.01, len(shape)),
                         rng.choice(special, len(shape))+.01*rng.normal(size=len(shape)))
            z = np.exp(2j*np.pi*rng.random(2)) if kind == "r" else rng.choice([-1, 1], 5).astype(complex)
            count, mat = two_contact_matrix(shape, x, z)
            phi = np.pi*count+np.arctan2(1, np.linalg.eigvalsh(mat)).sum()-np.pi/2
            u = np.arccos(min(1, 2*abs(mat[0, 1])/abs(np.linalg.det(mat+1j*np.eye(2)))))
            assert phi <= x.sum()-(1-2*gamma/np.pi)*u*(kind == "r")+1e-7
            total, turn, top = total+phi, turn+u, max(top, u)
            start = 1+max((max(e) for e in edges), default=-1)
            edges += [(a+start, b+start) for a, b in shape]
            lengths += list(x)
            phases += list(z)
        starts = np.cumsum([0]+[2 if k == "r" else 4 for k in kinds])
        for i in range(len(kinds)):
            edges.append((starts[i]+1, starts[(i+1) % len(kinds)]))
            lengths.append(rng.uniform(.01, 2*np.pi))
            phases.append(np.exp(2j*np.pi*rng.random()))
            total += lengths[-1]
        mat = np.zeros((starts[-1], starts[-1]), complex)
        for (a, b), x, z in zip(edges, lengths, phases, strict=True):
            pinned += int(x//np.pi)
            mat[a, a] += 1/np.tan(x)
            mat[b, b] += 1/np.tan(x)
            mat[a, b] -= z/np.sin(x)
            mat[b, a] -= z.conjugate()/np.sin(x)
        n, size = pinned+(np.linalg.eigvalsh(mat) < 0).sum(), sum(lengths)
        worst = max(worst, np.pi*(n-1)-total-turn+2*top)
        rank = len(edges)-len(mat)+1
        if kinds != "rrrrr":
            low = min(low, size/np.pi-n+1, n+rank-size/np.pi)
    assert worst < 1e-7 and low > -1e-7
    print(f"PASS five shapes with four cycles, closing bound on 12500 chains with margin {-worst:.2e}, window margin {low:.2f}")


def averaged_zeros():
    """Step 15: mean loss at a vertex with slopes at 120 degrees, and zeros of random eigenfunctions on the chains."""
    import numpy as np

    rng, gamma = np.random.default_rng(15), np.arccos(7/9)
    t = np.tan(np.pi*((np.arange(200001)+.5)/200001-.5))
    for x, y in rng.normal(size=(50, 2)):
        assert abs(np.arctan(x+y*t).mean()-np.arctan(x/(1+abs(y)))) < 1e-4
    rho, theta = np.linspace(0, 1, 201)[:, None, None], np.linspace(0, 2*np.pi, 361)[None, :, None]
    x = rho*np.cos(theta+2*np.pi/3*np.arange(3))
    last = 0
    for size in (.1, .3, .7, 1, 2**.5, 2, 5, 50, 1e4):
        mean = np.arctan(size*x/(1+size*np.sqrt(np.maximum(0, 1-x*x)))).sum(2)
        least = 2*np.arctan(size/(2+3**.5*size))-np.arctan(size)
        assert abs(mean.min()-least) < 1e-9 and -np.pi/6 < least < last
        last = least
    assert abs(2*np.arctan(2**.5/(2+6**.5))-np.arctan(2**.5)+gamma/2) < 1e-12
    p, tau = np.pi-np.arctan(np.sqrt(2)), np.arctan(1/np.sqrt(2))
    for r in (3, 5, 6):
        edges = [e for i in range(r) for e in ((2*i, 2*i+1, p), (2*i, 2*i+1, p+np.pi), (2*i+1, (2*i+2) % (2*r), 2*tau))]
        mat = np.zeros((2*r, 2*r))
        for a, b, size in edges:
            mat[a, a] += 1/np.tan(size)
            mat[b, b] += 1/np.tan(size)
            mat[a, b] -= 1/np.sin(size)
            mat[b, a] -= 1/np.sin(size)
        value, vector = np.linalg.eigh(mat)
        kernel = vector[:, abs(value) < 1e-9]
        f = kernel @ rng.normal(size=(kernel.shape[1], 1000))
        count = 0
        for a, b, size in edges:
            zero = np.mod(np.arctan2(-f[a], (f[b]-f[a]*np.cos(size))/np.sin(size)), np.pi)
            count = count+np.ceil((size-zero)/np.pi)
        assert (count == 3*r).all()
    print("PASS mean loss at a vertex, and 3r zeros for random eigenfunctions of the chains")


UNIT = 2**40  # lengths in last_piece are pi*n/UNIT with integers n


@lru_cache(None)
def edge_entries(n):
    """Cotangent and cosecant of pi*n/UNIT for 0 < n < UNIT."""
    x = arb(n)/UNIT
    s, c = arb.sin_pi(x), arb.cos_pi(x)
    return c/s, 1/s


def upper_argument(z):
    """Argument in [0, pi] of a number with nonnegative imaginary part, or pi if the ball contains zero."""
    if z.real.contains(0) and z.imag.contains(0):
        return arb.pi()
    return arb.pi()/2+(acb(0, -1)*z).arg()


def piece_phase(n, first, second):
    """Phase of K4 without an edge, edges pr, ps, rq, sq, rs. The triangles at p and q have the given signs.

    A length pi is moved up by pi/2^26. The phase does not decrease, so the result is an upper bound.
    """
    sign, shift, entries = [first, 1, second, 1, 1], 0, []
    for i, v in enumerate(n):
        if v == UNIT:
            v, shift = UNIT >> 26, shift+1
            sign[i] = -sign[i]
        cot, csc = edge_entries(v)
        entries.append((cot, sign[i]*csc))
    (ca, a), (cb, b), (cc, c), (cd, d), (ce, e) = entries
    p, q = acb(ca+cb, 1), acb(cc+cd, 1)
    # Eliminate the two contacts, then r, then s.
    rr = ca+cc+ce-a*a/p-c*c/q
    ss = cb+cd+ce-b*b/p-d*d/q
    rs = -e-a*b/p-c*d/q
    if rr.contains(0):
        inner = 2*arb.pi()
    else:
        inner = upper_argument(rr)+upper_argument(ss-rs*rs/rr)
    return upper_argument(p)+upper_argument(q)+inner+(shift-arb(1)/2)*arb.pi()


def piece_boxes(job):
    """Bisect one cube. Return the numbers of boxes and of boxes near the zero point."""
    low, high, first, second = job
    near = UNIT >> 12
    stack, boxes, skipped = [(low, high)], 0, 0
    with ctx.workprec(80):
        while stack:
            low, high = stack.pop()
            g = [1 if y <= near else -1 if x >= UNIT-near else 0 for x, y in zip(low, high, strict=True)]
            if 0 not in g and first*g[0]*g[1]*g[4] == 1 == second*g[2]*g[3]*g[4]:
                skipped += 1
                continue
            boxes += 1
            if piece_phase(high, first, second) < arb.pi()*sum(low)/UNIT:
                continue
            width = [y-x for x, y in zip(low, high, strict=True)]
            i = width.index(max(width))
            assert width[i] > UNIT >> 24, (low, high, first, second)
            middle = (low[i]+high[i])//2
            stack.append((low, high[:i]+(middle,)+high[i+1:]))
            stack.append((low[:i]+(middle,)+low[i+1:], high))
    return boxes, skipped


def last_piece():
    """Step 16: K4 without an edge turns no wave by more than its length, and the estimate near the zero point."""
    import numpy as np

    corners = product(range(0, UNIT, UNIT//4), repeat=5)
    jobs = [(x, tuple(v+UNIT//4 for v in x), s, t) for x in corners for s in (1, -1) for t in (1, -1)]
    with Pool(min(8, cpu_count())) as pool:
        result = pool.map(piece_boxes, jobs, chunksize=4)
    print("PASS Step 16:", sum(r[0] for r in result), "boxes,", sum(r[1] for r in result), "near the zero point")

    # Compare the phase with the mean number of modes for random Dirichlet arms, and test the estimate near zero.
    rng = np.random.default_rng(16)
    ends = [(0, 2), (0, 3), (2, 1), (3, 1), (2, 3)]
    arms = (np.arange(200)+.5)*np.pi/200
    for _ in range(4):
        n = tuple(int(v) for v in rng.integers(UNIT//50, UNIT, 5))
        s, t = (int(v) for v in rng.choice([1, -1], 2))
        form = np.zeros((4, 4))
        for (i, j), v, g in zip(ends, n, (s, 1, t, 1, 1), strict=True):
            x = np.pi*v/UNIT
            form[[i, j], [i, j]] += 1/np.tan(x)
            form[[i, j], [j, i]] -= g/np.sin(x)
        x, y = np.meshgrid(1/np.tan(arms), 1/np.tan(arms))
        forms = np.repeat(form[None], x.size, 0)
        forms[:, 0, 0] += x.ravel()
        forms[:, 1, 1] += y.ravel()
        mean = (np.linalg.eigvalsh(forms) < 0).sum(1).mean()
        assert abs(mean-float(piece_phase(n, s, t).mid())/np.pi-.5) < .03
    least = 9
    for trial in range(20000):
        rho = rng.uniform(-1, 1, 5)
        if trial % 2:
            x, y = rng.uniform(-1, 1, 2)
            rho = np.array([x, -x, y, -y, 0])+rng.normal(size=5)*10**rng.uniform(-3, -.5)
        rho *= 1e-3/abs(rho).max()
        form = np.zeros((9, 9), complex)
        form[0, 0] = form[1, 1] = 1j
        for k, (i, j) in enumerate(ends):
            form[np.ix_([i, j], [i, j])] -= rho[k]/4
            form[[i, 4+k], [4+k, i]] += 1
            form[[j, 4+k], [4+k, j]] -= 1
            form[4+k, 4+k] -= rho[k]
        w = np.linalg.eigvals(form)
        phase = np.arctan2(np.maximum(w.imag, 0), w.real).sum()-5.5*np.pi
        least = min(least, (2*np.arctan(rho/2).sum()-phase)/1e-3)
    assert least > .04
    print(f"PASS Step 16 near zero: least ratio of the gap to the largest length {least:.3f}")


def pinned_graphs():
    """Wheels with a pinned hub, K33 and the prism with a pinned vertex: at most |G|/pi modes up to one."""
    import numpy as np

    rng = np.random.default_rng(7)
    shapes = [[(0, i) for i in range(1, n+1)]+[(i, i % n+1) for i in range(1, n+1)] for n in range(3, 8)]
    shapes += [[(i, j) for i in range(3) for j in (3, 4, 5)],
               [(0, 1), (1, 2), (0, 2), (3, 4), (4, 5), (3, 5), (0, 3), (1, 4), (2, 5)]]
    rows, least = 4000, 9.
    for edges in shapes:
        size, m = 1+max(max(e) for e in edges), len(edges)
        for _ in range(12):
            signs = rng.choice([-1, 1], m)

            def slack(y, edges=edges, signs=signs, size=size):
                mat = np.zeros((len(y), size, size))
                for (a, b), sign, x in zip(edges, signs, y.T, strict=True):
                    mat[:, a, a] += 1/np.tan(x)
                    mat[:, b, b] += 1/np.tan(x)
                    mat[:, a, b] -= sign/np.sin(x)
                    mat[:, b, a] -= sign/np.sin(x)
                return y.sum(1)/np.pi-(np.linalg.eigvalsh(mat[:, 1:, 1:]) < 0).sum(1)

            y = np.pi*np.clip(rng.choice([.01, .25, 1/3, .5, .7, .8, .99], (rows, m))+.02*rng.normal(size=(rows, m)),
                              1e-3, 1-1e-3)
            value = slack(y)
            for step in .3*.8**np.arange(20):
                near = np.repeat(y[np.argsort(value)[:40]], 40, axis=0)
                y = np.clip(near+step*rng.normal(size=near.shape)*(rng.random(near.shape) < .5), 1e-3, np.pi-1e-3)
                y[::40] = near[::40]
                value = slack(y)
            least = min(least, value.min())
    assert -1e-9 < least < .05
    print(f"PASS pinned wheels, K33 and prism, {12*len(shapes)} local searches, least slack {least:.1e}")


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
    zeros()
    three_cycles()
    trails()
    zeros_and_length()
    three_cycles_with_phases()
    chains_of_rings()
    rings_in_a_chain()
    chains_of_pieces()
    averaged_zeros()
    last_piece()
    pinned_graphs()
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
