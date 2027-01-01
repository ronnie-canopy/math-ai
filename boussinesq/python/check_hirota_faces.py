"""Fevola–Mandelshtam, Conjectures 6 and 7. Exact square identities,
reconstruction and independent coefficient equations including higher faces.
Weights are projective on the flows only. The vector-nonzero example has
two inactive modes and violates the main-component cube quartic.
"""

from itertools import combinations
from math import prod

import sympy as sp


def h(u, v, w):
    return u**4 - 4*u*w + 3*v**2


def symbolic():
    p, q, r, s = sp.symbols("p q r s")
    a, b = [[i**k-j**k for k in (1, 2, 3)] for i, j in [(p, q), (r, s)]]
    plus = h(*(x+y for x, y in zip(a, b, strict=True)))
    minus = h(*(x-y for x, y in zip(a, b, strict=True)))
    assert sp.expand(h(*a)) == 0
    assert sp.expand(plus-12*(p-q)*(r-s)*(p-s)*(r-q)) == 0
    assert sp.expand(minus-12*(p-q)*(r-s)*(p-r)*(q-s)) == 0
    assert sp.expand(plus+minus-12*(p-q)**2*(r-s)**2) == 0


def symbolic_cube():
    # After square elimination the only new sum in genus three is (1,1,1).
    # Strip off the common empty coefficient and singleton amplitudes.
    z = sp.symbols("p0 q0 p1 q1 p2 q2")
    flows = [[p**k-q**k for k in (1, 2, 3)]
             for p, q in zip(z[::2], z[1::2], strict=True)]
    terms = []
    for mask in range(8):
        nodes = [z[2*i + int(not (mask & (1 << i)))] for i in range(3)]
        terms.append(prod(x-y for x, y in combinations(nodes, 2)))
    total = 0
    for mask in range(4):
        diff = [sum((1 if mask & (1 << i) else -1)*flows[i][k]
                    for i in range(3)) for k in range(3)]
        total += terms[mask]*terms[7-mask]*h(*diff)
    assert sp.Poly(total, *z).is_zero


def residuals(a, flows):
    # Base-three codes distinguish all vertex sums, even for coincident phases.
    data = []
    for mask, coeff in enumerate(a):
        indices = [i for i in range(len(flows)) if mask & (1 << i)]
        u, v, w = [sum(flows[i][k] for i in indices) for k in range(3)]
        data.append((sum(3**i for i in indices), coeff, u, v, w))
    eqs = {}
    for (i, x, u, v, w), (j, y, r, s, t) in combinations(data, 2):
        eqs[i+j] = eqs.get(i+j, 0) + x*y*h(u-r, v-s, w-t)
    assert len(eqs) == 3**len(flows)-len(a)
    return sum(bool(value) for value in eqs.values())


def verify(g):
    nodes = [(3*i+1, -2*i-2) for i in range(g)]
    flows = [[p**k-q**k for k in (1, 2, 3)] for p, q in nodes]
    a = []
    for mask in range(1 << g):
        z = [p if mask & (1 << i) else q for i, (p, q) in enumerate(nodes)]
        a.append(13*prod(x-y for x, y in combinations(z, 2))
                 * prod(i+2 for i in range(g) if mask & (1 << i)))
    assert all(a) and residuals(a, flows) == 0
    out = [a[0]]
    for mask in range(1, len(a)):
        bits = [1 << i for i in range(g) if mask & (1 << i)]
        if len(bits) == 1:
            out.append(a[mask])
            continue
        i, j = bits[:2]
        u, v = flows[i.bit_length()-1], flows[j.bit_length()-1]
        plus = h(*(x+y for x, y in zip(u, v, strict=True)))
        minus = h(*(x-y for x, y in zip(u, v, strict=True)))
        val, rem = divmod(-minus*out[mask-i]*out[mask-j], plus*out[mask-i-j])
        assert rem == 0
        out.append(val)
    assert out == a
    a[-1] *= 2
    assert residuals(a, flows) > 0
    print(f"g={g}: {3**g-2**g} coefficients, reconstruction and perturbation passed")


def main():
    symbolic()
    symbolic_cube()
    for g in (2, 3, 5, 10):
        verify(g)
    a = [1]*7+[2]
    assert residuals(a, [(1, 1, 1), (0, 0, 0), (0, 0, 0)]) == 0
    assert a[0]*a[3]*a[5]*a[6] != a[1]*a[2]*a[4]*a[7]
    print("ALL PASS")


if __name__ == "__main__":
    main()
