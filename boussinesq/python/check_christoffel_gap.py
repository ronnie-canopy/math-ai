"""Finite checks for notes/christoffel-gap.md, Schubr's Question 2.

At gap radius d use incomplete gamma moments for exp(-x^2) and exp(-|x|).
Arb solves the full moment system and the even system independently. A
separate shifted Laguerre example tests the proposed shape at high degrees.
Moment matrices lose accuracy rapidly. Check ball widths before comparison.
For notes/christoffel-gap-extension.md also compare asymmetric Gaussian
tails with the predicted kernel and weighted zero laws. Use a monic
polynomial at i to avoid extracting poorly conditioned roots.
For notes/christoffel-gap-real.md use principal minors (subtraction
of two large products can erase a Wronskian). Also test real diagonals
on the exterior rays and a Gaussian with two open gaps.
For Christoffel III Section 6 check the two-step equality and compare
three length scales for scalar Hamiltonians. Use log sinh at large argument.
For the many-switch limit in the notes compare the elastica quadratures
with an ODE and integrate one logarithmic layer in a stable coordinate.
No convergence claim is certified by the finite tests.
"""

import numpy as np
from flint import acb, arb, arb_mat, ctx
from scipy.special import ellipe, ellipk


def moments(n, d, gaussian):
    if gaussian:
        # m_j = Gamma(j+1/2,d^2) on the two rays.
        m = [arb.pi().sqrt()*d.erfc()]
        for j in range(n):
            m.append((j+arb(1)/2)*m[-1] + d**(2*j+1)*(-d*d).exp())
    else:
        # m_j = 2 Gamma(2j+1,d) on the two rays.
        tail = 2*(-d).exp()
        m = [tail]
        for k in range(1, 2*n+1):
            tail = k*tail+2*d**k*(-d).exp()
            if k % 2 == 0:
                m.append(tail)
    return m


