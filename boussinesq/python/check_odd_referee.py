"""#222. Finite identities for the infinite-soliton proof.

Symbolic Lax commutators and threshold denominator, plus direct nonsymmetric
Gram solves versus trace derivatives, rational residues and both flows.
Use 55-digit arithmetic, tolerance 1e-32. No infinite truncation estimate.
"""
import mpmath as mp
import numpy as np
import sympy as sp
from scipy.linalg import expm


def algebra():
    x = sp.Symbol("x")
    q, p = (sp.Function(a)(x) for a in "qp")

    def dx(f, n=1):
        return sp.diff(f, x, n)

    def coef(A, B, k):
        return sum(a*sp.binomial(i, m)*dx(b, m)
                   for i, a in A.items() for j, b in B.items()
                   for m in range(i+1) if i+j-m == k)

    for kk in [True, False]:
        L = {3: 1, 1: q, 0: dx(q)/2+(0 if kk else sp.I*p)}
        if kk:
            A = {5: 9, 3: 15*q, 2: 45*dx(q)/2, 1: 35*dx(q, 2)/2+5*q*q,
                 0: 5*dx(q, 3)+5*q*dx(q)}
            qt = -dx(q, 5)-5*q*dx(q, 3)-25*dx(q)*dx(q, 2)/2-5*q*q*dx(q)
            pt = 0
        else:
            A = {2: -sp.I, 0: -2*sp.I*q/3}
            qt, pt = 2*dx(p), dx(q, 3)/6+2*q*dx(q)/3
        target = {1: qt, 0: dx(qt)/2+sp.I*pt}
        for k in range(max(A)+4):
            assert sp.expand(coef(A, L, k)-coef(L, A, k)-target.get(k, 0)) == 0
    r, t = sp.symbols("r t", real=True)
    for sign in [-1, 1]:
        k = r*(sign+sp.I*sp.sqrt(3))/2
        den = (-sp.I*t-k)*(-sp.I*t-sp.conjugate(k))
        assert sp.expand(den*sp.conjugate(den)-(t**2-r**2/2)**2-3*r**4/4) == 0
        assert sp.expand(9*((sp.I*k)**5-(sp.I*sp.conjugate(k))**5)-9*sp.sqrt(3)*r**5) == 0


def trace_identity():
    """#224. Test IX.4.2 on a nonreal Gram matrix with unequal masses."""
    k = [1+sp.I*sp.sqrt(3), -2+2*sp.I*sp.sqrt(3)]
    e = sp.Matrix([1+2*sp.I, 3-sp.I])
    c = [4, 9]
    C = sp.diag(2, 3)
    K = sp.diag(*k)
    b = [2*sp.im(z) for z in k]
    M = sp.diag(*[sp.Rational(1, v) for v in c])+sp.Matrix(2, 2,
        lambda i, j: sp.I*e[i]*sp.conjugate(e[j])/(k[i]-sp.conjugate(k[j])))
    shift = sp.diag(*[b[i]/c[i] for i in range(2)])
    assert (e*e.H+sp.I*(K*M-M*K.H)+shift).applyfunc(sp.simplify) == sp.zeros(2)
    L = C*M*C-sp.eye(2)
    assert sp.simplify(L[0, 1]-L[1, 0]) != 0
    prob = sp.eye(2)-(sp.eye(2)+L).inv()
    other = sp.eye(2)-(sp.eye(2)+L.T).inv()
    assert (prob.diagonal()-other.diagonal()).applyfunc(sp.simplify) == sp.zeros(1, 2)
    inv = M.inv().applyfunc(sp.simplify)
    lhs = sp.re(sp.expand_complex((e.H*K.H*inv*e)[0]))
    rhs = sum(b[i]*sp.re(k[i])*prob[i, i] for i in range(2))
    assert sp.simplify(lhs-rhs) == 0


