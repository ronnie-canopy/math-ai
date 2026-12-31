"""Exact tests of reflection recovery in the odd stationary KdV family.

Differentiate the moving roots twice by the oval ODE, not by solving the
stationary identity for N_xx. At a turning point s=0 one must retain s_x.
Test the local parameter by reversion as well as by residue. Sharpness is
tested on real curves, with strict edge brackets on both sides of each gap.
The fixed symmetric quintic tests the square-root loss at a pair of endpoints.
These tests do not prove the topological lower bound or the uniform estimate.
"""

from functools import cache
from itertools import product
from math import prod

import sympy as sp

y = sp.Symbol("y")
one = sp.Poly(1, y, domain=sp.QQ)


def factor(a):
    return sp.Poly(y-a, y, domain=sp.QQ)


def sample(points, heights):
    """Build R with prescribed R(gamma) and simple, separated real edges."""
    n = prod(map(factor, points), start=one)
    r = factor(-2*sum(points))*n**2 + n*sp.Rational(1, 100)
    for a, s in zip(points, heights, strict=True):
        r += n.exquo(factor(a))*(s*s/n.diff().eval(a))
    assert r.nth(2*len(points)) == 0
    for a, s in zip(points, heights, strict=True):
        assert r.eval(a) == s*s
        assert r.eval(a-sp.Rational(1, 3)) < 0 and r.eval(a+sp.Rational(1, 3)) < 0
        if not s:
            assert r.diff().eval(a) != 0
    # Two roots per bracket and one to the right exhaust the degree.
    return n, r


def from_flow(points, signs, n, r):
    """Take the x and xx coefficients by the product rule at the given point."""
    nx = nxx = one*0
    velocity = {a: 2*s/n.diff().eval(a) for a, s in zip(points, signs, strict=True)}
    for a in points:
        part = n.exquo(factor(a))
        v = velocity[a]
        acc = 2*r.diff().eval(a)/n.diff().eval(a)**2
        for b in points:
            if b != a:
                acc -= v*(v-velocity[b])/(a-b)
                nxx += part.exquo(factor(b))*(v*velocity[b])
        nx -= part*v
        nxx -= part*acc
    return nx, nxx


