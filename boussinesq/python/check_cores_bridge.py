"""Bridge note (not in a paper): monomial rank-one modules of C[d^s, d^t] and simultaneous (s, t)-cores.

Claim tested: a span V of monomials x^beta (beta a finite set, read as the beta-set of a partition lambda) is
invariant under d^s and d^t exactly when lambda is an s-core and a t-core; there are binom(s+t, s)/(s+t) of
them (the rational Catalan number), the largest has size (s^2-1)(t^2-1)/24 and is the semigroup partition
of <s, t>; and for every one of them the central character omega_lambda(h) vanishes for h in <s, t>, which is
the vanishing of the coefficient of (x zeta)^(-h-1) in the Green's function at u = (x, 0, ..., 0) (Paper 0,
remark after Theorem 10.8). These are the C*-fixed rank-one modules, i.e. the homogeneous points of the
Sato Grassmannian whose ring contains d^s and d^t.
Known: the bijection is Keith-Nath (arXiv:1011.1945) Theorem 4 in operator language, the count is Anderson's
(quoted in Armstrong-Hanusa-Jones arXiv:1308.0572 Theorem 2.1), the largest size Olsson-Stanton; the semimodules
index Piontkowski's cells of the compactified Jacobian of y^s = z^t (Gorsky-Mazin arXiv:1105.1151 Theorem 2.8,
arXiv:1204.5448 Section 2.4). The script checks the dictionary; nothing here is new.
Arithmetic: exact integers (Murnaghan-Nakayama). Tested: (3,4), (3,5), (3,7), (4,5), (3,8), (5,6).
"""

from functools import lru_cache
from math import comb, factorial

from sympy.utilities.iterables import partitions


@lru_cache(None)
def chi(lam, mu):
    if not mu:
        return 1 if sum(lam) == 0 else 0
    r, n = mu[0], len(lam)
    beta = [lam[i]+n-1-i for i in range(n)]
    tot = 0
    for b in beta:
        nb = b-r
        if nb < 0 or nb in beta:
            continue
        sign = (-1)**sum(1 for c in beta if nb < c < b)
        newb = sorted([c for c in beta if c != b]+[nb], reverse=True)
        tot += sign*chi(tuple(newb[j]-(n-1-j) for j in range(n)), mu[1:])
    return tot


def hooks(lam):
    conj = [sum(1 for r in lam if r > j) for j in range(lam[0])] if lam else []
    return [lam[i]-j+conj[j]-i-1 for i in range(len(lam)) for j in range(lam[i])]


def dim(lam):
    p = 1
    for h in hooks(lam):
        p *= h
    return factorial(sum(lam))//p


def is_core(lam, h):
    return all(k % h for k in hooks(lam))


for s, t in [(3, 4), (3, 5), (3, 7), (4, 5), (3, 8), (5, 6)]:
    N = (s*s-1)*(t*t-1)//24
    H = {a*s+b*t for a in range(t+N) for b in range(s+N)}
    cores = []
    for n in range(N+1):
        for P in partitions(n):
            lam = tuple(sorted([k for k, v in P.items() for _ in range(v)], reverse=True))
            if is_core(lam, s) and is_core(lam, t):
                cores.append(lam)
    ok = 0
    for lam in cores:
        g = len(lam)
        V = {lam[i]+g-1-i for i in range(g)}
        inv = all(d-h < 0 or d-h in V for d in V for h in (s, t))
        n = sum(lam)
        van = all(chi(lam, (h,)+(1,)*(n-h)) == 0 for h in range(2, n+1) if h in H)
        ok += inv and van
    assert len(cores) == ok == comb(s+t, s)//(s+t) and max(map(sum, cores)) == N, (s, t)
    assert hooks(max(cores, key=sum)) and sorted({lam[i]+len(lam)-1-i for lam in [max(cores, key=sum)] for i in range(
        len(lam))}) == sorted(k for k in range(1, s*t) if k not in H)
    print(f"({s},{t}): {len(cores)} cores = rational Catalan; all invariant, chi = 0 on the semigroup; largest |lambda| = {N}")
print("ALL PASS")
