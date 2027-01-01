"""Test regular differentials and cycles on the singular (3,4,5) curve.
Use exact dressed jets from the Wronskian of x,x^2, plus a free control.
Compare theta derivatives and the shifted first row against a Wronskian.
Individual oriented cycles have diagonal poles. Sum before testing gaps.
"""
import sympy as sp


def frame(x, phase, cusp=False):
    t = sp.Symbol("t")
    q = t**2-2*t/x+2/x**2 if phase else 1
    if cusp:
        q = t-1/x
    rows = []
    for _ in range(3):
        rows.append([sp.expand(q).coeff(t, i) for i in range(3)] +
                    [sp.expand(q).coeff(t, i) for i in range(3, 5)] + [0])
        q = sp.diff(q, x)+t*q
    f = sp.Matrix(rows)
    return (f[:, :3]+t**3*f[:, 3:]).subs(x, phase)


def main():
    a, b, c, t, x = sp.symbols("a b c t x")
    y = sp.Symbol("y")

    def direction(g, u):
        return -sp.diff(g, x)/u**2-sp.diff(g, y)/u**3

    kernels = []
    for phase, cusp in [(0, False), (1, False), (2, False), (2, True)]:
        f = frame(x, phase, cusp)
        w = f*sp.Matrix([1, t, t**2])
        v = sp.Matrix([[t**2, t, 1]])*f.inv()
        assert sp.cancel((v*w)[0]) == 3*t**2
        for j, entry in enumerate(w[0]*v):
            poly = sp.Poly(sp.cancel(entry*t**3), t)
            assert poly.degree() == 5-j and poly.LC() == 1
            assert not poly.nth(2)
        k = sp.cancel((v.subs(t, a)*w.subs(t, b))[0]/(a**3-b**3))
        if phase:
            tau = sp.Matrix([[x, x**2+2*y], [1, 2*x]]).det()
            if cusp:
                tau = x  # pushforward from C[t^2,t^3], independent of the second time
            at = {x: phase, y: 0}

            hess = direction(direction(sp.log(tau), a), b)
            assert sp.cancel(-k*k.xreplace({a: b, b: a})-1/(a-b)**2-hess.subs(at)) == 0
            shifted = tau.subs({x: x-1/b, y: y-1/(2*b**2)})
            change = direction(sp.log(shifted/tau), a).subs(at)
            normalized = k*w[0].subs(t, a)/w[0].subs(t, b)
            assert sp.cancel(change+normalized-1/(a-b)) == 0
        kernels.append(k)
        if not phase:
            assert k == 1/(a-b)
        else:
            expected = 1-1/(phase*t)**2 if cusp else 1-2/(phase*t)**2+4/(phase*t)**3
            assert sp.cancel(w[0]*v[2]-expected) == 0
        forward = k*k.xreplace({a: b, b: c})*k.xreplace({a: c, b: a})
        assert sp.cancel((a-b)*forward).subs(a, b) != 0
        triple = sp.cancel((forward+forward.xreplace({a: b, b: a}))*(a*b*c)**3)
        assert all(max(m) <= 1 for m in sp.Poly(triple, a, b, c).monoms())
        if phase:
            assert sp.cancel(triple/(a*b*c)**3-direction(hess, c).subs(at)) == 0
        assert bool(triple) == bool(phase)
    pair = [k*k.xreplace({a: b, b: a}) for k in kernels]
    diff = sp.Poly(sp.cancel((a*b)**3*(pair[1]-pair[2])), a, b)
    assert diff and all(max(m) <= 1 for m in diff.monoms())
    # Local conditions on exp(x*t+y*t^2) times a section of O(n-1).
    for n, sign in [(2, -1), (1, 1)]:
        rows = [1, 2] if n == 2 else [2]
        e = [1, x, x**2/2+y]
        mat = sp.Matrix([[e[i-j] for j in range(n)] for i in rows])
        theta = x**2+sign*2*y
        assert sp.expand(2*mat.det()-theta) == 0
        rhs = sp.Matrix([sum(e[i-j]/a**(j+1) for j in range(i+1)) for i in rows])
        corr = mat.inv()*rhs
        kernel = 1/(a-b)-sum(corr[j]*b**j for j in range(n))
        pair = -kernel*kernel.xreplace({a: b, b: a})
        assert sp.cancel(pair-1/(a-b)**2-direction(direction(sp.log(theta), a), b)) == 0
    print("ALL PASS")


if __name__ == "__main__":
    main()
