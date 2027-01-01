"""Direct controls for notes/christoffel-switch.md.

The proof uses elementary inequalities, checked below with rational and
integer arithmetic. A finite example uses Arb's ball arithmetic for the
low-rank update of the Chebyshev kernel. Smearing the atoms over intervals
is enclosed by a uniform quadratic-form estimate, without a moment solve
in powers of x. This finite example has its own scales and mass.
"""

from fractions import Fraction as Q
from math import comb, factorial

import numpy as np
from flint import acb, acb_mat, arb, arb_mat, ctx, fmpq, fmpq_mat
from scipy.special import roots_legendre


def constants():
    a = Q(1, 10)
    assert ((1+a)/(1-a))**2 < 2
    assert 1+((2+a)/(1-a))**2 < 7
    assert 2*(2+a)/(1-a)**2 < 6
    assert 1-(1-a)**2/16 < Q(19, 20)
    assert Q(19, 20)**64 < Q(1, 16)
    for e in [32, 64, 128, 512]:
        high = e**3
        per_side = high**4
        radius_inv_exponent = 8*2**5*(2*per_side)
        assert radius_inv_exponent > (2*per_side).bit_length()+1
        assert Q(8*per_side, 2**(3*e)) < Q(1, 100000)
        assert 2*high**3 < per_side
        assert Q(high, (high+64*e+2)*Q(50001, 100000)) > Q(9, 5)
    # Upper envelope. The derivative of A^2 on [0,1/2] is at most 16/3,
    # so both A and its reciprocal have uniformly bounded derivatives.
    assert 6*Q(1, 2)/(1-Q(1, 4))**2 == Q(16, 3)
    assert Q(16, 128) < (Q(1, 2)-a)**2
    # exp(2)>4, hence 2^e exp(-2e) < 2^-e. Bound the polynomial prefactor.
    assert Q(129, 128)**12 < 2 and 8*128**12*2**30 < 2**128
    assert Q(33, 32)**12 < 8
    assert (2*64+1) * 7**4 < 2**64
    assert Q(131, 129)**16 * 7 < 2**16
    print("Cutoffs, degree loss, maximum-norm and tail constants exact")


def updated(n, nodes, inverse_mass, probes):
    points = nodes + probes
    table = [(z.chebyshev_t(n), z.chebyshev_t(n-1), n*z.chebyshev_u(n-1),
              (n-1)*z.chebyshev_u(n-2)) for z in points]

    def kernel(i, j):
        u, v, du, dv = table[i]
        if i == j:
            return du*v-u*dv
        a, b = table[j][:2]
        return (u*b-a*v)/(points[i]-points[j])

    m = len(nodes)
    matrix = arb_mat([[kernel(i, j) + (inverse_mass if i == j else 0)
                       for j in range(m)] for i in range(m)])
    before = arb_mat([[kernel(i, m+j) for j in range(len(probes))] for i in range(m)])
    correction = before.transpose()*matrix.solve(before)
    answer = []
    for j in range(len(probes)):
        value = n/(kernel(m+j, m+j)-correction[j, j])
        assert value.is_finite() and value.rad() < arb("1e-25")
        answer.append(value)
    return answer


def smeared():
    # Arcsine mass on [-1,1], then total mass 1/1000 on 32 tiny intervals.
    ctx.prec = 1536
    m = 16
    pos = [1+(arb(2*j+1)/(2*m)) for j in range(m)]
    nodes = pos + [-x for x in pos]
    probes = [arb(0), arb(1)/20, arb(1)/10]
    for n in [32, 48, 128, 512, 1024]:
        result = updated(n, nodes, 2000*m, probes)
        # For a base-unit polynomial of degree < n, use the Chebyshev
        # expansion and |T_j| <= 4^j, |T'_j| <= j^2 4^j on [-2,2].
        # The absolute norm-square error <= 8 n^4 16^n times the radius.
        assert 8*n**4*16**n < 2**(8192-2000)
        band = 1+arb(0, arb(2)**-2000)
        smeared_result = [v*band for v in result]
        print(f"n={n:4d}  n lambda_n at 0, .05, .1  "
              + "  ".join(v.str(10) for v in smeared_result))
        if n == 32:
            assert all(1.75 < v < 1.80 for v in smeared_result)
        if n == 1024:
            assert all(1.022 < v < 1.024 for v in smeared_result)