def gram(roots, coeff, symmetric):
    n = len(roots)
    k = [mp.mpf(r)/2+1j*mp.sqrt(3)*abs(r)/2 for r in roots]
    b = [2*z.imag for z in k]
    speed = [9*mp.sqrt(3)*abs(z)**5 if symmetric else -2*v*z.real for z, v in zip(k, b, strict=True)]

    def data(x, t):
        g = mp.matrix([mp.sqrt(c)*mp.exp(1j*z*x+s*t/2) for c, z, s in zip(coeff, k, speed, strict=True)])
        T = mp.eye(n)+mp.matrix([[1j*g[i]*g[j].conjugate()/(k[i]-k[j].conjugate())
                                  for j in range(n)] for i in range(n)])
        return g, T

    def fields(x, t):
        g, T = data(x, t)
        w = mp.lu_solve(T, g)
        return tuple(3*sum(b[j]*abs(w[j])**2*k[j].real**m for j in range(n)) for m in (0, 1))

    def trace(x, m):
        inv = data(x, 0)[1]**-1
        return sum(b[j]*k[j].real**m*(1-inv[j, j]) for j in range(n))

    x = mp.mpf('0.35')
    g, T = data(x, 0)
    w = mp.lu_solve(T, g)

    def wave(z):
        return 1-1j*sum(w[j]*g[j].conjugate()/(z-k[j].conjugate()) for j in range(n))

    err = []
    for z in [mp.mpf(0), -1j*mp.mpf('.05'), -1j*mp.mpf('.8')]:
        ratio = wave(z)*mp.conj(wave(mp.conj(z)))
        err.append(abs(ratio-1+sum(b[j]*abs(w[j])**2/((z-k[j])*(z-mp.conj(k[j]))) for j in range(n))))
        assert abs(ratio) <= 1+2/mp.sqrt(3)
    q, p = fields(x, 0)
    err += [abs(q+3*mp.diff(lambda y: trace(y, 0), x)), abs(p+3*mp.diff(lambda y: trace(y, 1), x))]
    d = mp.diffs(lambda y: fields(y, 0)[0], x, 5)
    q, qx, qxx, qxxx, _, q5 = list(d)
    qt = mp.diff(lambda t: fields(x, t)[0], 0)
    if symmetric:
        err += [abs(p), abs(qt+q5+5*q*qxxx+25*qx*qxx/2+5*q*q*qx)]
    else:
        err += [abs(qt-2*mp.diff(lambda y: fields(y, 0)[1], x)),
                abs(mp.diff(lambda t: fields(x, t)[1], 0)-qxxx/6-2*q*qx/3)]
    print(n, symmetric, mp.nstr(max(err), 5))
    assert max(err) < mp.mpf("1e-32")


def coupling():
    """Alternating cross terms against two distinct outer blocks.

    The 3-by-3 positive matrices have cross terms with opposite signs.
    Check middle-channel decoupling and surviving outer dependence.
    """
    J = np.diag([1., -1., -1.])
    outer = []
    for vals in [(1., 3.), (2., 2.)]:
        M = np.diag([1.5, *vals])
        C = np.array([[0., .3, -.2], [.3, 0., 0.], [-.2, 0., 0.]])
        assert np.linalg.eigvalsh(M+C)[0] > 0
        for n in (32, 2048):
            T = np.linalg.matrix_power(expm(-J@(M-C)/(2*n))@expm(-J@(M+C)/(2*n)), n)
            err = np.linalg.norm(T[:, 0]-[np.exp(-1.5), 0., 0.])
            if n == 32:
                initial = err
            else:
                assert err < initial/50 and err < .002
                outer.append(T[1:, 1:])
    assert np.linalg.norm(outer[0]-outer[1]) > 1


def main():
    trace_identity()
    coupling()
    algebra()
    mp.mp.dps = 55
    gram([1], [2], False)
    gram([1, -.7, .12], [1e-6, 4, 1000], False)
    gram([1, -1, .75, -.75], [2, 2, .5, .5], True)
    print("ALL PASS")


if __name__ == "__main__":
    main()
