"""Independent checks (Claude, 2026-12-19) of recovery_1_spectral_curve.tex, written without check_spectral_recovery.py.

A. Sheet entry, Section 4. Build the fifth-order operator B = sum_k (b_k d - b_k'/2) L^k of the stationary KdV pair from
   the Dubrovin variables (mu_1, mu_2, v_1, v_2) by a symbolic derivation, form the 5 x 5 matrix of L acting on the jets
   of solutions of B u = z u at one point, and compare the (1,5) entries of its eigenprojectors with F(eta)/R'(eta)
   (the note's F(-y)/R'(-y), eta = -y). Also checks the eigenvalues against z^2 = -R(eta), B^2 = -R(L) on jets, the
   zero sum of the five entries. For the physical sum of Theorem 2.1 it only confirms that q = 2 sheets decay at
   +infinity for the chosen z (the projector entry is then the sum of their entries by construction, so this part is not
   a test of the theorem).
B. Coefficients H_n of 5f = r^2 sum H_n r^n, Section 4, by Newton iteration of the quintic as a power series (not the
   residue formula of the note), against the note's list H_0..H_6, for symbolic a, b, c, d.
C. The sharpness pairs and the interior pair: agreement orders, the differences 2348 sqrt5 - 5260 and 669/20000, the
   band and gap inequalities.
D. Monodromy groups of R(y) = z^2 computed numerically by following the five roots around every finite branch point
   (not by the discriminant argument): order 10 (D_5) for the Chebyshev quintic, 120 (S_5) for the others.
E. Arithmetic only: the bound of Proposition 3.1 for (p, M) = (5, 2), and the finite ramification sum (p - 1) m from
   Riemann-Hurwitz with the genus (p - 1)(m - 1)/2.

Run from the repository root: python python/check_spectral_recovery_independent.py  (about 30 s).
"""

import cmath
import math

import mpmath as mp
import numpy as np
import sympy as sp
from sympy.combinatorics import Permutation, PermutationGroup

m1, m2, v1, v2, eta, zz = sp.symbols("mu1 mu2 v1 v2 eta z")
uu = sp.symbols("u0:12")


def section_a(av, bv):
    """Sheet entries of the fifth-order member of the stationary KdV pair at one point."""
    def R(e):
        return e**5 + av * e**3 + bv * e

    def Rp(e):
        return 5 * e**4 + 3 * av * e**2 + bv

    def D(expr):
        """The x-derivation: Dubrovin flow on (mu, v) and u_k -> u_{k+1} on jets."""
        out = (sp.diff(expr, m1) * 2 * v1 / (m1 - m2) + sp.diff(expr, m2) * 2 * v2 / (m2 - m1)
               + sp.diff(expr, v1) * (-Rp(m1)) / (m1 - m2) + sp.diff(expr, v2) * (-Rp(m2)) / (m2 - m1))
        for k in range(len(uu) - 1):
            out += sp.diff(expr, uu[k]) * uu[k + 1]
        return out

    c, d = m1 + m2, m1 * m2
    V = -2 * c

    def Lop(w):
        return -D(D(w)) + V * w
    b = {2: sp.Integer(1), 1: -c, 0: d}
    # B u = sum_k (b_k d - b_k'/2) L^k u
    Lk = [uu[0]]
    for _ in range(2):
        Lk.append(sp.expand(Lop(Lk[-1])))
    Bu = sum(b[k] * D(Lk[k]) - D(b[k]) / 2 * Lk[k] for k in range(3))
    Bu = sp.together(sp.expand(Bu))
    num, den = sp.fraction(Bu)
    # monic in u5
    lead = sp.Poly(num, uu[5]).coeff_monomial(uu[5])
    assert sp.simplify(lead / den - 1) == 0
    # numeric state: mu1 in (-u,0), mu2 in (u,v); v_j = +- sqrt(-R(mu_j))
    roots = sorted(complex(r).real for r in sp.Poly(eta**5 + av * eta**3 + bv * eta, eta).nroots())
    uval, vval = roots[3], roots[4]
    mu1v, mu2v = -0.37 * uval, uval + 0.41 * (vval - uval)
    v1v, v2v = math.sqrt(-float(R(mu1v))), -math.sqrt(-float(R(mu2v)))
    state = {m1: mu1v, m2: mu2v, v1: v1v, v2: v2v}
    z = sp.Symbol("z")
    u5 = sp.solve(sp.Eq(Bu, z * uu[0]), uu[5])[0]

    def reduce(expr):
        """Replace u5, u6, ... using B u = z u and its derivatives."""
        e = sp.expand(expr)
        subs = {uu[5]: u5}
        u6 = D(u5).subs(subs)
        subs[uu[6]] = u6
        u7 = D(u6).subs(subs)
        subs[uu[7]] = u7
        for k in (7, 6, 5):
            e = e.subs(uu[k], subs[uu[k]])
        return e

    rows = []
    w = Lop(uu[0])
    for _ in range(5):
        rows.append(reduce(w))
        w = D(w)
    zval = sp.Float(37.0) * sp.exp(sp.I * sp.Rational(3, 10))
    J = np.zeros((5, 5), dtype=complex)
    for i, row in enumerate(rows):
        rnum = sp.expand(row.subs(state).subs(z, zval))
        for k in range(5):
            J[i, k] = complex(sp.N(rnum.coeff(uu[k])))
    # rows of J give (L u)^{(i)} in terms of the jet (u0..u4): J acts on jets by jet -> J jet
    ev, vecs = np.linalg.eig(J)
    inv = np.linalg.inv(vecs)
    zc = complex(zval)

    def F(e):
        return e**2 - (mu1v + mu2v) * e + mu1v * mu2v
    worst = 0.0
    entries = []
    for j in range(5):
        e = ev[j]
        assert abs(zc**2 + complex(R(e))) < 1e-7 * abs(zc) ** 2, (zc**2, -complex(R(e)))
        proj15 = vecs[0, j] * inv[j, 4]
        formula = F(e) / complex(Rp(e))
        worst = max(worst, abs(proj15 - formula) / abs(formula))
        entries.append((e, proj15))
    assert worst < 1e-8, worst
    total = sum(p for _, p in entries)
    assert abs(total) < 1e-10, total
    # physical sum: decaying at +inf means Re(lambda) < 0 for the solution u ~ exp(lambda x), lambda ~ zeta omega^j.
    # Use the jet eigenvalues of d/dx at high energy: the B-eigenfunctions behave like exp(zeta_j x) with zeta_j^5 = z.
    zeta_all = [zc ** 0.2 * cmath.exp(2j * math.pi * k / 5) for k in range(5)]
    # match each sheet (eigenvalue eta of L, eta ~ -zeta^2 since -L has eigenvalue y ~ zeta^2) to its zeta

    def decays(e):
        k = min(range(5), key=lambda k: abs(-zeta_all[k] ** 2 - e))
        return zeta_all[k].real < 0

    decaying = [p for e, p in entries if decays(e)]
    # projector onto N_+ from the actual eigenvectors: N_+ = span of eigenvectors with Re(zeta) < 0
    idx = [j for j in range(5) if decays(ev[j])]
    Pplus = sum(np.outer(vecs[:, j], inv[j, :]) for j in idx)
    assert len(idx) in (2, 3) and abs(Pplus[0, 4] - sum(decaying)) < 1e-12
    return worst, len(idx)


