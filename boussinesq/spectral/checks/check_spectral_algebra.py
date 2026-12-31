"""IX.2.1. Exact independent checks of the core, half pulse and cost savings.

Use the unmodified scalar equation for the core and exponentiate the full
nilpotent matrix before taking coordinates. No sampled energies or floats.
"""
import sympy as sp


def core():
    x = sp.Symbol("x", real=True)
    f = sp.Function("f")(x)
    q = -4*f.diff(x, 2)/f
    u = f**2
    assert sp.simplify(u.diff(x, 3)+q*u.diff(x)+q.diff(x)*u/2) == 0
    z = u.diff(x, 2)+q*u/2
    assert sp.simplify(z-2*f.diff(x)**2) == 0
    assert sp.simplify(2*z*u-u.diff(x)**2) == 0


def matching():
    m, c, a, b, h, k = sp.symbols("m c a b h k", real=True)
    # Normalize the incoming jet by its nonzero first coordinate.
    v = sp.Matrix([1, a+sp.I*b, h+sp.I*k])
    generator = sp.Matrix([[0, 0, 0], [-m/2, 0, 0], [-sp.I*c, -m/2, 0]])
    half = (generator/2).exp()
    assert (half*half-generator.exp()).applyfunc(sp.expand).is_zero_matrix
    _, slope, curvature = half*v
    equations = sp.Matrix([sp.re(slope), sp.im(curvature)])
    assert sp.simplify(equations.jacobian([m, c]).det()-sp.Rational(1, 8)) == 0
    sol = sp.solve(equations, [m, c], dict=True)
    assert sol == [{m: 4*a, c: 2*k-2*a*b}]
    # The full kick must take the jet to its conjugate reflection.
    target = sp.diag(1, -1, 1)*v.conjugate()
    assert (generator.exp()*v-target).subs(sol[0]).applyfunc(sp.expand).is_zero_matrix


def costs():
    x = sp.Symbol("x", positive=True)
    r = sp.Rational
    length = 2/x-r("2.35")
    bound = 4*x**3-r("0.9")*x**4
    q = 8*x**2/(length+r("2.88"))
    p = x**4*(2*length+r("3.68"))
    assert sp.factor(bound-q-x**4*(320-477*x)/(10*(200+53*x))) == 0
    assert sp.factor(bound-p-r("0.12")*x**4) == 0


def main():
    core()
    matching()
    costs()
    print("ALL PASS: core ODE, full and half transfer, strict cost remainders")


if __name__ == "__main__":
    main()
