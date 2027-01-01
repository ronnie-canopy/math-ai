"""Checks for tex/christoffel_2_local.tex (zeros and the local size of Christoffel functions).

Orthonormal polynomials come from the Stieltjes recurrence with full reorthogonalization on composite Gauss rules with
more nodes in each panel than the largest degree, so the integrals of polynomials against piecewise constant weights
are exact up to rounding. Weights that are not piecewise constant are replaced by the discrete measure of the rule.

  potential_identity   k_n = |P_n|^2/||P_(n-1)||^2 sum s_j/|z-x_j|^2, and 0 <= y^2 Laplacian(log k_n) <= 1
  height_estimate      |log(k_n(x+iA/n)/n)/(2 pi A) - rho(x)| <= C(1+log A)/A for two weights without continuity at x
  lebesgue_points      w K_n/n against the density of the actual zeros, for a measure with jumps and outer atoms,
                       where the zero distribution still changes with n
  szego_points         the same for a density that vanishes exponentially at five points, log w integrable, with three
                       atoms inside the interval as well
  one_point            U_n, V_n at a jump against U = log(B/A)/(pi(B-A)), V/U = -log(B/A)/(2 pi), and the even case
  coulomb              the canonical system of the paper solved numerically against the two heights
  continuum_controls   shifted trials, constant-potential kernel and finite-interval spectral transform
  circle_controls      centered kernels and paraorthogonal zeros for three circle measures
  schroedinger         int_0^L |v|^2 = -Im(v' conj v)/y, its Laplacian bound and monotonicity in y for random step
                       potentials

Finite n only. The limits are proved in the paper, not here.
"""

from itertools import pairwise

import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.integrate import solve_ivp


def rule(edges, m):
    t, g = leggauss(m)
    x = np.concatenate([(a+b)/2+(b-a)/2*t for a, b in pairwise(edges)])
    w = np.concatenate([(b-a)/2*g for a, b in pairwise(edges)])
    return x, w


def jacobi(x, w, n):
    """Coefficients a_0..a_(n-1), b_1..b_n and the total mass."""
    q = np.zeros((n+1, len(x)))
    a, b = np.zeros(n), np.zeros(n+1)
    q[0] = np.sqrt(w/w.sum())
    for k in range(n):
        v = x*q[k]
        a[k] = v@q[k]
        for _ in range(2):
            v -= q[:k+1].T@(q[:k+1]@v)
        b[k+1] = np.linalg.norm(v)
        q[k+1] = v/b[k+1]
    return a, b, w.sum()


def polys(coef, n, z):
    """p_0..p_n at the points z."""
    a, b, mass = coef
    p = [np.ones_like(z)/np.sqrt(mass)]
    for k in range(n):
        p.append(((z-a[k])*p[k]-(b[k]*p[k-1] if k else 0))/b[k+1])
    return np.array(p)


def kdiag(coef, n, z):
    return (abs(polys(coef, n-1, np.atleast_1d(z)))**2).sum(0)


def zeros(coef, n):
    a, b, _ = coef
    return np.linalg.eigvalsh(np.diag(a[:n])+np.diag(b[1:n], 1)+np.diag(b[1:n], -1))


def square_wave(n):
    edges = np.concatenate([[-1], np.arange(-12, 13)*np.pi/40, [1]])
    x, w = rule(edges, n+2)
    return x, w*(1+.5*np.sign(np.sin(40*x)))


