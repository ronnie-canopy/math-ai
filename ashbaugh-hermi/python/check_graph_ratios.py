"""Prepared for Lotfi Hermi. Numerical controls for notes/tree-eigenvalue-ratios.md.

Eigenvalues on random trees from the phase recursion, compared with finite elements.
Tests the subadditivity of square roots, and the bounds on graphs with cycles.
Run python/check_graph_ratios.py from ashbaugh-hermi, about 30 seconds. No proof.
"""
import time
from concurrent.futures import ProcessPoolExecutor

import numpy as np
from scipy.linalg import eigh

PI = np.pi


def random_tree(rng, size):
    edges, n = [(0, 1), (0, 2), (0, 3)], 4
    while len(edges) < size:
        v = int(rng.integers(n))
        if sum(v in e for e in edges) == 1:
            edges += [(v, n), (v, n+1)]
            n += 2
        else:
            edges.append((v, n))
            n += 1
    return edges, n


def elements(edges, n, length, pot, delta, neumann, count, cells):
    """Linear finite elements. Leaves are Dirichlet unless listed in neumann."""
    degree = np.bincount(np.array(edges).ravel(), minlength=n)
    index = {v: i for i, v in enumerate(v for v in range(n) if degree[v] > 1 or v in neumann)}
    size, rows = len(index), []
    for e, (a, b) in enumerate(edges):
        q = max(4, int(cells*length[e]/sum(length)))
        ids = [index.get(a, -1), *range(size, size+q-1), index.get(b, -1)]
        size += q-1
        rows += [(ids[i], ids[i+1], length[e]/q, pot[e]) for i in range(q)]
    A, M = np.zeros((size, size)), np.zeros((size, size))
    for i, j, h, v in rows:
        for x, y, same in ((i, i, 1), (j, j, 1), (i, j, 0), (j, i, 0)):
            if x >= 0 and y >= 0:
                mass = h*(1/3 if same else 1/6)
                A[x, y] += (1 if same else -1)/h + v*mass
                M[x, y] += mass
    for v, i in index.items():
        A[i, i] += delta[v]
    return eigh(A, M, eigvals_only=True, subset_by_index=[0, count-1])


def along(theta, w, length, v):
    """Advance cot theta = u'/(w u) over an edge with constant potential."""
    n, t = divmod(theta, PI)
    if v == 0:
        return theta + w*length
    square = w*w-v
    if abs(square) < 1e-9:
        square = 1e-9
    k = np.sqrt(abs(square))
    if square > 0:
        m, s = divmod(np.arctan2(k*np.sin(t), w*np.cos(t)) + k*length, PI)
        return (n+m)*PI + np.arctan2(w*np.sin(s), k*np.cos(s))
    u, d, c = np.sin(t), w*np.cos(t), np.exp(-2*k*length)
    end = np.arctan2(w*(u*(1+c)+d*(1-c)/k), u*k*(1-c)+d*(1+c))
    return n*PI + (end if end >= 0 else end+2*PI)


def phase(w, edges, n, length, pot, delta):
    near = [[] for _ in range(n)]
    for e, (a, b) in enumerate(edges):
        near[a].append((b, e))
        near[b].append((a, e))

    def inward(v, parent):
        children = [(x, e) for x, e in near[v] if e != parent]
        if not children:
            return 0.0
        whole, c = 0, delta[v]/w
        for x, e in children:
            m, t = divmod(along(inward(x, e), w, length[e], pot[e]), PI)
            whole += m
            c += 1/np.tan(t) if t > 0 else 1e300
        return whole*PI + np.arctan2(1, c)

    root = next(v for v in range(n) if len(near[v]) == 1)
    x, e = near[root][0]
    return along(inward(x, e), w, length[e], pot[e])


def frequencies(count, *tree):
    top = 1.0
    while phase(top, *tree) < count*PI+1e-9:
        top *= 1.5
    out = []
    for k in range(1, count+1):
        lo, hi = 0.0, top
        for _ in range(55):
            mid = (lo+hi)/2
            lo, hi = (lo, mid) if phase(mid, *tree) >= k*PI else (mid, hi)
        out.append(hi)
    return np.array(out)


def trees(seconds):
    rng, start, done, least, error = np.random.default_rng(8), time.time(), 0, 9.0, 0.0
    while time.time()-start < seconds:
        edges, n = random_tree(rng, int(rng.integers(3, 10)))
        length = 10**(-1.5*rng.random(len(edges)))
        pot, delta = np.zeros(len(edges)), np.zeros(n)
        if done % 3:
            pot = rng.random(len(edges))*10**(3*rng.random())*(rng.random(len(edges)) < .6)
        if done % 3 == 2:
            delta = rng.random(n)*10**(3*rng.random())
        w = frequencies(8, edges, n, length, pot, delta)
        least = min(least, *((w[j-1]+w[k-1])/w[j+k-1] for j in range(1, 8) for k in range(1, 9-j)))
        if done % 12 < 3:
            fem = np.sqrt(elements(edges, n, length, pot, delta, (), 5, 500))
            error = max(error, np.max(np.abs(fem/w[:5]-1)))
        done += 1
    assert least > 1-1e-9 and error < 3e-3
    print(f"{done} trees, least ratio {least:.9f}, finite element difference {error:.1e}")