def series_H(order=9):
    """5 f = r^2 sum H_n r^n from y(r) with R(y) = r^-5 by Newton iteration in Q[a,b,c,d][[r]]."""
    a, b, c, d, r = sp.symbols("a b c d r")
    # X = 1/y satisfies X^5 = r^5 (1 + a X^2 + b X^4); write X = r w, so w^5 = 1 + a r^2 w^2 + b r^4 w^4, w(0) = 1
    W = sp.Symbol("W")
    g = W**5 - 1 - a * r**2 * W**2 - b * r**4 * W**4
    gW = sp.diff(g, W)
    w = sp.Integer(1)
    for _ in range(5):
        w = sp.expand(sp.series(w - (g / gW).subs(W, w), r, 0, order + 2).removeO())
    assert sp.expand(sp.series(g.subs(W, w), r, 0, order + 2).removeO()) == 0
    X = sp.expand(r * w)
    yinv = X
    f5 = sp.series(5 * (1 + c * yinv + d * yinv**2) * yinv**2 / (5 + 3 * a * yinv**2 + b * yinv**4), r, 0, order + 3)
    f5 = sp.expand(f5.removeO())
    H = [sp.simplify(f5.coeff(r, n + 2)) for n in range(order + 1)]
    h = d - a / 5
    k = sp.expand((b - a**2 / 5 + a * h) / 5)
    ref = [1, c, h, 0, k, c * (h**2 + 2 * k - d**2), (a**3 + 15 * h * a**2 - 75 * (h**2 + k) * a + 375 * h * k) / 125]
    for n, val in enumerate(ref):
        assert sp.simplify(H[n] - val) == 0, n
    return H, (a, b, c, d)