def potential_identity():
    n = 60
    coef = jacobi(*square_wave(n+1), n+1)
    _, b, mass = coef
    x = zeros(coef, n)
    norm2 = mass*np.prod(b[1:n]**2)                      # ||P_(n-1)||^2
    s = np.array([np.prod(t-zeros(coef, n-1))/np.prod(t-np.delete(x, i)) for i, t in enumerate(x)])
    assert (s > 0).all() and abs(s.sum()-1) < 1e-8
    rng = np.random.default_rng(1)
    low, high = 9, -9
    for _ in range(300):
        z = rng.uniform(-1.3, 1.3)+1j*10**rng.uniform(-3, 0)
        k = kdiag(coef, n, z)[0]
        other = np.exp(2*np.log(abs(z-x)).sum())/norm2*(s/abs(z-x)**2).sum()
        assert abs(other/k-1) < 1e-7
        p = polys(coef, n, np.array([z]))[:, 0]
        assert abs(b[n]*(p[n]*p[n-1].conjugate()).imag/z.imag/k-1) < 1e-9
        h = z.imag*1e-3
        pts = np.log(kdiag(coef, n, np.array([z+h, z-h, z+1j*h, z-1j*h, z])))
        lap = (pts[:4].sum()-4*pts[4])/h**2*z.imag**2
        low, high = min(low, lap), max(high, lap)
    assert -1e-5 < low and high < 1+1e-5
    print(f"potential_identity: y^2 Laplacian(log k_n) between {low:.2e} and {high:.6f}")


def height_estimate():
    n = 300
    x, g = rule([-1, 0, 1], 900)
    tests = {"1+cos(log|x|)/4": jacobi(x, g*(1+.25*np.cos(np.log(abs(x)))), n),
             "square wave": jacobi(*square_wave(n), n)}
    for name, coef in tests.items():
        worst = 0
        for x0 in (0., np.pi/40, .3, .55):
            rho = 1/(np.pi*np.sqrt(1-x0**2))
            for A in (1, 3, 10, 30):
                e = np.log(kdiag(coef, n, x0+1j*A/n)[0]/n)/(2*np.pi*A)-rho
                worst = max(worst, abs(e)*A/(1+np.log(A)))
        assert worst < .6
        print(f"height_estimate: {name}: constant at most {worst:.3f}")


def lebesgue_points():
    n = 800
    edges = [-1, -np.pi/4, 0, np.pi/4, 1]
    x, g = rule(edges, n+2)
    w = g*(1+.5*np.sign(np.sin(4*x)))
    coef = jacobi(np.concatenate([x, np.linspace(1.1, 2, 150)]), np.concatenate([w, np.full(150, 1e-60)]), n)
    rows = []
    for m in (100, 200, 400, 800):
        z = zeros(coef, m)
        for x0 in (-.4, .2, .4):                         # distance at least 0.2 from the jumps
            arcsine = 1/(np.pi*np.sqrt(1-x0**2))
            f = (1+.5*np.sign(np.sin(4*x0)))*kdiag(coef, m, x0)[0]/m/arcsine
            # density of the zeros in a window, with interpolated ends so that the count is not an integer
            ends = np.interp([x0-.2, x0+.2], z, np.arange(m))
            dens = (ends[1]-ends[0])/(.4*m)/arcsine
            rows.append((m, x0, f, dens))
            assert abs(f/dens-1) < .025
    f = [r[2] for r in rows if r[1] == .4]
    assert f[0] > f[1] > f[2] < f[3] and f[0]/f[2] > 1.15   # the zero distribution goes down and up again
    print("lebesgue_points: relative to the arcsine density, n: w K_n/n, density of the zeros at x = 0.4:",
          *[f"{m}: {f:.3f}, {d:.3f};" for m, x0, f, d in rows if x0 == .4])


def szego_points():
    n = 800
    x, g = rule(np.linspace(-1, 1, 17), n+10)

    def dens(t):
        return np.exp(1-abs(np.sin(7*t))**-.5)
    nodes = np.concatenate([x, [-.61, .13, .33], np.linspace(1.1, 2, 150)])
    coef = jacobi(nodes, np.concatenate([g*dens(x), [.05, .2, .01], np.full(150, 1e-60)]), n)
    worst, seen = 0, []
    for m in (200, 400, 800):
        z = zeros(coef, m)
        for x0 in (-.2, .22, .6):
            f = dens(x0)*kdiag(coef, m, x0)[0]/m
            ends = np.interp([x0-.2, x0+.2], z, np.arange(m))
            worst = max(worst, abs(f*.4*m/(ends[1]-ends[0])-1))
            seen.append(f)
    assert worst < .025 and seen[3] < .98*seen[0] and seen[6] > 1.07*seen[3]
    print(f"szego_points: w K_n/n within {worst:.3f} of the density of the zeros, with zeros of w and atoms on J")


