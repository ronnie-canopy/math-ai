"""Checks for the comment on the reality conjectures of Bernatska and Skrypnyk (notes/bernatska-skrypnyk-comment.tex).

Curves w^3 = P(z) w + Q(z), that is y^3 + S y = T with S = -P, T = Q (Paper 0 notation), m = 3N + 1, genus g = 3N.
Bernatska and Skrypnyk (J. Math. Phys. 67 (2026) 053502, (55)) take the coefficient h_2 of z^(2N) w to be zero.

A. (exact) Oval counts: their first curve V_8R (r = 1), their second curve V_2R6C (r = 2), and the example
   w^3 = (6z^2 + 3) w + z^4 + 9z^2 + 1 of Paper 0, Section 10 (h_2 = 6, r = 4 = g + 1). r = compact ovals + 1.
B. (exact, symbolic) The counting step of Proposition 3 of the comment: for deg S = d and T monic of degree 3N + 1,
   W = 2 T' S - 3 T S' has degree 3N + d with leading coefficient (6N + 2 - 3d) s_d != 0; the bound
   floor((3N + d + floor(d/2) + 1) / 2) on compact ovals is <= 3N - 1 for d <= 2N - 1 (h_2 = 0) and equals 3N for
   d = 2N, for N <= 30.
C. (exact) The bound is attained for N = 1: an explicit nonsingular curve with h_2 = 0 and two compact ovals (r = 3 = g),
   found by a small integer search. Independently certify the printed polynomial by Sturm variations and rational
   sign brackets, so changing the search order cannot silently change the example being tested.
D. (numerical) A random hill-climbing search over N = 1 curves never finds more than two compact ovals with h_2 = 0 and
   finds three with h_2 free (consistency, not proof).
E. (exact) The count in journal Conjecture 3 on their example (80): the classes of e_1 and e_3 in F_2^3 / H F_2^3, with
   H = 2 Re tau mod 2 read from (80), coincide and are nonzero, so the shifts by (1/2) omega_1 and (1/2) omega_3 generate
   2 = 2^1 translates, not 2^2.
Run from inside checks/. About 20 s.
"""

import itertools

import numpy as np
import sympy as sp
from check_m_curves import count_ovals, nonsingular, z


def poly(expr: sp.Expr) -> sp.Poly:
    return sp.Poly(sp.expand(expr), z)


def r_of(p_expr: sp.Expr, q_expr: sp.Expr) -> int:
    """Number of real components of w^3 = P w + Q, exactly (compact ovals plus the branch through infinity)."""
    s, t = poly(-p_expr), poly(q_expr)
    assert nonsingular(s_poly=s, t_poly=t)
    return count_ovals(s_poly=s, t_poly=t) + 1


def part_a() -> None:
    v8r = r_of(8 * z + 238, z**4 - 192 * z**2 - 836 * z + 680)
    v2r6c = r_of(8 * z + 238, z**4 - 75 * z**2 - 175 * z + 680)
    example = r_of(6 * z**2 + 3, z**4 + 9 * z**2 + 1)
    assert (v8r, v2r6c, example) == (1, 2, 4)
    print(f"A. r = {v8r} for V_8R, r = {v2r6c} for V_2R6C, r = {example} = g + 1 for w^3 = (6z^2+3)w + z^4+9z^2+1 (exact)")


