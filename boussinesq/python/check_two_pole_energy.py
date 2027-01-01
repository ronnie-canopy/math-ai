"""Exact checks for notes/two-pole-energy.md.

Compute the differential commutator by Leibniz's rule before specializing to
two poles. Reduce the scalar first integral using the Weierstrass addition
formula. Test the eigenfunction by Laurent coefficients, without fitting.
"""
import sympy as sp


def main():
    x, k, d, p, u, v, g, t, z, Q, w, T = sp.symbols("x k d p u v g t z Q w T")
    q, r = [sp.Function(name)(x) for name in ("q", "r")]
    op = {3: 1, 1: q, 0: q.diff(x) / 2 + r}
    aux = {4: 1, 2: 4*q/3 - 2*k, 1: 4*(q.diff(x)+r)/3,
           0: 5*q.diff(x, 2)/9 + 2*r.diff(x)/3 + 2*q**2/9 - 4*k*q/3}
    comm = [0]*7
    for a, b, sign in [(aux, op, 1), (op, aux, -1)]:
        for i, left in a.items():
            for j, right in b.items():
                for l in range(1, i+1):
                    comm[i+j-l] += sign*sp.binomial(i, l)*left*sp.diff(right, x, l)
    first = 2*(r.diff(x, 2) + (2*q-6*k)*r)/3
    scalar = (-q.diff(x, 4)/18 - q*q.diff(x, 2)/3 - q.diff(x)**2/6 - 4*q**3/27
              + 2*r**2/3 + k*q.diff(x, 2)/3 + 2*k*q**2/3)
    comm[1] -= first.diff(x)
    comm[0] -= first.diff(x, 2)/2 + scalar.diff(x)
    assert all(sp.expand(c) == 0 for c in comm)
    uv = 2*p*(u-v)**2 - 2*u*v*(u+v) + g*(u+v)/2 + t
    values = {q: 3*(k-u-v), r**2: 9*(p-k)*(u-v)**2,
              q.diff(x)**2: 9*(4*u**3+4*v**3-g*(u+v)-2*t+2*uv),
              q.diff(x, 2): -3*(6*u**2+6*v**2-g),
              q.diff(x, 4): -3*sum(120*y**3-18*g*y-12*t for y in (u, v))}
    assert sp.expand(scalar.xreplace(values) - (2*k**3-2*g*k-4*t)) == 0
    assert sp.expand(first.xreplace({q: values[q], r: 3*d*(u-v), r.diff(x, 2): 18*d*(u**2-v**2)})) == 0

    P = k + z**2
    p = k + d**2
    y = (1/x - d + ((z**2-P)/2 - (z+d)*(z+T))*x
         + ((z**3-3*z*P+Q)/6 - (z+d)*(z**2+2*z*T+2*p+P)/2)*x**2)
    a = 3*(k-x**-2-p-w*x)
    b = 3*d*(x**-2-p)
    energy = 4*z**3 + 6*k*z - 2*Q
    res = sp.expand(y.diff(x, 3) + a*y.diff(x) + (a.diff(x)/2 + b - energy)*y)
    assert all(res.coeff(x, -j) == 0 for j in range(2, 5))
    assert sp.expand(res.coeff(x, -1).subs(w, 2*(p-P)*T-Q)) == 0
    energy, y, z = sp.symbols("energy y z")
    cubic = -8*energy*y**3 - (12*k**2-4*g)*y**2 + 12*k*energy*y + energy**2 + 4*(4*k**3-g*k-t)
    disc = sp.Poly(sp.discriminant(cubic, y).subs(energy**2, z), z)
    assert disc.degree() == 3 and disc.LC() == -1728
    assert sp.expand(disc.TC()-1024*(3*k**2-g)**3*(4*k**3-g*k-t)) == 0
    # Rectangular lattices with e1=1 and a rational or quadratic threshold.
    for gv, kv, count in [(4, sp.Rational(11, 10), 2), (4, 2, 3),
                          (sp.Rational(243, 64), sp.Rational(9, 8), 2)]:
        test = sp.Poly(disc.as_expr().subs({g: gv, t: 4-gv, k: kv}), z)
        assert test.count_roots(0, sp.oo) - int(test.TC() == 0) == count
    negative = disc.as_expr().subs(k, -1)
    factor = 115964116992*(g**3-27*t**2)*(-g**2-54*g+72*t+243)**3
    assert sp.expand(sp.discriminant(negative, z)-factor) == 0
    h = sp.Symbol("h")
    bound = 27*(1-h)**2*(2+h)*(6+9*h+12*h**2+5*h**3)
    assert sp.expand(-negative.coeff(z, 1).subs({g: 3*h**2, t: -h**3})/256-bound) == 0
    for gv, tv, count in [(4, sp.Rational(1, 2), 1), (3, 0, 0), (2, 0, 0)]:
        test = sp.Poly(negative.subs({g: gv, t: tv}), z)
        assert test.count_roots(0, sp.oo) - int(test.TC() == 0) == count
    print("ALL PASS pole equations, fourth-order commutator, first integrals and band discriminants")


if __name__ == "__main__":
    main()
