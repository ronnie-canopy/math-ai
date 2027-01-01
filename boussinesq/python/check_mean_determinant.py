"""#233. Determinant/shell argument for indefinite flux in odd dimension.

Use exact rational noncommuting flux-preserving transfers. Check determinant
domination by the trace inequality and iterate the shell decay in matrix
order. Additional tests cover the spectral filter, logarithmic channel,
variational kernel and separated powers. They test algebra only.
"""

import sympy as sp


def positive(m):
    return all(m[:i, :i].det() > 0 for i in range(1, m.rows+1))


def variable_weight():
    """Check the varying exponent, its derivative margin and unit product."""
    t, c, d, k = sp.symbols("t c d k", positive=True)
    phase = sp.log(1+t)/k
    power = t*(c+d*sp.sin(phase))
    target = c+d*sp.sin(phase)+d*t*sp.cos(phase)/(k*(1+t))
    assert sp.simplify(power.diff(t)-target) == 0
    # Example with extreme rates 1/4 and 3/4.
    mid, radius, stretch = sp.Rational(1, 2), sp.Rational(1, 4), 2
    assert 0 < mid-radius*(1+1/stretch) < mid+radius*(1+1/stretch) < 1
    for degree in range(2, 18, 2):
        rates = [sp.Rational(2*j-degree, degree) for j in range(degree+1)]
        assert sum(rates) == 0 and max(map(abs, rates)) == 1
        assert min(1+r*(mid+radius) for r in rates) == sp.Rational(1, 4)


def finite_window():
    """A window of j shells with determinant bound K loses K² once."""
    # Model constants c=1/16, C=4. Use integer powers to test the
    # geometric tail threshold, including the bounded K case.
    for k in (1, 2, 4, 8, 16):
        blocks = (8*k*k).bit_length()
        j = 16*k*blocks
        assert 8*k*k*(16*k-1)**j <= (16*k)**j
    # In the normalized terminal mean the smallest eigenvalue is
    # at least 1/D times the initial one, determinant ratio at most K.
    d, k = sp.symbols("D K", positive=True)
    for n in range(3, 18, 2):
        largest = k/(1/d)**(n-1)
        assert sp.simplify(1/(d*largest)-1/(k*d**n)) == 0


def resolvent_filter():
    """Exact scalar filter and matrix test with a nonconstant potential."""
    x = sp.symbols("x", real=True)
    q = 1/(1+sp.I*x)
    for m in (1, 2, 7):
        assert sp.cancel(1-q**m-sp.I*x*sum(q**j for j in range(1, m+1))) == 0
    # A free scalar mode at the edge saturates the spectral bound.
    assert sp.simplify((q*sp.conjugate(q)).subs(x, 1)) == sp.Rational(1, 2)
    # Noncommuting diagonal weight. Check the absorptive conjugation
    # identity on a finite self-adjoint difference operator, for Q*.
    t = sp.diag(1, -2, 3, 0, -1)
    for j in range(4):
        t[j, j+1] = t[j+1, j] = 1
    w = sp.diag(1, 1, sp.Rational(9, 8), sp.Rational(9, 8)**2, sp.Rational(9, 8)**3)
    a = sp.eye(5)-sp.I*t
    b = w*a*w.inv()-a
    assert positive(sp.eye(5)/4-b.H*b)
    f = sp.eye(5)[:, 0]
    r = a.inv()
    assert w*f == f and w*r*w.inv() == (a+b).inv()
    for j in range(1, 6):
        u = w*r**j*f
        assert ((a+b)*u-w*r**(j-1)*f).expand() == sp.zeros(5, 1)
        assert (u.H*u)[0].expand() <= 4**j*((r*f).H*r*f)[0].expand()


def critical_channel():
    """Check the endpoint Gram integrals and the flux normalization."""
    x = sp.symbols("x", positive=True)
    for m in range(2, 18, 2):
        rates = [sp.Rational(2*j-m, m) for j in range(m+1)]
        primitives = [sp.log(x)]+[x**(1+t)/(1+t) for t in rates[1:]]
        for primitive, t in zip(primitives, rates, strict=True):
            assert sp.simplify(primitive.diff(x)-x**t) == 0
        assert sum(rates) == 0 and min(1+t for t in rates[1:]) > 0
    # Conjugate the indefinite flux by the mean square roots.
    b = sp.Matrix([[0, 0, 1], [0, -1, 0], [1, 0, 0]])
    root = sp.diag(3/x, 1, x)
    assert (root*b.inv()*root)**2 == sp.diag(9, 1, 9)


