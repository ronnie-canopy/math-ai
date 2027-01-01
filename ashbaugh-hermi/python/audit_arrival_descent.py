"""Claude. Checks for notes/arrival-descent.md: linear programs over ALL submodular functions, random exact covers.
Usage: audit_arrival_descent.py [seed n seconds]"""
import os
import sys
import time

import numpy as np
from scipy.optimize import linprog

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from audit_arrival_cuts import polymatroid_rows, random_cover


def occupation(n, c):
    """occ[R] = expected time during which R is exactly the uncovered set, R nonempty"""
    N = 1 << n
    Q = np.zeros((N, N))
    for R in range(1, N):
        for F, v in c.items():
            Q[R, R] -= v
            Q[R, R & ~F] += v
    e = np.zeros(N - 1)
    e[-1] = -1
    occ = np.zeros(N)
    occ[1:] = np.linalg.solve(Q[1:, 1:].T, e)
    return occ


def main(seed, n, seconds):
    rng = np.random.default_rng(seed)
    A = polymatroid_rows(n)
    N = 1 << n
    V = N - 1
    t0 = time.time()
    unit = np.eye(N)
    tol = 1e-7
    count = 0
    tight = dict(step=-9., gamma=0., local=0., pair=0., cut=0.)

    def largest(num, den):
        num = num.copy()
        den = den.copy()
        num[0] = den[0] = 0
        r = linprog(-num, A_ub=A, b_ub=np.zeros(len(A)), A_eq=[den, unit[0]], b_eq=[1, 0], bounds=(None, None),
                    method="highs")
        assert r.status == 0, r.message
        return -r.fun

    while time.time() - t0 < seconds:
        c = random_cover(rng, n, False)
        sg = {(i, j): sum(v for F, v in c.items() if F >> i & 1 and not F >> j & 1) for i in range(n) for j in range(n)
              if i != j}
        s = min(sg.values())
        if s < .05:
            continue
        occ = occupation(n, c)
        states = [(V ^ R, occ[R]) for R in range(1, N) if occ[R] > 1e-15]
        # Exp(1) covering times
        assert all(abs(sum(p for W, p in states if not W >> i & 1) - 1) < 1e-8 for i in range(n))
        # survival of a pair
        for (i, j), z in sg.items():
            both = sum(v for F, v in c.items() if F >> i & F >> j & 1)
            assert abs(both * sum(p for W, p in states if not W >> i & 1 and not W >> j & 1) - (1 - z) / (1 + z)) < 1e-8
        G = -unit[V] + sum(v * unit[F] for F, v in c.items())

        def gam(S, U):
            # Gamma_S(h(.|U))
            return unit[S | U] - unit[U] - sum(p * (unit[S | U] - unit[S & W | U]) for W, p in states)
        g0 = gam(V, 0)
        # chain rule h(V) = int sum c_e E h(e|W_v) dv is an identity
        assert np.abs((unit[V] - unit[0] - sum(p * v * (unit[F | W] - unit[W]) for W, p in states
                                               for F, v in c.items()))[1:]).max() < 1e-7
        r = largest(sum(v * gam(F, 0) for F, v in c.items()), G)
        assert r <= 1 + tol
        tight["local"] = max(tight["local"], r)
        # Lemma 2, against G because Gamma may vanish
        r = largest(sum(p * v * gam(F, W) for W, p in states for F, v in c.items()) - g0, G)
        assert r <= tol
        tight["gamma"] = max(tight["gamma"], r)
        for Z in rng.choice(np.arange(1, V), 4, replace=False):
            Z = int(Z)
            r = largest(unit[Z] - g0
                        - sum(p * v * (unit[F & Z | W] - unit[W]) for W, p in states for F, v in c.items()), G)
            assert r <= tol
            tight["step"] = max(tight["step"], r)                                    # Lemma 1
            # Theorem, every cut
            r = largest(unit[Z] + unit[V ^ Z] - unit[V], G)
            split = [(i, j) for i in range(n) for j in range(n) if Z >> i & 1 and not Z >> j & 1]

            def weight(F):
                return [(1 + sg[q]) / sg[q] * ((1 - sg[q]) / (1 + sg[q])) ** np.arange(200) for q in split
                        if F >> q[0] & F >> q[1] & 1]
            inside = [np.sum(weight(F), axis=0) if weight(F) else np.zeros(200) for F in c]
            bound = min(1 + 2 * k + max(w[k] for w in inside) for k in range(200))
            assert r <= bound * (1 + tol)
            tight["cut"] = max(tight["cut"], r * s)
        i, j = rng.choice(n, 2, replace=False)
        K = int(rng.integers(N)) & ~(1 << int(i) | 1 << int(j))
        a, b = 1 << int(i), 1 << int(j)
        r = largest(unit[K | a] + unit[K | b] - unit[K | a | b] - unit[K], G) * sg[i, j]
        assert r <= 1 + tol
        z = sg[i, j]
        r = largest(z / (1 + z) * (unit[K | a] + unit[K | b] - unit[K | a | b] - unit[K]) - g0, G)
        assert r <= tol   # Lemma 3
        tight["pair"] = max(tight["pair"], r)
        count += 1
    print(f"n {n} seed {seed}: {count} covers; largest sigma*I(Z)/G over the cuts tried {tight['cut']:.4f}; "
          f"local gain/G {tight['local']:.3f}; Lemmas 1, 2, 3 excess {tight['step']:.0e} {tight['gamma']:.0e} {tight['pair']:.0e}  PASS", flush=True)


if __name__ == "__main__":
    a = sys.argv[1:]
    if a:
        main(int(a[0]), int(a[1]), float(a[2]))
    else:
        for n in (3, 4, 5):
            main(1, n, 12)
        print("ALL PASS")
