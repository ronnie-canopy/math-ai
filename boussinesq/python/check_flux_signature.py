"""The form B on plane waves: B(e^{ikx}, e^{ikx}) = -sigma'(k), minus the group velocity (remark after Theorem VII.2.4).

For a formally symmetric H = sum_j h_j d^j with constant coefficients and symbol sigma(k) = sum_j h_j (ik)^j (real for
real k), the Lagrange form of Lemma VII.2.1(ii), B(f, g) = -i sum_j sum_{m<j} (-1)^m f^(j-1-m) (h_j conj g)^(m), gives
on plane waves B(e^{ikx}, e^{ik'x}) = -(sigma(k) - sigma(k'))/(k - k') e^{i(k-k')x}. So,
at a real energy E with simple real roots k_1, ..., k_m of sigma = E, the plane waves are B-orthogonal,
B(e^{ik_j x}, e^{ik_j x}) = -sigma'(k_j), and the other n - m solutions come in pairs e^{zeta x},
e^{-conj(zeta) x} (non-real roots k, conj k of sigma = E) that span planes of signature (1, 1). Hence

    #{j : sigma'(k_j) < 0} - #{j : sigma'(k_j) > 0} = p_+ - p_-   (the signature of B),

which is -sign(leading coefficient of sigma) for odd n and 0 for even n.

Tests (exact, sympy): A. the plane-wave formula from the general formula, n = 2..8, symbolic constant coefficients;
B. the signature of B (from the formula, with random rational coefficients) and the signed count of real roots at
random rational energies (exact real-root isolation), n = 2..8, 30 energies each; C. the pair planes have signature
(1, 1): B(e^{i k x}, e^{i conj(k) x}) != 0 while B vanishes on each of the two exponentials.

Run from python: python check_flux_signature.py   (about 10 s)
"""

import itertools
import random

import sympy as sp

x = sp.Symbol("x", real=True)
random.seed(3)


def b_form(f, g, h):
    """Lemma VII.2.1(ii) with constant coefficients h[j]; g is conjugated (g has real exponent symbols here)."""
    gb = sp.conjugate(g)
    out = 0
    for j, hj in enumerate(h):
        for m in range(j):
            out += (-1) ** m * sp.diff(f, x, j - 1 - m) * sp.diff(hj * gb, x, m)
    return sp.expand(-sp.I * out)


def coeffs_from_symbol(c):
    """h_j with sum_j h_j (i k)^j = sum_j c_j k^j."""
    return [cj / sp.I**j for j, cj in enumerate(c)]


def part_a() -> None:
    kr, kpr = sp.symbols("kr kpr", real=True)
    for n in range(2, 9):
        cs = sp.symbols(f"c0:{n + 1}", real=True)
        h = coeffs_from_symbol(cs)
        sig = sum(c * kr**j for j, c in enumerate(cs))
        val = b_form(sp.exp(sp.I * kr * x), sp.exp(sp.I * kpr * x), h) * sp.exp(-sp.I * (kr - kpr) * x)
        target = -(sig - sig.subs(kr, kpr)) / (kr - kpr)
        assert sp.simplify(sp.expand(val) - sp.expand(sp.cancel(target))) == 0, n
        diag = sp.limit(target, kpr, kr)
        assert sp.simplify(diag + sp.diff(sig, kr)) == 0
    print("A. B(e^{ikx}, e^{ik'x}) = -(sigma(k) - sigma(k'))/(k - k') e^{i(k-k')x}, so B = -sigma'(k) on the diagonal; n = 2..8 (exact)")