def diagonals(m, degrees, points):
    g = arb_mat([[m[(i+j)//2] if (i+j) % 2 == 0 else arb(0)
                  for j in degrees] for i in degrees])
    v = arb_mat([[x**j if j else arb(1) for x in points] for j in degrees])
    k = v.transpose()*g.solve(v)
    ans = [k[i, i] for i in range(len(points))]
    assert all(x > 0 and x.rel_accuracy_bits() > 120 for x in ans)
    return ans


def parity():
    count = 0
    with ctx.workprec(1024):
        for gaussian in (True, False):
            for radius in (1, 2):
                d = arb(radius)
                xs = [d*j/8 for j in range(9)]
                for n in (7, 8, 31, 32, 63, 64):
                    m = moments(n, d, gaussian)
                    full = diagonals(m, range(n+1), xs)
                    even = diagonals(m, range(0, n+1, 2), xs)
                    assert full[0].overlaps(even[0])
                    for i in range(1, len(xs)):
                        x = xs[i]
                        assert even[i-1] > even[i]
                        assert even[i] < full[i] < (1+(x/d)**2)*even[i]
                        count += 1
                    # At an off-centre point omitting the odd space is wrong.
                    assert not full[4].overlaps(even[4])
    print(f"{count} strict parity bounds, 24 overlapping centre enclosures and 24 negative controls")


def laguerre():
    # For |x| exp(1-x^2) on |x|>=1 the pushforward by x^2-1 is exp(-u) du.
    # The even degree-2m kernel equals the sum of squared L_j(-y^2), j<=m.
    # Use a recurrence, avoiding the moment system at these degrees.
    y = np.array([1., .9, .75, .5, .25, .1, 0.])
    prev, cur = np.zeros_like(y), np.ones_like(y)
    kernel = np.zeros_like(y)
    for j in range(10001):
        kernel += cur**2
        if j in (100, 1000, 10000):
            assert np.all(np.isfinite(kernel))
            ratios = np.log(kernel)/np.log(kernel[0])
            error = np.max(np.abs(ratios-y))
            # Parity bound gives a uniform additive enclosure of log K.
            bound = error+np.log(2)/np.log(kernel[0])
            print(f"degree {2*j}, grid error including parity allowance {bound:.5f}")
            assert bound < {100: .20, 1000: .08, 10000: .03}[j]
        prev, cur = cur, ((2*j+1+y*y)*cur-j*prev)/(j+1)


def ray_moments(n, scale):
    # Integral from 1 to infinity against exp(-(t/scale)^2).
    a = arb(scale)**2
    tail = (-1/a).exp()
    m = [arb.pi().sqrt()*scale*(1/arb(scale)).erfc()/2, a*tail/2]
    for j in range(2, 2*n+2):
        m.append(a*((j-1)*m[j-2]+tail)/2)
    return m


def unequal_tails(n):
    # On the negative ray the exponent is -t^2/4, on the positive ray -t^2.
    r, l = ray_moments(n, 1), ray_moments(n, 2)
    m = [a+(-1)**j*b for j, (a, b) in enumerate(zip(r, l))]
    g = arb_mat([[m[j+k] for k in range(n+1)] for j in range(n+1)])
    xs = [arb(t)/4 for t in range(-3, 4)]
    v = arb_mat([[(x**j if j else arb(1)) for x in xs]
                 + [int((1j**j).real), int((1j**j).imag), -m[n+1+j]]
                 for j in range(n+1)])
    coeff = g.solve(v)
    bulk = [arb(-2), arb(-3)/2, arb(3)/2, arb(2)]
    b = arb_mat([[x**j for x in bulk] for j in range(n+1)])
    diagonal = b.transpose()*g.solve(b)
    k = v.transpose()*coeff
    # Bound via the orthogonal complement of polynomials vanishing at 0.
    for j, x in enumerate(xs):
        assert k[j, j].rel_accuracy_bits() > 100
        if j != 3:
            assert (1-x*x)*k[j, j]*k[3, 3] < k[j, 3]**2 < k[j, j]*k[3, 3]
    assert not k[0, 0].overlaps(k[6, 6])
    # Logarithmic derivative of p_{n+1} at i gives the full weighted mass.
    z = acb(0, 1)
    val, deriv = acb(1), acb(0)
    for j in reversed(range(n+1)):
        val, deriv = z*val+coeff[j, 9], z*deriv+val
    mass = -(deriv/val).imag
    scale = (k[7, 7]+k[8, 8]).log()/2
    assert mass.rel_accuracy_bits() > 100 and scale.rel_accuracy_bits() > 100
    bulk_errors = []
    for j, x in enumerate(bulk):
        density = (-x*x/(4 if x < 0 else 1)).exp()
        rho = abs(x)/(arb.pi()*((x*x-1)*2).sqrt())
        assert diagonal[j, j].rel_accuracy_bits() > 100
        bulk_errors.append(abs(diagonal[j, j]*density/(scale*rho)-1))
    print(f"unequal tails n={n}, max relative real error {max(map(float, bulk_errors)):.6f}")
    assert all(e < {32: .41, 64: .26, 128: .20}[n] for e in bulk_errors)
    ratios = [k[j, j].log()/k[3, 3].log() for j in range(7)]
    errors = [abs(a-(1-x*x).sqrt()) for a, x in zip(ratios, xs)]
    centre = abs(k[3, 3].log()/(2*scale)-1/arb(2).sqrt())
    weighted = abs(mass/scale-arb(1)/2)
    print(f"unequal tails n={n}: shape {max(map(float, errors)):.6f}, "
          f"centre {float(centre):.6f}, weighted mass {float(weighted):.6f}")
    return errors+[centre, weighted]


def asymmetric():
    with ctx.workprec(1024):
        for n, tol in [(32, .10), (64, .065), (128, .05)]:
            errors = unequal_tails(n)
            assert all(a < tol for a in errors[:-2])
            assert errors[-2] < .006 and errors[-1] < .09


def wedge(a, b, z):
    # Minor for rows i<j is -det(z-J[i+1:j])/prod(a[i:j]).
    rows = np.zeros((len(b), len(b)), dtype=complex)
    for i in range(len(b)-1):
        rows[i, i+1] = -1/a[i]
        for j in range(i+1, len(b)-1):
            rows[i, j+1] = ((z-b[j])*rows[i, j]-a[j-1]*rows[i, j-1])/a[j]
    return np.linalg.norm(rows)


def count_radius():
    # Exact equality case J = [[0,2],[2,0]], interval [-2,2].
    assert 2*wedge([2], [0, 0], 0) == 1
    rng = np.random.default_rng(429)
    count = 0
    largest = 0.
    for size in (3, 5, 9, 16):
        for trial in range(12):
            a = np.exp(rng.uniform(-1, 1, size-1)) if trial else np.ones(size-1)
            b = rng.uniform(-1.5, 1.5, size) if trial else np.zeros(size)
            jac = np.diag(b)+np.diag(a, 1)+np.diag(a, -1)
            eig, vectors = np.linalg.eigh(jac)
            mass = vectors[0]**2
            # Check the wedge against both fundamental solutions in the free case.
            if trial == 0:
                p, q = [1., .25], [0., -1.]
                for _ in range(size-2):
                    for v in (p, q):
                        v.append(.25*v[-1]-v[-2])
                assert abs(wedge(a, b, .25)-np.linalg.norm(np.triu(
                    np.outer(p, q)-np.outer(q, p)))) < 1e-12
            for i in range(size):
                for j in range(i+1, size):
                    x = (eig[i]+eig[j])/2
                    radius = (eig[j]-eig[i])/2
                    area = wedge(a, b, x)
                    assert wedge(a, b, x+.2j) >= area*(1-1e-12)
                    z = x+.2j
                    den = np.sum(mass/abs(eig-z)**2)
                    prev, cur = 0., 1.
                    kernel = 1.
                    for k in range(size-1):
                        prev, cur = cur, ((z-b[k])*cur-a[k-1]*prev)/a[k]
                        kernel += abs(cur)**2
                    assert kernel*den >= ((j-i)/radius)**2*(1-1e-9)
                    ratio = (j-i)/(radius*area)
                    assert ratio <= 1+1e-9
                    largest = max(largest, ratio)
                    count += 1
    print(f"{count} spectral intervals, largest count ratio {largest:.6f}, exact two-node equality")


def lobatto():
    # Exact squared minor sum at x=0 and both endpoints by determinants.
    # a_j^2 = 1/(d_{j-1} d_j). Only opposite parity minors survive.
    from fractions import Fraction

    for size in range(2, 66):
        d = [1]+[2]*(size-2)+[1]
        sq = [Fraction(1, u*v) for u, v in zip(d, d[1:])]
        area2 = 0
        for i in range(size-1):
            prev, cur = Fraction(0), Fraction(1)
            prod = Fraction(1)
            for j in range(i+1, size):
                prod *= sq[j-1]
                area2 += cur**2/prod
                prev, cur = cur, -sq[j-1]*prev
        assert area2 == (size-1)**2
        for t in (-1, 1):
            prev, cur = 1, t
            for w in sq:
                prev, cur = cur, t*cur-w*prev
            assert cur == 0
        # Direct spectrum comparison and a nonsymmetric negative control.
        a = np.sqrt(np.array(sq, dtype=float))
        jac = np.diag(a, 1)+np.diag(a, -1)
        expected = np.cos(np.pi*np.arange(size)/(size-1))[::-1]
        assert np.max(abs(np.linalg.eigvalsh(jac)-expected)) < 1e-13
        jac[-1, -1] = .1
        assert np.linalg.eigvalsh(jac)[-1] > 1
    print("Lobatto sizes 2 to 65: exact areas and endpoints, spectra and perturbations")


def two_gaps():
    # Gaussian restricted to |x|<=1 or |x|>=2. At zero use only even degrees.
    # c = mean of t^2 with density 1/sqrt((t^2-1)(4-t^2)) on [1,2].
    c = 4*ellipe(.75)/ellipk(.75)
    target = c/(2*np.pi)
    with ctx.workprec(3072):
        for n in (64, 128, 256):
            outer = moments(n, arb(2), True)
            inner = [arb.pi().sqrt()*arb(1).erf()]
            for j in range(n):
                inner.append((j+arb(1)/2)*inner[-1]-arb(-1).exp())
            m = [u+v for u, v in zip(inner, outer)]
            val, = diagonals(m, range(0, n+1, 2), [arb(0)])
            error = abs(float(val)/np.sqrt(2*n)/target-1)
            print(f"two gaps n={n}, relative real error {error:.6f}")
            assert error < .025


def canonical_area():
    # Exact transfer on constant rank-one steps. On each step the first
    # column follows a line segment, hence turns by strictly less than pi.
    rot = np.array([[0., -1.], [1., 0.]])
    rng = np.random.default_rng(432)

    def solve(rows, z):
        t = np.eye(2, dtype=complex)
        samples = []
        angle = 0.
        for u in rows:
            row = u@t
            samples.append(row)
            new = t+z*np.outer(rot@u, row)
            if np.isreal(z):
                old_v, new_v = t[:, 0].real, new[:, 0].real
                angle += np.arctan2(new_v@rot@old_v, old_v@new_v)
            t = new
        # Gram area via singular values, avoiding determinant cancellation.
        return np.prod(np.linalg.svd(samples, compute_uv=False)), angle/np.pi

    # Two unit steps. The first component is 1-z^2. A complex height
    # adds a multiple of the first row to the second, preserving area.
    for z in (-1., 0., 1., 1j):
        area, ang = solve(np.eye(2), z)
        assert abs(area-1) < 1e-14
        if np.isreal(z):
            assert abs(ang-z/2) < 1e-14

    largest = 0.
    for _ in range(120):
        rows = rng.normal(size=(24, 2))*.55
        x, h = rng.uniform(-.4, .4), rng.uniform(.8, 2.)
        area, _ = solve(rows, x)
        cmplx, _ = solve(rows, x+.12j)
        assert cmplx >= area*(1-1e-11)
        _, lo = solve(rows, x-h)
        _, hi = solve(rows, x+h)
        count = np.floor(hi-.5)-np.ceil(lo-.5)+1
        assert 0 <= count <= 1+h*area+1e-10
        largest = max(largest, (count-1)/(h*area))
    print(f"120 canonical intervals, largest count ratio {largest:.6f}")


def intrinsic_scale():
    # A=(1+s)^p I, B=0, m=i. Count zeros of cos(t T) in [-1,1].
    # T is the integrated speed. Test the intrinsic scale, including
    # the zero limit at scale L, and the height bound using the Weyl norm.
    for power in (-.5, 0., 1.):
        ratios = []
        for length in (100, 10000, 1000000):
            t = ((1+length)**(1+power)-1)/(1+power)
            count = 2*int(np.floor(t/np.pi+.5))
            assert abs(count-2*t/np.pi) <= 1
            scale = t-np.log(2)+.5*np.log1p(-np.exp(-4*t))
            assert abs(t/scale-1) < 1/scale
            assert abs(count/scale-2/np.pi) < 2/scale
            y = 1/scale
            kernel = np.sinh(2*t*y)/(2*y)
            assert kernel >= y*(count-1)**2
            ratios.append(t/length)
        trend = np.sign(np.diff(ratios))
        assert np.all(trend == np.sign(power))
    print("Section 6: two unit steps and nine scalar scale tests passed")


def count_stability():
    """Test Section 6 in trace time. The transfer uses the lab frame.

    Independently integrate the two endpoint solutions in the varying
    rank-one example. Split at the jumps to resolve the thin rotation layer.
    The small defect subtracts two numbers near two, so stop at 1e-5.
    """
    from scipy.integrate import solve_ivp

    j = np.array([[0., -1.], [1., 0.]])
    # Alternating directions give exactly n endpoint-line hits, including
    # both ends. Compute the lifted angles, not just their values mod pi.
    for n in range(2, 20):
        u = np.array([1., 0.])
        turn = 0.
        for i in range(n):
            v = np.eye(2)[i % 2]
            length = 1 if i in (0, n-1) else 2
            new = u+length*(v@u)*(j@v)
            turn += np.arctan2(new@j@u, new@u)
            u = new
        assert abs(2*turn/np.pi-(n-1)) < 1e-12

    for eps in (1e-2, 1e-3, 1e-4, 1e-5):
        state = np.array([0., 0., 0., 0., 0., 0., 1., 0., 1., 0.])
        for left, right, part in ((0, np.pi/4, 0), (np.pi/4, np.pi/2, 1),
                                  (np.pi/2, np.pi, 2)):
            def rhs(q, z, part=part, eps=eps):
                beta = (0., eps/(eps+np.pi/2-q) if part == 1 else 0., np.pi/2)[part]
                rate = 1/(1+np.cos(q)*np.cos(2*beta))
                angle = z[1]+beta
                vec = np.array([np.cos(angle), np.sin(angle)])
                k = np.outer(vec, vec)
                return rate*np.r_[1., .5*np.sin(q)*np.sin(2*beta), k.ravel(),
                                  j@k@z[6:8], -j@k@z[8:10]]

            sol = solve_ivp(rhs, (left, right), state, method="DOP853",
                            rtol=1e-12, atol=2e-15)
            assert sol.success
            state = sol.y[:, -1]
        time, drift = state[:2]
        terminal_normal = np.array([np.cos(drift), np.sin(drift)])
        assert max(abs(terminal_normal@state[6:8]), abs(terminal_normal@state[8:10])) < 1e-10
        gram = state[2:6].reshape(2, 2)
        lam, axes = np.linalg.eigh(gram)
        area = np.sqrt(lam.prod())
        deficit = 2*area-2
        assert 0 < deficit <= time-2+1e-13
        s = (axes*np.sqrt(area/lam))@axes.T
        assert np.linalg.norm(s@gram@s-area*np.eye(2)) < 1e-12
        start = np.linalg.solve(s, [1., 0.])
        last = s@j@terminal_normal
        distance = abs(last@start)/(np.linalg.norm(last)*np.linalg.norm(start))
        ratio = distance/np.sqrt(deficit*np.log(2/deficit))
        print(f"eps={eps:g}, deficit={deficit:.7g}, scaled last direction={ratio:.6g}")
        assert .1 < ratio < 2


def sharp_constants():
    """Two sides of every switch, with the full distance after balancing.

    Composite Gauss quadrature, resolving u on a logarithmic grid. Compute
    the small excess directly and only then subtract the anisotropy correction.
    A second mesh tests the switch locations and absolute-value quadrature.
    """
    from numpy.polynomial import legendre as lg

    def evaluate(n, eps, panels):
        nodes, weights = lg.leggauss(12)
        basis = np.eye(len(nodes))
        primitive = lg.legint(basis, lbnd=-1)
        integration = lg.legvander(nodes, len(nodes))@primitive
        integration = integration@np.linalg.inv(lg.legvander(nodes, len(nodes)-1))
        # Each half period runs from the central direction to a switch, or back.
        grid = eps*np.expm1(np.linspace(0., np.log1p(np.pi/(2*eps)), panels+1))
        delta = np.diff(grid)/2
        dist = grid[:-1, None]+delta[:, None]*(nodes+1)
        pieces = []
        for hit in range(1, n):
            amp = (n-hit)/(4*n)
            for side in (-1, 1):
                order = slice(None, None, side)
                u = dist[order, order]
                cosine = np.sin(u)
                gamma = amp*eps/(eps+u)
                speed = 1/(1+cosine*np.cos(2*gamma))
                drift = .5*np.cos(u)*np.sin(2*gamma)*speed
                step = delta[order, None]
                partial = (drift@integration.T)*step
                whole = ((drift@weights)*step[:, 0])
                angle = partial+np.r_[0., np.cumsum(whole)[:-1]][:, None]
                axis = (hit-1+(side == 1))*np.pi/2
                phase = axis-side*gamma+angle
                ds = speed*step*weights
                excess = 2*ds*cosine*np.sin(gamma)**2/(1+cosine)
                pieces.append((phase.ravel(), ds.ravel(), excess.sum(), whole.sum()))

        offset = np.r_[0., np.cumsum([part[3] for part in pieces])[:-1]]
        angle = np.concatenate([piece[0]+start for piece, start in zip(pieces, offset, strict=True)])
        ds = np.concatenate([piece[1] for piece in pieces])
        extra = sum(piece[2] for piece in pieces)
        length = 2*(n-1)+extra
        assert abs(ds.sum()-length) < 1e-11
        rows = np.column_stack((np.cos(angle), np.sin(angle)))
        gram = rows.T@(ds[:, None]*rows)
        lam, axes = np.linalg.eigh(gram)
        area = np.sqrt(lam.prod())
        deficit = extra-(lam[1]-lam[0])**2/(length+2*area)
        assert 0 < deficit <= extra
        s = (axes*np.sqrt(area/lam))@axes.T
        line = np.linalg.solve(s, [1., 0.])
        line /= np.linalg.norm(line)
        rotated = np.array([-line[1], line[0]])
        balanced = rows@s
        speed = (balanced**2).sum(axis=1)
        dt = ds*speed
        assert abs(dt.sum()-2*area) < 2e-11
        clock = np.cumsum(dt)-dt/2
        odd = (np.floor((clock+1)/2) % 2).astype(bool)
        # Distance of two rank-one projections is the sine of their angle.
        error = np.abs(np.where(odd, balanced@line, balanced@rotated))/np.sqrt(speed)
        target = np.sqrt(n*(n-1)*(2*n-1)/3)
        return (dt@error)/(target*np.sqrt(deficit*np.log(2/deficit)))

    for n in (2, 3, 5, 8):
        ratios = []
        for eps in (1e-3, 1e-6, 1e-9, 1e-12):
            fine = evaluate(n, eps, 96)
            coarse = evaluate(n, eps, 48)
            assert abs(coarse-fine) < .002
            ratios.append(fine)
        print(f"n={n}, fraction of leading term", np.round(ratios, 5))
        # Lower order terms can approach the limit from either side.
        assert abs(ratios[-1]-1) < .08


def cantilever_integrals(tip):
    """Use u = tip - tip*v^2 and factor the sine difference at the free end."""
    from scipy.integrate import quad

    def root(v):
        return np.sqrt(tip*np.cos(tip*(1-v*v/2))*np.sinc(tip*v*v/(2*np.pi)))

    a = quad(lambda v: 2*tip/root(v), 0, 1, epsabs=1e-12)[0]
    b = quad(lambda v: 2*tip*v*v*root(v), 0, 1, epsabs=1e-12)[0]
    return a, a*b, np.sin(tip)-b/a


def cantilever_figure():
    """Figure 1. Compute displacement both by quadrature and along the beam."""
    from pathlib import Path

    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from scipy.integrate import solve_ivp

    with plt.rc_context({"font.family": "DejaVu Serif", "mathtext.fontset": "dejavuserif",
                         "font.size": 10, "axes.spines.top": False, "axes.spines.right": False}):
        fig, (beam, graph) = plt.subplots(1, 2, figsize=(7.4, 2.7), width_ratios=[1, 1.34],
                                         layout="constrained")
        data = np.array([cantilever_integrals(tip) for tip in np.linspace(.0001, 1.55, 260)])
        assert np.all(np.diff(data[:, 1:], axis=0) > 0)
        graph.plot(data[:, 1], data[:, 2], lw=1.6, color="#212a3b")
        graph.plot(data[:, 1], np.sqrt(data[:, 1]/3), ls="--", lw=1, color="#707681")
        graph.text(1.75, .89, r"$\sqrt{z/3}$", color="#525866")
        graph.set(xlim=(0, 5), ylim=(0, 1), xlabel=r"Energy $z$", ylabel=r"Tip height $M(z)$")
        graph.grid(axis="y", color="#d8dbe1", lw=.5)
        beam.set(xlim=(-.04, 1.05), ylim=(-.03, 1.02), aspect="equal",
                 xticks=[0, .5, 1], yticks=[0, .5, 1])
        beam.plot([0, 0], [0, .14], lw=3, color="#212a3b")
        for tip, color, marker in [(.4, "#12796f", "o"), (1., "#b34419", "s"),
                                   (1.45, "#4f4a9a", "^")]:
            a, z, height = cantilever_integrals(tip)

            def rhs(t, u):
                angle, speed = u[:2]
                return speed, -a*a*np.cos(angle)/2, np.cos(angle), np.sin(angle)

            sol = solve_ivp(rhs, (0, 1), (0, a*np.sqrt(np.sin(tip)), 0, 0),
                            t_eval=np.linspace(0, 1, 200), rtol=1e-11, atol=1e-13)
            assert sol.success and abs(sol.y[3, -1]-height) < 1e-9
            beam.plot(sol.y[2], sol.y[3], lw=1.7, color=color)
            beam.plot(sol.y[2, -1], height, marker=marker, color=color, ms=5)
            graph.plot(z, height, marker=marker, color=color, ms=5)
        fig.savefig(Path(__file__).resolve().parents[1]/"tex"/"fig_christoffel_beam.png", dpi=320)
        plt.close(fig)


def many_switches():
    """Two descriptions of Theorem 6.4 and the remainders in Corollary 6.5."""
    from scipy.integrate import quad, solve_ivp

    for tip in (.01, .4, 1., 1.45):
        a, budget, value = cantilever_integrals(tip)

        def rhs(t, y):
            angle, speed = y[:2]
            return speed, -a*a*np.cos(angle)/2, speed**2, np.sin(angle)

        y0 = [0, a*np.sqrt(np.sin(tip)), 0, 0]
        solution = solve_ivp(rhs, (0, 1), y0, method="DOP853", rtol=2e-12, atol=1e-14,
                             dense_output=True)
        assert solution.success
        assert np.max(np.abs(solution.y[:, -1]-[tip, 0, budget, value])) < 1e-9
        assert 0 < value < min(1, np.sqrt(budget/3))
        # Corollary 6.5. Compare the exact remainder against the tangent inequality
        # for a different angle with the same derivative energy.
        nodes, weights = np.polynomial.legendre.leggauss(64)
        x, weights = (nodes+1)/2, weights/2
        f, df = solution.sol(x)[:2]
        g = np.sqrt(3*budget)*(x-x*x/2)
        dg = np.sqrt(3*budget)*(1-x)
        if g.max() > np.pi/2:
            # Weight the derivative more heavily near the initial point.
            g = np.sqrt(7*budget)*(1-(1-x)**4)/4
            dg = np.sqrt(7*budget)*(1-x)**3
        assert g.max() < np.pi/2 and abs(weights@(dg**2)-budget) < 1e-12
        loss = value-weights@np.sin(g)
        slope = weights@((dg-df)**2)/a**2
        remainder = weights@(np.sin(f)+np.cos(f)*(g-f)-np.sin(g))
        assert abs(loss-slope-remainder) < 2e-10 and remainder >= -1e-14
        print(f"tip={tip:g}, budget={budget:.8g}, mean distance={value:.8g}")

    # Constant sampled derivative one. Parameterize by ell, with m*rho=1/sqrt(ell)
    # so the dimensionless budget is one. Integrate both sides of a switch.
    for ell in (12., 40., 120.):
        rho = np.exp(-ell)
        m = 1/(rho*np.sqrt(ell))
        end = np.log1p(np.pi/(2*rho))

        def layer(v):
            jac = rho*np.exp(v)
            u = rho*np.expm1(v)
            gamma = 1/(2*m*ell*jac)
            speed = 1/(1+np.sin(u)*np.cos(2*gamma))
            turn = m*jac*np.cos(u)*np.sin(2*gamma)*speed
            cost = (m*jac)*m*ell*4*np.sin(u)*np.sin(gamma)**2*speed/(1+np.sin(u))
            return turn, cost

        values = [quad(lambda v: layer(v)[i], 0, end, epsabs=1e-12)[0] for i in (0, 1)]
        assert max(abs(x-1) for x in values) < 4/ell
        # Interior logarithmic bands, both sides of a single switch.
        limits = np.log1p(np.exp(ell*(1-np.array([.8, .5, .2]))))
        for left, right in zip(limits[:-1], limits[1:], strict=True):
            mass = quad(lambda v: layer(v)[1], left, right)[0]
            assert abs(mass-.3) < 2/ell
        print(f"ell={ell:g}, scaled rotation and cost", np.round(values, 6))


def main():
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--figure", action="store_true", help="Regenerate the cantilever plot")
    if parser.parse_args().figure:
        cantilever_figure()
    parity()
    laguerre()
    asymmetric()
    count_radius()
    lobatto()
    canonical_area()
    intrinsic_scale()
    count_stability()
    sharp_constants()
    many_switches()
    two_gaps()
    print("ALL PASS")


if __name__ == "__main__":
    main()