def one_point():
    n = 400
    for A, B in ((1, 4), (3, 1), (1, 1.5)):
        x, g = rule([-1, 0, 1], n+2)
        coef = jacobi(x, g*np.where(x < 0, A, B), n)
        h = 1e-5j
        p0, p1 = polys(coef, n-1, np.zeros(1)), polys(coef, n-1, np.array([h]))
        U, V = (p0**2).sum()/n, ((p1.imag/h.imag)*p0).sum()/n**2
        t = np.log(B/A)
        assert abs(U*np.pi*(B-A)/t-1) < 3e-3 and abs(V/U+t/(2*np.pi)) < 3e-3
    print("one_point: jump constants agree to 0.003 at n = 400")


def coulomb():
    for A, B in ((1, 4), (3, 1)):
        alpha, gam = np.log(B/A)/(B-A), -np.log(B/A)/(2*np.pi)

        def rhs(t, u, x, alpha, gam):
            Y, X = u[0], u[1]
            return [-x/alpha*X+2*gam/(alpha*t)*X, x*alpha*Y, alpha*Y*Y+X*X/alpha]
        for x, height in ((1, B), (-1, A)):
            T, e = 400, 1e-8
            s = solve_ivp(rhs, (e, T), [1, alpha*x*e, 0], args=(x, alpha, gam),
                          rtol=1e-9, atol=1e-11, method="DOP853")
            assert abs(s.y[2, -1]/T*height-1) < .02
    print("coulomb: pi R_t(x,x)/t tends to the reciprocal heights on both sides")


def schroedinger():
    rng = np.random.default_rng(2)
    steps = rng.uniform(-4, 4, 24)                       # potential on [0, 12], steps of length 1/2

    def solve(z):
        """v(L), v'(L) and int_0^L |v|^2 by a fine Gauss rule on each step."""
        t, g = leggauss(24)
        v, d, tot = 1+0j, 0j, 0.
        for q in steps:
            k = np.sqrt(z-q+0j)
            x = (t+1)/4
            tot += (g/4*abs(v*np.cos(k*x)+d*np.sin(k*x)/k)**2).sum()
            v, d = v*np.cos(k/2)+d*np.sin(k/2)/k, -v*k*np.sin(k/2)+d*np.cos(k/2)
        return v, d, tot
    low, high = 9, -9
    for _ in range(200):
        z = rng.uniform(-3, 12)+1j*10**rng.uniform(-2, .5)
        v, d, k = solve(z)
        assert abs(-(d*v.conjugate()).imag/z.imag/k-1) < 1e-8
        assert solve(z+.01j)[2] > k
        h = z.imag*1e-3
        lap = (sum(np.log(solve(z+e)[2]) for e in (h, -h, 1j*h, -1j*h))-4*np.log(k))/h**2*z.imag**2
        low, high = min(low, lap), max(high, lap)
    assert -1e-5 < low and high < 1+1e-5
    print(f"schroedinger: y^2 Laplacian between {low:.2e} and {high:.6f} for a random step potential")