def part_b() -> None:
    for n in range(1, 31):
        for d in range(2 * n + 1):
            sc = sp.symbols(f"s0:{d + 1}")
            tc = sp.symbols(f"t0:{3 * n}")
            s = sum(sc[k] * z**k for k in range(d + 1))
            t = z ** (3 * n + 1) + sum(tc[k] * z**k for k in range(3 * n))
            if n <= 3:
                w = sp.Poly(sp.expand(2 * sp.diff(t, z) * s - 3 * t * sp.diff(s, z)), z)
                assert w.degree() == 3 * n + d and sp.simplify(w.LC() - (6 * n + 2 - 3 * d) * sc[d]) == 0
            assert 6 * n + 2 - 3 * d != 0
            bound = (3 * n + d + d // 2 + 1) // 2
            assert bound <= (3 * n - 1 if d <= 2 * n - 1 else 3 * n)
            if d == 2 * n:
                assert bound == 3 * n
    print("B. deg W = 3N + d, leading coefficient (6N + 2 - 3d) s_d (symbolic, N <= 3); "
          "bound <= 3N - 1 if h_2 = 0, = 3N otherwise (N <= 30)")


def float_count(s: np.ndarray, t: np.ndarray) -> int:
    disc = np.polynomial.polynomial.polysub(-4 * np.polynomial.polynomial.polypow(s, 3),
                                            27 * np.polynomial.polynomial.polypow(t, 2))
    roots = np.roots(disc[::-1])
    re = np.sort(roots[np.abs(roots.imag) < 1e-9 * (1 + np.abs(roots.real))].real)
    if len(re) % 2:
        return -1
    st = np.polynomial.polynomial.polymul(s, t)
    vals = np.sign(np.polynomial.polynomial.polyval(re, st))
    return int(sum(a == b != 0 for a, b in zip(vals[::2], vals[1::2], strict=True)))


def printed_example() -> None:
    t = (z**2 - 1) * (z**2 - 2)
    disc = poly(4 * (2 - z)**3 - 27 * t**2)
    assert disc.gcd(disc.diff()).degree() == 0
    seq = disc.sturm()

    def variations_at_infinity(side: int) -> int:
        signs = [sp.sign(p.LC()) * side**p.degree() for p in seq]
        return sum(a != b for a, b in itertools.pairwise(signs))

    assert variations_at_infinity(-1) - variations_at_infinity(1) == 4
    half = sp.Rational(1, 2)
    for lo, hi in [(-2, -3 * half), (-half, 0), (half, 1), (sp.Rational(10, 7), 3 * half)]:
        assert disc.eval(lo) * disc.eval(hi) < 0
        # T is positive on each open bracket. The endpoint 1 is not a root of D.
        assert hi <= -sp.sqrt(2) or -1 <= lo < hi <= 1 or sp.sqrt(2) <= lo
    print("Printed example: squarefree D, four real roots by Sturm, T positive at each fold")


def part_c() -> tuple:
    cands = []
    for a, b, c, d, e in itertools.product(range(-4, 5), range(-4, 5), range(-6, 7), range(-4, 5), range(-4, 5)):
        if a == 0:
            continue
        if float_count(np.array([-b, -a], float), np.array([e, d, c, 0, 1], float)) == 2:
            cands.append((abs(a) + abs(b) + abs(c) + abs(d) + abs(e), (a, b, c, d, e)))
    for _, (a, b, c, d, e) in sorted(cands):
        s, t = poly(-(a * z + b)), poly(z**4 + c * z**2 + d * z + e)
        if sp.gcd(s, t).degree() > 0 or sp.gcd(s * t, s.diff(z)).degree() > 0:
            continue
        if not nonsingular(s_poly=s, t_poly=t):
            continue
        disc = poly(-4 * s.as_expr() ** 3 - 27 * t.as_expr() ** 2)
        if sp.gcd(disc, disc.diff(z)).degree() > 0:
            continue
        if count_ovals(s_poly=s, t_poly=t) == 2:
            print(f"C. w^3 = ({a}z + {b}) w + z^4 + {c}z^2 + {d}z + {e}: h_2 = 0, nonsingular, 2 compact ovals, r = 3 = g (exact)")
            return a, b, c, d, e
    raise AssertionError("no example found")


def part_d() -> None:
    rng = np.random.default_rng(7)

    def search(h2zero: bool, trials: int = 300, hill: int = 200) -> int:
        best = 0
        for _ in range(trials):
            scale = rng.choice([0.3, 1, 3, 10])
            s = rng.normal(size=2 if h2zero else 3) * scale
            t = np.zeros(5)
            t[4], t[:3] = 1, rng.normal(size=3) * scale
            cnt = float_count(s, t)
            for _ in range(hill):
                s2 = s + rng.normal(size=s.shape) * 0.2 * (1 + abs(s))
                t2 = t.copy()
                t2[:3] += rng.normal(size=3) * 0.2 * (1 + abs(t[:3]))
                c2 = float_count(s2, t2)
                if c2 >= cnt:
                    s, t, cnt = s2, t2, c2
            best = max(best, cnt)
        return best

    free, zero = search(h2zero=False), search(h2zero=True)
    assert free == 3 and zero == 2
    print(f"D. random search, N = 1: max compact ovals {free} with h_2 free, {zero} with h_2 = 0 (floating point)")


def part_e() -> None:
    # (80): Im omega'_j = sum_k c_jk Im (1/2) omega_k with c = rows below; H = 2 Re tau mod 2 has these as columns.
    c = sp.Matrix([[-1, 1, -1], [1, 0, -1], [-1, -1, -1]])
    h = c.T.applyfunc(lambda a: a % 2)
    span = {tuple(int(v) % 2 for v in h * sp.Matrix(bits)) for bits in itertools.product((0, 1), repeat=3)}
    e1, e3 = (1, 0, 0), (0, 0, 1)
    diff = tuple((a - b) % 2 for a, b in zip(e1, e3, strict=True))
    assert diff in span and e1 not in span and len(span) == 4
    print("E. (80): [e_1] = [e_3] != 0 in F_2^3 / H F_2^3 (image of order 4, quotient of order 2): 2 translates")


def main() -> None:
    part_a()
    part_b()
    printed_example()
    part_c()
    part_d()
    part_e()
    print("ALL PASS")


if __name__ == "__main__":
    main()
