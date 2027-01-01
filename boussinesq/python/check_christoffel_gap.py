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


def main():
    parity()
    laguerre()
    asymmetric()
    count_radius()
    lobatto()
    canonical_area()
    two_gaps()
    print("ALL PASS")


if __name__ == "__main__":
    main()