def two_stage():
    """Independent enclosures at x=0 for the two point-mass stages in the draft figure.

    Average a trial polynomial with its reflection. Its norm cannot increase.
    In u=2t^2-1 the even problem has arcsine base, ceil(n/2) columns and 158
    positive-side nodes with doubled masses. Scale the Gram update on both
    sides by the reciprocal of T_d. This is a congruence, so the Schur
    complement at u=-1 is unchanged since T_d(-1)^2=1.
    """
    for n, target in [(12, "1.8709678611"), (65, "1.2676921989"),
                      (400, "1.6664605871"), (1600, "1.1573114350")]:
        ctx.prec = 5600 if n > 100 else 832
        d = (n+1)//2
        samples = [(2*(1+arb(2*i+1)/(2*m))**2-1, arb(m)*2**e)
                   for m, e in [(8, 6), (150, 150)] for i in range(m)]
        count = len(samples)
        samples.append((arb(-1), 0))
        t = [s[0] for s in samples]
        vals = [(z.chebyshev_t(d), z.chebyshev_t(d-1),
                 d*z.chebyshev_u(d-1), (d-1)*z.chebyshev_u(d-2)) for z in t]

        def normalized(i, j, vals=vals, samples=samples, t=t):
            a, b, da, db = vals[i]
            u, v, _, _ = vals[j]
            if i == j:
                return (da*b-db*a+samples[i][1])/(a*a)
            return (v/u-b/a)/(t[i]-t[j])

        mat = arb_mat([[normalized(i, j) for j in range(count)] for i in range(count)])
        col = arb_mat([[normalized(i, count)] for i in range(count)])
        y = mat.solve(col, algorithm="lu")
        value = n/(normalized(count, count)-(col.transpose()*y)[0, 0])
        assert value.is_finite() and value.rad() < arb("1e-20")
        assert abs(value-arb(target)) < arb("5e-11")
        print(f"Two stages, n={n}, n lambda_n(0) = {value.str(20)}")


def stage_budgets():
    # Endpoints note. Exact budgets without logarithm rounding.
    eps = Q(1, 32)
    for j, m in enumerate((1, 10, 32**6, 2**110), 1):
        inv = 4*m*m
        s = 8*inv*(4*inv).bit_length()
        eta = eps/(4*(1+s))
        beta = eta/(2*m*2**j)
        assert 2*m*beta*2*(1+s) == eps/(2*2**j)
        assert (10*inv).bit_length()*eta <= Q(1, 2)
        assert 8/beta > (4*m).bit_length()+j
    print("Whole-interior degree, growth and length budgets exact")


def endpoint_controls():
    # Taylor tail on the half-radius disc. Use 2 < exp(1) < 3.
    # After multiplying the error by exp(e) the bound is
    # 8 e^6 * 2^(e/2) * exp(2e) * 2^(-8e).
    assert 8*32**6*2**16*3**64 < 2**(8*32)
    assert Q(33, 32)**6 * 2 * 9 < 2**8
    assert (1+Q(1, 32**2))**2 < 3  # |4-z^2| > 1 on the disc
    for e in (32, 64, 256, 1024):
        # h=1/(2e^2), so 2 sqrt(2/h) = 4e.
        degree = 8*e+1
        lower = Q(1, 4*e*(2*degree+1))-Q(1, 2**(2*e))
        assert e**3*lower > Q(e, 65)
    # The arcsine probe at an edge has cost 1/(2l-1) instead of 1/l.
    for n in (2, 9, 40):
        assert updated(n, [arb(3)/2], arb(2)**1024, [arb(1)])[0] > arb("0.50")
        for x in [arb(-1), arb(1)]:
            deriv = n*x.chebyshev_u(n-1)
            prev = (n-1)*x.chebyshev_u(n-2)
            kernel = deriv*x.chebyshev_t(n-1)-prev*x.chebyshev_t(n)
            assert kernel.contains(2*n-1) and not kernel.contains(n)
    print("Endpoint Taylor, norm comparison and edge kernel controls passed")


