"""Paper 0, Theorem 10.8 (`thm:weierstrass`): the Green differential on a curve with any Weierstrass semigroup.

Claim tested: Omega(x) = d zeta + sum over gaps k of wp_{1k}(u(x)) du_k, and u_{p-2} = p e_2 - p wp_11, for
rank-one rings that need not have a plane spectral curve, including non-symmetric semigroups and p = 4.

Tested on: rational rings A = {f : f(d) V in V} for spans V of polynomials (the monomial curves of the
semigroups <3,4,5>, <3,5,7>, <3,4> and <4,5,6,7>), at general phases (V moved by the higher flows). There
the holomorphic differentials are exactly kappa^(k-1) d kappa, d Omega_1 = d zeta, and sigma is the Schur
function of the semigroup (Komeda-Matsutani-Previato, arXiv:2207.02690, Theorem 4.9(5): all higher terms
have coefficients of positive degree in the curve coefficients, which vanish on the monomial curve); we use
the Wronskian tau of the moved span, which needs no theta function. f = psi psi^* is computed from the
inverse Wronskian of the p sheets. <3,4> is the plane case of Theorem 7.2; <3,4,5> is the Rueda-Zurro
operator. Control: dropping the top gap term must fail.
Also (remark after Theorem 10.8): at the monomial point u = (x, 0, ..., 0), sigma = s_lambda and Frobenius's
character expansion give wp_11 = |lambda|/x^2 and wp_1k = k^2 omega_lambda(k) x^(-k-1), omega_lambda(k) the central
character of the class sum of k-cycles in S_|lambda| (characters by Murnaghan-Nakayama, coded independently
of sympy); omega_lambda(2) is the sum of the contents and omega_lambda(h) = 0 for h in the semigroup.
Not tested: a smooth non-plane curve with theta functions evaluated numerically.
Arithmetic: exact (sympy); the rational identity is compared at six random rational points (x, t)
per case, in Q(i, sqrt 3), and the coefficient identity symbolically. Run time: see README.
"""

import random

import sympy as sp

x, t, D = sp.symbols("x t D")


def semigroup_gaps(V, p):
    N = max(sp.degree(v, x) for v in V) + p + 2

    def coeffs(f):
        return [sp.Poly(f, x).coeff_monomial(x**k) if f != 0 else 0 for k in range(N)]
    B = sp.Matrix([coeffs(v) for v in V])
    H = [n for n in range(1, N)
         if sp.Matrix.vstack(B, sp.Matrix([coeffs(sp.diff(v, x, n)) for v in V])).rank() == B.rank()]
    S = {0}
    for _ in range(N):
        S |= {a + b for a in S for b in H if a + b < 3*N}
    return [n for n in range(1, 3*N) if n not in S]


def flow(v, ts, degree):
    expo = sum(ts[k-1]*D**k for k in range(1, len(ts)+1))
    ser = sp.Poly(sp.series(sp.exp(expo), D, 0, degree+1).removeO(), D)
    return sp.expand(sum(c*sp.diff(v, x, k) for (k,), c in ser.terms()))


def wronskian(funcs):
    g = len(funcs)
    return sp.Matrix([[sp.diff(f, x, i) for f in funcs] for i in range(g)]).det()


def run(p, V, phase, label):
    g = len(V)
    gaps = semigroup_gaps(V, p)
    assert len(gaps) == g, (gaps, g)
    top = max(sp.degree(v, x) for v in V)
    ts = sp.symbols(f"s1:{max(gaps)+2}")
    at = {ts[k-1]: phase.get(k, 0) for k in range(1, len(ts)+1)}
    at[ts[0]] = 0
    Vt = [flow(v, ts, top) for v in V]            # tau(s) = Wr(e^{sum s_k d^k} V)
    tau = wronskian(Vt)
    V0 = [sp.expand(v.subs(at)) for v in Vt]      # the operator's own span, at phase s
    assert semigroup_gaps(V0, p) == gaps
    Wr0 = wronskian(V0)
    T = sp.Symbol("T")
    # psi = e^{T x} Q(x, T), Q = Wr(V0, e^{Tx}) e^{-Tx} / (Wr0 T^g): no exponentials needed.
    Q = sp.Matrix([[sp.diff(f, x, i) for f in V0] + [T**i] for i in range(g+1)]).det()/(Wr0*T**g)
    jets = [sp.cancel(Q)]
    for _ in range(p-1):
        jets.append(sp.cancel(sp.diff(jets[-1], x) + T*jets[-1]))   # (d + T)^i Q
    om = {3: (-1 + sp.sqrt(3)*sp.I)/2, 4: sp.I}[p]
    wp = {k: sp.cancel(-sp.diff(sp.log(tau), ts[0], ts[k-1]).subs(at)) for k in gaps}
    assert sp.expand(sp.diff(tau, ts[0]) - sp.diff(tau, x)) == 0   # s_1 is a shift of x
    rnd = random.Random(p*10 + g)
    for _ in range(6):   # exact comparison at random rational points (x, t)
        xv, tv = sp.Rational(rnd.randint(2, 40), rnd.randint(1, 9)), sp.Rational(rnd.randint(2, 40), rnd.randint(1, 9))
        M = sp.Matrix([[jets[i].subs({x: xv, T: tv*om**n}) for n in range(p)] for i in range(p)])
        # (1,p) entry of the projector on the sheet zeta = t; the factors e^{T x} cancel.
        f0 = jets[0].subs({x: xv, T: tv})*M.adjugate()[0, p-1]/M.det()
        lhs = f0*p*tv**(p-1)
        rhs = 1 - sum(wp[k].subs(x, xv)*tv**(-k-1) for k in gaps)
        assert sp.simplify(lhs - rhs) == 0, (label, xv, tv)
        control = rhs + wp[max(gaps)].subs(x, xv)*tv**(-max(gaps)-1)
        assert sp.simplify(lhs - control) != 0
    # u_{p-2} of L = W d^p W^{-1} is p (log Wr0)'' = -p wp_11, as (iii) states with e_2 = 0.
    up2 = p*sp.diff(sp.log(Wr0), x, 2)
    assert sp.cancel(up2 + p*wp[1]) == 0
    lead = [up2]
    print(f"{label}: gaps {gaps}, phase {phase}: Omega = d zeta + sum wp_1k du_k exactly; "
          f"u_(p-2) = {sp.factor(lead[0])}; control fails")


