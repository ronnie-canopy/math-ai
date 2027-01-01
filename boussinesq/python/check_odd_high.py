"""IX.5.5. A single constant plateau in every odd order.

Check the change of jet basis directly and by its rational formula. Solve
the real matching problem including evanescent modes, and compare the
center jet with its reflection. These are high precision examples, not
interval proofs. The all-order argument is in the paper.
"""
import mpmath as mp
import sympy as sp


def algebra():
    x, a, p, q = sp.symbols("x a p q")
    for n in range(3, 24, 2):
        v = sum(q**(n-1-j)*p**j for j in range(n))-a/2
        assert sp.expand(2*(q-p)*v-a*(q+p)-2*(q**n-a*q-p**n)) == 0
    # Dual row applied to the D jet gives the interpolation numerator.
    for k in range(1, 5):
        r = sp.symbols(f"r:{k}")
        z = sp.symbols(f"z:{k}")
        s = sp.symbols(f"s:{k}")
        numerator = sum(s[i]*(x+r[i])*sp.prod(x-r[j] for j in range(k) if j != i)
                        for i in range(k))
        assert sp.expand(numerator.subs(x, 0)+sum(s)*sp.prod(-t for t in r)) == 0
        assert sp.expand(numerator).coeff(x, k) == sum(s)
        if k < 3:
            mat = sp.Matrix([[(u+t)/(u-t) for t in r] for u in z])
            expected = sp.Matrix([[1/(u-t) for t in r] for u in z])
            assert sp.cancel(mat.det()-2**(k-1)*(sp.prod(r)+sp.prod(z))*expected.det()) == 0


def basis(n, scale):
    k = n//2
    a = scale**(n-1)
    p = [mp.expjpi(-2*mp.mpf(j)/n) for j in range(1, k+1)]
    # Solve in q/scale to keep the large roots separated.

    def solve(z):
        return scale*mp.findroot(lambda w: w**n-w-scale**(-n), z, solver="newton")
    lower = [solve(mp.expjpi(-mp.mpf(j)/k)) for j in range(1, k)]
    modes = [solve(mp.mpf(j)) for j in (-1, 0, 1)]
    q = lower + modes + [t.conjugate() for t in lower]
    assert len(q) == n and all(t.imag < 0 for t in lower)

    def frame(roots, g):
        return mp.matrix([[t**j-(g/2 if j == n-1 else 0) for t in roots] for j in range(n)])

    mat = mp.matrix([[a*(u+t)/(2*(u-t)*(n*u**(n-1)-a)) for t in p] for u in q])
    assert mp.norm(frame(q, a)*mat-frame(p, 0)) < mp.mpf("1e-78")
    # Use the growing rows and the middle oscillatory row as coordinates.
    co = mat*mp.matrix([list(mat[j, :]) for j in [*range(k-1), k]])**-1
    assert all(abs(co[j, k-1]) > mp.mpf("1e-40") for j in (k-1, k+1))
    return q, co, frame(q, a)


def example(n):
    k = n//2

    def match(length, scale, report=False):
        q, co, frame = basis(n, scale)
        u = mp.matrix(k, 1)
        u[k-1] = 1
        for _ in range(12):
            v = co*u
            for j in range(k-1):
                u[j] = mp.expj(-2*(q[j]-q[k])*length)*v[j+k+2].conjugate()
        v = co*u
        for j in range(k-1):
            v[j] = u[j]  # avoid amplifying rounding error in the identity block
        y = mp.matrix([v[j]*mp.expj((q[j]-q[k])*length) for j in range(n)])
        if report:
            jet = frame*y
            assert max(abs(t.imag) for t in jet) < mp.mpf("1e-55")
            print(n, "R,L", mp.nstr(scale, 10), mp.nstr(length, 10),
                  "center error", mp.nstr(max(abs(t.imag) for t in jet), 4))
        return y[k-1].imag, y[k+1].imag

    scale = mp.root(12, n)
    q, co, _ = basis(n, scale)
    gap = [q[j]-q[k] for j in (k-1, k+1)]
    phase = [mp.arg(co[j, k-1]) for j in (k-1, k+1)]
    length = mp.mpf(20*n)
    target = [mp.nint((g*length+p)/mp.pi)*mp.pi for g, p in zip(gap, phase, strict=True)]

    def approx(l, r):
        q, c, _ = basis(n, r)
        return [(q[j]-q[k])*l+phase[i]+mp.arg(c[j, k-1]*mp.expj(-phase[i]))-target[i]
                for i, j in enumerate((k-1, k+1))]

    ll, rr = mp.findroot(approx, (length, scale), tol=mp.mpf("1e-80"))
    ll, rr = mp.findroot(match, (ll, rr), tol=mp.mpf("1e-80"))
    assert abs(mp.det(mp.mp.jacobian(match, [ll, rr]))) > 1
    match(ll, rr, True)


if __name__ == "__main__":
    mp.mp.dps = 115
    algebra()
    for order in [3, 5, 7, 9, 11, 13, 17]:
        example(order)
    print("ALL PASS")