def packet_moments():
    """Exact replacement in one gap for section 5 of christoffel-endpoints.md."""
    n = 4
    count = 2*n
    centres = [fmpq(2*i-count+1, count) for i in range(count)]
    target = fmpq_mat([[fmpq(1-(-1)**(j+1), j+1)] for j in range(count)])

    def average(x, radius, j):
        return ((x+radius)**(j+1)-(x-radius)**(j+1))/(2*radius*(j+1))

    def gram_and_monic(moments):
        gram = fmpq_mat([[moments[i+j] for j in range(n)] for i in range(n)])
        rhs = fmpq_mat([[-moments[n+i]] for i in range(n)])
        return gram.inv(), gram.solve(rhs)

    # Uniform measure on [-1,1] has the monic Legendre polynomial of degree four.
    reference = gram_and_monic([target[i, 0] for i in range(count)])
    assert reference[1] == fmpq_mat([[fmpq(3, 35)], [0], [fmpq(-6, 7)], [0]])
    for exponent in (8, 32, 128):
        radius = fmpq(1, 2**exponent)
        assert radius < fmpq(1, count)
        matrix = fmpq_mat([[average(x, radius, j) for x in centres] for j in range(count)])
        weights = matrix.solve(target)
        assert all(weights[i, 0] > 2*radius for i in range(count))

        # Recompute via the binomial formula, independently of the endpoint integrals.
        from math import comb

        def moment(j, radius=radius, weights=weights):
            return sum(weights[i, 0]*comb(j, h)*x**(j-h)*radius**h/(h+1)
                       for i, x in enumerate(centres) for h in range(0, j+1, 2))

        assert gram_and_monic([moment(j) for j in range(count)]) == reference
        assert moment(count) != fmpq(2, count+1)
    print("Positive packets reproduce the exact degree-four Legendre data at three radii")


def energy_control():
    """Arb Galerkin test of the interval widths in christoffel-endpoints.md, §8."""
    def primitive(t):
        if t.is_zero():
            return arb(0)
        return t*t*(arb(3)/2-abs(t).log())/2

    def entropy(t):
        return arb(0) if t.is_zero() else t*t*(t.log()-arb(1)/2)/2

    height = 1+arb(2).log()
    eta = arb(1)/64
    previous = arb(1)
    for n in (8, 16, 32, 64):
        h = arb(1)/n
        points = []
        for i in range(n):
            a, b = i*h, (i+1)*h
            deficit = arb(2).log()+n*(entropy(b)-entropy(a)+entropy(1-a)-entropy(1-b))
            length = h/4*(-n*(deficit+eta)).exp()
            points.append(((a+b-length)/2, (a+b+length)/2, length))
        matrix = arb_mat(n, n)
        for i, (a, b, length) in enumerate(points):
            matrix[i, i] = arb(3)/2-length.log()
            for j, (c, d, width) in enumerate(points[:i]):
                value = (primitive(b-c)+primitive(a-d)-primitive(b-d)-primitive(a-c))/(width*length)
                matrix[i, j] = matrix[j, i] = value
        flat = arb_mat(n, 1, [h]*n)
        energy = (flat.transpose()*matrix*flat)[0, 0]
        weights = matrix.solve(arb_mat(n, 1, [1]*n))
        mass = sum(weights[i, 0] for i in range(n))
        assert all(weights[i, 0] > 0 for i in range(n))
        error = sum(abs(weights[i, 0]/mass-h) for i in range(n))
        assert height+eta < 1/mass < energy < height+eta+2*h
        assert error < previous
        previous = error
        if n == 64:
            assert error < arb(3)/10000
            # Wrong diagonal without the deficit misses the target from below.
            assert energy-(height-arb(3)/2) < height
    print("Arb interval energies and positive mass controls through 64 bins passed")