def mn_character(lam, mu):
    """chi^lam at cycle type mu, by the Murnaghan-Nakayama rule on beta-numbers."""
    if not mu:
        return 1 if sum(lam) == 0 else 0
    r, n = mu[0], len(lam)
    beta = [lam[i] + n - 1 - i for i in range(n)]
    tot = 0
    for b in beta:
        nb = b - r
        if nb < 0 or nb in beta:
            continue
        sign = (-1)**sum(1 for c in beta if nb < c < b)
        newb = sorted([c for c in beta if c != b] + [nb], reverse=True)
        tot += sign*mn_character(tuple(newb[j] - (n - 1 - j) for j in range(n)), mu[1:])
    return tot


def central_character(lam, k):
    n = sum(lam)
    size = sp.factorial(n)/(sp.factorial(n - k)*k)
    return size*mn_character(lam, (k,) + (1,)*(n - k))/mn_character(lam, (1,)*n)


def characters(p, V):
    """wp_1k at u = (x, 0, ..., 0) from the Wronskian tau against central characters of S_n."""
    gaps = semigroup_gaps(V, p)
    g = len(gaps)
    lam = tuple(sorted((gaps[g-i] - g + i for i in range(1, g+1)), reverse=True))
    n = sum(lam)
    tau = wronskian(V)
    contents = sum(j - i for i, row in enumerate(lam) for j in range(row))
    assert central_character(lam, 2) == contents
    assert sp.cancel(-sp.diff(sp.log(tau), x, 2) - n/x**2) == 0
    for k in range(2, n + 1):
        # d tau / d s_k at s = 0: replace one column v by its k-th derivative (first order of e^{s_k d^k}).
        dtau = sum(wronskian(V[:j] + [sp.diff(V[j], x, k)] + V[j+1:]) for j in range(g))
        wp = sp.cancel(-sp.diff(dtau/tau, x))
        assert sp.cancel(wp - k**2*central_character(lam, k)/x**(k+1)) == 0, (V, k)
        if k not in gaps:
            assert wp == 0 and central_character(lam, k) == 0
    print(f"  gaps {gaps}, lambda {lam}: wp_1k(x,0,...) = k^2 omega_lambda(k) x^(-k-1), k <= {n}")


def main():
    run(3, [x, x**2], {2: sp.Rational(1, 3)}, "<3,4,5> (Rueda-Zurro)")
    run(3, [x, x**2, x**4], {2: sp.Rational(1, 2), 4: sp.Rational(-2, 3)}, "<3,5,7>, non-symmetric")
    run(3, [x, x**2, x**5], {2: 1, 5: sp.Rational(1, 4)}, "<3,4>, plane (Theorem 7.2)")
    run(4, [x, x**2, x**3], {2: sp.Rational(1, 2), 3: sp.Rational(1, 5)}, "<4,5,6,7>, order four")
    print("central characters at the monomial point:")
    for p, V in [(3, [x, x**2]), (3, [x, x**2, x**4]), (3, [x, x**2, x**5]), (4, [x, x**2, x**3]),
                 (3, [x, x**2, x**4, x**5]), (4, [x, x**2, x**3, x**6]), (3, [x, x**2, x**4, x**7]),
                 (5, [x, x**2, x**3, x**4, x**8])]:
        characters(p, V)
    print("ALL PASS")


if __name__ == "__main__":
    main()
