"""Period two, spans 6 and 7. Check the generic weighted degrees before
specializing. Remove the five denominator zeros with multiplicity four.
"""
from math import prod

from check_span_degree import P, equations, inverse, walk_check
from flint import nmod_mat, nmod_mpoly_ctx, nmod_poly

CTX = nmod_mpoly_ctx.get(("x", "y", "z"), P)
X, Y, Z = CTX.gens()
T = nmod_poly([0, 1], P)
MS = [3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47]


def specialize(poly):
    out = CTX.constant(0)
    for ex, v in poly.to_dict().items():
        num = int(v.numerator)*pow(int(v.denominator), -1, P)
        num *= prod(a**b for a, b in zip(MS, ex[4:], strict=False))
        out += X**ex[0]*Y**ex[1]*Z**ex[2]*(num % P)
    return out


def weight(poly):
    return max(i+2*j for i, j, *_ in poly.monoms())


def system(r):
    f, g, h, reading = equations(r)
    x, _, z = f.context().gens()[:3]
    a = f.derivative(2)
    b = f-a*z
    assert a.degrees()[:3] == (2, 1, 0) and b.degrees()[2] == 0
    assert weight(a) == 2 and weight(b) == 5
    m3 = f.context().gens()[4]
    assert a.derivative(1) == -5*m3/6
    assert g.derivative(2).derivative(2) == -2*m3/3
    last = 4+(14 if r == 6 else 15)-3
    assert not f.derivative(last) and not g.derivative(last)
    assert h.derivative(last) == -1

    def clear(poly):
        assert poly.degrees()[2] == 2
        c = poly.derivative(2).derivative(2)/2
        d = poly.derivative(2)-2*c*z
        return c*b*b-d*b*a+(poly-c*z*z-d*z)*a*a

    left, right = clear(g), clear(h)
    if r == 7:
        right += 21*x*x*left
    assert (left.degrees()[1], right.degrees()[1]) == (5, 12-r)
    assert (weight(left), weight(right)) == (10, 18-r)
    return list(map(specialize, (a, b, left, right, reading, g, h)))


def univariate(poly):
    assert all(j == k == 0 for i, j, k in poly.monoms())
    return nmod_poly([int(poly[i, 0, 0]) for i in range(poly.degrees()[0]+1)], P)


def in_y(poly):
    assert poly.degrees()[2] == 0
    return [nmod_poly([int(poly[i, j, 0]) for i in range(poly.degrees()[0]+1)], P)
            for j in range(poly.degrees()[1]+1)]


def recover_y(g, h, modulus):
    # Euclidean algorithm over the reduced quotient. Every pivot must be a unit.
    u, v = in_y(h), in_y(g)
    while len(v) > 2:
        inv = inverse(v[-1], modulus)
        while len(u) >= len(v):
            ratio = u[-1]*inv % modulus
            shift = len(u)-len(v)
            for j, coeff in enumerate(v):
                u[j+shift] = (u[j+shift]-ratio*coeff) % modulus
            while u and not u[-1]:
                u.pop()
        u, v = v, u
    assert len(v) == 2
    return -v[0]*inverse(v[1], modulus) % modulus


def verify(r):
    a, b, g, h, reading, orig_g, orig_h = system(r)
    assert in_y(g)[5].degree() == 0 and in_y(a)[1].degree() == 0
    base = univariate(a.resultant(b, 1))
    assert base.degree() == 5 and base.gcd(base.derivative()).is_one()
    full = univariate(g.resultant(h, 1))
    poly, rem = divmod(full, base**4)
    degree = 40 if r == 6 else 35
    assert not rem and poly.degree() == degree and poly.gcd(base).is_one()
    assert poly.gcd(poly.derivative()).is_one()
    y = recover_y(g, h, poly)

    def evaluate(f, z=None):
        val = nmod_poly([], P)
        for (i, j, k), v in f.to_dict().items():
            term = int(v)*T**i*y**j
            if k:
                term *= z**k
            val += term
        return val % poly

    z = -evaluate(b)*inverse(evaluate(a), poly) % poly
    assert not evaluate(orig_g, z) and not evaluate(orig_h, z)
    value = evaluate(reading, z)
    v = nmod_poly([1], P)
    rows = []
    for _ in range(degree):
        rows.append([int(v[i]) for i in range(degree)])
        v = v*value % poly
    det = int(nmod_mat(rows, P).det())
    assert det
    print(r, base[5], full[degree+20], poly[degree], degree, det)


def main():
    for r in (6, 7):
        walk_check(r)
        verify(r)
    print("ALL PASS")


if __name__ == "__main__":
    main()