def kernel_identity():
    """Exact divided-difference identity in §9 for a sloping weight and an atom."""
    # Measure (2+x) dx on [-1,1] plus mass 1/3 at 2.
    leb = [fmpq(1+(-1)**j, j+1) for j in range(50)]
    moments = [2*leb[j]+leb[j+1]+fmpq(2**j, 3) for j in range(48)]
    for n in (1, 2, 4, 8, 12):
        inverse = fmpq_mat([[moments[i+j] for j in range(n)] for i in range(n)]).inv()
        # A_r represents integration against x^r in the polynomial basis.
        operators = [inverse*fmpq_mat([[moments[i+j+r] for j in range(n)]
                                       for i in range(n)]) for r in range(11)]
        traces = [sum(op[i, i] for i in range(n)) for op in operators]
        slope = [sum(inverse[i, j]*leb[i+j+r] for i in range(n) for j in range(n))
                 for r in range(11)]
        assert traces[0] == n
        for power in range(7):
            # f = x^power (1-x^2) (x-2)^2. No endpoint or atom contributes.
            derivative = drift = product = exchange = fmpq(0)
            for r, c in enumerate([4, -4, -3, 4, -1], power):
                if r:
                    derivative += c*r*traces[r-1]
                drift += c*slope[r]
                for l in range(r):
                    product += c*traces[l]*traces[r-1-l]
                    op = operators[l]*operators[r-1-l]
                    exchange += c*sum(op[i, i] for i in range(n))
            assert derivative+drift+product-exchange == 0
            if power == 0:
                assert drift > 0 and exchange != 0
    print("35 rational kernel identities passed with nonconstant weight and exterior atom")


