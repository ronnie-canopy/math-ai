"""Paper 0, the remark after Proposition 11.2: 3n compact ovals with s_* = 0 from Proposition 10.2.

For m' = 3n + 1 the curve of Proposition 10.2, y^3 - 3 z beta gamma y = z beta^3 + z^2 gamma^3 - eps gamma, has
beta monic of degree n and deg gamma <= n - 1, so deg S = 2n, and 3n compact ovals. Adding eta z^(3n+2) gives a
curve of the family m = 3n + 2 with deg S = 2n, that is s_* = 0. For small eta its compact ovals persist, and
Proposition 11.1 allows no more.

Tested, exactly (sympy, rational arithmetic):
A. m = 5, 8, 11 (n = 1, 2, 3) with the pairs of Proposition 10.2 for t_k = k (from check_m_curves.py) and
   eps = 1/100 as there: for the listed eta, the curve is nonsingular (resultants) and has exactly 3n compact ovals.
B. The example y^3 - 21 z (z+6) y = z^5/10^6 + z (z+6)^3 + 343 z^2 - 7/100 (beta = z + 6, gamma = 7).
C. The shift of z that makes the monic T free of z^(m-1) keeps deg S = 2n.
Three oval counters agree: count_ovals of check_m_curves.py (signs of T S at the roots of the discriminant), count
of check_h2_sharp.py (joint isolation of the discriminant and T) and a bisection counter written here (n = 1 only,
for speed). Trap: eta too large destroys ovals. A scan over eta = 10^-k gave all 3n ovals from k = 6, 14, 22
(m = 5, 8, 11) up to the largest k tried (12, 22, 36); at m = 5, eta = 10^-3 gives two. Negative eta needs k >= 10, 20, 34 and is not used.
Runtime about 160 seconds, mostly the resultants for m = 11.
"""

from itertools import pairwise

import sympy as sp
from check_h2_sharp import count
from check_m_curves import count_ovals, nonsingular, rational_curve

z = sp.symbols("z")


def count_bisect(S, T):
    """Independent counter: isolate the real roots of D, refine until T has no root in each interval."""
    D = -4*S**3 - 27*T**2
    assert sp.gcd(D, D.diff(z)).degree() == 0 and sp.gcd(D, T).degree() == 0
    ends = []
    for (a, b), _ in D.intervals():
        a, b = sp.Rational(a), sp.Rational(b)
        while T.count_roots(a, b) > 0:
            mid = (a + b)/2
            a, b = (a, mid) if D.count_roots(a, mid) == 1 else (mid, b)
        ends.append((a, b, sp.sign(T.eval(a))))
    ends.sort()
    # D has no root between the right end of one isolating interval and the left end of the next.
    return sum(1 for (_, b1, s1), (a2, _, s2) in pairwise(ends) if D.eval((b1 + a2)/2) > 0 and s1 == s2)


def oval_count(S, T, bisect=False):
    c = count_ovals(S, T)
    assert count(-S, T) == c
    if bisect:
        assert count_bisect(S, T) == c
    return c


def keeps_sstar(S, T, n):
    m = 3*n + 2
    shift = -T.nth(m - 1)/(m*T.LC())
    assert T.monic().shift(shift).nth(m - 1) == 0 and S.shift(shift).degree() == 2*n


ETA = {1: sp.Rational(1, 10**6), 2: sp.Rational(1, 10**14), 3: sp.Rational(1, 10**22)}


def main():
    eps = sp.Rational(1, 100)
    for n, eta in ETA.items():
        m = 3*n + 2
        s0, t0, beta, gamma = rational_curve(3*n + 1)
        assert beta.degree() == n and beta.LC() == 1 and gamma.degree() <= n - 1
        assert s0.degree() == 2*n
        T = t0 - gamma.mul_ground(eps) + sp.Poly(eta*z**m, z, domain="QQ")
        assert T.degree() == m
        keeps_sstar(s0, T, n)
        assert nonsingular(s0, T)
        c = oval_count(s0, T, bisect=(n == 1))
        print(f"m={m}, eta={eta}: deg S={s0.degree()}, nonsingular, compact ovals={c}", flush=True)
        assert c == 3*n

    S = sp.Poly(-21*z*(z + 6), z, domain="QQ")
    T = sp.Poly(z**5/10**6 + z*(z + 6)**3 + 343*z**2 - sp.Rational(7, 100), z, domain="QQ")
    s0, t0, beta, gamma = rational_curve(4)
    assert beta == sp.Poly(z + 6, z, domain="QQ") and gamma == sp.Poly(7, z, domain="QQ")
    assert S == s0 and T == t0 - gamma.mul_ground(eps) + sp.Poly(z**5/10**6, z, domain="QQ")
    assert nonsingular(S, T) and oval_count(S, T, bisect=True) == 3
    print("m=5 example in the remark: nonsingular, 3 compact ovals (three counters)")
    print("ALL PASS")


if __name__ == "__main__":
    main()
