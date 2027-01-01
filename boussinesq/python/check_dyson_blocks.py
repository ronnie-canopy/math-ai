"""Local interval counting and monomial walks for notes/dyson-blocks.md.

Exact checks of the centering and stopped second moment, a finite difference
version of the local forced-solution decomposition, and the exchange Jacobian.
These do not simulate the random density of states or prove the tail estimates.
"""

from collections import defaultdict

import sympy as sp


def stopped_walk():
    # (probability, flip, log stretch). Include flips of different strengths.
    law = [(sp.Rational(1, 2), 0, 2), (sp.Rational(1, 4), 1, 3),
           (sp.Rational(1, 4), 1, -1)]
    q = sum(p*f for p, f, _ in law)
    c = sum(p*y for p, _, y in law)/(2*q)
    assert sum(p*(y-2*c*f) for p, f, y in law) == 0
    var = sum(p*(y-2*c*f)**2 for p, f, y in law)
    assert var > 0
    # Propagate the first four moments without stopping. At each step
    # the odd conditional moments change sign with the line index.
    full = {(1, 0): sp.Integer(1)}
    states = {(1, 0, 0): sp.Integer(1)}
    for n in range(1, 17):
        raw = defaultdict(int)
        for (sign, z), mass in full.items():
            for p, f, y in law:
                raw[sign*(-1)**f, z+sign*(y-2*c*f)] += mass*p
        full = raw
        assert sum(p*z for (_, z), p in raw.items()) == 0
        assert sum(p*z*z for (_, z), p in raw.items()) == n*var
        fourth = sum(p*z**4 for (_, z), p in raw.items())
        assert fourth <= 10*(n*var)**2
        for side in (-1, 1):
            assert sum(p for (_, z), p in raw.items() if side*z > 0 and 16*z*z >= n*var) >= sp.Rational(1, 100)
        nxt = defaultdict(int)
        for (sign, x, hit), mass in states.items():
            if hit:
                nxt[sign, x, hit] += mass
                continue
            for p, f, y in law:
                z = x+sign*y
                nxt[sign*(-1)**f, z, n if abs(z) >= 8 else 0] += mass*p
        states = nxt
        assert sum(states.values()) == 1
        assert sum(p*((x+c*(s-1))**2-var*(hit or n))
                   for (s, x, hit), p in states.items()) == 0


def recurrence():
    # With variable potential reconstruct every vector from two homogeneous
    # columns and a strictly causal kernel acting on the interior residual.
    for v in ([0]*8, [2, -1, 3, 0, 1, -2, 4, -1]):
        n = len(v)
        h = sp.diag(*v)
        for i in range(n-1):
            h[i, i+1] = h[i+1, i] = 1
        basis = sp.eye(n)
        steps = [basis[0, :], basis[1, :]]
        for i in range(1, n-1):
            steps.append(basis[i+1, :]-steps[-2]-v[i]*steps[-1])
        u = sp.Matrix.vstack(*steps)
        homogeneous, kernel = u[:, :2], u[:, 2:]
        assert homogeneous.rank() == 2
        assert homogeneous*basis[:2, :]+kernel*h[1:-1, :] == basis
        assert all(kernel[i, j] == 0 for i in range(n) for j in range(n-2) if i <= j+1)


def exchange():
    # S=-d²-q/4, q=-4*k² or 4*w² on the unit cell.
    k, w = sp.symbols("k w", positive=True)
    a = sp.Matrix([[sp.cosh(k), sp.sinh(k)/k], [k*sp.sinh(k), sp.cosh(k)]])
    b = sp.Matrix([[sp.cos(w), sp.sin(w)/w], [-w*sp.sin(w), sp.cos(w)]])
    eq = sp.Matrix([b.trace(), (a*b).trace()])
    point = {k: sp.pi/2, w: sp.pi/2}
    assert eq.subs(point) == sp.zeros(2, 1)
    assert sp.simplify(eq.jacobian([k, w]).det().subs(point)-8*sp.sinh(sp.pi/2)/sp.pi) == 0


def growth_identity():
    """Check the two coordinate gains and the signed variance correction."""
    a, b, x, y, u, w = sp.symbols("a b x y u w", real=True)
    z1, z2 = x+sp.I*y, u+sp.I*w
    solution = a*z1+b*z2
    flux = sp.im(sp.conjugate(z1)*z2)
    for z, dz, c in [(z1, -sp.I*b*solution, b), (z2, sp.I*a*solution, a)]:
        assert sp.expand(sp.re(sp.conjugate(z)*dz)-c**2*flux) == 0, "flux"
    assert sp.expand(sp.im(sp.conjugate(-sp.I*b*solution)*z2 +
                           sp.conjugate(z1)*sp.I*a*solution)-sp.conjugate(solution)*solution) == 0, "imag"
    # Variation of constants for X'=A X+X A^t + (h/2)g e2 e2^t.
    direction = sp.Matrix([-b, a])
    assert (direction*direction.T).diagonal() == sp.Matrix([[b*b, a*a]]), "direction"
    r, m, stretch, mean = sp.symbols("r m stretch mean", real=True)
    for flip in (0, 1):
        sign = (-1)**flip
        raw = sign*(r+2*m*stretch)+m*mean
        centered = sign*(r+m*mean+2*m*(stretch-flip*mean))
        assert sp.expand(raw-centered) == 0, "center"
    prob, k = sp.symbols("prob k", positive=True)
    var = prob*k**2+(1-prob)*(k*prob/(1-prob))**2
    assert sp.cancel(var-k**2*prob/(1-prob)) == 0, "var"


def main():
    growth_identity()
    stopped_walk()
    recurrence()
    exchange()
    print("ALL PASS")


if __name__ == "__main__":
    main()