def power_controls():
    """Independent moment checks for the bulk power and its quadratic lift."""
    def inverse_entry(a, size, i, j):
        result = fmpq((-1)**(i+j))/(a+i+j)
        for k in (i, j):
            result /= factorial(k)*factorial(size-k-1)
            for t in range(size):
                result *= a+k+t
        return result

    cases = 0
    for a in (fmpq(1, 4), fmpq(1, 2), fmpq(2, 3), fmpq(1), fmpq(3, 2), fmpq(5, 2)):
        # alpha = 2a-1. The direct full moment solve uses both parities.
        for n in (1, 2, 5, 8, 13, 20):
            moments = [1/(a+k//2) if k % 2 == 0 else 0 for k in range(2*n)]
            inv = fmpq_mat([[moments[i+j] for j in range(n)] for i in range(n)]).inv()
            for i in range(n):
                for j in range(n):
                    parity = i % 2
                    target = (inverse_entry(a+parity, (n+1-parity)//2, i//2, j//2)
                              if parity == j % 2 else 0)
                    assert inv[i, j] == target
                    cases += 1
            if n % 2 == 0:
                # Weight t^(a-1) on [0,1]. The odd part must cancel.
                edge = fmpq_mat([[1/(a+i+j) for j in range(n//2)] for i in range(n//2)]).inv()
                assert all(inv[2*i, 2*j] == edge[i, j] for i in range(n//2) for j in range(n//2))
                assert inv[1, 1] != 0
        x = arb(a)
        for n in (4095, 4096):
            size = (n+1)//2
            diagonal = x*((x+size).gamma()/((x+1).gamma()*arb(size).gamma()))**2
            scaled = diagonal*arb(2)**(2*x)*x*x.gamma()**2/arb(n)**(2*x)
            assert abs(scaled-1) < arb("0.0031")
            assert abs(scaled/arb(2)**(2*x)-1) > arb("0.25")
    # At alpha=0 and bandwidth 1 compare pi times the series with sinc(u-v).
    for i in range(8):
        for j in range(8):
            for parity in (0, 1):
                a = fmpq(1, 2)+parity
                b = i+j+1+parity
                coeff = fmpq((-1)**(i+j), 2**(2*b-1))/(a+i+j)
                for k in (i, j):
                    coeff /= factorial(k)
                    for t in range(k+parity):
                        coeff /= fmpq(2*t+1, 2)
                assert coeff == fmpq((-1)**(i+j), (2*b-1)*factorial(2*i+parity)
                                     * factorial(2*j+parity))
    print(f"{cases} exact inverse entries, quadratic lift, 128 sinc coefficients and power scales passed")


def jump_controls():
    """Origin constants in §11 from interval moments and circle Fourier moments."""
    pi = arb.pi()
    tau = arb(4).log()/(2*pi)
    for alpha in (fmpq(-1, 2), fmpq(0), fmpq(1, 3), fmpq(1), fmpq(2)):
        a = arb(alpha)
        target = (4*pi*(1+a).gamma()*(2+a).gamma()
                  / (arb(2)**(1+a)*abs(acb(1+a/2, tau).gamma())**2))
        if not alpha:
            assert abs(target-3*pi/arb(4).log()) < arb("1e-100")
            assert abs(target-2*pi) > arb("0.5")
        previous = arb(1)
        for n in (24, 48, 96, 128):
            # Left height 1, right height 4 on [-1,1], bandwidth one.
            moments = [arb((4+(-1)**k)/(k+1+alpha)) for k in range(2*n)]
            gram = arb_mat([[moments[i+j] for j in range(n)] for i in range(n)])
            column = gram.solve(arb_mat(n, 1, [1]+[0]*(n-1)))
            if not alpha and n == 128:
                slope = column[1, 0]/(n*column[0, 0])
                assert abs(slope+tau) < arb("0.0015") and abs(slope-tau) > arb("0.4")
            error = abs(arb(n)**(1+a)/(column[0, 0]*target)-1)
            assert error < previous
            previous = error
        assert previous < arb("0.033")
    for b in range(4):
        # Integrate exp((pi-theta)*tau) |1-exp(i theta)|^(2b) by finite expansion.
        for n in (3, 7, 15):
            size = 2*n+1
            coeff = {}
            for k in range(1-size, size):
                coeff[k] = sum((-1)**abs(j)*comb(2*b, b+j)/acb(tau, -k-j)
                               for j in range(-b, b+1))*(pi*tau).sinh()/pi
            gram = acb_mat([[coeff[i-j] for j in range(size)] for i in range(size)])
            col = gram.solve(acb_mat(size, 1, [1]*size))
            origin = sum(col[j, 0] for j in range(size))
            # The solve uses moments exp(i*(i-j)*theta), so take conjugates
            # to get coefficients for a polynomial in exp(i*theta).
            slope = sum(acb(0, j-n)*col[j, 0].conjugate() for j in range(size))/(n*origin)
            assert abs(slope+tau/(1+b)) < arb("1e-100")
            mass = factorial(2*b)/abs(acb(1+b, tau).gamma())**2
            assert abs(coeff[0]-mass) < arb("1e-100")
            assert abs(mass*origin-comb(2*n+2*b+1, 2*b+1)) < arb("1e-100")
    print("20 interval jump tests and 12 independent circle normalizations passed")


def inverse_controls():
    """Floor loss in §10, and recovery up to a constant shear in §13."""
    # delta=1/4, n=28, l=1 gives p=0. At |t|/R=7/8 the cutoff is identically 1.
    assert Q(4, 7)*Q(8, 7) < 1 < Q(8, 7)*Q(8, 7)
    for n in range(1, 4097):
        for l in (1, 2, 5):
            p = n//(32*l)
            assert 4*l*p <= Q(n, 8) and 2*p+1 > Q(n, 32*l)
    # Integrate the canonical equations exactly on consecutive constant blocks.
    for shift in (Q(0), Q(2, 5), Q(-7, 3)):
        a = b = d = Q(0)
        for j in range(1, 21):
            u, v, width = Q(j+1, j), Q((-1)**j, j+2), Q(1, j+1)
            h = v+shift*u
            derivative = h*a-u*b
            assert derivative == v*a-u*(b-shift*a)
            if a:
                assert (b+h*width)/(a+u*width)-b/a == width*derivative/(a*(a+u*width))
            a += u*width
            b += h*width
            d += derivative*width
        if not shift:
            baseline = a, b, d
        assert (a, b-shift*a, d) == baseline
    print("Cutoff floor loss and 60 rational canonical blocks passed")


def log_periodic_controls():
    """Analytic width bound and finite samples using exact rational moment inputs."""
    pi, unit = arb.pi(), acb(0, 1)
    mellin = pi*acb(2)**(-unit)/((2-unit).gamma()*(pi/2).cosh())
    assert abs(abs(mellin)**2-pi*(pi/2).tanh()) < arb("1e-100")
    width = abs(mellin)/2-pi/12
    assert arb("0.5869") < width < arb("0.5870")
    for n, low, high in ((16, "2.802", "2.803"), (128, "3.293", "3.294"),
                         (256, "3.503", "3.504")):
        size = n//2
        # Only the even block contributes at zero.
        moments = [arb(fmpq(2, r)+fmpq(r, 2*(r*r+1))) for r in range(1, 2*n, 2)]
        gram = arb_mat([[moments[i+j] for i in range(size)] for j in range(size)])
        col = gram.solve(arb_mat(size, 1, [1]+[0]*(size-1)))
        result = n/col[0, 0]
        assert result.rel_accuracy_bits() > 100 and arb(low) < result < arb(high)
    print("Log-periodic width and 3 finite degree enclosures passed")


def sampling_controls():
    """Section 14. Compare canonical transfer to real polynomial recurrences."""
    # F=(4r(1-r))^5/128 on r=t-1 in [0,1]. Exact polynomial identities.
    from numpy.polynomial import Polynomial

    r = Polynomial([0, 1])
    f = (4*r*(1-r))**5/128
    first, second = f.deriv(), f.deriv(2)
    d = (1+r)*first-2*f
    assert d.deriv() == (1+r)*second-first
    for point in (0, 1):
        assert f(point) == first(point) == second(point) == d(point) == 0
    assert f(.5) == 1/128 and d(.5) == -1/64
    scale, steps = 320, 2048
    # The asymmetric density needs more nodes than a polynomial of degree 2n.
    x, weights = roots_legendre(6400)
    phase = scale*x
    co, si = np.cos(phase/steps), np.sin(phase/steps)
    samples = (240, 320, 400, 480, 560, 640, 720)
    free = {n: np.pi/scale*sum((4*j+1)/2*(comb(2*j, j)/4**j)**2
                               for j in range(n//2)) for n in samples}
    free_slope = {n: np.pi/scale**3*sum((4*j+3)/2*((2*j+1)*comb(2*j, j)/4**j)**2
                                       for j in range(n//2)) for n in samples}
    nodes, quadrature = roots_legendre(12)
    assert all(abs(free[n]-n/scale) < .0016 for n in samples)
    for shear in (False, True):
        # Exact constant-block propagators, evaluated in double precision.
        u, v = np.cos(phase), np.sin(phase)
        centers = (np.arange(steps)+.5)/steps
        for fp, fpp in zip(first(centers), second(centers), strict=True):
            a, b = (1, fpp) if shear else (1+fp, 0)
            c = (1+b*b)/a
            u, v = co*u-si*(b*u+c*v), co*v+si*(a*u+b*v)
        measure = weights/(u*u+v*v)
        # Orthonormalize for the density H(scale*x), keeping the jet at zero.
        p, prev = np.ones_like(x), np.zeros_like(x)
        val, slope, oldval, oldslope = 1., 0., 0., 0.
        norm, beta, diag, deriv = np.sqrt(measure.sum()), 0., 0., 0.
        errors, mixed_errors = [], []
        mixed = 0.
        for n in range(1, max(samples)+1):
            p, val, slope = p/norm, val/norm, slope/norm
            diag += val*val
            deriv += slope*val
            mixed += slope*slope
            if n in samples:
                t = n/scale
                y = min(1, max(t-1, 0))
                errors.extend((abs(np.pi*diag/scale-free[n]-(0 if shear else f(y))),
                               abs(np.pi*deriv/scale**2-(d(y) if shear else 0))))
                if shear:
                    excess = y/2*np.dot(quadrature, d.deriv()(y*(1+nodes)/2)**2)
                    mixed_errors.append(abs(np.pi*mixed/scale**3-free_slope[n]-excess))
            alpha = np.dot(measure, x*p*p)
            prev, p = p, (x-alpha)*p-beta*prev
            oldslope, slope = slope, val-alpha*slope-beta*oldslope
            oldval, val = val, -alpha*val-beta*oldval
            norm = beta = np.sqrt(np.dot(measure, p*p))
        print(f"Sampling shear={shear}, maximum scaled error {max(errors):.5g}")
        assert max(errors) < .00015
        if shear:
            print(f"Mixed derivative maximum scaled error {max(mixed_errors):.5g}")
            assert max(mixed_errors) < .0003


def mixed_controls():
    """Section 15. A common gap and the distinction between the two data sets."""
    from numpy.polynomial import Polynomial
    from scipy.optimize import brentq

    r = Polynomial([0, 1])
    bump = (4*r*(1-r))**5
    # On t in [1,2], integral t*bump*(r-mean) vanishes by beta integrals.

    def moment(i):
        return Q(factorial(5+i)*factorial(5), factorial(11+i))

    mean = (moment(1)+moment(2))/(moment(0)+moment(1))
    assert mean == Q(20, 39)
    nodes, weights = roots_legendre(96)
    y = (nodes+1)/2
    for eps in (.01, .02, .04):
        def change(c, eps=eps):
            return bump*(eps*(r-float(mean))+c)

        def defect(c):
            p = change(c)
            a = 1+p.deriv()(y)
            assert min(a) > .8
            return weights@(((1+y+p(y))**2/a)-(1+y)**2)/2

        assert defect(0) > 0 and defect(-eps) < 0
        c = brentq(defect, -eps, 0)
        p = change(c)
        alt = 4*(1+y)*p(y)+(p(y)-(1+y)*p.deriv()(y))**2/(1+p.deriv()(y))
        assert abs(weights@alt) < 1e-10 and abs(p(.4)) > .0005
    for gamma in (-.1, -.02, .02, .1):
        for u in (1., 1/(1+4*gamma**2)):
            s = -2*np.pi*gamma
            a, b = s/np.expm1(s)/u, -s/np.expm1(-s)/u
            diag = np.log(b/a)/(b-a)
            slope = -diag*np.log(b/a)/(2*np.pi)
            mixed = (diag+4*slope**2/diag)/3
            assert abs(diag-u) < 1e-13 and abs(mixed-u*(1+4*gamma**2)/3) < 1e-13
    print("Three common gaps and eight asymmetric step controls passed")


def main():
    constants()
    smeared()
    two_stage()
    stage_budgets()
    endpoint_controls()
    packet_moments()
    inverse_controls()
    sampling_controls()
    mixed_controls()
    kernel_identity()
    with ctx.workprec(512):
        energy_control()
        power_controls()
    with ctx.workprec(800):
        jump_controls()
    with ctx.workprec(3072):
        log_periodic_controls()
    print("ALL PASS")


if __name__ == "__main__":
    main()
