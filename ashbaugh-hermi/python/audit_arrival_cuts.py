"""Claude. Checks for notes/arrival-cuts.md (floating point linear programs over ALL submodular functions).
Usage: audit_arrival_cuts.py [seed n seconds]   or   audit_arrival_cuts.py kernel
1. random linear covers (blocks meet in at most one site, arbitrary weights): largest J/G, the gain bound, separation;
2. kernel: the one-variable inequality behind J <= max(2,1/s) G on a grid;
3. the two inequalities (6) valid for arbitrary covers, tested on random covers of any kind."""
import itertools
import sys
import time

import numpy as np
from scipy.linalg import expm
from scipy.optimize import linprog

U0 = np.log(2)


def polymatroid_rows(n):
    N = 1 << n
    rows = []
    for S in range(N):
        for i, j in itertools.combinations([i for i in range(n) if not S >> i & 1], 2):
            r = np.zeros(N)
            r[S] += 1
            r[S | 1 << i | 1 << j] += 1
            r[S | 1 << i] -= 1
            r[S | 1 << j] -= 1
            rows.append(r)
    return np.array(rows)


def random_cover(rng, n, linear):
    while True:
        blocks = []
        for _ in range(60):
            s = int(sum(1 << int(i) for i in rng.choice(n, rng.integers(2, n + (not linear)), replace=False)))
            if s not in blocks and (not linear or all(bin(s & b).count("1") <= 1 for b in blocks)):
                blocks.append(s)
            if len(blocks) > 2 * n:
                break
        blocks += [1 << i for i in range(n)]
        M = np.array([[b >> i & 1 for b in blocks] for i in range(n)], float)
        c = 0
        for w in rng.dirichlet(np.ones(3)):
            cost = -rng.exponential(size=len(blocks))
            cost[-n:] = rng.exponential(size=n) * (rng.random() < .8)
            c = c + w * linprog(cost, A_eq=M, b_eq=np.ones(n), bounds=(0, None)).x
        return {b: v for b, v in zip(blocks, c) if v > 1e-9}


def functionals(n, c, u0=U0):
    """vectors of G, of the cost J of the arrival partition, of E h(W_u)-integral, and separation probabilities"""
    N = 1 << n
    full = N - 1
    Q = np.zeros((N, N))
    for R in range(1, N):
        for F, v in c.items():
            Q[R, R] -= v
            Q[R, R & ~F] += v
    Z = np.zeros((2 * N, 2 * N))
    Z[:N, :N] = Q
    Z[:N, N:] = np.eye(N)
    E = expm(Z * u0)
    P, O = E[full, :N], E[full, N:]
    G = np.zeros(N)
    G[full] -= 1
    J = P.copy()
    J[full] -= 1
    for F, v in c.items():
        G[F] += v
        for R in range(1, N):
            J[R & F] += v * O[R]
    G[0] = J[0] = 0
    sep = {}
    for i, j in itertools.combinations(range(n), 2):
        a = sum(v for F, v in c.items() if (F >> i & 1) != (F >> j & 1))
        b = sum(v for F, v in c.items() if F >> i & F >> j & 1)
        sep[i, j] = a / (a + b) * (1 - np.exp(-u0 * (a + b)))
    e = np.zeros(N - 1)
    e[full - 1] = -1
    occ = np.zeros(N)
    occ[1:] = np.linalg.solve(Q[1:, 1:].T, e)
    return G, J, occ, P, O, sep


def local_gain(n, c, occ):
    """sum c_e [h(e) - int E(h(e) - h(e & W_u)) du] as a vector: the bound valid for all covers"""
    N = 1 << n
    full = N - 1
    v = np.zeros(N)
    for F, w in c.items():
        v[F] += w
        for R in range(1, N):
            v[F] -= w * occ[R]
            v[F & (full ^ R)] += w * occ[R]
    # after V is covered W contains e, so the integrand vanishes
    v[0] = 0
    return v


