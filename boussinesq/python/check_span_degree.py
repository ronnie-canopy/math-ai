"""Period-two global degrees. Exact generic elimination and a separating specialization."""
from flint import fmpq, fmpq_mpoly_ctx, nmod_mat, nmod_poly


def moment(k, a, b, u, zero):
    # Cayley-Hamilton for the two by two Bloch matrix.
    d = len(a)-1
    p, q = {0: zero+1}, dict(enumerate(a))
    for t in range(2, k+1):
        out = {}

        def add(i, val, out=out, t=t):
            if 2*i <= k-t:
                out[i] = out.get(i, zero)+val
        for i, val in q.items():
            for j in range(d+1):
                add(i+j, val*(a[j]+b[j]))
        for i, val in p.items():
            for j, coeff in enumerate(u):
                add(i+j-1, val*coeff)
            for j, x in enumerate(a):
                for l, y in enumerate(b):
                    add(i+j+l, -val*x*y)
        p, q = q, out
    return q[0]


def equations(r):
    n = 2*r+2
    d = r//2
    ctx = fmpq_mpoly_ctx.get(tuple(['b'+str(i) for i in range(d+1)]+['m'+str(i) for i in range(3, n+1)]))
    variables = ctx.gens()
    zero = ctx.constant(0)
    b = variables[:d+1]
    a = [zero]*(d+1)
    u = [zero+1]+[zero]*(2*((r+1)//2))
    targets = [zero+1, zero, zero+1, *variables[d+1:], zero]
    eq = []
    for k in range(2, n+2):
        j = k//2
        val = moment(k, a, b, u, zero)-targets[k]
        if k % 2 == 0 and j < len(u):
            u[j] = -val/j
            assert moment(k, a, b, u, zero) == targets[k]
        elif k % 2 and j <= d:
            a[j] = -val/(j+1)
            assert moment(k, a, b, u, zero) == targets[k]
        else:
            eq.append(val)
    pivot = eq.pop(0)
    assert pivot.derivative(d) == 1
    replacement = list(variables)
    replacement[d] -= pivot
    return [f.compose(*replacement) for f in eq]


P = 1000003


def sample(f, d, power):
    # m3,... at consecutive primes, taken modulo P.
    ms = [3, 5, 7, 11, 13, 17, 19, 23, 29, 31]
    out = [0]*(f.degrees()[0]+1)
    for ex, value in f.to_dict().items():
        if ex[1] != power:
            continue
        coeff = int(value.numerator)*pow(int(value.denominator), -1, P)
        for i, j in enumerate(ex[d+1:]):
            coeff *= ms[i]**j
        out[ex[0]] += coeff
    return nmod_poly([a % P for a in out], P)


def inverse(f, modulus):
    g, a, _ = f.xgcd(modulus)
    assert g.is_one()
    return a % modulus


def verify(r, degree):
    d = r//2
    eq = equations(r)
    if d == 1:
        eliminant = eq[0]
    else:
        assert [f.degrees()[1] for f in eq[:2]] == [2, 2]
        eliminant = eq[0].resultant(eq[1], 1)
    assert eliminant.degrees()[0] == degree
    poly = sample(eliminant, d, 0)
    assert poly.degree() == degree and poly.gcd(poly.derivative()).is_one()
    if d == 1:
        reading = sample(eq[-1], d, 0)
    else:
        a, b, c = (sample(eq[0], d, j) for j in (2, 1, 0))
        f, g, h = (sample(eq[1], d, j) for j in (2, 1, 0))
        assert a.gcd(poly).is_one()
        y = (f*c-a*h)*inverse(a*g-f*b, poly) % poly
        assert not (a*y*y+b*y+c) % poly
        assert not (f*y*y+g*y+h) % poly
        reading = sum(sample(eq[-1], d, j)*y**j for j in range(eq[-1].degrees()[1]+1))
    # Independent powers in the quotient imply pairwise distinct values.
    powers = []
    v = nmod_poly([1], P)
    for _ in range(degree):
        powers.append([int(v[i]) for i in range(degree)])
        v = v*reading % poly
    det = int(nmod_mat(powers, P).det())
    assert det
    print(f"r={r}, degree={degree}, leading={poly[degree]}, separator determinant={det}")


def walk_check(r):
    # Direct multiplication on Z, independent of Cayley-Hamilton. All one
    # coefficients also give the closed multinomial coefficient [z^k](1+...+z^(r+1))^k.
    from math import comb
    from random import Random
    rng = Random(352)
    d, g = r//2, (r+1)//2
    for constant in (True, False):
        rows = [[1 if constant else rng.randrange(1, 8) for _ in range(r+1)]+[1] for _ in range(2)]
        a, b = ([row[r-2*j] for j in range(d+1)] for row in rows)
        u = [0]*(2*g+1)
        for i in range(g+1):
            for j in range(g+1):
                u[i+j] += rows[0][r+1-2*i]*rows[1][r+1-2*j]
        v = {0: 1}
        for k in range(1, 2*r+4):
            nxt = {}
            for i, val in v.items():
                for step in range(-r, 2):
                    nxt[i+step] = nxt.get(i+step, 0)+val*rows[i % 2][step+r]
            v = nxt
            if constant:
                assert v[0] == sum((-1)**j*comb(k, j)*comb(2*k-1-(r+2)*j, k-1)
                                   for j in range(k//(r+2)+1))
            assert moment(k, a, b, u, fmpq(0)) == v[0]


def main():
    for r, degree in enumerate((4, 3, 12, 10), 2):
        walk_check(r)
        verify(r, degree)
    print("ALL PASS")


if __name__ == "__main__":
    main()
