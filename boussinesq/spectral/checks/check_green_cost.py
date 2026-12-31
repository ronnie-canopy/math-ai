"""IX.3.3. Exact checks for the Green function and equality profiles.

The component estimate uses the open interval, so atoms at the ends
have zero weight. Check both branches, the derivative jump, scaled
flux, normalization, and the gap hypothesis on a critical example.
"""
import sympy as sp


def green():
    x, t, length = sp.symbols("x t L", real=True)
    left, right = x*(length-t)/length, t*(length-x)/length
    assert left.subs(x, 0) == right.subs(x, length) == 0
    assert sp.simplify((left-right).subs(x, t)) == 0
    assert sp.simplify(sp.diff(right-left, x)) == -1
    for kernel, gap in [(left, (t-x)*(length-t)), (right, t*(x-t))]:
        assert sp.expand(length*(length/4-kernel)-(t-length/2)**2-gap) == 0
    assert sp.simplify((16/length)*left.subs(t, length/2)/4-2*x/length) == 0
    assert sp.simplify((16/length)*right.subs(t, length/2)/4-2*(length-x)/length) == 0


def flux():
    x = sp.Symbol("x", real=True)
    f, theta = [sp.Function(n, real=True)(x) for n in ("f", "theta")]
    u = f**2*sp.exp(sp.I*theta)
    v = sp.conjugate(u)
    form = u.diff(x, 2)*v + v.diff(x, 2)*u - u.diff(x)*v.diff(x)
    expected = f**3*(4*f.diff(x, 2)-3*theta.diff(x)**2*f)
    assert sp.simplify(form-expected) == 0


def equality():
    length, q, p, lam = sp.symbols("L Q P lambda", positive=True)
    x = sp.Symbol("x", real=True)
    assert sp.integrate(2*(2*x/length)**4, (x, 0, length/2)) == length/5
    optimum = 4*sp.sqrt(p/(q*lam))
    excess = p*16/length + q*lam*length - 8*sp.sqrt(p*q*lam)
    assert sp.simplify(excess-q*lam*(length-optimum)**2/length) == 0
    # The critical-scale pair in notes/critical-gap.md has nonconstant
    # relative phase. Its linear span contains a simple interior zero.
    u = 2*sp.exp(-4*sp.I*x)-3*sp.exp(-sp.I*x)+sp.exp(5*sp.I*x)
    t = sp.pi/3
    a = sp.expand_complex(u.subs(x, t))
    assert a != 0
    h = sp.conjugate(a)*u - a*sp.conjugate(u)
    assert sp.simplify(sp.expand_complex(h.subs(x, t))) == 0
    assert sp.simplify(sp.expand_complex(h.diff(x).subs(x, t))) != 0


def main():
    green()
    flux()
    equality()
    print("ALL PASS: both Green branches, flux, cost equality, critical simple zero")


if __name__ == "__main__":
    main()
