"""Finite controls for Paper 0 #339. See notes/review-paper-zero-339.md."""
from math import comb, factorial

import sympy as s


def observations():
    for p in range(3, 10):
        for h in range(1, p+1):
            depth = 2*p-1-h
            count = 0
            for d in range(2*p-1):
                first, last = max(0, d-p+1), min(p-1, d)
                lo, hi = max(0, d-depth), min(h-1, d)
                count += hi-lo+1
                assert hi-lo+1 == min(h, last-first+1)
                assert lo <= first
                mat = s.Matrix([[comb(j, k) for j in range(first, last+1)]
                                for k in range(lo, hi+1)])
                assert mat.rank() == hi-lo+1
            assert count == h*(2*p-h)
            if h <= p-2:
                u = s.zeros(p)
                dmat = s.zeros(p)
                for j in range(p-1):
                    u[j, j+1] = 1
                for j in range(1, h+1):
                    dmat[j, j+p-1-h] = j
                assert dmat.rank() == h and u*dmat-dmat*u == u**(p-h)
                assert not any(dmat[0, :])
    print("Rank-sensitive tests through order 9 passed")


def singular():
    x = s.Symbol("x")
    for p in range(3, 10):
        # W=D-(p-1)/x. Use actual differentiated jets of W on free polynomials.
        def wave(d, p=p):
            if d < 0:
                return s.Integer(0)
            f = x**d/factorial(d)
            return s.diff(f, x)-(p-1)*f/x

        def jet(d, p=p, wave=wave):
            return s.Matrix([s.diff(wave(d), x, j).subs(x, 2) for j in range(p)])
        degrees = [*range(p-1), 2*p-1]
        basis = s.Matrix.hstack(*(jet(d) for d in degrees))
        assert basis.det()
        images = []
        for j in range(1, p):
            transfer = basis.inv()*s.Matrix.hstack(*(jet(d-p-j) for d in degrees))
            assert transfer == s.eye(p)[:, p-1-j]*s.eye(p)[p-1, :]
            images.append(transfer[:, -1])
        assert s.Matrix.hstack(*images).rank() == p-1
    print("Common covector and p-1 independent images at zero passed")


def wronskian():
    x, z = s.symbols("x z")
    # Polynomial subspaces, including non-monomial bases. Check the entire
    # Laurent polynomial by an independent inverse on free solution jets.
    for p, basis in [(3, [x+2, x**2+5]), (4, [1+x, x**3+x**2]),
                     (3, [x, x**2, x**5+2*x**2])]:
        m = len(basis)
        tau = s.wronskian(basis, x)

        def dress(f, basis=basis, tau=tau):
            return s.cancel(s.wronskian([*basis, f], x)/tau)
        # W exp(zx) with the exponential removed, by expanding the last column.
        col = s.Matrix([z**j for j in range(m+1)])
        mat = s.Matrix([[s.diff(f, x, j) for f in basis] for j in range(m+1)])
        amp = s.cancel(mat.row_join(col).det()/tau)
        jets = [amp]
        for _ in range(p-1):
            jets.append(s.cancel(s.diff(jets[-1], x)+z*jets[-1]))
        target = 1
        for k in range(1, max(s.degree(f, x) for f in basis)+1):
            dt = sum(s.wronskian([s.diff(f, x, k) if i == j else f
                                  for j, f in enumerate(basis)], x) for i in range(m))
            target += s.diff(dt/tau, x)/z**(k+1)
        assert all(dress(s.diff(f, x, p)) == 0 for f in basis)
        for point in (2, 3):
            vals = [s.Poly(a.subs(x, point), z) for a in jets]
            # Reduce z^p to lambda. In free derivative coordinates column j
            # is the coefficient of z^j in the reduced jet.
            a = s.Matrix(p, p, lambda i, j, vals=vals, p=p: sum(c*z**(k-j)
                         for (k,), c in vals[i].terms() if k % p == j))
            left = s.Matrix([[z**(p-1-j) for j in range(p)]])
            got = vals[0].as_expr()*(left*a.inv())[p-1]
            assert s.cancel(got-target.subs(x, point)) == 0
    print("Wronskian identity via inverse jet matrices passed")


def cubic():
    x, z = s.symbols("x z")
    f, h, q, q0 = [s.Function(a)(x) for a in ("f", "h", "q", "q0")]
    u = s.Matrix([[0, 1, 0], [0, 0, 1], [z-q0-q.diff(x)/2, -q, 0]])
    b = s.Matrix([[f.diff(x, 2)/6+2*q*f/3-h.diff(x)+s.Rational(1, 3),
                   h-f.diff(x)/2, f]])
    db = b.diff(x)+b*u
    minor = b[1]*db[2]-f*db[1]
    alpha = h**2+q*f**2/3+f*f.diff(x, 2)/3-f.diff(x)**2/4
    assert s.expand(minor-alpha+f/3) == 0
    r, t = (f.diff(x)/2+h)/f, (f.diff(x)/2-h)/f
    flux = f*(r.diff(x)+r*r+t.diff(x)+t*t-r*t+q)
    assert s.cancel(f*(flux-1)-3*minor) == 0
    # Counterexample from the old zero-interval condition.
    other = b[0]*db[2]-f*db[0]
    assert other.subs({f: s.Rational(1, 3), q: 3, q0: 0, h: 0, z: 1}).doit() == -s.Rational(1, 9)
    print("Cubic minors, flux and zero-interval control passed")


if __name__ == "__main__":
    cubic()
    observations()
    singular()
    wronskian()
    print("ALL PASS")