def linear_gain(n, c, occ):
    """the stronger bound for linear covers: sum c_e (1-c_e) int E[ sum_x h(x|W&e) - h(e-W|W&e) ; e not arrived ]"""
    N = 1 << n
    full = N - 1
    v = np.zeros(N)
    for F, w in c.items():
        k = w * (1 - w)
        for R in range(1, N):
            W = full ^ R
            r = R & F
            if not r:
                continue
            for i in range(n):
                if r >> i & 1:
                    v[W & F | 1 << i] += k * occ[R]
                    v[W & F] -= k * occ[R]
            v[F] -= k * occ[R]
            v[W & F] += k * occ[R]
    v[0] = 0
    return v


def kernel():
    t = np.linspace(1e-4, 1 - 1e-4, 4001)
    worst = 0
    for c in np.linspace(0, .995, 200):
        s = 1 - c

        def K(T):
            return (1 - np.exp(-c * T)) / c if c else T
        A = s * t * K(np.minimum(U0, np.log(1 / t) / s))
        B = s * (1 - t) * K(np.log(1 / (1 - t)) / s)
        worst = max(worst, np.max(A / B) / max(1, c / s))
        assert np.all(A <= max(1, c / s) * B * (1 + 1e-9))
    x = np.linspace(0, 1, 1001)
    assert np.all((1 - 2.0 ** (x - 2)) * 2 / (2 - x) >= .75 - 1e-12)
    print("kernel: largest ratio / bound %.6f  PASS" % worst)


def main(seed, n, seconds):
    rng = np.random.default_rng(seed)
    A = polymatroid_rows(n)
    N = 1 << n
    t0 = time.time()
    k = 0
    worst = worst2 = worstr = 0
    nl = 0
    zero = np.eye(N)[0]

    def largest(num, den):
        r = linprog(-num, A_ub=A, b_ub=np.zeros(len(A)), A_eq=[den, zero], b_eq=[1, 0], bounds=(None, None),
                    method="highs")
        assert r.status == 0, r.message
        return -r.fun
    while time.time() - t0 < seconds:
        c = random_cover(rng, n, True)
        G, J, occ, P, O, sep = functionals(n, c)
        big = [v for F, v in c.items() if bin(F).count("1") > 1]
        if not big or max(big) > .97:
            continue
        k += 1
        s = 1 - max(big)
        bound = max(2, 1 / s)
        r = largest(J, G)
        assert r <= bound * (1 + 1e-7)
        worst = max(worst, r / bound)
        worst2 = max(worst2, r if s >= .5 else 0)
        assert largest(linear_gain(n, c, occ), G) <= 1 + 1e-7 and largest(local_gain(n, c, occ), G) <= 1 + 1e-7
        for (i, j), p in sep.items():
            both = sum(v for F, v in c.items() if F >> i & F >> j & 1)
            assert p >= .75 * (1 - both) - 1e-9
        c = random_cover(rng, n, False)                                                      # arbitrary cover
        sg = min(sum(v for F, v in c.items() if F >> i & 1 and not F >> j & 1) for i in range(n) for j in range(n) if i
                 != j)
        if sg < .02:
            continue
        G, J, occ, P, O, sep = functionals(n, c)
        assert largest(local_gain(n, c, occ), G) <= 1 + 1e-7
        worstr = max(worstr, largest(J, G) * sg)
        nl += 1
    print(f"n {n}: {k} linear covers, largest J/G over its bound {worst:.4f}, largest J/G with weights at most 1/2: {worst2:.4f}; "
          f"{nl} arbitrary covers, largest sigma*J/G {worstr:.4f}  PASS", flush=True)


if __name__ == "__main__":
    a = sys.argv[1:]
    if a == ["kernel"]:
        kernel()
    elif a:
        main(int(a[0]), int(a[1]), float(a[2]))
    else:
        kernel()
        for n in (4, 5, 6):
            main(1, n, 12)
        print("ALL PASS")
