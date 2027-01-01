"""Part IV. One nonnegative control q, p = 0.

Check the elliptic pulse reversing X, the parity Lie brackets and
interpolation, and free-interval variations at extra positive energies.
Compare point variations with finite differences for a nonconstant
positive control. Finite checks do not certify global controllability.
"""
import numpy as np
import sympy as sp
from scipy.linalg import expm

E = np.eye(3, k=1)
X = E.T
Y = 1j*X@X


def bracket(a, b):
    return a*b-b*a


def algebra():
    e = sp.Matrix([[0, 1, 0], [0, 0, 1], [0, 0, 0]])
    x = e.T
    y = sp.I*x**2
    h = bracket(e, x)
    chain = [y]
    for _ in range(4):
        chain.append(bracket(e, chain[-1]))
    assert bracket(y, chain[3]) == 3*x
    assert bracket(h, y) == -2*y
    assert sp.Matrix.hstack(*(a.reshape(9, 1) for a in [e, x, h, *chain])).rank() == 8
    c, k, lam = sp.symbols("c k lam", real=True)
    assert sp.expand((sp.I*k*sp.eye(3)-e+c*x+lam*y).det() - sp.I*(-k**3+2*c*k+lam)) == 0
    for vals in ([0, 1, 2, 5], [0, 2, -2, 5]):
        v = sp.Matrix([[a**(2*j) for j in range(len(vals))] for a in vals])
        assert 3*v.rank()+5*(sp.diag(*vals)*v).rank() == 3+8*len(set(map(abs, vals))-{0})
    # Free frequencies at 1 and 8, with 27 as the unwanted energy.
    w = sp.sqrt(3)/2-sp.I/2
    roots = [w, sp.I, -sp.conjugate(w)]
    assert all(sp.simplify(a**3+sp.I) == 0 for a in roots)

    def frequencies(r):
        return {sp.expand(r*(a-b)) for a in roots for b in roots if a != b}
    used = frequencies(1) | frequencies(2)
    extra = frequencies(3)
    assert len(extra) == 6 and used.isdisjoint(extra)
    for b in roots[:2]:
        assert sp.simplify((b+roots[-1])/(3*b**2)) != 0


def pulses():
    c = 2*np.pi**2
    for lam in (0., 1., 8.):
        errors = []
        for delta in (.04, .02, .01, .005, .0025):
            # Conjugate first to avoid exponentiating an ill-conditioned matrix.
            d = np.diag([delta, 1., 1/delta])
            a = E-c*X-lam*delta**3*Y
            t = d@expm((1-delta/c)*a)@np.linalg.inv(d)
            errors.append(np.linalg.norm(t-expm(X)))
        assert errors[-1] < .01 and errors[-1] < errors[0]/5, errors


def variation():
    rng = np.random.default_rng(185)
    q = rng.uniform(1., 9., 48)
    rows, forcing = [], []
    for lam in (0., 1., 3.):
        t = np.eye(3)
        columns = []
        for a in q:
            half = expm(.12*(E-lam*Y-a*X/2))
            mid = half@t
            v = np.linalg.solve(mid, X@mid)
            eps = 1e-6

            def perturbed(s, mid=mid):
                return np.linalg.solve(mid, expm(s*X)@mid)
            assert np.linalg.norm((perturbed(eps)-perturbed(-eps))/(2*eps)-v) < 1e-7
            columns.append(np.r_[v.real.ravel(), v.imag.ravel()])
            t = half@mid
        rows.extend(np.array(columns).T)
        if lam:
            y = np.linalg.solve(t, Y@t)
            forcing.extend(np.r_[y.real.ravel(), y.imag.ravel()])
    singular = np.linalg.svd(rows, compute_uv=False)
    assert singular[18] > 1e-6 and singular[19] < 1e-10, singular

    # At positive energies a Y variation can be compensated by X variations.
    positive = np.array(rows[18:])
    weights = np.linalg.lstsq(positive, forcing, rcond=1e-10)[0]
    assert np.linalg.norm(positive@weights-forcing) < 1e-9


def budgets():
    q, p = sp.symbols("Q P", positive=True)
    s = q/p
    x = q**2/p
    assert sp.simplify(s*q-x) == sp.simplify(s**2*p-x) == 0
    assert sp.simplify(x/s**sp.Rational(3, 2)-sp.sqrt(q*p)) == 0


def main():
    algebra()
    budgets()
    pulses()
    variation()
    print("ALL PASS")


if __name__ == "__main__":
    main()