def measurement(r, g):
    """Matrix for H_0 through H_(g+1), rows indexed by n.

    Revert r^p R(Y/r)=1 for Y=r*y, then divide by r^(p-1) R'(Y/r).
    Check independently by residues using the binomial series.
    """
    p = 2*g+1
    rc = r.all_coeffs()
    root = [sp.S.One]
    den = []
    rows = []
    for j in range(g+2):
        @cache
        def power(exponent, order):
            if order < 0:
                return 0
            if exponent == 0:
                return int(order == 0)
            return sum(t*power(exponent-1, order-i) for i, t in enumerate(root[:order+1]))

        if j:
            root.append(-sum(a*power(p-i, j-i) for i, a in enumerate(rc))/p)
            power.cache_clear()
        assert sum(a*power(p-i, j-i) for i, a in enumerate(rc)) == int(j == 0)
        den.append(sum((p-i)*a*power(p-i-1, j-i) for i, a in enumerate(rc[:-1])))
        vals = []
        for i in range(g+1):
            value = p*power(g-i, j-i)-sum(den[k]*rows[j-k][i] for k in range(1, j+1))
            vals.append(sp.sympify(value)/den[0])
        rows.append(vals)
        u = sp.Poly.from_list(list(reversed(rc)), y, domain=sp.QQ)-one
        exponent = sp.Rational(j-g-1, p)
        series = sum((u**k*sp.binomial(exponent, k) for k in range(1, j//2+1)), start=one)
        assert vals == [series.nth(j-i) if j >= i else 0 for i in range(g+1)]
    assert rows[-1] == [0]*(g+1)
    for j in range(g+1):
        assert rows[j][j:] == [1]+[0]*(g-j)
    # A physical consecutive block cannot annihilate a coefficient.
    block = sum(y**j for j in range(g))
    assert sp.gcd(block, y**p-1) == 1
    return sp.Matrix(rows)


def verify(points, heights):
    g = len(points)
    n, r = sample(points, heights)
    transform = measurement(r, g)
    fixed = 4*r-4*factor(-2*sum(points))*n**2
    classes = {}
    for signs in product(*[(s, -s) if s else (s,) for s in heights]):
        nx, nxx = from_flow(points, signs, n, r)
        assert nx**2 == fixed+2*n*nxx
        measured = transform*sp.Matrix([nxx.nth(i) for i in range(g, -1, -1)])
        # Reconstruct using only the measured H_2,xx through H_g,xx and R,N.
        coeff = [sp.S.Zero, -fixed.nth(2*g-1)/2]
        for j in range(2, g+1):
            coeff.append(measured[j]-sum(transform[j, i]*coeff[i] for i in range(j)))
        recovered = sp.Poly.from_list(coeff, y, domain=sp.QQ)
        assert recovered == nxx
        assert fixed+2*n*recovered == nx**2
        for a, s in zip(points, signs, strict=True):
            assert nx.eval(a) == -2*s
        key = tuple(measured[2:g+1])
        opposite = tuple(-s for s in signs)
        assert classes.setdefault(key, min(signs, opposite)) == min(signs, opposite)
    count = sum(bool(s) for s in heights)
    assert len(classes) == 2**max(0, count-1)


def sharp(points):
    g = len(points)
    b = sp.Rational(1, 100)
    # The first derivatives can first distinguish opposite signs at H_g.
    n, r = sample(points, [b]*g)
    nx, _ = from_flow(points, [b]*g, n, r)
    assert nx == -2*b*one
    if g == 1:
        return
    # For the second derivatives the sharp pair is NOT a reflection pair.
    a = points[0]
    heights = [b]+[b*(u-a) for u in points[1:]]
    n, r = sample(points, heights)
    _, plus = from_flow(points, heights, n, r)
    _, minus = from_flow(points, [b]+[-s for s in heights[1:]], n, r)
    delta = 8*b**2/n.diff().eval(a)
    assert plus-minus == delta*one
    assert list(measurement(r, g)[:, g]*delta) == [0]*g+[delta, 0]


def endpoint_limit():
    # R stays fixed. The two amplitudes are chosen in the gaps (-2,-1),(0,1).
    # At equal projections the only changing datum is H_2,xx = d_xx.
    u = sp.Symbol("u", positive=True)
    a, b = u-2, u

    def quintic(x):
        return x*(x**2-1)*(x**2-4)

    def acceleration(x, other, v, other_v):
        dr = sp.diff(quintic(y), y).subs(y, x)
        return 2*dr/(x-other)**2 - v*(v-other_v)/(x-other)

    def dxx(sign):
        va = 2*sp.sqrt(quintic(a))/(a-b)
        vb = sign*2*sp.sqrt(quintic(b))/(b-a)
        return b*acceleration(a, b, va, vb)+2*va*vb+a*acceleration(b, a, vb, va)

    delta = sp.expand(dxx(1)-dxx(-1))
    assert sp.simplify(delta+2*sp.sqrt(quintic(a))*sp.sqrt(quintic(b))) == 0
    assert sp.limit(quintic(a)/u, u, 0, dir="+") == 24
    assert sp.limit(quintic(b)/u, u, 0, dir="+") == 4
    # The nearer reflection representative flips the smaller height at b.
    assert sp.limit((4*quintic(b))**2/delta**2, u, 0, dir="+") == sp.Rational(2, 3)


def main():
    endpoint_limit()
    for g in range(1, 7):
        points = tuple(map(sp.Integer, range(-2*g, 0, 2)))
        heights = [sp.Rational((j+1)**2, 1000) for j in range(g)]
        verify(points, heights)
        verify(points, [s if j % 2 else 0 for j, s in enumerate(heights)])
        verify(points, [0]*g)
        sharp(points)
        print(f"g={g}: interior, mixed and endpoint signs; sharp order {4*g}")
    print("ALL PASS")


if __name__ == "__main__":
    main()