def continuum_controls():
    """Lemma 5.1 and the counting measure in the companion note, Section 16."""
    for length in (1., 4., 20., 80.):
        c = 6.
        for s in (-4., 0., 3.):
            kappa = np.sqrt(s+c)
            t = np.r_[-5., s, np.linspace(-5, 6, 501), np.geomspace(7., 1e5, 200)]
            z = np.sqrt(t+c)
            arg = length/(4*np.pi)
            trial = (np.sinc(arg*(z-kappa))**4+np.sinc(arg*(z+kappa))**4)
            trial /= 1+np.sinc(arg*2*kappa)**4
            assert trial[1] == 1
            near = abs(t-s) <= 1
            assert np.max(trial[near]**2*(1+length**2*(t[near]-s)**2)) < 400
            # For these s,c, |sqrt(t+c)-kappa| >= sqrt(1+|t|)/20 off the unit window.
            assert np.all(abs(z[~near]-kappa)*20 >= np.sqrt(1+abs(t[~near])))
            assert np.max(trial[~near]**2*length**8*(1+abs(t[~near]))**4) < 4*80.**8
        potential = -1.25
        energies = potential+((np.arange(50000)+.5)*np.pi/length)**2
        for energy in (-.4+.8j, 1+1.5j, 2+.3j):
            root = np.sqrt(energy-potential)
            # Product of cos(L sqrt(z-V)) and an independent, truncated spectral sum.
            log_deriv = -np.tan(length*root)/(2*root)
            assert abs((1/(energy-energies)).sum()/length-log_deriv) < 2*length/(np.pi**2*len(energies))
            a, b = root.real, root.imag
            mass = np.sinh(2*length*b)/(4*b)+np.sin(2*length*a)/(4*a)
            assert abs(mass/abs(np.cos(length*root))**2-(root*np.tan(length*root)).imag/energy.imag) < 1e-10
            if length == 80:
                assert abs(np.log(mass)/(2*length)-b) < .02
    print("continuum: 12 trial windows and 12 finite-interval transforms")


def circle_controls():
    """Section 17. Use the Szego recurrence independently of the zero potential."""
    rng = np.random.default_rng(161)
    n = 24
    for first, rest in [(0j, np.zeros(n-1)), (.35-.24j, np.zeros(n-1)),
                        (.1j, .32*np.exp(2j*np.pi*rng.random(n-1)))]:
        poly = [np.array([1.+0j])]
        for alpha in np.r_[first, rest]:
            p = poly[-1]
            poly.append((np.r_[0, p]-alpha.conjugate()*np.r_[p[::-1].conj(), 0])/np.sqrt(1-abs(alpha)**2))
        for phase in (1., np.exp(.82j)):
            psi = poly[-1][::-1].conj()-phase*poly[-1]
            zeros = np.roots(psi[::-1])
            assert max(abs(abs(zeros)-1)) < 1e-9
            const = sum(abs(p[0])**2 for p in poly[:-1])/abs(psi[0])**2
            for theta in (-1., .1, 2.):
                previous = 0
                for y in (0., .03, .4, 1.5):
                    z = np.exp(1j*theta-y)
                    kernel = sum(abs(np.polyval(p[::-1], z))**2 for p in poly[:-1])
                    centered = kernel*np.exp((n-1)*y)
                    assert centered > previous
                    previous = centered
                    if not np.any(rest) and not y:
                        density = (1-abs(first)**2)/abs(z-first.conjugate())**2
                        assert abs(density*(kernel-1)-(n-1)) < 1e-9
                    if y:
                        product = abs(psi[-1])**2*np.prod(abs(z-zeros)**2)
                        ratio = (1-abs(z)**2)*kernel/(product*const)
                        radius = (1+abs(z))/(1-abs(z))
                        assert 1/radius-1e-9 <= ratio <= radius+1e-9
                        potential = np.log(abs(2*np.sin((theta+1j*y-np.angle(zeros))/2))).mean()
                        correction = (np.log(abs(psi[-1])**2*const*ratio/n)-np.log(2*np.sinh(y)))/(2*n)
                        assert abs(np.log(centered/n)/(2*n)-potential-correction) < 1e-9
    print("circle: 72 centered kernel tests including 54 potential identities")


def main():
    potential_identity()
    height_estimate()
    lebesgue_points()
    szego_points()
    one_point()
    coulomb()
    schroedinger()
    continuum_controls()
    circle_controls()
    print("ALL PASS")


if __name__ == "__main__":
    main()
