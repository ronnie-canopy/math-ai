"""Trace identities and checks for graph-ratio-growth.tex and graph-cycle-cost.tex.

Run with the shared environment from ashbaugh-hermi. Symbolic identities are
exact. The analytic join bounds use Arb and integer lower sums.
Floating point tests exercise analytic proofs and do not certify them.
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
    # Coefficients of T^-r in the exact large-index optimum (growth paper, Remark 3.3).
    C = sp.Poly(1+a*q-angle/h, q)
    coeff = [-sp.Rational(2, r)*(C**r).nth(r+2) for r in range(1, 5)]
    expected = [-2*kappa*h**2/3, 64*beta*h**2,
                2*fifth*h**4/15-96*beta*h**2,
                beta*(128*h**2+(576-64*a**2)*h**4)-3*(kappa*h**2/3)**2]
    assert all(sp.expand(u-v) == 0 for u, v in zip(coeff, expected, strict=True))
    # t=1/N. Multiply the root equation by the reciprocal eigenvalue p.
    p = R*b/t+(R**2+b**2)/3+(R**4-5*R**2*b**2+b**4)*t/(45*R*b)
    eq = p-R**2/3-R*b/t-(R**4/45+R*b**3/(3*t))/p-2*R*b**5/(15*t*p**2)
    assert sp.simplify(sp.series(eq, t, 0, 2).removeO()) == 0
    print("PASS symbolic phase through order six, four optimum coefficients and large-N correction")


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


def join_tests():
    """Joins at the lower frequency with both signs of the errors, including nearly cancelling cotangents."""
    rng = np.random.default_rng(233)
    size = 10000
    q = rng.uniform(.001, .055, size)
    t, u = rng.uniform(.02, .24, (2, size))

    def merge(a, b):
        return np.arctan(np.tan(a)+np.tan(b))

    y = -rng.uniform(.00001, .06, size)
    for mixed in (False, True):
        x = -y*rng.uniform(.001, .999, size) if mixed else -rng.uniform(.00001, .06, size)
        z = np.arctan(1/(1/np.tan(x)+1/np.tan(y)))
        assert np.all(z > np.maximum(x, y))
        assert np.all((z > 0) == mixed)
        slack = merge(t, u)+q*z-merge(t+q*x, u+q*y)
        assert np.all(slack >= q*(.6*abs(y) if mixed else .1*(abs(x)+abs(y))))
    # At large angles a partial derivative can be smaller than 3/5.
    assert (1+np.tan(1.)**2)/(1+4*np.tan(1.)**2) < .6
    print("PASS 20000 signed phase joins and one large-angle control")


def junction_tests():
    """Resolve two branches into a separate fork. Compute spectra without phases."""
    rng = np.random.default_rng(825)
    count = 0
    with mp.workdps(45):
        for n, beta in ((0, 3), (1, 2), (3, 1), (2, 3), (4, 0)):
            m = beta+16
            optimum, d, handle = optimized(m, n, beta)
            tips = list(range(3, 3+n))
            loops = list(range(3+n, 3+n+beta))
            arms = tips+loops
            for eps in (.003, .035):
                for case in ("pinned", "unequal", "dirichlet"):
                    edges = [(0, 1), (1, 2)]
                    lengths = [np.pi*(m-beta), eps]
                    # In the pinned test the joined high phase has error -eps,
                    # exactly cancelled by the short edge. This keeps lambda_k=1.
                    shift = np.arctan(2*np.tan(eps))
                    for i, v in enumerate(arms):
                        edges.append((2 if i < 2 else 1, v))
                        b = np.pi/2 if v in tips else float(handle)
                        lengths.append(b-shift if i < 2 else b)
                    edges += [(v, v) for v in loops]
                    lengths += [float(2*(mp.pi-d))]*beta
                    vertices = 3+n+beta
                    if case == "unequal":
                        for i in range(2, len(lengths)):
                            lengths[i] += rng.uniform(-eps, eps)
                    if case == "dirichlet":
                        edges += [(0, vertices), (0, vertices+1)]
                        lengths += [eps, 2*eps]
                        vertices += 2
                    eig = free_graph_spectrum(edges, vertices, np.array(lengths), tips, m+1)
                    if case == "pinned":
                        assert abs(eig[-1]-1) < 1e-8
                    assert eig[-1]/eig[0] < float(optimum)*(1-1e-9)
                    count += 1
    print(f"PASS {count} split junctions including phase-matched forks and extra fixed ends")


def wave_tests(threshold=None):
    """Move half waves off the stem while keeping lambda_k at one."""
    count = 0
    with mp.workdps(45):
        for n, beta in ((2, 0), (0, 1), (0, 2), (1, 1), (3, 1)):
            s = n+3*beta
            if threshold is None:
                a = n+5*beta
                m = beta+(11*a+4)//5
                assert 5*(2*m+s) >= 27*a > 5*(2*m-2+s)
            else:
                m = int(np.ceil((threshold*s-s)/2))
                assert 2*m+s >= threshold*s > 2*m-2+s
            ratio, d, handle = optimized(m, n, beta)
            tips = list(range(2, 2+n))
            loops = list(range(2+n, 2+n+beta))
            edges = [(0, 1)]+[(1, i) for i in tips+loops]+[(i, i) for i in loops]
            for odd, extra in ((0, 0), (0, 1), (1, 0), (2, 3), (0, m-beta-1)):
                if (odd and not beta) or (n+beta == 1 and extra and not odd):
                    continue
                # Extra lengths on both folded half-loops cost two stem half waves.
                lengths = [np.pi*(m-beta-2*odd-extra)]+[np.pi/2]*n+[float(handle)]*beta
                lengths[1] += extra*np.pi
                lengths += [float(2*(mp.pi-d))]*beta
                if odd:
                    lengths[-1] += 2*odd*np.pi
                eig = free_graph_spectrum(edges, n+beta+2, np.array(lengths), tips, m+1)
                assert abs(eig[-1]-1) < 1e-8
                relative = eig[-1]/(float(ratio)*eig[0])
                if odd+extra:
                    assert relative < 1-1e-9
                else:
                    assert abs(relative-1) < 1e-8
                count += 1
    label = "27a/5" if threshold is None else f"{threshold}s"
    print(f"PASS {count} spectra at threshold {label} with redistributed half waves")


def length_tests():
    """Cycle paper, Lemma 2.1 and Proposition 3.2. Include forbidden cycle contacts."""
    rng = np.random.default_rng(11233)
    a, b = rng.uniform(0, np.pi, (2, 200000))
    out = np.arctan2(np.ones_like(a), 1/np.tan(a)+1/np.tan(b))
    loss = np.pi+out-a-b
    mask = loss < 1/6
    for angle in (a, b, out):
        assert np.all(np.minimum(angle, np.pi-angle) <= loss+1e-13)
    assert mask.sum() > 200 and np.any(mask & (a < np.pi/2))
    # Two contacts, a chord, a free arm at the loop base, and two shared loops.
    graphs = [
        ([(0, 1), (1, 2), (1, 2), (2, 3)], [3], 1),
        ([(0, 1), (1, 2), (1, 2), (1, 2)], [], 2),
        ([(0, 1), (1, 2), (1, 1)], [2], 1),
        ([(0, 1), (1, 1), (1, 1)], [], 2),
    ]
    for edges, tips, beta in graphs:
        for _ in range(10):
            lengths = rng.uniform(.1, 5, len(edges))
            size = max(max(edge) for edge in edges)+1
            freq = np.sqrt(free_graph_spectrum(edges, size, lengths, tips, 14))
            cap = np.pi*(np.arange(14)+(len(tips)+3*beta)/2)
            assert np.min(cap-lengths.sum()*freq) >= np.pi/8
    print(f"PASS {len(loss)} join losses ({mask.sum()} small) and 560 forbidden-topology eigenvalues")


def uniform_tail_tests(threshold):
    """Extract coefficients on the Cauchy circle, independently of symbolic reversion."""
    with mp.workdps(60):
        h = mp.pi/2
        roots = [mp.exp(2j*mp.pi*j/128) for j in range(128)]
        for n, beta in ((1, 0), (2, 0), (0, 1), (1, 1), (0, 500), (1700, 8)):
            a = n+5*beta
            s = n+3*beta
            m = ((threshold-1)*s+1)//2
            T = mp.mpf(2*m+s)
            exact, _, _ = optimized(m, n, beta)
            values = []
            for root in roots:
                z = root/(6*a)
                flux = n*mp.tan(h*z)
                if beta:
                    theta = h*z+(1+z)*mp.atan(2*mp.tan(mp.pi*z/(1+z)))
                    flux += beta*mp.tan(theta)
                c = 1+a*z-mp.atan(flux)/h
                assert abs(c) < mp.mpf(5)/3
                values.append(c)
            approx = T**2
            for r in range(1, 17):
                terms = (c**r/root**(r+2) for c, root in zip(values, roots, strict=True))
                coeff = mp.fsum(terms)*(6*a)**(r+2)/128
                approx -= 2*coeff/(r*T**r)
                bound = 72*a**2*(10*a/T)**(r+1)/((r+1)*(1-10*a/T))
                assert abs(approx-exact) <= bound
            assert abs(approx/exact-1) < mp.mpf("1e-23" if threshold == 100 else "1e-11")
    print(f"PASS 96 truncation bounds through order sixteen at threshold {threshold}s")


def short_ring_tests():
    """Lemma 6.2 in the cycle paper. Exact determinant and lifted argument tests."""
    rng = np.random.default_rng(1416)
    pi = np.pi
    for m in (3, 4, 5):
        # Clear the edge denominators before expanding the cyclic determinant.
        y = sp.symbols(f"y:{m}")
        matrix = sp.eye(m)*sp.I
        transfer = sp.eye(2)
        den = sp.S.One
        for j, w in enumerate(y):
            k = (j+1) % m
            cot = sp.I*(w*w+1)/(w*w-1)
            csc = 2*sp.I*w/(w*w-1)
            matrix[j, j] += cot
            matrix[k, k] += cot
            matrix[j, k] = matrix[k, j] = -csc
            transfer = transfer*sp.Matrix([[w*w, w*w], [-1, 3]])
            den *= (w*w-1)/sp.I
        # Clear denominators in each row before using fraction-free elimination.
        factors = [(w*w-1)/sp.I for w in y]
        cleared = sp.diag(*(factors[j-1]*factors[j] for j in range(m)))*matrix
        det = sp.cancel(cleared.applyfunc(sp.cancel).det(method="domain-ge")/den)
        D = transfer.trace()-2**(m+1)*sp.prod(y)
        # Substitute exp(ix) = 1/w (conjugate for real lengths).
        assert sp.cancel(det-D.subs({w: 1/w for w in y})*sp.prod(y)**2) == 0

        if m == 5:  # Auxiliary extension in the notes only.
            continue
        size = 4096
        x = pi*rng.uniform(.03, 4.97, (size, m))
        x[:100] = pi*rng.integers(1, 5, (100, m))+rng.uniform(-1.e-4, 1.e-4, (100, m))
        form = np.zeros((size, m, m))
        T = np.broadcast_to(np.eye(2), (size, 2, 2))
        for j in range(m):
            k = (j+1) % m
            form[:, j, j] += 1/np.tan(x[:, j])
            form[:, k, k] += 1/np.tan(x[:, j])
            form[:, j, k] = form[:, k, j] = -1/np.sin(x[:, j])
            U = np.full((size, 2, 2), -1+0j)
            U[:, 0, :] = np.exp(2j*x[:, j, None])
            U[:, 1, 1] = 3
            T = T @ U
        length = x.sum(axis=1)
        phase = np.trace(T, axis1=1, axis2=2)-2**(m+1)*np.exp(1j*length)
        average = pi*np.floor(x/pi).sum(axis=1)+np.arctan2(1, np.linalg.eigvalsh(form)).sum(axis=1)
        assert np.min(phase.real) > -1e-11
        assert np.max(abs(average-length+np.angle(phase))) < 2.e-7

        # Direct strict counts with uniform loads, and a two-tip input in place of one.
        for j in range(100, 108):
            loads = rng.standard_cauchy((32768, m))
            for double in (False, True):
                if double:
                    a = np.arctan2(1, loads[:, 0]+rng.standard_cauchy(len(loads)))
                    loads[:, 0] = 1/np.tan(a+rng.uniform(0, pi))
                shifted = form[j]+loads[:, None, :]*np.eye(m)
                count = (np.linalg.eigvalsh(shifted) < 0).sum(axis=1)
                error = pi*(count.mean()+np.floor(x[j]/pi).sum())-average[j]
                assert abs(error) < .045+(np.arcsin(1/3) if double else 0)
    print("PASS three exact ring determinants, 8192 phase lifts and 32 random-load means")


def one_input_tests():
    """One-input Fourier bound, moment centres and the one-intermediate-tip charge."""
    pi = np.pi
    a = (np.arange(32768)+.5)*pi/32768
    m = np.minimum(a, pi-a)+2*np.where(a < pi/2, np.arctan(2*np.tan(a))-a, 0)
    coeff = np.fft.rfft(m)/len(a)
    assert coeff[0].real > 1 and 2*abs(coeff[1]) < .677 and 2*abs(coeff[2]) < .144
    u = np.exp(2j*np.linspace(0, pi, 10001))/3
    r = abs((1+u)/(3-u))
    assert np.min(1.03-.88*r-pi/7-2*np.angle(3-u)) > .005
    assert np.min(1-.677*r-.144*r**2-.142*r**3/(1-r)-1.03+.88*r) > -1e-12
    print("PASS first Fourier coefficients and 10001 rotations of a one-tip join")


def angle_quadratics():
    """Exact arithmetic for the three angle inequalities in Section 6."""
    x = sp.Symbol("x")
    z = sp.Symbol("z", nonzero=True)
    p = 3-2*z/3-z**2/9
    v = 1+2*z/3-z**2/3
    # Real part and imaginary magnitude divided by |sin| on the upper half circle.
    for q, X, Y in [(9*p, 28-6*x-2*x*x, 6+2*x),
                    ((9-z)**2, 80-18*x+2*x*x, 18-2*x)]:
        bar = q.subs(z, 1/z)
        assert sp.cancel((q+bar)/2-X.subs(x, (z+1/z)/2)) == 0
        assert sp.cancel((bar-q)/(z-1/z)-Y.subs(x, (z+1/z)/2)) == 0
    w2 = (10-6*x)*(2+2*x)
    assert sp.cancel(9*v*v.subs(z, 1/z)-w2.subs(x, (z+1/z)/2)) == 0
    for i, (a, b, t) in enumerate(((241, 971, 4), (416, 910, 4), (382, 924, 9))):
        X, Y = (28-6*x-2*x*x, 6+2*x) if i<2 else (80-18*x+2*x*x, 18-2*x)
        w = [0, (w2+sp.Rational(81, 4))/9, 10+6*x][i]
        r = [sp.Rational(244, 1000), sp.Rational(3141, 8000)+sp.Rational(37, 1000),
             sp.Rational(3141, 8000)][i]
        assert r-r**3/6 > sp.Rational(a, 1000)
        assert 1-r**2/2+r**4/24 < sp.Rational(b, 1000)
        f = sp.Poly(a*X/1000-t*(1-x*x)-(b*Y/1000)**2/(4*t)-w, x)
        assert f.degree() == 2 and f.LC() > 0 and f.discriminant() < 0
    print("PASS three angle inequalities by rational quadratic comparison")


def two_inputs_certificate():
    """For two chord-free inputs of radii <= 3/5, bound the loss using the mixed moment."""
    from flint import acb, arb, ctx

    with ctx.workprec(80):
        n = 2048
        h = arb.pi()/2
        step = arb.pi()/n
        coeffs = [acb(-214, 269), acb(-34, -164), acb(-45, -18),
                  acb(-34, -1), acb(-12, -9)]
        k = arb(384)/1000

        def g(z):
            return (334+sum((z**i*c.conjugate()).real for i, c in enumerate(coeffs, 1)))/1000

        # Upper bounds on the full circle and a lower bound at radius 3/5.
        mid = [acb(0, (2*j+1)*step).exp() for j in range(n)]
        bound = sum(i*abs(c) for i, c in enumerate(coeffs, 1))/1000
        upper = [g(z)+step*bound for z in mid]
        r = arb(3)/5
        inner = sum(i*abs(c)*r**i for i, c in enumerate(coeffs, 1))/1000
        assert min(g(z*r) for z in mid)-step*inner > arb(176)/1000
        assert 2*arb(176)/1000+k*(1-r*r) > arb(597)/1000

        # The mixed term depends only on the difference of the two indices.
        cross = [k*(1-(2*j*step).cos()+2*step) for j in range(n)]
        cot = [None]+[(i*step).cot() for i in range(1,n)]
        price = [upper[i]+(i+1)*step-h for i in range(n)]
        for i in range(n):
            for j in range(i+1):
                join = h-(cot[i]+cot[j]).atan() if j else 0
                assert join > price[i]+price[j]+cross[i-j], (i,j)
    print("PASS symmetric correction on 2048^2 cells, mean > 0.597 at radii <= 3/5")


def short_path_certificate():
    """Sharp cycle question. Short path products, independent pairs and a shared tip."""
    from math import comb

    from flint import acb, arb, ctx

    # Retain the dependence of the three arguments on the same rotations.
    def transfer(z):
        return (1+z)/(3-z)

    z, xi, eta = sp.symbols("z xi eta")
    y = xi*transfer(z)
    pair = (3-z)*(3-y)
    assert sp.cancel(pair-3*(3-z-xi/3-z*xi/3)) == 0
    triple = (3-z)*(3-eta/3)*3*(1-xi*transfer(z)*transfer(eta/3))
    assert sp.cancel(pair*(3-eta*transfer(y))-triple) == 0

    with ctx.workprec(80):
        pi = arb.pi()
        n = 512
        # Cover the upper half circle. Use conjugation and swapping for the second input.
        grid = [acb(0, arb(2*i+1, 1)*pi/(2*n)).exp()/3 for i in range(n)]
        for i, x in enumerate(grid):
            assert 2*abs((3-x).arg())+(abs((1+x)/(3-x))**2).asin() < pi/8
            for y in grid[:i+1]:
                for z in (y, y.conjugate()):
                    p = 3-x-z-x*z
                    debt = abs(p.arg())
                    r = abs((1+x+z-3*x*z)/p)
                    assert debt < arb(244)/1000
                    assert debt+(r/3).asin() < pi/8+arb(37)/1000

        # Upper bound for asin(sqrt(s)) by a line plus a positive eighth power.
        c, b, d = arb(236)/1000, arb(1155)/1000, arb(18)/100
        assert pi/6-1/(2*arb(3).sqrt()) < c and 2/arb(3).sqrt() < b
        for s in [arb(1)/2, arb(93)/100]:
            assert s.sqrt().asin() < c+b*s
        assert c+b+d > pi/2 and (b+8*d)**2*7 < 100
        moment = arb(sum(comb(7, j)**2*4**j for j in range(8)))/3**15
        assert moment < arb(75)/1000
        assert pi/2-(arb(1)/9).asin()-c-b/3-d*moment > pi/4+arb(37)/1000
        r = arb(3)/5
        tail = 4/pi*(r**3/9+r**4/16+r**5/(25*(1-r)))
        assert 1-arb(677)/1000*r-arb(144)/1000*r**2-tail > arb(488)/1000
    print("PASS two path product identities, independent rotations, one shared end and two requests")


def analytic_join_certificate():
    """Arb and integer lower sums for the analytic-input question in the notes.
    Used at a two-tip child against an arbitrary sibling in Section 6.
    """
    from flint import acb, arb, ctx

    n, scale = 2048, 10**6
    with ctx.workprec(80):
        pi = arb.pi()
        delta = pi/n
        mid = [acb(0, (2*i+1)*delta).exp() for i in range(n)]
        t = [i*delta for i in range(n+1)]
        cot = [None]+[x.cot() for x in t[1:-1]]
        coeff = [[acb(20, -195)/1000, acb(10, -45)/1000],
                 [acb(-50, -180)/1000, acb(-30, -15)/1000]]
        # Q(z,w) = sum c_ij z^i conjugate(w)^j. Use cell centres for Q.
        err = sum(abs(c)*(i+j+j/arb(3)**i) for i, row in enumerate(coeff, 1)
                  for j, c in enumerate(row, 1))*delta
        rate = sum(abs(c)*i/arb(3)**i for i, row in enumerate(coeff, 1) for c in row)

        def lower(x):
            return int((x*scale).lower().floor().unique_fmpz())

        def terms(z):
            return [z*(a+z*b) for a, b in zip(*coeff)]

        w = [x.conjugate() for x in mid]
        w2 = [x*x for x in w]
        base = np.empty((n, n), dtype=np.int64)
        for i, z in enumerate(mid):
            u, v = terms(z)
            for j in range(n):
                # B is increasing in both phases on (0,pi)^2.
                join = 0 if not i or not j else pi/2-(cot[i]+cot[j]).atan()
                base[i, j] = lower(pi+join-t[i+1]-t[j+1]-err-(u*w[j]+v*w2[j]).real)
        assert np.abs(base).max() < 6*scale
        leaves = []

        def cover(k, m):
            # Cover arg u in [2*pi*k/m, 2*pi*(k+1)/m].
            u = acb(0, (2*k+1)*pi/m).exp()/3
            a, b = terms(u)
            extra = np.array([lower((a*x+b*y).real-rate*pi/m) for x, y in zip(w, w2)],
                             dtype=np.int64)
            assert np.abs(extra).max() < scale
            low = (base+extra).min(axis=1)
            # Add 1 before bounding the Poisson density by a positive lower sum.
            assert low.min() >= -scale and low.max() < 6*scale
            # |d log P / d angle| <= 2r/(1-r^2) = 3/4. Use exp(-s) >= 1-s.
            factor = (1-3*(delta+pi/m)/4)*8/9
            weights = np.array([lower(factor/abs(z-u)**2) for z in mid], dtype=np.int64)
            assert weights.min() >= 0 and weights.max() <= 2*scale
            # n * 7 * 2 * scale^2 < 2^63, so the dot product is exact.
            bound = arb(int(weights @ (low+scale)))/(n*scale**2)-1
            if bound > arb(79)/100:
                leaves.append((m, lower(bound)))
            else:
                assert m < 16384, (k, m, bound)
                cover(2*k, 2*m)
                cover(2*k+1, 2*m)

        for k in range(16):
            cover(k, 16)
        print(f"PASS analytic input, {len(leaves)} arcs, largest subdivision "
              f"{max(m for m, _ in leaves)}, lower bound {min(v for _, v in leaves)}/{scale}")


def shared_moment_bound():
    """Earlier 3*pi/16 proof, retained to reproduce the shared-edge calculation."""
    t = sp.Symbol("t")
    i = sp.I
    def poly(expr):
        return sp.Poly(expr, t, domain=sp.ZZ_I)

    # xi = (1-it)/(1+it), Y = (25u+3)/(39-11u), u = xi*(1+z)/(3-z).
    # |Y|^2 = (l*Y + conjugate(l*Y) + e)/d on the unit circle.
    d = poly(2*(1521*(1+t**2)-429*(1-t**2)))
    e = poly(-2*(9*(1+t**2)+75*(1-t**2)))
    l = poly(234*(1+t**2)+975*(1+i*t)**2-33*(1-i*t)**2)
    lc = l.compose(poly(-t))
    w = poly(106**2+128**2*t**2)
    b = d*w
    y = d*poly((34-16*i*t)*(106-128*i*t))
    yc = y.compose(poly(-t))
    # Scale mixed moments by b**(j+k) to use only Gaussian integers.
    m = {}
    for j in range(6):
        for k in range(6):
            if not j or not k:
                m[j, k] = y**j*yc**k
            else:
                m[j, k] = w*(l*m[j, k-1]+lc*m[j-1, k]+e*b*m[j-1, k-1])
    q = poly(106+128*t*t)
    # arcsin x <= x + x^3/6 + (17/42)x^5 for 0 <= x <= 1.
    upper = 42*b**8*m[1, 1]+7*b**4*m[3, 3]+17*m[5, 5]
    full = (157*q-poly(400*44*t))*42*b**10-400*q*upper
    p = full.exquo(d*w**5).set_domain(sp.ZZ)
    assert p.degree() == 30
    # Cover [0,1/2], [1/2,1] and [1,infinity).
    for a, c in ((t, 2+2*t), (1+2*t, 2+2*t), (1+t, 1)):
        cert = p.transform(sp.Poly(a, t), sp.Poly(c, t))
        assert min(cert.all_coeffs()) > 0
    # Replacing 157/400 by 156/400 in this majorant fails at t=2/5. Also check against direct circular quadrature.
    assert (full-42*q*b**10).eval(sp.Rational(2, 5)) < 0
    z = np.exp(2j*np.pi*(np.arange(2048)+.5)/2048)
    for x in (0, sp.Rational(2, 5), 1, 4):
        xi = (1-1j*float(x))/(1+1j*float(x))
        u = xi*(1+z)/(3-z)
        Q = abs((25*u+3)/(39-11*u))**2
        for j in (1, 3, 5):
            exact = m[j, j].eval(x)/b.eval(x)**(2*j)
            assert abs(float(exact)-(Q**j).mean()) < 1e-13
    print("PASS shared-edge moment certificate on three intervals, degree 30")


def shared_edge_tests():
    """Retain the earlier pi/6 moment test and check the stronger conditional loss."""
    x = sp.Symbol("x")
    r = sp.sqrt(1-x)
    expansion = sp.series(1+x/(r*(3+r)), x, 0, 10).removeO()
    moments = [expansion.coeff(x, j) for j in range(1, 10, 2)]
    assert moments == [sp.Rational(a, b) for a, b in (
        (1, 4), (31, 256), (1471, 16384), (78079, 1048576), (4361215, 67108864))]
    poly = sp.series(sp.asin(x), x, 0, 9).removeO()
    bound = sum(poly.coeff(x, 2*j+1)*(m-moments[-1]) for j, m in enumerate(moments))
    bound += sp.Rational(11, 7)*moments[-1]
    assert bound < sp.Rational(299, 1000)
    z = np.exp(2j*np.pi*(np.arange(2048)+.5)/2048)
    q = abs((1+z)/(4-2*z))**2
    for j, m in enumerate(moments):
        assert abs((q**(2*j+1)).mean()-float(m)) < 1e-13
    rng = np.random.default_rng(812)
    least = np.pi
    for a, b, c in np.exp(2j*np.pi*rng.random((512, 3))):
        u = a*(1+z)/(3-z)
        v = b*(1+c/z)/(3-c/z)
        loss = np.pi/2-np.angle(3-u-v-u*v).mean()
        least = min(least, loss)
        # A mixed pair, sharing the cut at the lower or upper join of the longer path.
        t = c/z
        base = b/3
        upper = (1+t+base-3*t*base)/(3-t-base-t*base)
        second = 1-(1-abs(base)**2)*(1-((1+base)/(3-base)).real)/(1-base.real)
        assert abs((abs(upper)**2).mean()-second) < 1e-13
        for other in ((1+v)/(3-v), upper):
            assert (abs(other)**2).mean() < .5
            actual = np.pi/2-np.angle(3-u-other-u*other).mean()
            assert actual > np.pi/4+np.arcsin(1/9)
    assert least > 3*np.pi/8
    print(f"PASS five odd moments, tail bound {float(bound):.7f}, least shared-edge mean {least:.5f}")


def parent_tests():
    """Earlier pi/5 proof. Test both uses of the next join."""
    pi = np.pi
    h = pi/2
    t = (np.arange(4096)+.5)*pi/4096
    z = np.exp(2j*t)
    best = np.minimum(t, pi-t)+np.where(t < h, 2*(np.arctan(2*np.tan(t))-t), 0)
    for r, target in ((1/3, .71), (.5, .56), (.75, .245), (.95, .049)):
        for rot in np.exp(2j*np.linspace(0, pi, 97)):
            law = (1-r*r)/abs(z-r*rot)**2
            assert (law*best).mean() > target
    opposite = 2/(5+np.tan(t)**2+1/np.tan(t)**2)
    floor = 2/3*(1-2/np.sqrt(7))
    assert abs(opposite.mean()-floor) < 1e-13 and .98*floor > pi/20
    rng = np.random.default_rng(1173)
    least = 1.
    for a, b, c, rot in np.exp(2j*pi*rng.random((256, 4))):
        u = a*(1+z)/(3-z)
        y = c/z
        v = b*(1+y)/(3-y)
        out = rot*(1+u+v-3*u*v)/(3-u-v-u*v)
        R = abs(out)
        bound = 2/(1+(1+abs(u))/(1-abs(u))+(1+abs(v))/(1-abs(v)))
        assert np.min(1-R-bound) > -1e-12
        assert bound.mean() > floor
        least = min(least, .98*(1-R).mean())
        # A shared cut at the upper of the two joins in the longer path.
        base = a/3
        s = abs((1+base)/(3-base))**2
        joined = b*(1+y+base-3*base*y)/(3-y-base-y*base)
        second = (120*s*s-81*s+25)/(49*(1-s))
        assert abs((abs(joined)**2).mean()-second) < 1e-12
        assert second <= .5-2*s/3+1e-13
        transformed = abs((25*joined+3)/(39-11*joined))**2
        assert (100*transformed-75*abs(joined)**2-23*joined.real-2).max() < 1e-12
        assert transformed.mean() < .422
    assert least > pi/20
    print(f"PASS 256 parent configurations and mixed moments, analytic parent margin {.98*floor-pi/20:.6f}")



def junction_loop_tests():
    """Proposition 3.5. Compare folded phases with the unfurled graph, then test the limit."""
    count = 0
    with mp.workdps(50):
        for n, beta, m, winner in ((0, 6, 17, 3), (0, 6, 26, 0), (2, 3, 8, 2),
                                   (0, 5, 14, 3), (1, 3, 9, 1), (5, 1, 6, 0)):
            ratios = []
            for j in range(beta+1):
                ratio, d, handle = optimized(m, n+2*j, beta-j)
                tips = list(range(2, 2+n))
                bases = list(range(2+n, 2+n+beta-j))
                edges = ([(0, 1)]+[(1, i) for i in tips+bases]
                         +[(i, i) for i in bases]+[(1, 1)]*j)
                lengths = ([np.pi*(m-beta+j)]+[np.pi/2]*n+[float(handle)]*(beta-j)
                           +[float(2*(mp.pi-d))]*(beta-j)+[np.pi]*j)
                eig = free_graph_spectrum(edges, 2+n+beta-j, np.array(lengths), tips, m+1)
                assert abs(eig[-1]-1) < 1e-8 and abs(eig[0]*float(ratio)-1) < 1e-8
                ratios.append(ratio)
                count += 1
            assert ratios.index(max(ratios)) == winner
            assert (ratios[0] > ratios[1]) == (winner == 0)
        critical = 1+mp.sqrt(2)*mp.atan(mp.sqrt(2))
        for n, beta in ((0, 2000), (5000, 1000), (9995, 1)):
            a = n+5*beta
            for c in (mp.mpf('1.08'), mp.mpf('1.9'), critical-0.01, critical+0.01):
                m = beta+int(mp.nint((c-1)*a/2))

                def score(j):
                    return optimized(m, n+2*j, beta-j)[0]

                assert (score(1) > score(0)) == (c < critical)
                # Strict concavity in j at a fixed frequency makes the ratios unimodal.
                lo, hi = 0, beta
                while lo < hi:
                    j = (lo+hi)//2
                    if score(j+1) > score(j):
                        lo = j+1
                    else:
                        hi = j
                prediction = min(beta, max(0, a*(critical-c)/(3*critical-1)))
                assert abs(lo-prediction) < 2
    print(f"PASS {count} junction-loop spectra and 12 large-count comparisons")


def split_tree_tests():
    """Theorem 4.1. Local losses, grouping, the finite criterion and actual split spectra."""
    from flint import arb

    rng = np.random.default_rng(41927)
    h = np.pi/2
    rows = 50000
    x = rng.uniform(1e-6, h, rows)

    def phi(z):
        return np.arctan2(2*np.sin(z), np.cos(z))

    f = 2*phi(x)-x
    assert np.max((2*f-x)/3) < h/2
    z = rng.random(rows)*(h+phi(x))
    handle = h+x-phi(z)
    q = rng.uniform(.00001, .004, rows)
    angle = q*handle+phi(q*z)
    assert np.max(angle/q-2*h-2*phi(x)) < 1e-10
    small = x <= .05
    assert np.all(np.tan(angle[small]) <= (2*np.tan(q*h)+4.1*q*x)[small])
    d = np.pi*q/(1+q)
    theta = h*q+(1+q)*phi(d)
    assert np.all(np.tan(angle) <= np.tan(theta)-q*(3*h-x-f-63*q*q))
    # Build whole groups with random edge lengths up to the vanishing deficit.
    # Each leaf has at least h of reference mass. Check before and after each join.
    cases = 0
    for scale in (.3, 1., 3., 8.):
        q = scale/4096
        cap = rng.uniform(h, 3*h, (32, 1024))*q
        weight = np.tan(cap)
        K = 2+np.max(weight.sum(axis=1))
        assert K*weight.max() < 1
        deficit = rng.uniform(.01, h, cap.shape)
        actual = np.tan(cap-q*deficit)
        while actual.shape[1] > 1:
            left, right = deficit[:, ::2], deficit[:, 1::2]
            deficit = np.arctan(1/(1/np.tan(left)+1/np.tan(right)))
            actual = actual[:, ::2]+actual[:, 1::2]
            weight = weight[:, ::2]+weight[:, 1::2]
            edge = deficit*rng.uniform(0, .75, deficit.shape)
            actual = np.tan(np.arctan(actual)+q*edge)
            deficit -= edge
            assert np.all(actual <= weight-q*deficit*np.maximum(2, K*weight)+1e-12)
            cases += actual.size

    # Six loops, M=k-1. Enclose the first root by strict monotonicity.
    pi = arb.pi()
    half = pi/2

    def fold(x):
        return x+((2*x).sin()/(3-(2*x).cos())).atan()

    def target(u):
        return half*u+(1+u)*fold(pi*u/(1+u))

    def phase(m, u, j):
        return pi*(m-6+j)*u+((6-j)*target(u).tan()+2*j*(u*half).tan()).atan()-half

    for m, left, right in ((24, "0.01621204", "0.01621205"),
                           (25, "0.01564650", "0.01564652"),
                           (26, "0.01512325", "0.01512327"),
                           (27, "0.01463734", "0.01463736")):
        lo, hi = arb(left), arb(right)
        assert phase(m, lo, 0) < 0 < phase(m, hi, 0)
        if m == 24:
            assert phase(m, lo, 1) > 0
            continue
        u = lo.union(hi)
        t = target(u)
        total = 6*t.tan()
        p = 1/(1+total**2)
        if m == 27:
            assert p > arb(2)/3+27*u**2
            continue
        assert p < arb(2)/3+27*u**2
        assert p > arb(16)/25
        # Evaluate increasing factors at opposite ends, avoiding dependency on x.
        for i in range(1024):
            left, right = half*i/1024, half*(i+1)/1024
            upper = fold(u*half)+2*u*fold(right)
            assert upper < t < half
            cost = pi-left-(total.atan()-(5*t.tan()+upper.tan()).atan())/u
            assert cost < arb("0.72") and cost < arb("0.6")*(2*fold(left)-left)

    with mp.workdps(45):
        spectra = 0
        for n, beta, m in ((0, 6, 27), (0, 6, 17), (1, 3, 9), (2, 2, 12)):
            best = max(optimized(m, n+2*j, beta-j)[0] for j in range(beta+1))
            for _ in range(12):
                # A tree with two or three junctions, loops at both leaf and inner vertices.
                hubs = int(rng.integers(2, 4))
                edges = [(0, 1)]+[(i, i+1) for i in range(1, hubs)]
                lengths = [np.pi*(m-beta)]+list(rng.uniform(.02, 2., hubs-1))
                tips = list(range(1+hubs, 1+hubs+n))
                for tip in tips:
                    edges.append((int(rng.integers(1, hubs+1)), tip))
                    lengths.append(h*rng.uniform(.85, 1.15))
                size = 1+hubs+n
                for i in range(beta):
                    base = i+1 if i < hubs else int(rng.integers(1, hubs+1))
                    if i == 0 or (i > 1 and rng.integers(2)):
                        edges.append((base, size))
                        lengths.append(h*rng.uniform(.4, 1.3))
                        base, size = size, size+1
                    edges.append((base, base))
                    lengths.append(np.pi*rng.uniform(.9, 2.1))
                eig = free_graph_spectrum(edges, size, np.array(lengths), tips, m+1)
                assert eig[-1]/eig[0] < best
                spectra += 1
    print(f"PASS {rows} terminal bounds, {cases} grouped joins, four root brackets and 2048 Arb cells and {spectra} split spectra")



def threshold_tests():
    """Enclose margins used at 5T = 27a in Theorem 1.2, including the single free arm."""
    from flint import arb

    pi = arb.pi()
    h, ratio, bound = pi/2, arb(27)/5, arb(1012)/1000
    frac = pi**2/(3*ratio**3)
    x = bound*h/ratio
    assert frac < arb(21)/1000 and (1-frac)*bound**2 > 1
    assert x**2 < arb(87)/1000 and x.tan() < arb(31)/100
    assert 1/arb("0.36").tan()-arb("0.31") > 2
    assert arb("0.36")+bound*pi/7+arb("0.31") < h
    assert h/(1-frac-(pi/(2*ratio))**2) < 2
    assert h/(1-(pi/7)**2) < 2
    assert 18/arb(7)**3 < arb("0.053") < 3*(arb(1)/4-h/7)
    assert 2*(arb("6.6")+arb(9)/8)/ratio**3 < arb("0.1") < 3*(arb(1)/4-h/(2*ratio))
    assert arb("0.351")*bound < arb("0.36")
    assert h+2*(arb(1)/3).asin()+63*(bound/27)**2 < 3*pi/4
    assert 2*arb(2).atan()-pi/4 > 9*pi/20
    # The same upper estimate for epsilon cannot certify the closing margins at 5a.
    assert 8*(bound*h/5)**2 > arb(7)/10
    with mp.workdps(55):
        for n in (0, 1, 2, 5, 24, 200):
            for beta in (0, 1, 2, 8, 71):
                a = n+5*beta
                if not a:
                    continue
                m = beta+(11*a+4)//5
                T = 2*m+n+3*beta
                val, d, handle = optimized(m, n, beta)
                q = 1/mp.sqrt(val)
                angle = handle*q+mp.atan(2*mp.tan(q*(mp.pi-d)))
                t = mp.atan(n*mp.tan(q*mp.pi/2)+beta*mp.tan(angle))
                assert q*T < mp.mpf("1.012") and mp.sin(t)**2 < mp.mpf("0.087")
                assert mp.tan(angle) > mp.tan(q*mp.pi/2)+2*mp.pi*q
    print("PASS Arb margins and 29 first admissible indices at 5T >= 27a")


def linear_tests():
    """Test the capped sum and short terminal charges in Theorem 1.2."""
    rng = np.random.default_rng(20270101)

    def phi(x):
        return x+np.arctan2(np.sin(2*x), 3-np.cos(2*x))

    def merge(x, y):
        return np.arctan(np.tan(x)+np.tan(y))

    rows = 4096
    for n in (2, 8, 32):
        loops = rng.random((rows, n)) < .55
        scale = n+4*loops.sum(axis=1)
        q = rng.uniform(.05, 1, rows)*1.012/(5.4*scale)
        q[::7] = 1.012/(5.4*scale[::7])
        h = np.pi/2
        d = np.pi*q/(1+q)
        targets = np.where(loops, (h*q+(1+q)*phi(d))[:, None], (h*q)[:, None])
        # Include short shared-base handles, long loops and the optimum itself.
        z = rng.uniform(.001, 3*np.pi, (rows, n))
        z[::3] = np.pi-d[::3, None]
        z[1::4] = rng.uniform(.001, .99, z[1::4].shape)
        z[~loops] = 0
        v = rng.uniform(0, 4, (rows, n))
        v[1::4] = 0
        v[::6] = h+loops[::6]*phi(d[::6, None])
        high = v+phi(z)+np.pi*np.floor(z/np.pi)
        low = q[:, None]*v+phi(q[:, None]*z)
        delta = high-h*(1+2*loops)
        loss = (targets-low)/q[:, None]+delta
        assert np.min(loss) > -1e-11
        a, b = np.split((h+high) % np.pi, 2, axis=1)
        # The right-limit convention also gives zero for a pair of exact poles.
        joined = np.arctan2(np.sin(a)*np.sin(b), np.sin(a+b))
        sigma = np.pi+joined-a-b
        for x in (a, b):
            mask = x < h
            assert np.all(sigma[mask]+1e-12 >= 2*phi(x[mask])-x[mask])
        budget = sigma.sum(axis=1)
        short = np.maximum(-delta, 0).sum(axis=1)
        assert np.all(short <= (10/3)*budget+4*loss.sum(axis=1)+1e-9)
        cap = np.minimum(low, targets)
        shifted = np.arctan(np.tan(cap).sum(axis=1))+(low-cap).sum(axis=1)
        actual = low
        straight = np.zeros(rows)
        while actual.shape[1] > 1:
            first, second = np.split(actual, 2, axis=1)
            edge = q[:, None]*rng.uniform(0, .5, first.shape)
            actual = merge(first, second)+edge
            straight += edge.sum(axis=1)
        assert np.all(actual[:, 0] <= shifted+straight+1e-12)
        tangent = np.tan(targets).sum(axis=1)
        eps = tangent**2/(1+tangent**2)
        assert np.max(eps) < .087
        upper = np.arctan(tangent)+q*(delta.sum(axis=1)-(1-eps)*loss.sum(axis=1)+eps*short)
        assert np.all(shifted <= upper+1e-12)
    print("PASS 12288 capped angle sums, terminal charges and excess transfers")


def terminal_tests():
    """Compare the two terminal matrices after arbitrary symmetric exterior loads."""
    pi = np.pi
    rng = np.random.default_rng(20270101)
    rows = 16384
    a, b = rng.uniform(-5, 5, (2, rows))
    coupling = rng.choice([-1, 1], rows)*np.exp(rng.uniform(-2, 2, rows))
    p = abs(coupling)
    # The least phase displacement is the lifted centre minus the angular radius.
    centre = np.angle(a+b+1j*(1-a*b+p*p))
    centre += 2*pi*np.rint((np.arctan2(1, b)-centre)/(2*pi))
    radius = np.arccos(2*p/np.hypot(a+b, 1-a*b+p*p))
    e = centre-radius
    assert np.min(e) > -pi and np.max(e) < pi
    # Check the lift against elimination at independently chosen input angles.
    u = rng.uniform(0, pi, rows)
    pivot = a+1/np.tan(u)
    displacement = (pivot < 0)*pi+np.arctan2(1, b-p*p/pivot)-u
    assert np.min(displacement-e) > -1e-12
    assert np.max(displacement-centre-radius) < 1e-12
    length = np.where(coupling > 0, 2*pi, pi)+e
    old, new = np.zeros((2, rows, 2, 2))
    old[:, 0, 0] = a
    old[:, 1, 1] = b
    old[:, 0, 1] = old[:, 1, 0] = -coupling
    new[:, 0, 0] = new[:, 1, 1] = 1/np.tan(length)
    new[:, 0, 1] = new[:, 1, 0] = -1/np.sin(length)
    diff = np.linalg.eigvalsh(new-old)
    assert np.max(np.min(abs(diff), axis=1)) < 1e-8
    assert np.min(diff[e > 0, 0]) > -1e-8
    exterior = rng.normal(0, 3, (rows, 2, 2))
    exterior += exterior.swapaxes(1, 2).copy()
    before = (np.linalg.eigvalsh(old+exterior) < 0).sum(axis=1)
    after = (np.linalg.eigvalsh(new+exterior) < 0).sum(axis=1)
    assert np.all(after+np.floor(e/pi) <= before)
    assert all(np.any((e*i > 0) & (coupling*j > 0)) for i in (-1, 1) for j in (-1, 1))
    # e = 0, A = B = p. A slightly shortened full turn costs one pinned mode less.
    for p in (.1, 1, 10):
        for x in (-.1, -.001, -.00001):
            delta = np.array([[1/np.tan(x)-p, p-1/np.sin(x)],
                              [p-1/np.sin(x), 1/np.tan(x)-p]])
            assert np.linalg.eigvalsh(delta)[1] > 0
    print("PASS 16384 terminal replacements and the zero-phase limit")



def rank_three_tests():
    """Matrix trace bound, path lifts, two marked paths and subdivided K4."""
    pi = np.pi
    h = pi/2
    kappa = np.arcsin(1/3)
    rng = np.random.default_rng(33019)
    rows = 8192

    def theta(matrix):
        return np.arctan2(1, np.linalg.eigvalsh(matrix)).sum(axis=-1)

    def index(matrix):
        return (np.linalg.eigvalsh(matrix) < 0).sum(axis=-1)

    def angle():
        return rng.uniform(.015, 4*pi-.015, rows)

    def edge(t):
        mat = np.zeros((rows, 2, 2))
        mat[:, 0, 0] = mat[:, 1, 1] = 1/np.tan(t)
        mat[:, 0, 1] = mat[:, 1, 0] = -1/np.sin(t)
        return mat

    def matrices():
        t = rng.normal(size=(rows, 2, 2))*np.exp(rng.uniform(-6, 6, (rows, 1, 1)))
        return t+t.swapaxes(1, 2)

    a, b = matrices(), matrices()
    x = np.exp(rng.uniform(-6, 6, rows))
    x[::4] = 1
    c = np.zeros_like(a)
    c[:, 0, 0], c[:, 1, 1] = x, -1/x
    assert np.all(theta(a)+theta(-c-a) <= 2*pi+2*np.arctan(x/2)+1e-10)
    assert np.all(theta(a)+theta(b)+theta(c) <= 7*h+pi*index(a+b+c))
    # An escaping eigenvalue pair. The scalar maximum on the other pair
    # shows that the estimate with fixed x is attained in the limit.
    for s in (.001, 1., 50.):
        d = np.diag([-s/2, 1e9])
        other = np.diag([-s/2, 1/s-1e9])
        assert abs(theta(d)+theta(other)-2*pi-2*np.arctan(s/2)) < 1e-10

    def path(left, right, arm):
        matrix = np.zeros((rows, 2, 2))
        pivot = 1/np.tan(left)+1/np.tan(right)+1/np.tan(arm)
        matrix[:, 0, 0] = 1/np.tan(left)
        matrix[:, 1, 1] = 1/np.tan(right)
        column = 1/np.sin(np.stack([left, right], axis=1))
        matrix -= column[:, :, None]*column[:, None, :]/pivot[:, None, None]
        pinned = np.floor(left/pi)+np.floor(right/pi)+np.floor(arm/pi)+(pivot < 0)
        error = left+right+arm-pi*pinned-theta(matrix)
        assert np.max(abs(error)) <= kappa+1e-8
        remainder = arm % pi
        assert np.max(abs(error-remainder+h-np.arctan(.5/np.tan(arm)))) < 1e-8
        return matrix, pinned

    def direct(edges, arms, count):
        mat = np.zeros((rows, count, count))
        pinned = np.zeros(rows)
        for i, j, t in edges:
            piece = edge(t)
            mat[:, i, i] += piece[:, 0, 0]
            mat[:, j, j] += piece[:, 1, 1]
            mat[:, i, j] += piece[:, 0, 1]
            mat[:, j, i] += piece[:, 1, 0]
            pinned += np.floor(t/pi)
        for i, t in arms:
            mat[:, i, i] += 1/np.tan(t)
            pinned += np.floor(t/pi)
        return pinned+index(mat)

    l, r, u, v, t, y, z = (angle() for _ in range(7))
    a, f = path(l, r, y)
    b, g = path(u, v, z)
    edges = [(0, 2, l), (2, 1, r), (0, 3, u), (3, 1, v), (0, 1, t)]
    n = direct(edges, [(2, y), (3, z)], 4)
    assert np.array_equal(n, f+g+np.floor(t/pi)+index(a+b+edge(t)))
    length = l+r+u+v+t+y+z
    assert np.all(pi*(n+4)-length >= pi-2*kappa)
    # Rejoin the two arm tips and add a new fixed leaf there.
    arm = angle()
    n = direct(edges+[(2, 4, y), (3, 4, z)], [(4, arm)], 5)
    assert np.all(pi*(n+4.5)-length-arm >= pi-2*kappa)
    print("PASS 8192 matrix triples, 16384 lifted paths, 8192 two-arm theta graphs and 8192 K4 cores")



def rank_four_tests():
    """Scattering phase, residual matrix bounds and direct rank-four counts."""
    rng = np.random.default_rng(43017)
    pi = np.pi
    h = pi/2
    rows = 8192

    for m in (2, 3, 4, 7):
        u = np.r_[rng.uniform(0, h, rows), np.arctan(1/np.sqrt(m))]
        rho = (1-m)/(1+m)
        phase = np.angle(1+rho*np.exp(-2j*u))
        response = (1j-m*np.tan(u))/(1j+m*np.tan(u))
        assert np.max(abs(response-np.exp(2j*(phase+u)))) < 1e-12
        assert abs(phase.max()-np.arcsin(abs(rho))) < 1e-13
    assert abs(np.cos(2*np.arcsin(1/3))-7/9) < 1e-14

    def eig(mat):
        return np.linalg.eigvalsh(mat)

    def data(mat):
        angles = np.arctan2(1, eig(mat))
        theta = angles.sum(axis=1)
        gamma = 2*abs(mat[:, 0, 1])*np.prod(np.sin(angles), axis=1)
        assert gamma.max() <= 1+1e-11
        correction = np.arccos(np.minimum(gamma, 1))
        k = np.arctan(2*np.tan(correction))-correction
        bound = np.minimum(pi/8, np.minimum(angles, pi-angles)/2).sum(axis=1)
        assert np.max(k-bound) < 1e-10
        return theta, gamma, bound

    def matrix():
        a = rng.normal(size=(rows, 2, 2))*np.exp(rng.uniform(-5, 5, (rows, 1, 1)))
        return a+a.swapaxes(1, 2)

    a, b, c = matrix(), matrix(), matrix()
    x = rng.uniform(0, pi, rows)
    v = np.stack([np.cos(x), np.sin(x)], axis=1)
    t = np.exp(rng.uniform(-7, 7, rows))
    updated = a+t[:, None, None]*v[:, :, None]*v[:, None, :]
    ta, ga, _ = data(a)
    ty, gy, _ = data(updated)
    d = ta-ty
    assert d.min() > -1e-10 and np.max(d-2*np.arctan(t/2)) < 1e-10
    assert np.max(abs(ga-gy)-np.sin(d)) < 1e-10
    assert np.max(d+abs(ga-gy)/2-2*np.arctan(t)) < 1e-10

    def index(mat):
        return (eig(mat) < 0).sum(axis=1)

    def majorant(mat):
        theta, _, bound = data(mat)
        return theta+bound

    assert np.all(majorant(a)+majorant(b)+majorant(c) <= 4*pi+pi*index(a+b+c))
    assert np.all(majorant(a)+majorant(b)+majorant(-a-b) <= 4*pi)
    scale = np.exp(rng.uniform(-6, 6, rows))
    u, w = np.cos(x), np.sin(x)
    c[:, 0, 0] = scale*u*u-w*w/scale
    c[:, 1, 1] = scale*w*w-u*u/scale
    c[:, 0, 1] = c[:, 1, 0] = (scale+1/scale)*u*w
    tc = data(c)[0]
    for other, nu in [(b, index(a+b+c)), (-a-c, 0)]:
        tb, gb, _ = data(other)
        assert np.max(ta+tb+tc+(gb-ga)/2-7*h-pi*nu) < 1e-9

    def graph(size, edges, fixed):
        matrix = np.zeros((rows, size, size))
        pinned, length = np.zeros((2, rows))
        for i, j in edges:
            y = rng.uniform(.005, 3*pi, rows)
            length += y
            pinned += np.floor(y/pi)
            matrix[:, i, i] += 1/np.tan(y)
            matrix[:, j, j] += 1/np.tan(y)
            matrix[:, i, j] -= 1/np.sin(y)
            matrix[:, j, i] -= 1/np.sin(y)
        for i in fixed:
            y = rng.uniform(.005, 3*pi, rows)
            length += y
            pinned += np.floor(y/pi)
            matrix[:, i, i] += 1/np.tan(y)
        rank = len(edges)-size+1
        n = pinned+index(matrix)
        assert np.min(pi*(n-1+len(fixed)+1.5*rank)-length) >= pi

    # Three marked points 2,3,4 between endpoints 0,1.
    graph(5, [(0, i) for i in (2, 3, 4)]+[(i, 1) for i in (2, 3, 4)], [2, 3, 4])
    graph(5, [(0, 2), (2, 3), (3, 1), (0, 4), (4, 1), (0, 1)], [2, 3, 4])
    prism = [(0, 1), (1, 2), (2, 0), (3, 4), (4, 5), (5, 3), (0, 3), (1, 4), (2, 5)]
    bipartite = [(i, j) for i in range(3) for j in range(3, 6)]
    for edges, (i, j) in [(prism, (0, 1)), (prism, (0, 3)), (bipartite, (0, 3))]:
        graph(7, [e for e in edges if e != (i, j)]+[(i, 6), (6, j)], [6])
    print("PASS junction phases, 8192 rank-one changes, both trace bounds, "
          "16384 three-arm theta graphs and 24576 rank-four cores")



def cycle_tests():
    """Strict counts by pinning vertices, independently of the transfer proof."""
    rng = np.random.default_rng(17391)
    pi = np.pi
    h = pi/2
    rows = 4096

    def inertia(arcs, edges, strengths):
        mat = np.zeros((len(arcs), strengths.shape[1], strengths.shape[1]))
        for (i, j), x in zip(edges, arcs.T, strict=True):
            mat[:, i, i] += 1/np.tan(x)
            mat[:, j, j] += 1/np.tan(x)
            mat[:, i, j] -= 1/np.sin(x)
            mat[:, j, i] -= 1/np.sin(x)
        ii = np.arange(strengths.shape[1])
        mat[:, ii, ii] += strengths
        return np.floor(arcs/pi).sum(axis=1)+(np.linalg.eigvalsh(mat) < 0).sum(axis=1)

    for m in (2, 3, 4, 7):
        edges = [(i, (i+1) % m) for i in range(m)]
        arcs = rng.uniform(.0001, 4*pi, (rows, m))
        psi = rng.uniform(.0001, pi-.0001, (rows, m))
        n = inertia(arcs, edges, 1/np.tan(psi))
        excess = (arcs+psi).sum(axis=1)-(n+m)*pi
        assert np.max(excess) < (2*np.arcsin(1/3) if m == 2 else 0)
        if m == 2:
            v = np.arctan(np.sqrt(2))
            arcs, arms, goal = [v, pi+v], [h+v, v], 1
        else:
            arcs, arms, goal = [pi]*m, [pi]+[h]*(m-1), m
        w = np.array([1-1e-6, 1+1e-6])[:, None]
        psi = w*arms
        psi[:, 1:] += h
        left, right = inertia(w*arcs, edges, 1/np.tan(psi))+np.floor(psi/pi).sum(axis=1)
        assert left == goal and right == goal+m
        assert abs(sum(arcs)+sum(arms)-(goal+(m-1)/2+1.5)*pi
                   +(h-2*np.arcsin(1/3) if m == 2 else h)) < 1e-12

    edges = [(0, 1), (1, 2), (1, 2), (2, 0)]
    arcs = rng.uniform(.0001, 4*pi, (rows, 4))
    psi = rng.uniform(.0001, pi-.0001, rows)
    strengths = np.zeros((rows, 3))
    strengths[:, 0] = 1/np.tan(psi)
    n = inertia(arcs, edges, strengths)
    assert np.max(arcs.sum(axis=1)+psi-(n+2.5)*pi) < 0
    # Compare the centre of the parallel transfer with its distortion.
    t, s = arcs[:, 1:3].T
    c = 1/np.tan(t)+1/np.tan(s)
    p = abs(1/np.sin(t)+1/np.sin(s))
    offset = pi+np.arctan2(1, c+p)+np.arctan2(1, c-p)-t % pi-s % pi
    tangent = abs(1+c*c-p*p)/(2*p)
    assert np.min(offset-h-np.arctan(2*tangent)+np.arctan(tangent)) > -1e-10
    strengths = np.zeros((2, 3))
    strengths[:, 0] = 1/np.tan(w[:, 0]*h)
    left, right = inertia(w*[h, pi, pi, h], edges, strengths)
    assert left == 1 and right == 4
    # Cycle paper, Corollary 4.1, with a new Dirichlet arm at the common vertex.
    v = np.arctan(np.sqrt(2))
    for a in range(5):
        for b in range(5):
            if not a+b:
                continue
            pairs, lengths = [], []
            size = 1+2*a+3*b
            potential = np.zeros((2, size))
            potential[:, 0] = 1/np.tan(pi*w[:, 0])
            for i in range(1, 2*a+1, 2):
                pairs.extend([(0, i), (i, i+1), (i, i+1)])
                lengths.extend([h+v, v, pi+v])
                potential[:, i+1] = -np.tan(v*w[:, 0])
            for i in range(2*a+1, size, 3):
                pairs.extend([(0, i), (i, i+1), (i+1, i+2), (i+1, i+2), (i+2, i)])
                lengths.extend([h, h, pi, pi, h])
            left, right = inertia(w*lengths, pairs, potential)+[0, 1]
            assert left == a+b+1 and right >= a+b+2
            bound = pi*(a+b+1+a/2+1.5*(a+2*b))
            assert abs(bound-sum(lengths)-a*v-pi-a*np.arcsin(7/9)-b*h) < 1e-11

            if not a:
                # The coefficient 5/4 persists at arbitrarily high indices.
                for j in (2, 17, 250):
                    potential[:, 0] = 1/np.tan(j*pi*w[:, 0])
                    left, right = inertia(w*lengths, pairs, potential)+[j-1, j]
                    k = b+j+1
                    assert left < k <= right
                    assert abs((sum(lengths)/pi+j-(k-1))/(2*b)-1.25) < 1e-12

    # Cyclic strings of double edges, tested with the strict and inclusive counts.
    for m in range(1, 33):
        pairs, lengths = [], []
        for i in range(0, 2*m, 2):
            pairs.extend([(i, i+1), (i, i+1), (i+1, (i+2) % (2*m))])
            lengths.extend([v, pi+v, 2*v])
        potential = np.zeros((2, 2*m))
        potential[:, 0] = 1/np.tan(w[:, 0]*h)
        left, right = inertia(w*lengths, pairs, potential)
        assert left == m and right == 2*m
        gap = pi*(m+1.5*(m+1))-sum(lengths)-h
        assert abs(gap-m*np.arcsin(7/9)-pi) < 1e-10
        phases = rng.uniform(.02, 3*pi, (128, len(pairs)))
        arm = rng.uniform(.02, 3*pi, len(phases))
        loads = np.zeros((len(phases), 2*m))
        loads[:, 0] = 1/np.tan(arm)
        n = inertia(phases, pairs, loads)+np.floor(arm/pi)
        gap = pi*(n+1.5*(m+1))-phases.sum(axis=1)-arm
        assert np.min(gap-h-(m-1)*np.arcsin(7/9)) > -1e-10
    print("PASS 4096 cyclic chains and 32 asymptotically sharp constructions")

    print("PASS 16384 circles and 4096 theta graphs, plus sharp examples and 24 bridge assemblies")


if __name__ == "__main__":
    terminal_tests()
    rank_three_tests()
    rank_four_tests()
    cycle_tests()
    trace_tests()
    expansion_tests()
    loading_tests()
    graph_tests()

    join_tests()
    junction_tests()
    junction_loop_tests()
    split_tree_tests()
    threshold_tests()
    wave_tests()
    wave_tests(11)
    wave_tests(100)
    length_tests()
    short_ring_tests()
    one_input_tests()
    analytic_join_certificate()
    angle_quadratics()
    two_inputs_certificate()
    short_path_certificate()
    shared_moment_bound()
    shared_edge_tests()
    parent_tests()
    linear_tests()
    uniform_tail_tests(20)
    uniform_tail_tests(100)
