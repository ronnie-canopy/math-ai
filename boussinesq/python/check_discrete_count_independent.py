"""Discrete Green note, Theorem 6.2: an independent count by direct elimination (Claude, 2026-12-21).

For (L psi)_n = psi_{n+1} + b_n psi_n + c_n psi_{n-1} + d_n psi_{n-2} with period N, the germ of
G_0(z) = [(L - z)^-1]_00 = -sum_k (L^k)_00 / z^(k+1) is given by the moments (L^k)_00. Take a random tuple
over GF(32003), impose equal moments for k <= K and prod d != 0 (saturation variable), and count the
solutions by the standard monomials of a Groebner basis. Then the characteristic polynomial of multiplication
by b_1 on the quotient ring tells whether the solutions are simple and separated by b_1.

Expected (Theorem 6.2): binom(2g, g) with g = floor(3(N-1)/2), so 2 for N = 2 and 20 for N = 3;
b_1 separates the solutions for N = 3 but not for N = 2 (reflection keeps b_1 in period two).
No divisor, van Moerbeke-Mumford or theta computation is used, so this is independent of
check_discrete_general.py. One random example per period; it does not establish genericity.
Runtime about 3 minutes (N = 3). Trap: sympy's groebner needs modulus=, not a GF domain, for speed.
"""

import random
from itertools import product

import sympy as sp

PRIME = 32003


def moments(B, C, D, N, K):
    """(L^k)_00 for k = 1..K by sparse propagation of e_0; sites beyond 2K + 2 cannot return in K steps."""
    R = 2 * K + 2
    v, out = {0: sp.Integer(1)}, []
    for _ in range(K):
        w = {}
        for n in range(-R, R + 1):
            t = v.get(n + 1, 0) + B[n % N] * v.get(n, 0) + C[n % N] * v.get(n - 1, 0) + D[n % N] * v.get(n - 2, 0)
            t = sp.expand(t)
            if t != 0:
                w[n] = t
        v = w
        out.append(v.get(0, sp.Integer(0)))
    return out


def count(N, K, seed=1):
    b, c, d = sp.symbols(f"b0:{N}"), sp.symbols(f"c0:{N}"), sp.symbols(f"d0:{N}")
    s = sp.Symbol("s")
    gens = b + c + d + (s,)
    rng = random.Random(seed)
    val = {x: rng.randrange(1, PRIME) for x in b + c + d}
    sym = moments(b, c, d, N, K)
    eqs = [sp.expand(m - (m.subs(val) % PRIME)) for m in sym] + [sp.expand(s * sp.prod(d) - 1)]
    G = sp.groebner(eqs, *gens, modulus=PRIME, order="grevlex")
    lead = [sp.Poly(g, *gens, modulus=PRIME).monoms(order="grevlex")[0] for g in G.exprs]
    bound = [None] * len(gens)
    for m in lead:
        nz = [i for i, e in enumerate(m) if e]
        if len(nz) == 1:
            i = nz[0]
            bound[i] = m[i] if bound[i] is None else min(bound[i], m[i])
    assert None not in bound, "not zero-dimensional"
    std = [e for e in product(*[range(x) for x in bound])
           if not any(all(e[k] >= m[k] for k in range(len(gens))) for m in lead)]
    mon = [sp.prod([g**k for g, k in zip(gens, e, strict=True)]) for e in std]
    M = sp.zeros(len(std))
    for j, m in enumerate(mon):
        _, r = G.reduce(sp.expand(b[1 % N] * m))
        rp = sp.Poly(r, *gens, modulus=PRIME)
        for i, e in enumerate(std):
            M[i, j] = rp.coeff_monomial(e) % PRIME
    x = sp.Symbol("x")
    cp = sp.Poly(M.charpoly(x).as_expr(), x, modulus=PRIME)
    return len(std), sp.gcd(cp, cp.diff()).degree() == 0


def main():
    n2, sep2 = count(2, 10)
    print(f"N=2: {n2} solutions, b_1 separates: {sep2}", flush=True)
    assert n2 == 2 and not sep2
    n3, sep3 = count(3, 14)
    print(f"N=3: {n3} solutions, b_1 separates (all simple): {sep3}", flush=True)
    assert n3 == 20 and sep3
    print("ALL PASS")


if __name__ == "__main__":
    main()
