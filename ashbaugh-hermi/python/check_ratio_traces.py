"""Trace identities and higher corrections for tex/graph-ratio-growth.tex.

Run with the shared environment from ashbaugh-hermi. Symbolic identities are
exact. Numerical tests exercise analytic proofs and do not certify them.
"""
import mpmath as mp
import numpy as np
import sympy as sp
from check_graph_ratios import free_graph_spectrum


def trace_tests():
    """Determinants in lambda, including hub-zero modes."""
    R, b, N, B, W, z = sp.symbols("R b N B W z")
    q = sp.sqrt(z)
    loaded = sp.cos(R*q)-W*q*sp.sin(R*q)
    K = N+2*B
    radial = sp.cos(R*q)*sp.cos(b*q)-K*sp.sin(R*q)*sp.sin(b*q)

    def moments(det, n):
        coeff = sp.series(det, z, 0, n+1).removeO()
        out = [0]
        for j in range(1, n+1):
            out.append(sp.expand(-j*coeff.coeff(z, j)
                                 - sum(out[i]*coeff.coeff(z, j-i) for i in range(1, j))))
        return out

    l = moments(loaded, 5)
    assert sp.expand(l[1]-R**2/2-W*R) == 0
    assert sp.expand(l[2]-R**4/6-2*W*R**3/3-W**2*R**2) == 0
    dn, dd = moments(sp.cos(b*q), 5), moments(sp.sin(b*q)/(b*q), 5)
    g = moments(radial, 5)
    for j in range(1, 6):
        assert dd[j] == sp.expand((b/sp.pi)**(2*j)*sp.zeta(2*j))
        assert dn[j] == sp.expand((4**j-1)*dd[j])
        mixed = g[j]+(N+B-1)*dn[j]+B*dd[j]
        star = g[j]+(K-1)*dn[j]
        assert sp.expand(star-mixed-B*(4**j-2)*dd[j]) == 0
        if j == 1:
            assert sp.expand(mixed-R**2/2-R*K*b-N*b**2/2-2*B*b**2/3) == 0
    # Exact equality of the second-order flux corrections for each branch.
    x = sp.Symbol("x")
    assert sp.integrate((x-x**2/2)**2, (x, 0, 1)) == sp.Rational(2, 15)
    assert (sp.integrate(((5*x-x**2/2)**2), (x, 0, 1))
            + sp.integrate((sp.Rational(9, 2)+x*(4-x)/2)**2, (x, 0, 4))
            == sp.Rational(434, 3))
    print("PASS five determinant moments, pairing and two pinned second moments")


def expansion_tests():
    """Expand the phase independently of the spectral root solver."""
    q, h, n, beta, R, b, t = sp.symbols("q h n beta R b t", positive=True)
    x = h*q

    def cut(p):
        return sp.series(p, q, 0, 7).removeO().expand()

    d = 2*x/(1+q)
    theta = cut(x+(1+q)*sp.atan(2*sp.tan(d)))
    flux = cut(n*sp.tan(x)+beta*sp.tan(theta))
    angle = cut(sp.atan(flux))
    a = n+5*beta
    kappa = a**3-n-77*beta
    fifth = 2*n+2170*beta-5*a**2*(n+77*beta)+3*a**5
    assert sp.factor(angle-(a*x-kappa*x**3/3+32*beta*x**3*q
                            +fifth*x**5/15-48*beta*x**3*q**2
                            +64*beta*x**3*q**3+(288-32*a**2)*beta*x**5*q)) == 0
    # t=1/N. Multiply the root equation by the reciprocal eigenvalue p.
    p = R*b/t+(R**2+b**2)/3+(R**4-5*R**2*b**2+b**4)*t/(45*R*b)
    eq = p-R**2/3-R*b/t-(R**4/45+R*b**3/(3*t))/p-2*R*b**5/(15*t*p**2)
    assert sp.simplify(sp.series(eq, t, 0, 2).removeO()) == 0
    print("PASS symbolic phase through order six and large-N correction")