def free_graph_spectrum(edges, n, length, neumann, count):
    """Free edges, no mesh. Count negative directions after pinning all vertices.

    Evaluate off the Dirichlet poles. The remaining form on vertex values is
    the normal derivative matrix divided by frequency. Add both ends of loops.
    """
    degree = np.bincount(np.array(edges).ravel(), minlength=n)
    free = np.flatnonzero((degree > 1) | np.isin(np.arange(n), neumann))

    def below(w):
        angles = w*length
        matrix = np.zeros((n, n))
        for (a, b), c, s in zip(edges, np.cos(angles), np.sin(angles), strict=True):
            matrix[a, a] += c/s
            matrix[b, b] += c/s
            matrix[a, b] -= 1/s
            matrix[b, a] -= 1/s
        signs = np.linalg.eigvalsh(matrix[np.ix_(free, free)])
        return int(np.floor(angles/PI).sum()) + np.count_nonzero(signs < 0)

    frequencies = []
    for k in range(1, count+1):
        lo, hi = 0.0, (k+0.3)*PI/max(length)
        for _ in range(40):
            mid = (lo+hi)/2
            # Approach a pole from below, keeping the matrix entries finite.
            if np.min(abs(np.sin(mid*length))) < 1e-12:
                mid *= 1-1e-11
            if below(mid) >= k:
                hi = mid
            else:
                lo = mid
        frequencies.append(hi)
    return np.square(frequencies)