def critical_resolvent():
    """Variational minimum, shell integral and two-height differences."""
    t, r, d, x, y = sp.symbols("t r d x y", positive=True)
    w = t/(t*t+r*r)
    assert sp.cancel(w**2+(t*w-1)**2/r**2-1/(t*t+r*r)) == 0
    delta = 1/(t*t+r*r/d**2)-1/(t*t+r*r)
    assert sp.cancel(delta-(1-1/d**2)*r**2/((t*t+r*r/d**2)*(t*t+r*r))) == 0
    # At t=r the d=2 kernel is minimal on [0,r].
    assert sp.simplify(delta.subs({d: 2, t: r})*r**2) == sp.Rational(3, 10)
    # Backward integral after interchanging the two variables.
    for m in range(2, 18, 2):
        for j in range(1, m+1):
            a = sp.Rational(j, m)
            assert sp.simplify(y**(1-2*a)*sp.integrate(x**(2*a-1), (x, 0, y))-y/(2*a)) == 0
            assert sp.simplify(y**(sp.Rational(1, 2)-a)*sp.integrate(x**(a-1), (x, 0, y))-sp.sqrt(y)/a) == 0


def separated_channels():
    """A rank-one density with different powers has full interval rank."""
    r = sp.symbols("r", positive=True)
    for n in (3, 5, 7):
        gram = sp.Matrix(n, n, lambda i, j: sp.Rational(1, i+j+1))
        assert positive(gram)
        scale = sp.diag(*(r**i for i in range(n)))
        mass = r*scale*gram*scale
        vector = sp.Matrix([r**i for i in range(n)])
        assert mass.diff(r) == vector*vector.T
        assert sp.simplify(mass.det()-r**(n*n)*gram.det()) == 0


def jet_green():
    """Flux difference for a nonorthogonal projection and the cutoff error."""
    b = sp.Matrix([[0, 0, 1], [0, -1, 0], [1, 0, 0]])
    p = sp.Matrix([[1, 0, 0], [1+sp.I, 0, 0], [2, 0, 0]])
    assert p*p == p and p.H != p
    left = sp.I*(sp.eye(3)-p)*b.inv()
    right = -sp.I*p*b.inv()
    assert (right-left+sp.I*b.inv()).expand() == sp.zeros(3)
    assert (left.H*b*left-right.H*b*right-b.inv()+p*b.inv()+b.inv()*p.H).expand() == sp.zeros(3)
    t, eta = sp.symbols("t eta", positive=True)
    assert sp.simplify(1-t**2/(t**2+eta**2)).is_positive
    assert sp.simplify(t**2-t**4/(t**2+eta**2)).is_positive


def main():
    variable_weight()
    finite_window()
    resolvent_filter()
    critical_channel()
    critical_resolvent()
    separated_channels()
    jet_green()
    b = sp.Matrix([[0, 0, 1], [0, -1, 0], [1, 0, 0]])
    g = sp.eye(3)
    # A shell inequality cannot simply be inverted in the same direction.
    p = sp.diag(4, 1, sp.Rational(1, 4))
    assert p.T*b*p == b
    h = (g+p.T*p)/2
    factor = 2-1/(8*h.det())
    assert positive(factor*h-g)
    assert (factor*h.inv()-g.inv())[0, 0] < 0

    initial = g
    det_bound = 1
    ratios = []
    for j in range(1, 9):
        # Null shear followed by dilation, scaled differently at each step.
        t = sp.Rational((-1)**j, j+1)
        a = sp.Rational(6, 5)**j
        u = sp.Matrix([[1, t, t*t/2], [0, 1, t], [0, 0, 1]])
        p = u*sp.diag(a, 1, 1/a)
        assert p.T*b*p == b
        shell = p.T*p
        old = g
        g = (old+shell)/2
        assert g*old != old*g or j == 1
        assert g.det() >= 1 and shell.det() == 1
        # Eigenvalues of g^{-1/2} shell g^{-1/2} are at most 2.
        delta = 1/(8*g.det())
        assert positive(shell-delta*g)
        assert positive((2-delta)*g-old)
        inv = g.inv()
        assert positive(2*inv-b*g*b/(g.det()**2))
        assert positive(2*b*g*b-inv)
        det_bound = max(det_bound, g.det())
        ratios.append(1-delta/2)
        # Transfer the direct iteration to inverses only at its endpoints.
        decay = sp.prod(ratios)
        assert positive(decay*g-initial/2**j)
        assert positive(4*det_bound**2*decay*inv-initial.inv()/2**j)
    print("ALL PASS")


if __name__ == "__main__":
    main()