def loading_tests():
    """Lagrange inversion at the Dirichlet limit and the point-mass limit."""
    y = sp.Symbol("y")
    h = sp.pi/2
    D = sum(2*sp.zeta(2*i)*(y/sp.pi)**(2*i) for i in range(1, 5))
    phi = h-(h-y)*D

    def lagrange(f, j):
        return sp.expand(f.diff(y)*phi**j).coeff(y, j-1)/j

    coeff = [sp.factor(2*lagrange(D, i+2)-lagrange(D**2, i+1)) for i in range(4)]
    assert coeff == [sp.zeta(2), 0, -9*sp.zeta(4)/4, 3*sp.zeta(2)**2/4]
    with mp.workdps(55):
        for r in (1, 3, 12):
            for n in (1, 2, 10, 1000, 10**9):
                lo = mp.mpf(0)
                hi = mp.pi/(2*r)
                for _ in range(170):
                    q = (lo+hi)/2
                    if mp.cot(r*q) > n*mp.tan(q/2):
                        lo = q
                    else:
                        hi = q
                star = q**-2
                loaded = mp.findroot(lambda p: mp.cot(r/mp.sqrt(p))-n/(2*mp.sqrt(p)),
                                     mp.mpf(r*n)/2+mp.mpf(r*r)/3)
                gap = mp.pi**2*(star-loaded)
                assert 0 < gap < 1
                if n == 10**9:
                    assert abs(gap-mp.pi**2/12) < mp.mpf("1e-7")
    print("PASS four Lagrange coefficients and fifteen loaded-star comparisons")


def optimized(m, n, beta):
    """Solve for frequency, with m=k-1, in the first pole interval."""
    h = mp.pi/2
    T = 2*m+n+3*beta

    def phase(q):
        d = mp.pi*q/(1+q)
        theta = h*q+(1+q)*mp.atan(2*mp.tan(d))
        return mp.pi*(m-beta)*q+mp.atan(n*mp.tan(h*q)+beta*mp.tan(theta))-h

    q = mp.findroot(phase, (1/mp.mpf(T), 1/mp.mpf(T-1)))
    d = mp.pi*q/(1+q)
    stem = h+mp.atan(2*mp.tan(d))
    assert 0 < q < mp.mpf(1)/(2*(m-beta))
    assert stem*q+mp.atan(2*mp.tan((mp.pi-d)*q)) < h
    return q**-2, d, stem


def graph_tests():
    """Check multiplicities and the optimized family against vertex inertia."""
    # Common poles give N modes at frequency pi and at 3 pi.
    for n in (1, 2, 4, 8):
        edges = [(0, 1)]+[(1, i+2) for i in range(n)]
        length = np.array([2.]+[.5]*n)
        eig = free_graph_spectrum(edges, n+2, length, range(2, n+2), 10+2*n)
        for j in (1, 3):
            assert np.sum(abs(eig-(j*np.pi)**2) < 1e-6) == n
    with mp.workdps(65):
        for n, beta in ((0, 1), (0, 3), (1, 2), (3, 1), (4, 0)):
            a = n+5*beta
            kappa = a**3-n-77*beta
            fifth = 2*n+2170*beta-5*a**2*(n+77*beta)+3*a**5
            for m in (beta+6, beta+12):
                ratio, d, stem = optimized(m, n, beta)
                tips = list(range(2, 2+n))
                loops = list(range(2+n, 2+n+beta))
                edges = [(0, 1)]+[(1, i) for i in tips+loops]+[(i, i) for i in loops]
                lengths = [np.pi*(m-beta)]+[np.pi/2]*n+[float(stem)]*beta
                lengths += [float(2*(mp.pi-d))]*beta
                eig = free_graph_spectrum(edges, 2+n+beta, np.array(lengths), tips, m+1)
                assert abs(eig[-1]-1) < 1e-8
                assert abs(float(ratio)*eig[0]-1) < 1e-8
            for m in (1000, 10000, 100000):
                T = 2*m+n+3*beta
                ratio, _, _ = optimized(m, n, beta)
                approx = (T**2-mp.zeta(2)*kappa/T+96*mp.zeta(2)*beta/T**2
                          +(3*mp.zeta(4)*fifth/4-144*mp.zeta(2)*beta)/T**3)
                # Both the sixth-order phase and inversion contribute at T^-4.
                h = mp.pi/2
                sixth = beta*(128*h**2+(576-64*a**2)*h**4)
                residual = (ratio-approx)*T**4-sixth
                assert abs(residual/(mp.zeta(2)*kappa/2)**2+3) < 200/T
                if n == 0 and beta == 1:
                    x = mp.findroot(lambda v: m*v+mp.atan(2*mp.tan(v))-mp.pi/2,
                                    mp.pi/(2*m+4))
                    assert abs((mp.pi/x-1)**2-ratio) < mp.mpf("1e-48")
    print("PASS eight common poles, ten graph spectra and fifteen high-index comparisons")


if __name__ == "__main__":
    trace_tests()
    expansion_tests()
    loading_tests()
    graph_tests()