def graphs(samples):
    # Three spectra known in closed form, including a multiple pole and a loop.
    for edges, n, neumann, modes in [
        ([(0, 1)], 2, [0], [.5, 1.5, 2.5]),
        ([(0, 1), (0, 2), (0, 3)], 4, [], [.5, 1, 1, 1.5, 2, 2]),
        ([(0, 0)], 1, [], [0, 2, 2, 4, 4]),
    ]:
        vals = free_graph_spectrum(edges, n, np.ones(len(edges)), neumann, len(modes))
        assert np.allclose(np.sqrt(vals)/PI, modes, atol=1e-7, rtol=1e-8)
    rng = np.random.default_rng(3)
    first, later, resolved, overshoots = 0.0, 0.0, 0.0, 0
    for _ in range(samples):
        edges, n = random_tree(rng, int(rng.integers(3, 9)))
        leaves = [v for v in range(n) if sum(v in e for e in edges) == 1]
        inner = [v for v in range(n) if v not in leaves]
        beta = int(rng.integers(0, 3))
        edges += [(int(rng.choice(inner)), int(rng.choice(inner))) for _ in range(beta)]
        neumann = rng.permutation(leaves)[:int(rng.integers(0, len(leaves)))]
        m = max(2, 2*len(neumann)+3*beta-1)
        length = 10**(-rng.random(len(edges))*rng.choice([.3, 2]))
        lam = elements(edges, n, length, np.zeros(len(edges)), np.zeros(n), neumann, 8, 220)
        first = max(first, *(lam[k-1]/lam[0]/(2*PI*m*k)**2 for k in range(2, 9)))
        # Use the stronger mixed bound. It implies the earlier j > N + beta test.
        pairs = []
        for j in range(beta+len(neumann)//2+1, 8):
            for k in range(j+1, 9):
                factor = next(p for p in range(1, 2*k+2)
                              if p*(j-beta)-(p//2)*len(neumann) >= k)
                pairs.append((j, k, factor))
        if not pairs:
            continue
        ratio = max(lam[k-1]/lam[j-1]/p**2 for j, k, p in pairs)
        later = max(later, ratio)
        if ratio > 1:
            overshoots += 1
            actual = free_graph_spectrum(edges, n, length, neumann, 8)
            assert np.max(abs(lam/actual-1)) < .02
            ratio = max(actual[k-1]/actual[j-1]/p**2 for j, k, p in pairs)
            assert ratio <= 1+1e-7, (edges, length, neumann, ratio)
            resolved = max(resolved, ratio)
    assert first < 1 and later < 1.005
    print(f"{samples} graphs, FEM maxima {first:.4f} and {later:.7f}, "
          f"{overshoots} overshoots rechecked by inertia, maximum {resolved:.9f}")


def lifted(length, parent, hang, free, t):
    """Lifted phase at the Dirichlet root. Vertex 0 hangs from the root, leaf i hangs from hang[i]."""
    n = len(parent)
    turns, cot = np.zeros(n), np.zeros(n)
    items = [(v, (PI/2 if f else 0)+t*x) for v, f, x in zip(hang, free, length[n:])]
    for v in range(n-1, -2, -1):
        for w, a in items:
            k = np.floor(a/PI)
            turns[w] += k*PI
            cot[w] += 1/max(np.tan(a-k*PI), 1e-300) if a == k*PI else 1/np.tan(a-k*PI)
        if v < 0:
            break
        a = turns[v]+np.arctan2(1, cot[v])+t*length[v]
        if v == 0:
            return a
        items = [(parent[v], a)]


def root(count, *tree):
    lo, hi = 0.0, 1.0
    while lifted(*tree, hi) < count*PI:
        hi *= 2
    for _ in range(50):
        mid = (lo+hi)/2
        lo, hi = (mid, hi) if lifted(*tree, mid) < count*PI else (lo, mid)
    return hi


def rho(n, m):
    """Least root of cot((m-1) pi q) = n tan(pi q/2), inverted."""
    if n == 0 or m == 1:
        return float(m)
    lo, hi = 0.0, 1/(2*(m-1))
    for _ in range(60):
        q = (lo+hi)/2
        value = np.cos((m-1)*PI*q)*np.cos(PI*q/2)-n*np.sin((m-1)*PI*q)*np.sin(PI*q/2)
        lo, hi = (q, hi) if value > 0 else (lo, q)
    return 1/hi


def shares(total, parts):
    if parts == 1:
        return [(total,)]
    return [(i, *rest) for i in range(total+1) for rest in shares(total-i, parts-1)]


def sharp(j, k, neumann):
    return max((min(rho(n, e+1) for n, e in zip(a, b)), a, b)
               for a in shares(neumann, j) for b in shares(k-1, j))


def leaves(samples):
    """Theorem 1.5: random trees stay below the formula, the stars of its proof reach it."""
    rng = np.random.default_rng(5)
    table = {(j, k, n): sharp(j, k, n) for j in (1, 2, 3) for k in range(j+1, j+4) for n in range(7)}
    top = 0
    for _ in range(samples):
        inner, n = int(rng.integers(1, 5)), int(rng.integers(0, 7))
        parent = [-1, *(int(rng.integers(0, i)) for i in range(1, inner))]
        hang = [int(rng.integers(0, inner)) for _ in range(n+int(rng.integers(0, 3)))]
        if not set(range(inner)) <= set(parent) | set(hang):
            continue            # a vertex with nothing attached is one more Neumann leaf
        free = [i < n for i in range(len(hang))]
        tree = (10**(-2*rng.random(inner+len(hang))), parent, hang, free)
        f = [root(i, *tree) for i in range(1, 7)]
        for (j, k, m), (r, _, _) in table.items():
            if m == n:
                top = max(top, f[k-1]/f[j-1]/r)
    assert top < 1+1e-9, top
    low = 2
    for (j, k, _), (r, a, b) in table.items():
        parent, hang, free, stem, tips = [-1], [], [], [1e-4], []
        for n, e in zip(a, b):
            q = 1/rho(n, e+1)
            if n:
                parent.append(0)
                stem.append(e*q)
                hang += [len(parent)-1]*n
                free += [True]*n
                tips += [q/2]*n
            else:
                hang.append(0)
                free.append(False)
                tips.append(1.0)
        tree = (np.array(stem+tips), parent, hang, free)
        x = root(k, *tree)/root(j, *tree)/r
        low = min(low, x)
        assert x < 1+1e-9, (j, k, a, b, x)
    assert low > 0.997, low
    print(f"Neumann leaves: {samples} random trees, largest ratio of roots over the formula {top:.6f}; "
          f"{len(table)} extremal trees, smallest {low:.6f}")


def one_cycle(rng, samples):
    """Theorem 1.7: trees with Dirichlet leaves at one to four points of a cycle."""
    best = np.zeros(6)
    for _ in range(samples):
        m, edges = int(rng.integers(1, 5)), []
        n = m
        edges = [(i, (i+1) % m) for i in range(m)]
        for i in range(m):
            end = i
            if rng.random() < .4:
                edges += [(i, n), (n, n+1)]
                end, n = n, n+2
            edges.append((end, n))
            n += 1
        length = 10**(-rng.random(len(edges))*rng.choice([.3, 2]))
        f = np.sqrt(free_graph_spectrum(edges, n, length, [], 5))
        for k in range(2, 6):
            g = np.linspace(1e-6, PI/(2*k-1), 20001)
            x = g[np.argmax(1/np.tan((k-1)*g) <= 2*np.tan(g))]
            best[k] = max(best[k], f[k-1]/f[0]/(PI/x-1))
    assert best.max() < 1+1e-3, best


def cycles(samples):
    """Theorem 1.6 on random graphs with up to three cycles, and its two examples."""
    rng = np.random.default_rng(17)
    known, top = {}, np.zeros(4)
    for _ in range(samples):
        edges, n = random_tree(rng, int(rng.integers(3, 7)))
        leaves = [v for v in range(n) if sum(v in e for e in edges) == 1]
        inner = [v for v in range(n) if v not in leaves]
        beta = int(rng.integers(0, 4))
        edges += [(int(rng.choice(inner)), int(rng.choice(inner))) for _ in range(beta)]
        free = rng.permutation(leaves)[:int(rng.integers(0, min(4, len(leaves))))]
        length = 10**(-rng.random(len(edges))*rng.choice([.3, 2]))
        f = np.sqrt(free_graph_spectrum(edges, n, length, free, 5))
        for j in range(1, 5):
            for k in range(j+1, 6):
                key = j, k, len(free), beta
                if key not in known:
                    known[key] = min(sharp(j-beta+s, k+s, len(free)+2*s)[0]
                                     for s in range(max(0, beta-j+1), beta+1))
                top[beta] = max(top[beta], f[k-1]/f[j-1]/known[key])
    assert top.max() < 1+1e-7, top
    for n in range(1, 40):
        assert all(rho(n, m) <= np.sqrt(n)*(2*m-1)+1e-9 for m in range(2, 30))
    for k in range(2, 6):
        f = np.sqrt(free_graph_spectrum([(0, 1), (0, 0)], 2, np.array([k-1.0, 2.0]), [], k))
        assert abs(f[0]+f[-1]-PI) < 1e-8 and rho(2, k) < f[-1]/f[0] < rho(2, k+1)
        for n, beta in ((0, 1), (1, 1), (0, 2), (2, 2)):     # the star with pairs of arms closed to loops
            edges = [(0, i+1) for i in range(n+1)]+[(0, 0)]*beta
            arms = np.array([k-1.0]+[.5]*n+[1.0]*beta)
            f = np.sqrt(free_graph_spectrum(edges, n+2, arms, list(range(2, n+2)), k))
            assert f[-1]/f[0] > rho(n+2*beta, k)-1e-7
    # Remark 7.1: two ends joined by edges c and 1+c, and a cycle with a doubled edge. Best c and p from a line search.
    for k, c, p, one, two in ((2, .2117123, .2685019, 20.1598, 26.3965), (3, .2565990, .3336346, 47.4741, 60.6848)):
        s = np.arctan(2/np.tan(PI*c))/PI
        f = np.sqrt(free_graph_spectrum([(0, 1), (1, 2), (1, 2), (2, 3)], 4, np.array([k-1.5+s, c, 1+c, s]), [3], k))
        assert abs(f[-1]-PI) < 1e-8 and abs((f[-1]/f[0])**2-one) < 1e-3 and f[-1]/f[0] > rho(3, k)
        a = k-1-np.arctan(np.tan(PI*p)/2)/PI
        f = np.sqrt(free_graph_spectrum([(0, 1), (1, 2), (1, 3), (2, 3), (2, 3)], 4, np.array([a, p, p, 1.0, 1.0]), [],
                                        k))
        assert abs(f[-1]-PI) < 1e-8 and abs((f[-1]/f[0])**2-two) < 1e-3 and f[-1]/f[0] > rho(4, k)
    # Remark 7.1: one loop of length 2h on a stem beats the star when N+2 beta is small compared with k.
    for k, n, h, value in ((4, 2, .9, 91.875), (5, 3, .92, 156.655), (8, 6, .96, 455.586)):
        stem = .5-np.arctan(2*np.tan(PI*h))/PI
        edges = [(0, i+1) for i in range(n+2)]+[(n+2, n+2)]
        f = np.sqrt(free_graph_spectrum(edges, n+3, np.array([k-2.0]+[.5]*n+[stem, 2*h]), list(range(2, n+2)), k))
        assert abs(f[-1]-PI) < 1e-8 and abs((f[-1]/f[0])**2-value) < 1e-2 and value > rho(n+2, k)**2
    one_cycle(rng, samples)
    print(f"Cycles: {samples} graphs, largest ratio of roots over the bound for 0 to 3 cycles {np.round(top, 4)}")


if __name__ == "__main__":
    with ProcessPoolExecutor(4) as pool:
        jobs = [pool.submit(*job) for job in ((cycles, 600), (leaves, 1500), (trees, 25), (graphs, 5000))]
        for job in jobs:
            job.result()
