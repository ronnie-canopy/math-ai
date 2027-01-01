"""Prepared for Lotfi Hermi. Check endpoint counts, the cubic scan and the path formula.

The main scan works in plane coordinates by recursive division. The control below
uses the four-variable map R -> (d_s d_t + d_x d_y)(G R) on monomials instead.
Run from ashbaugh-hermi. Pass the compiled scan as an argument for the comparison.
"""
import itertools
import re
import subprocess
import sys
from collections import Counter, defaultdict
from concurrent.futures import ProcessPoolExecutor
from functools import lru_cache
from math import comb

from flint import fmpq_mat, fmpz_mat, nmod_mat


def triangle(a, b, n):
    return sum(1 + (n - a*i)//b for i in range(n//a + 1))


def margins(k):
    raw = sum(range(k-2, 0, -3))
    target = comb((k+1)//2, 2)
    return (target-raw+triangle(9, 5, 2*k-7), target-raw+2*triangle(3, 2, k//2-2))


def counts():
    for k in range(7, 97):
        m, n = margins(k)
        assert m >= -1 and (m >= 0 or k in (10, 12))
        assert n > 0
        assert margins(k+90)[0]-m == 45*((k+1)//2)-22*k+17
        assert margins(k+12)[1]-n == 1+2*(k % 2)
        third, fourth = defaultdict(list), defaultdict(list)
        for p in range(-k, k+1):
            for w in range(abs(p)-k, k-abs(p)+1, 2):
                third[w-5*p].append((p, w))
                fourth[w-2*p].append((p, w))
        target = comb((k+1)//2, 2)
        for chains, slope, allowed, margin in (
            (third, 3, lambda ell, k=k: ell <= k-6, m),
            (fourth, 1, lambda ell, k=k: abs(ell) <= k-3, n),
        ):
            total = 0
            for ell, group in chains.items():
                if allowed(ell):
                    orders = [slope*p + max(-w, 0) for p, w in group]
                    total += len(group)-len(set(orders))
                else:
                    end = [max(-p, 0) if slope == 3 else abs(p) for p, _ in group]
                    assert len(set(end)) == len(group)
            assert target-total == margin
        assert third[22-5*k] == [(k-5, -3), (k-4, 2)]
    print("Two endpoint bounds and exceptional pair passed for degrees 7 through 96")


def matrices(k, N, prime):
    # A basis of quotients of degree k-3 and weight p=k-N.
    p = k-N
    basis = [(p+j, j, i, N-3-2*j-i) for j in range((N-3)//2+1) for i in range(N-2-2*j)]
    rows = [(p+j, j, i, N-2-2*j-i) for j in range((N-2)//2+1) for i in range(N-1-2*j)]
    terms = [(0, 0, 3-i, i) for i in range(4)] + [(1, 1, 1, 0), (1, 1, 0, 1)]
    result = []
    for exps in terms:
        a = nmod_mat(len(rows), len(basis), prime) if prime else fmpz_mat(len(rows), len(basis))
        for col, mon in enumerate(basis):
            powers = [x+y for x, y in zip(exps, mon, strict=True)]
            for i in (0, 2):
                coefficient = powers[i]*powers[i+1]
                if coefficient:
                    target = powers.copy()
                    target[i] -= 1
                    target[i+1] -= 1
                    a[rows.index(tuple(target)), col] = coefficient
        result.append(a)
    a, b, c, d, e, f = result
    return a, b, c, d, 2*(b+e), 2*(c+f)


def resonance():
    """At 2k+1-N=p the restricted powers lose their mixed term for one special cubic."""
    for prime in (13, 17, 19, 23, 29, 31, 37, 41, 43, 47):
        for n in range(4, min(prime, 22), 2):
            k = (prime-1+n)//2
            a, _, _, h, e, f = matrices(k, n, prime)
            assert a.ncols()-(a+h+e+f).rank() == n//4, (prime, k, n)
    for k in range(20, 24):
        n = 2*k-28
        a, _, _, h, e, f = matrices(k, n, None)
        assert (a+h+e+f).rank() == a.ncols()
    # The beta coefficients do distinguish k from p-2-k.
    for k, expected in ((20, 1), (7, 0)):
        a, b, _, h, e, _ = matrices(k, 3, 29)
        assert a.ncols()-(a+b+h+13*e).rank() == expected
    print("Resonance passed at ten primes. All four selected integer matrices have full column rank")


def cone():
    """For G=(x+y)(st+(x-y)^2) count zeros of individual three-variable harmonics."""
    from fractions import Fraction

    def value(u, ell):
        return sum(Fraction((-1)**i*comb(ell, 2*i)*comb(2*i, i), comb(u+i, i))
                   for i in range(ell//2+1))

    for prime, k, special, expected in (
        (43, 20, 19, [(2, 0), (10, -86), (18, 39560)]),
        (59, 25, 20, [(3, 0), (9, 0), (19, 590)]),
        (59, 27, 22, [(3, 0), (9, 0), (19, 590)]),
    ):
        assert prime > 2*k
        for n in range(3, k+1):
            terms = [(ell, value(k-n, ell)) for ell in range((n-1) % 2, n, 2)]
            roots = [(ell, v) for ell, v in terms if v.numerator % prime == 0]
            a, b, h, g, e, f = matrices(k, n, prime)
            assert a.ncols()-(2*(a+g)-4*(b+h)+e+f).rank() == len(roots)
            if n == special:
                assert roots == expected
                a, b, h, g, e, f = matrices(k, n, None)
                assert a.ncols()-(2*(a+g)-4*(b+h)+e+f).rank() == sum(v == 0 for _, v in terms)
    print("Cone decomposition agrees with direct modular ranks and rational nullities 1, 2, 2")


def compare(scan):
    prime, k = 11, 8
    blocks = [matrices(k, N, prime) for N in range(3, k+1)]
    hist = Counter()
    maxima = [0]*len(blocks)
    mirrors = 0
    # F_11 has two sixth-power cosets represented by 1 and 2.
    for nu, b, B in itertools.product((1, 2), range(prime), range(prime)):
        if (b*b*B*B-4*B**3-4*b**3*nu+18*b*B*nu-27*nu**2) % prime == 0:
            continue
        base = [(a+b*u+B*v+nu*d, e, f) for a, u, v, d, e, f in blocks]
        for c, d in itertools.product(range(prime), repeat=2):
            ns = [a.ncols()-(a+c*e+d*f).rank() for a, e, f in base]
            total = 2*sum(ns)-ns[-1]
            if c or d:
                hist[total] += 1
                maxima = list(map(max, maxima, ns))
            else:
                mirrors = max(total, mirrors)
    lines = subprocess.check_output([scan, str(prime), str(k)], text=True).splitlines()
    assert f"largest with L_1=0: {mirrors}," in lines[0]
    assert dict(hist) == {int(i): int(j) for i, j in re.findall(r"(\d+):(\d+)", lines[0])}
    assert maxima == list(map(int, lines[1].split(":")[-1].split()))
    print("Independent scan agrees over F_11 at k=8:", dict(sorted(hist.items())), maxima, mirrors)


def second_chain(k):
    """Maximal rank in each chain forced by matching global lower and upper bounds."""
    from check_degree_seven import CHAINS, P, chains, lune
    from sympy import isprime

    assert P > 2*k+1 and isprime(P)
    groups = defaultdict(list)
    for p in range(-k, k+1):
        for w in range(abs(p)-k, k-abs(p)+1, 2):
            groups[w+2*p].append((p, w))
    lower = 0
    for ell, g in groups.items():
        twice_min = min(-p + 2*max(-w, 0) for p, w in g)
        twice_degree = k-ell-twice_min-2*min(max(-p, 0) for p, _ in g)
        assert twice_degree >= 0 and twice_degree % 2 == 0
        lower += max(0, len(g)-1-twice_degree//2)
    upper, = chains(k, (CHAINS['s^2e+x^3'],))
    assert lower == upper <= lune(k), (k, lower, upper)
    assert 18*lower-k*(k-1) == (0, 0, -2, 12, 6, -2, 6, 12, -2)[k % 9]
    return lower



def path_count(k, d):
    return sum((h+d-1-r)//d for r in range(d) for h in range(1, (k-r)//d+1))


def exact_laplacian(k, d, power=0):
    """Integer matrix for Delta(s^power (s^(d-1) eta - xi^d) R)/2."""
    def basis(n):
        return [(i, j, l, n-i-j-l)
                for i in range(n+1) for j in range(n+1-i) for l in range(n+1-i-j)]
    cols = basis(k-d-power)
    rows = {v: i for i, v in enumerate(basis(k-2))}
    mat = fmpz_mat(len(rows), len(cols))
    for col, mon in enumerate(cols):
        for sign, powers in ((1, (power+d-1, 0, 0, 1)), (-1, (power, 0, d, 0))):
            a = [i+j for i, j in zip(mon, powers, strict=True)]
            for h in (0, 2):
                coefficient = sign*a[h]*a[h+1]
                if coefficient:
                    v = a.copy()
                    v[h] -= 1
                    v[h+1] -= 1
                    mat[rows[tuple(v)], col] += coefficient
    return len(cols)-mat.rank()


def contact_count(k, d, power):
    """Contact d, residual power of s. Sum first in i."""
    if not power:
        return path_count(k, d)
    t = k-power
    return sum(max(0, min((h-1-r)//d, t-d*h-r)+1)
               for h in range(1, t//d+1) for r in range(min(d, h)))


def contact_checks():
    for m in range(3, 10):
        for d in range(2, m+1):
            # A monomial with t or eta has weight loss 2*(d+1) or 2*d.
            # Pure powers s^(m-i) xi^i with i < d have zero coefficient.
            top = [(a, b, c, m-a-b-c) for a in range(m+1) for b in range(m-a+1)
                   for c in range(m-a-b+1)
                   if (b or m-a-b-c or c >= d)
                   and (a-b)*(d+1)+(c-(m-a-b-c))*(d-1) >= m*(d+1)-2*d]
            assert set(top) == {(m-1, 0, 0, 1), (m-d, 0, d, 0)}
            for k in range(m, 14):
                assert contact_count(k, d, m-d) == exact_laplacian(k, d, m-d)
            for k in range(m, 85):
                h = m-d
                count = contact_count(k, d, h)
                if h:
                    by_rank = sum(max(0, a//d-max(0, (a-k+h+d-2)//(d-1))-a//(d+1))
                                  for a in range(d*(k-h)+1))
                else:
                    by_rank = sum(max(0, min(k, a//d)-max(0, (a-k+d-1)//d)-a//(d+1))
                                  for a in range((d+1)*k+1))
                assert count == by_rank <= comb((k-h)//d+1, 2) <= comb((k+1)//2, 2)
    assert [contact_count(8, d, 4-d) for d in range(2, 5)] == [4, 3, 2]
    print("Contact weights, integer Laplacians up to k=13 and interval ranks up to k=84 passed")


def quartic_contacts():
    """Exceptional double points of a quartic section, including a simple ruling component."""
    from check_degree_seven import (
        QQ,
        basis,
        block,
        empty,
        inside,
        nullity_at_least,
        ring,
        sp,
    )

    R, a, c = ring("a c", QQ, sp.polys.orderings.grevlex)
    forms = [
        # (s weight, x weight), remaining terms, required nonzero polynomials
        ((5, 1), {(1, 0, 3, 0): R(1)}, ()),
        ((3, 1), {(0, 0, 4, 0): R(1), (1, 0, 2, 1): a, (2, 1, 1, 0): c}, ()),
        ((3, 1), {(1, 0, 2, 1): a, (2, 1, 1, 0): c}, (a-c,)),
        ((2, 1), {(0, 0, 3, 1): a, (1, 1, 2, 0): c}, (a-c,)),
        ((5, 3), {(0, 1, 3, 0): R(1)}, ()),
    ]

    def rank_drop(matrix, n, nullity, required):
        ideal = basis(nullity_at_least((matrix, n), nullity))
        if any(f.is_ground for f in ideal):
            return None
        if ideal and any(inside(ideal, f) for f in required):
            return None
        return ideal

    for k in range(7, 13):
        bounds = []
        for case, ((u, v), terms, required) in enumerate(forms):
            poly = {(2, 0, 0, 2): R(1), **terms}
            possible = {}
            for w in range(-u*k, u*k+1):
                matrix, n = block(R, poly, k, [(u, -u, v, -v)], (w,))
                if not n:
                    continue
                ideal = rank_drop(matrix, n, 1, required)
                if ideal is not None:
                    assert n == 1 or rank_drop(matrix, n, 2, required) is None
                    possible[w] = ideal
            bound = len(possible)
            if case == 1:
                # A common pair (a,c) must work in every surviving block.
                for size in range(2, bound+1):
                    if all(empty(list(itertools.chain.from_iterable(selection)))
                           for selection in itertools.combinations(possible.values(), size)):
                        bound = size-1
                        break
                # At the origin this upper bound is realized.
                assert sum(all(f.get((0, 0), 0) == 0 for f in ideal)
                           for ideal in possible.values()) == bound
            bounds.append(bound)
        assert bounds == [k//10+2, 1+(k >= 8)+(k >= 12), 1, 1, int(k in (8, 9, 12))]
        print("Quartic double point bounds", k, bounds, flush=True)


def torus_bounds(k):
    """A linear or quadratic factor in st,xy. Count the exact roots with signed modes."""
    import sympy as sp

    z = sp.Symbol("z")
    weights = [Counter() for _ in range(4)]
    for p in range(-k, k+1):
        for w in range(abs(p)-k, k+1-abs(p), 2):
            n = (k-abs(p)-abs(w))//2
            coeffs = [sp.Integer(1)]
            for i in range(1, n+1):
                coeffs.append(-coeffs[-1]*sp.Rational((n-i+1)*(abs(w)+n-i+1), i*(abs(p)+i)))
            poly = sp.Poly(sum(u*z**i for i, u in enumerate(coeffs)), z, domain=sp.QQ)
            assert poly.degree() == n and poly.eval(0) == 1
            for factor, exponent in sp.factor_list(poly)[1]:
                assert exponent == 1
                for group, keep in zip(weights, (p >= 1, min(p, w) >= 1, w >= 2, True), strict=True):
                    if keep:
                        group[factor.monic()] += 1
    assert [max(group.values()) for group in weights] == [4, 2, 2, 8]
    if k == 8:
        assert max(count for f, count in weights[3].items() if f.eval(1)) == 4
    # At a non-null double tangent only positive weights of transverse harmonics occur.
    latitude = Counter()
    for order in range(1, k-1):
        derivative = sp.Poly(sp.diff(sp.chebyshevu(k, z), z, order), z, domain=sp.QQ)
        for factor, exponent in sp.factor_list(derivative)[1]:
            assert exponent == 1
            if factor.eval(0):
                latitude[factor.monic()] += order
    assert max(latitude.values()) == k-2


def null_bounds(k):
    """Pure ruling tangents. The last quartic has three additional weight-zero terms."""
    from check_degree_seven import QQ, basis, block, inside, nullity_at_least, ring, sp

    R, a, c, d = ring("a c d", QQ, sp.polys.orderings.grevlex)
    for m in (3, 4):
        r = m-1
        cases = [
            (2*m-1, {(0, 0, m, 0): R(1)}),
            (2*m-3, {(0, 0, r, 1): a, (1, 1, r-1, 0): c}),
            (r, {(0, 1, r, 0): R(1)}),
        ]
        if m == 4:
            cases[2][1].update({(0, 0, 2, 2): a, (1, 1, 1, 1): c, (2, 2, 0, 0): d})
        bounds = []
        for case, (u, terms) in enumerate(cases):
            g = {(1, 0, 0, r): R(1), **terms}
            bound = 0
            for w in range(-k*u, k*u+1):
                data = block(R, g, k, [(u, -u, 1, -1)], (w,))
                for nullity in range(1, data[1]+1):
                    gb = basis(nullity_at_least(data, nullity))
                    if gb and (gb[0].is_ground or (case == 1 and inside(gb, a) and inside(gb, c))):
                        break
                    bound += 1
            bounds.append(bound)
        expected = {8: {3: [2, 1, 1], 4: [2, 1, 2]}, 9: {3: [3, 1, 2], 4: [2, 1, 0]}}
        assert bounds == expected[k][m]


def recurrence_pencil(R, n, k):
    """Harmonic extension from st=0 followed by binary division, independent of block()."""
    b, B, a, c, d, e, f = R.gens
    base = [R.one, B, a, b, R.one]
    first = [d, e, c]
    p = k-n
    columns = []
    for i in range(n-3):
        v = [R(int(i == j)) for j in range(n-3)]
        h = [R.zero]*i + base + [R.zero]*(n-4-i)
        prev = []
        column = []
        for j in range(1, n//2+1):
            degree = n-2*j
            h = [-h[l+1]*(l+1)*(degree+1-l)/(j*(p+j)) for l in range(degree+1)]
            residual = h.copy()
            for l, coeff in enumerate(v):
                for t, g in enumerate(first):
                    residual[l+t] -= coeff*g
            for l, coeff in enumerate(prev):
                residual[l] -= coeff*f
            prev, v = v, [R.zero]*max(0, degree-3)
            # Cancel from both ends to keep coefficient degrees small. Four consecutive
            # entries remain. Divisibility forces them all to vanish, since the binary
            # quartic is coprime to both x and y.
            lo, hi = 0, len(v)-1
            while lo <= hi:
                if lo <= len(v)-1-hi:
                    l = lo
                    v[l] = residual[l]
                    lo += 1
                else:
                    l = hi
                    v[l] = residual[l+4]
                    hi -= 1
                for t, g in enumerate(base):
                    residual[l+t] -= v[l]*g
            column.extend(residual[lo:lo+4])
        columns.append(column)
    matrix = [list(row) for row in zip(*columns, strict=True)]
    # Eliminate only nonzero rational constants. The surviving column count is the
    # dimension of the unknown initial data before imposing the remaining equations.
    count = n-3
    while True:
        pivot = next(((i, j) for i, row in enumerate(matrix) for j, h in enumerate(row)
                      if h and h.is_ground), None)
        if pivot is None:
            return matrix, count
        i, j = pivot
        row = matrix.pop(i)
        matrix = [[g-line[j]*q/row[j].LC for k, (g, q) in enumerate(zip(line, row, strict=True)) if k != j]
                  for line in matrix]
        count -= 1


def recurrence_certificate(R, coordinate, pairs, k):
    """Check the three pairs and the nullity bounds by rational row reduction."""
    from check_binary_cubics import degree, eliminate
    from check_degree_seven import nullity_at_least

    def reduce_rows(rows):
        # Multiplication adds characters modulo four. Each minor has just one.
        groups = defaultdict(list)
        for g in rows:
            weights = {(-u+v+2*a-c+d+2*e+2*f) % 4 for u, v, a, c, d, e, f in g}
            assert len(weights) == 1
            groups[weights.pop()].append(g)
        return [g for group in groups.values() for g in eliminate(group, split=False)]

    def refine(rows, cap, variables):
        low = [g for g in rows if degree(g) <= cap]
        return reduce_rows(low + [g*v for g in low if degree(g) < cap for v in variables])

    data = {n: recurrence_pencil(R, n, k) for n in range(4, k+1)}
    assert [v[1] for v in data.values()] == [1, 1, 2, 3, 4, 5][:k-3]
    for n in (6, 7, 8):
        rows = reduce_rows(nullity_at_least(data[n], 2+(n == 8)))
        assert R.one in refine(rows, 4, R.gens)
    if k == 9:
        minors = nullity_at_least(data[9], 3)
        small = [g for g in minors if degree(g) <= 6]
        assert (len(minors), len(small)) == (2860, 499)
        rows = reduce_rows(small)
        for _ in range(2):
            rows = refine(rows, 5, R.gens)
        assert R.one in rows
    single = {n: nullity_at_least(data[n], 1) for n in range(4, 8)}
    for i, j in pairs:
        equations = single[i]+single[j]
        targets = coordinate
        variables = R.gens
        caps = (5,) if i == 4 else (5, 5, 4)
        if (i, j) == (4, 7):
            # Eliminate b,B,a,e using just the four linear equations of order 4.
            linear = eliminate(single[4], split=False)
            equations = [h for g in single[7] if (h := g.rem(linear))]
            targets = [g.rem(linear) for g in coordinate]
            variables = [R.gens[l] for l in (3, 4, 6)]
            caps = (7,)
        rows = eliminate(equations, split=False)
        for cap in caps:
            rows = refine(rows, cap, variables)
        # Division with zero remainder proves membership even without a Groebner basis.
        assert all(not g.rem(rows[::-1]) for g in targets)
    print("Second quartic certificate passed by harmonic extension and exact row reduction")


def direct_quartic(R, g, k, n):
    """Use quotient coefficients in descending (st power, x power) pivot order."""
    p = k-n
    cols = [(i, j) for i in range((n-4)//2+1) for j in range(n-3-2*i)]
    rows = {}
    for index, (i, j) in enumerate(cols):
        for (a, b, x, y), coeff in g.items():
            assert a == b
            h, u, v = i+a, j+x, n-4-2*i-j+y
            for key, factor in [((h-1, u), h*(p+h)), ((h, u-1), u*v)]:
                if factor:
                    row = rows.setdefault(key, [R.zero]*len(cols))
                    row[index] += factor*coeff
    matrix = list(rows.values())
    count = len(cols)
    while True:
        pivot = next(((i, j) for j in reversed(range(count)) for i, row in enumerate(matrix)
                      if row[j] and row[j].is_ground), None)
        if pivot is None:
            return matrix, count
        i, j = pivot
        pivot_row = matrix.pop(i)
        matrix = [[entry-line[j]*pivot_row[t]/pivot_row[j].LC
                   for t, entry in enumerate(line) if t != j] for line in matrix]
        count -= 1


def direct_certificate(R, g, k):
    from check_degree_seven import empty

    for n in range(6, k+1):
        matrix, cols = direct_quartic(R, g, k, n)
        assert cols == 2+(n >= 8)
        equations = [entry for row in matrix for entry in row if entry]
        assert len(equations) == [14, 16, 30, 33][n-6]
        assert empty(equations)
    print(f"Degree {k} direct Laplacian exclusions passed", flush=True)


def quartic_pencil(k):
    """All binary quartics with both pure coefficients nonzero, allowing repeated factors."""
    from check_degree_seven import QQ, basis, block, empty, nullity_at_least, ring, sp

    R, b, B, a, c, d, e, f = ring("b B a c d e f", QQ, sp.polys.orderings.grevlex)
    g = {(0, 0, 4, 0): R(1), (0, 0, 0, 4): R(1), (0, 0, 3, 1): b, (0, 0, 1, 3): B,
         (0, 0, 2, 2): a, (1, 1, 2, 0): c, (1, 1, 0, 2): d, (1, 1, 1, 1): e, (2, 2, 0, 0): f}
    data = {n: block(R, g, k, [(1, -1, 0, 0)], (k-n,)) for n in range(4, k+1)}
    assert [v[1] for v in data.values()] == [1, 1, 2, 2, 4, 5][:k-3]
    assert all(empty(nullity_at_least(data[n], 2)) for n in (6, 7))
    if k == 8:
        # For a triple at zero weight, even the first 54 of the 330 minors are inconsistent.
        minors = sorted(nullity_at_least(data[8], 3), key=lambda p: (sum(p.LM), len(p)))
        assert len(minors) == 330
        gb = []
        for i in range(0, 54, 6):
            gb = basis(gb + minors[i:i+6])
            if gb[0].is_ground:
                break
        assert gb[0].is_ground
    single = {n: nullity_at_least(data[n], 1) for n in range(4, 8)}
    r = (b-c)/4
    coordinate = [r**4-1, a-e+f-6*r**2, B-d-4*r**3, d-c*r**2, e-2*f-2*c*r]
    pairs = [(4, 5), (4, 7), (5, 6)]
    for i, j in pairs:
        gb = basis(single[i]+single[j])
        assert all(not poly.rem(gb) for poly in coordinate)
    assert all(any(i in triple and j in triple for i, j in pairs)
               for triple in itertools.combinations(single, 3))
    print(f"Degree {k} torus, pure null tangents and quartic pair ideals passed", flush=True)
    direct_certificate(R, g, k)
    recurrence_certificate(R, coordinate, pairs, k)


def pencil_controls(k):
    """Direct cubic bounds, exceptional quartics, and the two cumulative spectral counts."""
    from check_binary_cubics import G, R, short
    from check_degree_seven import block, empty, nullity_at_least

    # All binary cubics with pure coefficients one, without discriminant assumptions.
    torus = [(1, -1, 0, 0)]
    caps = [1, 1, 1, 1, 2, 2][:k-3]
    for n, cap in enumerate(caps, 3):
        if n == 8:
            assert empty(short(k, n, cap+1, 7, 0))
            continue
        data = block(R, G, k, torus, (k-n,))
        assert data[1] <= cap or empty(nullity_at_least(data, cap+1))
    assert sum(caps) == {8: 6, 9: 8}[k]

    # The coordinate example lies on the (4,5) locus. Compare four mirrors.
    pure, coord, mirrors = {
        8: (14, (35, 45, -21, -36, 3), [1, 0, 1, 0, 2, 0, 1, 0, 1]),
        9: (6, (16, 21, -8, -14, 1), [1, 0, 1, 0, 2, 0, 2, 0, 1, 0, 1]),
    }[k]
    for (b, a, c, e, f), expected in [(coord, [1]*(2*k-7)), ((0,)*5, mirrors)]:
        poly = {(0, 0, 4, 0): R(pure), (0, 0, 0, 4): R(pure), (0, 0, 3, 1): R(b),
                (0, 0, 1, 3): R(b), (0, 0, 2, 2): R(a), (1, 1, 2, 0): R(c),
                (1, 1, 0, 2): R(c), (1, 1, 1, 1): R(e), (2, 2, 0, 0): R(f)}
        dims = [block(R, poly, k, torus, (p,))[1] for p in range(4-k, k-3)]
        assert dims == expected
    lower = sum(j+1 for j in range((k-3)//2+1))
    alternating = 3*sum(comb(k-3*h+2, 2) for h in range(1, k//3+1))
    assert (comb(k+1, 3), alternating, lower) == {8: (84, 81, 6), 9: (120, 117, 10)}[k]


def path_controls():
    from fractions import Fraction

    def matrix(x, y):
        return [comb(x, i)*comb(y, i) for i in range(min(x, y)+1)]

    for d in range(2, 8):
        for k in range(d, 14):
            assert path_count(k, d) == exact_laplacian(k, d), (k, d)

    for d in range(2, 8):
        for a in range(85):
            m = a//(d+1)
            upper = a//d

            @lru_cache(None)
            def weights(x, y, a=a, m=m, d=d):
                if d*x+y == a:
                    return tuple(Fraction(i == x) for i in range(m+1))
                assert 0 <= x <= y and d*x+y < a
                stay = weights(x, y+1)
                if not x:
                    return stay
                move = weights(x-1, y+1)
                q = Fraction(x, y+1)
                return tuple((1-q)*u+q*v for u, v in zip(stay, move, strict=True))

            beta = [matrix(i, a-d*i) for i in range(m+1)]
            for j in range(m+1, upper+1):
                w = weights(a-d*j, j)
                assert sum(w) == 1 and min(w) >= 0
                vec = matrix(j, a-d*j)
                for i in range(m+1):
                    assert sum(w[l]*beta[l][i] for l in range(i, m+1)) == (vec[i] if i < len(vec) else 0)
            for r in range(1, min(upper-m, m+1)+1):
                data = [weights(a-d*(m+t), m+t)[i] for t in range(1, r+1) for i in reversed(range(r))]
                minor = fmpq_mat(r, r, [str(q) for q in data])
                assert minor.det() > 0, (d, a, r)
            weights.cache_clear()

    for d in range(2, 12):
        for k in range(1, 501):
            by_chains = sum(max(0, min(k, a//d)-max(0, (a-k+d-1)//d)-a//(d+1))
                            for a in range((d+1)*k+1))
            assert by_chains == path_count(k, d), (k, d)
            if d == 3:
                assert 18*by_chains == k*(k-1)+(0, 0, -2, 12, 6, -2, 6, 12, -2)[k % 9]
                assert k < 7 or by_chains <= comb((k+1)//2, 2)
    print("Integer Laplacians through k=13, rational path minors through a=84 and counts through k=500 passed")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions must be enabled")
    counts()
    resonance()
    cone()
    contact_checks()
    quartic_contacts()
    for k in (8, 9):
        torus_bounds(k)
        null_bounds(k)
        quartic_pencil(k)
        pencil_controls(k)
    path_controls()
    if "--second" in sys.argv:
        with ProcessPoolExecutor(4) as pool:
            values = list(pool.map(second_chain, range(7, 181)))
        print("Second chain has maximal rank in every degree 7 to 180, last nullity", values[-1])
    for arg in sys.argv[1:]:
        if arg != "--second":
            compare(arg)