def section_c(H, sym):
    a, b, c, d = sym
    s = sp.sqrt(5)

    def jets(av, bv, cv, dv):
        return [sp.nsimplify(sp.radsimp(sp.expand(x.subs({a: av, b: bv, c: cv, d: dv})))) for x in H[:8]]

    p1 = (sp.Integer(-5), (s - 5) / 2)
    p2 = (20 * s - 55, (9 * s - 25) / 2)
    J = []
    for av, dv in (p1, p2):
        bv = sp.expand(dv * (av - dv))
        assert 0 < -dv.evalf() < (dv - av).evalf()
        J.append(jets(av, bv, 0, dv))
    for n in range(6):
        assert sp.simplify(J[0][n] - J[1][n]) == 0, n
    diff6 = sp.radsimp(J[1][6] - J[0][6])
    assert sp.simplify(diff6 - (2348 * s - 5260)) == 0, diff6
    J2 = []
    for av, bv, dv in ((-5, 5, sp.Rational(-9, 8)),
                       (sp.Rational(-49, 10), sp.Rational(9629, 2000), sp.Rational(-221, 200))):
        cv = sp.Rational(3, 4)
        rts = sorted(float(t) for t in sp.Poly(eta**5 + av * eta**3 + bv * eta, eta).nroots())
        uq, vq = rts[3], rts[4]
        mus = sorted(float(t) for t in sp.Poly(eta**2 - cv * eta + dv, eta).nroots())
        assert -uq < mus[0] < 0 < uq < mus[1] < vq
        J2.append(jets(av, bv, cv, dv))
    assert all(sp.simplify(J2[0][n] - J2[1][n]) == 0 for n in range(5))
    assert sp.simplify(J2[1][5] - J2[0][5] - sp.Rational(669, 20000)) == 0
    return float(diff6)


def monodromy_order(av, bv):
    """Order of the monodromy group of R(y) = z^2 over the z-line, by numerical root tracking."""
    mp.mp.dps = 30
    Rpoly = [1, 0, av, 0, bv, 0]
    crit = [complex(t) for t in np.roots([5, 0, 3 * av, 0, bv])]
    values = [np.polyval(Rpoly, t) for t in crit]
    branch = []
    for val in values:
        r0 = cmath.sqrt(val)
        for cand in (r0, -r0):
            if all(abs(cand - x) > 1e-6 for x in branch):
                branch.append(cand)
    base = complex(0.123, 3.7 + max(abs(x) for x in branch))
    gens = []

    def roots_at(zv):
        return np.roots([1, 0, av, 0, bv, -zv * zv])

    def follow(path):
        cur = roots_at(path[0])
        start = cur.copy()
        for zv in path[1:]:
            new = roots_at(zv)
            order = []
            for x in cur:
                j = int(np.argmin(abs(new - x)))
                order.append(new[j])
            cur = np.array(order)
        perm = [int(np.argmin(abs(start - x))) for x in cur]
        assert sorted(perm) == list(range(5))
        return perm

    rad = 0.5 * min(abs(x - y) for x in branch for y in branch if x != y)
    for bp in branch:
        n = 4000
        # go from base to near bp, circle it, come back (straight segments avoid other branch points generically)
        approach = [base + (bp + rad - base) * t / n for t in range(n + 1)]
        circle = [bp + rad * cmath.exp(2j * math.pi * t / n) for t in range(n + 1)]
        path = approach + circle + approach[::-1]
        gens.append(Permutation(follow(path)))
    G = PermutationGroup(gens)
    return G.order()


def section_e():
    p, M = 5, 2
    s = p - 1
    D = s * M
    K = s + p * (2 * D - s) if p % 2 else s + p * (p - 1) ** 2 * (4 * D - s)
    assert K == 64
    for pp in range(2, 8):
        for mm in range(2, 12):
            if math.gcd(pp, mm) != 1:
                continue
            g = (pp - 1) * (mm - 1) // 2
            # Riemann-Hurwitz: 2g - 2 = -2p + (p - 1) [infinity] + finite sum
            finite = 2 * g - 2 + 2 * pp - (pp - 1)
            assert finite == (pp - 1) * mm
    return K


def main():
    worst, q = section_a(-5, 5)
    print(f"A. sheet entry F(eta)/R'(eta) vs eigenprojector (1,5) entry, Chebyshev quintic: max rel. error {worst:.1e}; physical sum over {q} sheets OK")
    worst2, q2 = section_a(-7, 9)
    print(f"   second quintic (a,b) = (-7,9): max rel. error {worst2:.1e}; physical sum over {q2} sheets OK")
    H, sym = series_H()
    print("B. H_0..H_6 from Newton iteration agree with the note's list")
    d6 = section_c(H, sym)
    print(f"C. sharp pair agrees through H_5 (t^15), H_6 difference 2348 sqrt5 - 5260 = {d6:.6f}; interior pair through H_4, H_5 difference 669/20000")
    o1 = monodromy_order(-5, 5)
    o2 = monodromy_order(float(20 * math.sqrt(5) - 55),
                         float(((9 * math.sqrt(5) - 25) / 2) * (20 * math.sqrt(5) - 55 - (9 * math.sqrt(5) - 25) / 2)))
    o3 = monodromy_order(-4.9, 9629 / 2000)
    print(f"D. monodromy group orders: Chebyshev quintic {o1}, second sharp quintic {o2}, second interior quintic {o3}")
    assert (o1, o2, o3) == (10, 120, 120)
    K = section_e()
    print(f"E. Proposition 3.1 bound for (p, M) = (5, 2): K = {K}; finite ramification sum (p-1)m confirmed for coprime p < 8, m < 12")
    print("ALL PASS")


if __name__ == "__main__":
    main()
