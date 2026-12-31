"""Reconstruct 40 period-three pencils over a prime field from one determinant and minor.

Interpolate the two eigenvector numerators at each complementary triple.
Check polynomial identities on a grid, including the corner winding term.
This tests a split example, not genericity over C.
"""

from itertools import combinations, permutations, product
from random import Random

from flint import nmod_mat

P = 1009


def pair(rows, x, z):
    (a, b, c, d), (e, f, g, h), (i, j, k, l) = rows
    u, v, y = z-b-a*x, z-f-e*x, z-j-i*x
    m = v*y-k*(1+h*x)
    p1 = g*x*y+(1+h*x)*(1+l*x)
    p2 = g*k*x+v*(1+l*x)
    return (x*u*m-(1+d*x)*p1-c*x*p2) % P, m % P


def example():
    rng = Random(1701)
    for _ in range(10000):
        rows = [(a, *[rng.randrange(1, P) for _ in range(3)]) for a in (2, 3, 5)]
        (_, f, _, h), (_, j, k, _) = rows[1:]
        points = []
        # y = z-f-3x parametrizes the conic m=0.
        for y in range(P):
            den = (2*y+k*h) % P
            if den:
                x = ((y+f-j)*y-k)*pow(den, -1, P) % P
                z = (y+f+3*x) % P
                if pair(rows, x, z) == (0, 0):
                    points.append((x, z))
        if len(points) == 6:
            return rows, points
    raise AssertionError("No split example")


def solve(matrix, rhs):
    return list(map(int, nmod_mat(matrix, P).solve(nmod_mat([[v] for v in rhs], P)).entries()))


def recover(rows, triple, e, i):
    a = rows[0][0]
    u, v, y = solve([[x, x*z, x*x] for x, z in triple], [-1]*3)
    s, t, l = solve([[1, x, x*(z-e*x)] for x, z in triple], [-z for x, z in triple])
    systems = [([], []) for _ in range(3)]
    for x, z in product(range(5), repeat=2):
        det, m = pair(rows, x, z)
        p1 = (1+x*(u+v*z+y*x)) % P
        p2 = (z+s+t*x+l*x*(z-e*x)) % P
        for (mat, rhs), (row, value) in zip(systems, (
            ([x*m, x*p2, x*p1], (z-a*x)*x*m-p1-det),
            ([p1, x*m, x*p2], (z-e*x)*p1-p2),
            ([p2, p1, x*m], (z-i*x)*p2-m),
        )):
            if nmod_mat(mat+[row], P).rank() > len(mat):
                mat.append(row)
                rhs.append(value)
    candidate = tuple((lead, *solve(*system)) for lead, system in zip((a, e, i), systems))
    # Both degrees in each variable are at most four.
    for x, z in product(range(5), repeat=2):
        assert pair(candidate, x, z) == pair(rows, x, z)
    return candidate


def main():
    rows, points = example()
    print(rows, points)
    for x, z in points:
        derivatives = []
        for dx, dz in ((1, 0), (0, 1)):
            values = [pair(rows, x+j*dx, z+j*dz) for j in (-2, -1, 1, 2)]
            # Centered five-point derivative times 12 is exact through degree four.
            derivatives.append([a-8*b+8*c-d for a, b, c, d in zip(*values)])
        assert nmod_mat(derivatives, P).det() != 0
    answers = {recover(rows, triple, e, i) for triple in combinations(points, 3)
               for e, i in permutations((3, 5))}
    assert tuple(rows) in answers and len(answers) == 40
    print("40 distinct pencils with identical determinant and marked minor")
    assert len({row[1][1] for row in answers}) == 40
    print("six transverse intersections and 40 distinct next diagonals")
    print("ALL PASS")


if __name__ == "__main__":
    main()