def signature(n, h):
    """Signature of the matrix of B on jets: entry (b, a) multiplies f^(a) conj(g^(b))."""
    syms_f = sp.symbols(f"f0:{n}")
    syms_g = sp.symbols(f"g0:{n}")
    out = 0
    for j, hj in enumerate(h):
        for m in range(j):
            for l in range(m + 1):  # Leibniz on (h_j conj g)^(m), h_j constant: only l = m survives
                if l != m:
                    continue
                out += (-1) ** m * syms_f[j - 1 - m] * hj * syms_g[m]
    out = sp.expand(-sp.I * out)
    M = sp.Matrix(n, n, lambda b, a: out.coeff(syms_f[a]).coeff(syms_g[b]))
    assert sp.simplify(M - M.H) == sp.zeros(n, n)
    t = sp.Symbol("t")
    cp = sp.Poly(sp.expand(M.charpoly(t).as_expr()), t)  # real-rooted (M Hermitian): Descartes' rule is exact
    co = [sp.nsimplify(sp.expand(c)) for c in cp.all_coeffs()]
    assert all(sp.im(c) == 0 for c in co) and co[-1] != 0

    def changes(cs):
        sg = [sp.sign(c) for c in cs if c != 0]
        return sum(1 for a, b in itertools.pairwise(sg) if a != b)

    pos = changes(co)
    neg = changes([c * (-1) ** (len(co) - 1 - i) for i, c in enumerate(co)])
    assert pos + neg == n
    return pos, neg


def part_b() -> None:
    for n in range(2, 9):
        # sigma = +-prod (k - a_j) + small terms: many real roots near E = 0
        roots0 = [sp.Rational(random.randint(-20, 20), 4) for _ in range(n)]
        kk = sp.Symbol("kk")
        base = sp.Poly(random.choice((-1, 1)) * sp.prod([kk - a for a in roots0]) / 50, kk).all_coeffs()[::-1]
        c = [sp.Rational(b) + sp.Rational(random.randint(-3, 3), 100) for b in base[:-1]] + [base[-1]]
        h = coeffs_from_symbol(c)
        pos, neg = signature(n, h)
        kr = sp.Symbol("kr", real=True)
        sig = sp.Poly(sum(cj * kr**j for j, cj in enumerate(c)), kr)
        counts = set()
        for i in range(30):
            E = sp.Rational(random.randint(-400, 400),
                            random.randint(1, 7)) if i % 2 else sp.Rational(random.randint(-30, 30), 10)
            roots = sp.Poly(sig - E, kr).real_roots()
            assert len(set(roots)) == len(roots)
            d = sig.diff(kr)
            s = sum(-1 if d.eval(r) > 0 else 1 for r in roots)
            counts.add((len(roots), s))
            assert s == pos - neg, (n, E, s, pos, neg)
        expected = 0 if n % 2 == 0 else -int(sp.sign(c[-1]))
        assert pos - neg == expected
        print(f"B. n = {n}: signature of B = ({pos}, {neg}); at 30 energies (number of real roots, #{{sigma' < 0}} - #{{sigma' > 0}}) "
              f"in {sorted(counts)}: always p_+ - p_- = {pos - neg}")


def part_c() -> None:
    # sigma = k^5 - 5k^3 + 4k
    c = [sp.Integer(0), sp.Integer(4), sp.Integer(0), sp.Integer(-5), sp.Integer(0), sp.Integer(1)]
    h = coeffs_from_symbol(c)
    kr = sp.Symbol("kr")
    E = 40
    roots = sp.Poly(sum(cj * kr**j for j, cj in enumerate(c)) - E, kr).nroots(n=30)
    nonreal = [r for r in roots if abs(sp.im(r)) > 1e-20 and sp.im(r) > 0]
    for r in nonreal:
        u = sp.exp(sp.I * r * x)
        v = sp.exp(sp.I * sp.conjugate(r) * x)
        buu = sp.N(b_form(u, u, h).subs(x, 0), 25)
        bvv = sp.N(b_form(v, v, h).subs(x, 0), 25)
        buv = sp.N(b_form(u, v, h).subs(x, 0), 25)
        assert abs(buu) < 1e-15 and abs(bvv) < 1e-15 and abs(buv) > 1e-3
    print("C. n = 5, sigma = k^5 - 5k^3 + 4k, E = 40: each exponential solution is B-null and pairs with its partner (|B| > 1e-3)")


def main() -> None:
    part_a()
    part_b()
    part_c()
    print("ALL PASS")


if __name__ == "__main__":
    main()
