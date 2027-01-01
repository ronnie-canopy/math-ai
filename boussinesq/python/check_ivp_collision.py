"""Paper 0, 7.2 and 8.2. Invert Abel's map through a double point without separating its two roots.

Smooth curve y^3 = z^4 + 6 z^2 + 1, initial divisor 2(0,1) + (1,2).
The two nearby z coordinates are the roots of Z^2 - a Z + b. All arithmetic is over Q.
Check the two flow derivatives, stationary matrix, curve and full initial divisor at the collision.
"""

from fractions import Fraction as F

import sympy as sp
from check1 import U, first_row
from check_hierarchy import add, const, der, inv, mul, poly, pw, rat, solve
from jetlib import jet, jet_matrix, y, z


def scale(c, f):
    return [c * v for v in f]


def branch(center, n):
    """Taylor coefficients of the real branch y(center + h) through h^(n-1)."""
    h = const(center, n)
    h[1] = F(1)
    rhs = add(add(pw(h, 4), scale(6, pw(h, 2))), const(1, n))
    v = const(1 + center, n)
    for j in range(1, n):
        v[j] = (rhs[j] - pw(v, 3)[j]) / (3 * v[0]**2)
    assert pw(v, 3) == rhs
    return v


order = 8
left, right = branch(0, 2 * order + 2), branch(1, order + 1)


def evaluate(a, b, c):
    """Return the Abel Jacobian and interpolation coefficients for z^2 = A y + B z + C on D."""
    n = len(a)
    zero, one = const(0, n), const(1, n)
    # In Q[[x]][Z]/(Z^2-aZ+b) represent a function as (constant, linear).

    def reduce_pair(coeff):
        lo, hi = zero, zero
        for value in reversed(coeff):
            lo, hi = add(scale(value, one), mul(b, hi), -1), add(lo, mul(a, hi))
        return lo, hi

    d = add(one, c)
    v = poly(right, c)
    lo, hi = reduce_pair(left)
    matrix = [[lo, zero, one], [hi, one, zero], [v, d, one]]
    interp = solve(matrix, [scale(-1, b), a, pw(d, 2)])
    jac = []
    for f, single in [(inv(left), inv(v)), ([F(0)] + inv(pw(left, 2)), mul(d, inv(pw(v, 2)))),
                      (inv(pw(left, 2)), inv(pw(v, 2)))]:
        # Sum f(Z_i) dZ_i by divided differences. For f = L + H Z the result is
        # (L + a H) da - H db. The Abel differential has the additional factor -1/3.
        lo, hi = reduce_pair(f)
        jac.append([add(lo, mul(a, hi)), scale(-1, hi), single])
    return jac, interp


def along(direction, degree):
    coords = [[F(0)] for _ in range(3)]
    for j in range(degree):
        jac, _ = evaluate(*coords)
        speed = solve(jac, [const(-3 * int(i == direction), j + 1) for i in range(3)])
        for coord, ds in zip(coords, speed, strict=True):
            coord.append(ds[j] / (j + 1))
    _, (a, b, c) = evaluate(*coords)
    assert (a[0], b[0], c[0]) == (1, 0, -1)
    return scale(-3, a), scale(-F(3, 2), b), coords


assert sp.gcd(z**4 + 6 * z**2 + 1, 4 * z**3 + 12 * z) == 1
q1, q0, coords_x = along(0, order)
t1, t0, coords_t = along(1, 1)
assert coords_x[1][1] or coords_t[1][1]  # the pair splits in at least one direction
assert t1[1] == 2 * q0[1]
assert t0[1] == -der(q1, 3)[0] / 6 - F(2, 3) * q1[0] * q1[1]
jets = {jet(name, k): rat(der(v, k)[0]) for name, v in [('q1', q1), ('q0', q0)] for k in range(order + 1)}
J = jet_matrix(first_row(jet('q1', 0) / 3, z + jet('q0', 0) / 3), U).subs(jets)
M = y * sp.eye(3) - J
assert sp.expand(M.det() - (y**3 - z**4 - 6 * z**2 - 1)) == 0
row = M.adjugate()[0, :]
assert sp.expand(row[2] - (z**2 - y + 1)) == 0
for entry in row:
    assert entry.subs({z: 0, y: 1}) == entry.diff(z).subs({z: 0, y: 1}) == 0  # y'(0) = 0
    assert entry.subs({z: 1, y: 2}) == 0
print("PASS: exact confluent Abel inversion, t2 flow, characteristic polynomial and divisor 2(0,1)+(1,2)")
