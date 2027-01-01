"""Exact checks for recovery_1_spectral_curve.tex.

Compare the coefficient residue calculation with formal inversion of the
quintic over Q(sqrt(5)). Include turning points, where division by the sum
of the two gap coordinates would discard the extremal pair. Check the
oriented-chord argument independently by finite permutation enumeration.
"""

from itertools import permutations
from math import factorial

import sympy as sp

a, b, c, d, x, y, z = sp.symbols("a b c d x y z")
h, k = sp.symbols("h k")


def coefficient(n):
    exponent = sp.Rational(n-3, 5)
    terms = sum(sp.binomial(exponent, j)*(a*x**2+b*x**4)**j for j in range(n//2+1))
    return sp.expand((1+c*x+d*x**2)*terms).coeff(x, n)


def formulas():
    jet = [coefficient(n) for n in range(7)]
    assert jet[:4] == [1, c, d-a/5, 0]
    assert sp.expand(5*jet[4] - (b-a**2/5+a*jet[2])) == 0
    assert sp.expand(jet[5]-c*(jet[2]**2+2*jet[4]-d**2)) == 0
    last = 125*jet[6].subs({d: h+a/5, b: 5*k+a**2/5-a*h})
    assert sp.expand(last - (a**3+15*h*a**2-75*(h**2+k)*a+375*h*k)) == 0
    boundary = jet[4].subs(b, d*(a-d)).subs(d, h+a/5)
    assert sp.expand(125*boundary + 25*h**2-40*h*a+a**2) == 0
    other = 40*h-a
    delta = sp.cancel((last-last.subs(a, other))/(a-other))
    assert sp.expand((delta-2100*h**2+200*k).subs(k, boundary)) == 0
    return jet


def truncate(poly):
    return sum(sp.expand(poly).coeff(x, i)*x**i for i in range(7))


def direct(aa, bb, cc, dd):
    # x=t^2. Y=xy, solve Y^5+a*x^2*Y^3+b*x^4*Y=1, starting at Y=1.
    def power(arg, n):
        out = 1
        for _ in range(n):
            out = truncate(out*arg)
        return out

    root = sp.S.One
    for j in range(1, 7):
        error = sp.expand(power(root, 5)+aa*x**2*power(root, 3)+bb*x**4*root-1)
        root -= sp.expand(error.coeff(x, j)/5)*x**j
    assert truncate(power(root, 5)+aa*x**2*power(root, 3)+bb*x**4*root-1) == 0
    rhs = 5*(power(root, 2)+cc*x*root+dd*x**2)
    den = 5*power(root, 4)+3*aa*x**2*power(root, 2)+bb*x**4
    out = sp.S.Zero
    for j in range(7):
        out += sp.expand(rhs-out*den).coeff(x, j)*x**j/5
    assert truncate(rhs-out*den) == 0
    return [sp.expand(out).coeff(x, i) for i in range(7)]


def real_quintics():
    reference = formulas()
    r = sp.sqrt(5)
    jets = []
    for aa, dd in [(-5, (r-5)/2), (20*r-55, (9*r-25)/2)]:
        assert 0 < -dd < dd-aa
        bb = sp.expand(dd*(aa-dd))
        assert (sp.expand(aa**2-5*bb) == 0) == (aa == -5)
        disc = sp.Poly(sp.discriminant(y**5+aa*y**3+bb*y-z**2, y), z, extension=r)
        assert disc.is_sqf == (aa != -5)
        jet = direct(aa, bb, 0, dd)
        assert jet == [sp.expand(term.subs({a: aa, b: bb, c: 0, d: dd})) for term in reference]
        jets.append(jet)
    assert jets[0][:6] == jets[1][:6]
    gap = sp.expand(jets[1][6]-jets[0][6])
    assert gap != 0
    # Every power multiplier in a five-sheet adjacent sum is nonzero.
    for j in range(5):
        assert sp.gcd(1+x**j, sp.cyclotomic_poly(5, x)) == 1
    print(f"Distinct groups agree through t^15. Difference at t^16 for 5f = {gap}")

    # Sharpness even for strictly interior observations.
    interior = []
    for aa, bb, dd in [(sp.Integer(-5), sp.Integer(5), sp.Rational(-9, 8)),
                       (sp.Rational(-49, 10), sp.Rational(9629, 2000), sp.Rational(-221, 200))]:
        cc = sp.Rational(3, 4)
        u2, v2 = sorted(sp.solve(y**2+aa*y+bb, y))
        mu1, mu2 = sorted(sp.solve(y**2-cc*y+dd, y))
        assert mu1 < 0 < mu2 and 0 < mu1**2 < u2 < mu2**2 < v2
        assert sp.Poly(sp.discriminant(y**5+aa*y**3+bb*y-z**2, y), z).is_sqf == (aa != -5)
        interior.append(direct(aa, bb, cc, dd))
    assert interior[0][:5] == interior[1][:5]
    assert interior[1][5]-interior[0][5] == sp.Rational(669, 20000)
    print("Interior observations first differ at t^14 by 669/20000 for 5f")

    # An interior point of both earlier examples, and a boundary with d=0.
    for bb in [4, 5]:
        for mu in [sp.Rational(-3, 4), 0]:
            cc, dd = mu+sp.Rational(3, 2), mu*sp.Rational(3, 2)
            jet = direct(-5, bb, cc, dd)
            assert jet[1] == cc
            recovered_d = -sp.sqrt(jet[2]**2+2*jet[4]-jet[5]/jet[1])
            recovered_a = 5*(recovered_d-jet[2])
            assert (recovered_d, recovered_a) == (dd, -5)
            assert 5*jet[4]+recovered_a**2/5-recovered_a*jet[2] == bb


def chord_test(p):
    # Compute equality of directed chords in the exact cyclotomic field.
    q = p//2
    phi = sp.cyclotomic_poly(p, x)
    chords = {(i, j): sp.rem(x**i-x**j, phi, x) for i, j in permutations(range(p), 2)}
    by_value = {}
    for edge, value in chords.items():
        by_value.setdefault(value, set()).add(edge)
    for (i, j), value in chords.items():
        assert by_value[value] == {(i, j), ((j+q) % p, (i+q) % p)}

    # Fix sigma. Any competing image of 0 must match the chords from
    # 0 to both +-s for the same permutation tau. Test every s.
    for sigma in permutations(range(p)):
        for step in range(1, q+1):
            candidates = None
            for j in {step, -step % p}:
                possible = {u for u, _ in by_value[chords[sigma[0], sigma[j]]]}
                candidates = possible if candidates is None else candidates & possible
            if step < q or all((sigma[i]+q) % p == sigma[i+q] for i in range(q)):
                assert candidates == {sigma[0]}
    print(f"p={p}: exact directed chords and {factorial(p)} permutations")


def invisible_forms():
    # A smooth quartic over an elliptic quotient, with the parameter
    # multiplying a holomorphic pullback. Both half sums are unchanged.
    u, v, w, lam = sp.symbols("u v w lam")
    p = (y**2-2)**2-z**3-1
    assert list(sp.groebner([p, sp.diff(p, y), sp.diff(p, z)], y, z)) == [1]
    f = (y**2+lam*y)/sp.diff(p, y)
    assert sp.cancel(f-f.subs(lam, 0)-lam/(4*(y**2-2))) == 0
    for e in [-1, 1]:
        for g in [-1, 1]:
            value = f.subs(y, e*v)+f.subs(y, g*w)
            numerator = sp.fraction(sp.cancel(sp.diff(value, lam)))[0]
            assert sp.expand(numerator.subs({v**2: 2+u, w**2: 2-u})) == 0
    # Pole budgets for all and directed-difference orbits. At each
    # ramification index e there are e entries of pole order (e-1)/e.
    for n in range(2, 17):
        for size in range(2, n+1):
            poles = [sp.Rational(size-1, size)]*size+[0]*(n-size)
            for step in range(1, n):
                assert sum(max(poles[j], poles[(j+step) % n]) for j in range(n)) <= 2*(size-1)
    # The new odd bound for p=5, m=2 and the earlier bound.
    p, m = 5, 2
    s = p-1
    bound = s+p*(2*s*m-s)
    assert bound == 64 and bound < 2*p*s*m-s


def transpose_blocks():
    # With arbitrary trace-free entries the block is fixed, individual
    # sheets need not be. This tests the formal transpose in Theorem 2.1.
    for q in range(2, 9):
        f = list(sp.symbols(f"f0:{2*q-1}"))
        f.append(-sum(f))
        reflected = [-f[(i+q) % (2*q)] for i in range(2*q)]
        assert reflected[0] != f[0]
        for j in range(2*q):
            assert sp.expand(sum((f+f)[j:j+q])-sum((reflected+reflected)[j:j+q])) == 0


def main():
    transpose_blocks()
    real_quintics()
    invisible_forms()
    for p in [4, 6, 8]:
        chord_test(p)
    print("ALL PASS")


if __name__ == "__main__":
    main()
