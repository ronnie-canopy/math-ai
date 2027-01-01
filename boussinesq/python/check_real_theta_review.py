"""Review #336. Check the two mod-four tests and the signs in the real PDE argument.
Exact binary forms through genus four, journal (80), odd-characteristic
controls, and polynomial identities. No integration of periods or proof of
the analytic limiting arguments is attempted.
"""
from itertools import combinations_with_replacement, product

import sympy as sp


def parity():
    tested = 0
    for g in range(1, 5):
        slots = list(combinations_with_replacement(range(g), 2))
        for bits in product((0, 1), repeat=len(slots)):
            rows = [0]*g
            for flag, (i, j) in zip(bits, slots, strict=True):
                rows[i] |= flag << j
                rows[j] |= flag << i
            image = {0}
            for row in rows:
                image |= {v ^ row for v in image}
            if len(image) > 4:
                continue
            d = sum(((rows[i] >> i) & 1) << i for i in range(g))
            if not d and len(image) > 1:
                continue
            sub = [v for v in range(1 << g) if not (v & d).bit_count() % 2]
            q = {v: sum((rows[i] & v).bit_count() for i in range(g) if v >> i & 1) for v in sub}
            assert all((q[v ^ w]-q[v]-q[w]) % 4 == 0 for v in sub for w in sub)
            tested += 1
    print(tested, "low rank forms")


def second():
    hmat = sp.Matrix([[-1, 1, -1], [1, 0, -1], [-1, -1, -1]])
    n = sp.Matrix([1, 0, 1])
    for h in product((0, 1), repeat=3):
        if h[0] != h[2]:
            m = sp.Matrix(h)-hmat*n/2
            assert all(v.is_integer for v in m) and m.dot(n) % 2 == 1
            continue
        for a, b, c in product(range(4), repeat=3):
            v = sp.Matrix([a, b, c])
            power = (v.dot(hmat*v)+2*v.dot(sp.Matrix(h))) % 4
            if (a+c) % 2 == h[1]:
                assert power == (h[1]*(3+2*h[0])) % 4
            else:
                assert power % 2 != h[1]
    print("all eight shifts of (80)")


def pde():
    x, t, e = sp.symbols("x t e", real=True)
    f = sp.Function("f")(x, t)
    q = 3*e+3*sp.diff(f, x, 2)
    potential = 9*sp.diff(f, t, 2)+sp.diff(q, x, 2)+2*q**2
    assert sp.expand(sp.diff(potential, x, 2)-3*sp.diff(q, t, 2)
                     - sp.diff(q, x, 4)-2*sp.diff(q**2, x, 2)) == 0
    # The double-zero model splits on opposite time sides for opposite signs.
    for sign in (1, -1):
        tau = x**2+2*sign*t
        z = 3*sp.diff(sp.log(tau), x, 2)
        assert sp.cancel(9*sp.diff(sp.log(tau), t, 2)+sp.diff(z, x, 2)+2*z**2) == 0
    print("PDE and two local models")


def main():
    parity()
    second()
    pde()
    print("ALL PASS")


if __name__ == "__main__":
    main()
