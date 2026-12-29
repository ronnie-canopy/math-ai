"""Numerical checks for riesz-heat-loss.tex. No step of the proof uses these."""
from mpmath import mp


def require(ok, detail):
    if not ok:
        raise ArithmeticError(detail)


def log_prefactor(p, s):
    m = p + s
    return (p + s * mp.log(s) - m * mp.log(m)
            + mp.loggamma(m + 1) - mp.loggamma(s + 1))


def check_identity():
    # Multiple levels, a repeated level and endpoints of the truncated power.
    levels = [mp.mpf(x) for x in ("2", "3.5", "3.5", "6", "17")]
    count = 0
    for d in (3, 12, 101):
        p = mp.mpf(d) / 2
        for s in map(mp.mpf, ("1", "1.5", "12", "300")):
            m = p + s
            L = mp.beta(s + 1, p) / (mp.gamma(p) * (4 * mp.pi)**p)
            D = mp.mpf("1.25")
            for z in map(mp.mpf, ("3.5", "5", "20")):
                R = mp.fsum(max(z - E, 0)**s for E in levels)
                for t in (mp.mpf("0.4"), m / (z - D)):
                    weights = [mp.exp(-t * E) for E in levels]
                    T = (4 * mp.pi * t)**p * sum(weights)
                    b = t * z - s
                    X = [t * E - b for E in levels]
                    avg = mp.fsum(w * mp.exp(x) * max(1 - x/s, 0)**s
                                  for w, x in zip(weights, X)) / sum(weights)
                    lhs = mp.log(R / L) - m * mp.log(m / (mp.e*t)) - t*(z-D)
                    rhs = log_prefactor(p, s) + t*D + mp.log(T * avg)
                    require(abs(lhs - rhs) < mp.mpf("1e-60"), (d, s, z, t))
                    count += 1
    print(count, "direct comparisons of the two sides of the kernel identity passed")


def check_density():
    # The unrounded density at q = 1/(1-a), with a chosen on the predicted
    # scale. For integer p its binomial expansion is a finite gamma mixture.
    # The integral of X^j exp(-X) k_s(X) is s^(j+1) B(j+1,s+1).
    for d in (1000, 10000, 100000):
        p = mp.mpf(d) / 2
        a = d**(-mp.mpf(2)/5)
        orders = [mp.one, p/(d**mp.mpf("0.2")-1), p, p**4]
        mass = moment = mp.zero
        means = [mp.zero] * len(orders)
        factors = [s/(1+s) for s in orders]
        weight = mp.one
        for j in range(int(p)):
            mass += weight
            moment += weight * (j+1)*(j+2)
            for i, s in enumerate(orders):
                means[i] += weight * factors[i]
                factors[i] *= s/(s+j+2)
            weight *= (p-1-j)*(1-a)/p
            if weight < mp.mpf("1e-65"):
                break
        ratios = []
        for s, total in zip(orders, means):
            ell = mp.log1p(p/s)/2
            avg = total/mass
            require(0 < avg <= 1, (d, s, avg))
            if s >= 4:
                require(1 - avg <= moment/(s*mass), (d, s, avg))
            require(abs(log_prefactor(p, s) - ell) <= 1/(12*s), (d, s))
            ratio = (log_prefactor(p, s) + mp.log(avg))/min(mp.log(d)/10, ell)
            ratios.append(mp.nstr(ratio, 7))
        print("d =", d, "a^2 E[X^2] =", mp.nstr(a*a*moment/mass, 7),
              "log(P E[k])/M at 1, crossover, p, p^4 =", *ratios)


def kernel_maximum(xs, weights):
    """Maximize the first-mean and inclusive count kernels between knots."""
    from math import exp
    import numpy as np
    # At y+1 = x_i+s the active contribution is exp(1-s)*(B+sA).
    A = B = best = best_count = 0.0
    previous = xs[0]
    for i, (x, w) in enumerate(zip(xs, weights)):
        gap = x - previous
        B = exp(-gap) * (B + gap*A)
        A = exp(-gap)*A + w
        if A > best_count:
            best_count, endpoint = A, x
        previous = x
        if A > 0:
            end = xs[i+1]-x if i+1 < len(xs) else np.inf
            s = min(end, max(0.0, 1-B/A))
            candidate = exp(1-s)*(B+s*A)
            if candidate > best:
                best, center = candidate, x+s-1
    X = xs-center
    active = X < 1
    direct = weights[active] @ (np.exp(X[active])*(1-X[active]))
    require(np.isclose(direct, best, rtol=1e-9, atol=0), (direct, best))
    inside = xs <= endpoint
    counted = weights[inside] @ np.exp(xs[inside]-endpoint)
    require(np.isclose(counted, best_count, rtol=1e-9, atol=0), (counted, best_count))
    return best, best_count


def ball_row(d, width, radial):
    from math import e, exp, pi, sqrt
    import numpy as np
    from scipy.optimize import brentq
    from scipy.special import gammaln
    from check_shift_expansion import AIRY, KAPPA, XS, bessel_zero

    p = d/2
    y = XS*d**(-0.4)
    b = pi*y/KAPPA * exp(-gammaln(p+1)/p)
    u = brentq(lambda s: s*np.tanh(s)-y, 0, 3)
    middle = u/b-p+1
    lo = max(0, int(middle-width/sqrt(b)))
    hi = int(middle+width/sqrt(b))+1
    degrees = np.arange(lo, hi, dtype=float)
    nu = degrees+p-1
    # The common factor 1/Gamma(d-1) cancels in the heat law.
    log_mult = np.log(2*nu)+gammaln(degrees+d-2)-gammaln(degrees+1)
    levels = np.array([b*bessel_zero(nu, a)**2 for a in AIRY[:radial]])
    log_mass = log_mult-levels
    weights = np.exp(log_mass-log_mass.max())
    weights /= weights.sum()
    order = np.argsort(levels.ravel())
    xs = levels.ravel()[order]
    mass = weights.ravel()[order]
    cdf = np.r_[0.0, np.cumsum(mass)]
    left = np.searchsorted(xs, xs-1, side="right")
    window = np.max(cdf[1:]-cdf[left])
    kernel, count = kernel_maximum(xs, mass)
    log_count = p + gammaln(p+1) - p*np.log(p) + np.log(count)
    n = p+1
    prefactor = exp(p+gammaln(n+1)-n*np.log(n))
    return np.array([sqrt(pi*d)*window, sqrt(pi*d)*kernel/e,
                     e*prefactor/sqrt(pi*d), prefactor*kernel, np.log(prefactor*kernel)*KAPPA/y,
                     log_count*KAPPA/y/d**0.2])


def optimize_ball_count(d, width, radial):
    """Compare a heat minimum to direct minimization over nearby count jumps.

    Every retained degree is included. Radial levels and angular tails are
    truncated, so this does not bound the global optimum.
    """
    import numpy as np
    from scipy.optimize import brentq, minimize_scalar
    from scipy.special import gammaln
    from check_shift_expansion import KAPPA, AIRY, log_trace, bessel_zero

    p = d/2
    scale = KAPPA*d**0.4
    result = minimize_scalar(lambda x: -log_trace(x, d, 5000)*scale/x,
                             bounds=(3, 40), method="bounded")
    require(result.success and 3.01 < result.x < 39.99, result)
    t = result.x/scale
    radius_sq = np.exp(gammaln(p+1)/p)/np.pi
    b = t/radius_sq
    u = brentq(lambda s: s*np.tanh(s)-KAPPA*t, 0, 3)
    center = int(round(u/b-p+1))
    span = int(np.ceil(width/np.sqrt(b)))
    degrees = np.arange(max(0, center-span), center+span+1, dtype=float)
    nu = degrees+p-1
    energies = np.array([bessel_zero(nu, a)**2/radius_sq for a in AIRY[:radial]])
    log_mult = (np.log(2*nu)+gammaln(degrees+d-2)
                - gammaln(d-1)-gammaln(degrees+1))
    order = np.argsort(energies, axis=None)
    log_count = np.logaddexp.accumulate(log_mult[order % len(nu)])
    weyl = 4*np.pi*np.exp((log_count+gammaln(p+1))/p)
    shifts = energies.ravel()[order]-weyl
    index = order[np.argmin(shifts)]
    require(abs(degrees[index % len(nu)]-center) < span/2, (d, index))
    return (result.fun-shifts.min())/d**0.2


def check_count_and_fractional():
    """Diagnostics for the ball section of shifted-polya-high-dimensions."""
    import numpy as np
    from scipy.special import gammaln, logsumexp
    from check_shift_expansion import KAPPA, XS

    print("Limit for count at the critical scale", KAPPA/np.sqrt(XS))
    print("d, scaled gap from direct search over count jumps near the heat minimum")
    for d in (1000, 10000, 100000, 1000000):
        gap = optimize_ball_count(d, 8, 4)
        wider = optimize_ball_count(d, 11, 6)
        require(abs(gap-wider) < 1e-5, (d, gap, wider))
        print(d, gap)
    # Invert the phase by monotonicity in angle, then sum the exact cumulative
    # angular multiplicity of each row of the FLPS upper lattice. Retain the
    # outer band of 45 relative widths. Omitted rows have tiny total weight.
    print("d, L/d^1.5, numerical FLPS lattice deficit / sqrt(tau), limit sqrt(pi/2)")
    for d, scale in ((200, 10), (2000, 50), (20000, 200)):
        p = d/2
        L = scale*d**1.5
        end = np.arccos(1-45/d)
        target = np.arange(0.75, L*(np.sin(end)-end*np.cos(end))/np.pi, 1)
        lo, hi = np.zeros_like(target), np.full_like(target, end)
        for _ in range(55):
            mid = (lo+hi)/2
            below = L*(np.sin(mid)-mid*np.cos(mid)) < np.pi*target
            lo, hi = np.where(below, mid, lo), np.where(below, hi, mid)
        ell = np.floor(L*np.cos(mid)-(d-2)/2)
        log_rows = (gammaln(ell+d)-gammaln(d)-gammaln(ell+1)
                    + np.log1p(ell/(ell+d-1)))
        log_weyl = d*np.log(L/2)-2*gammaln(p+1)
        # Each omitted row is at most the last retained row, and there are < L.
        require(np.log(L)+log_rows[-1]-log_weyl < -24, (d, "omitted rows"))
        tau = KAPPA*d*d*np.exp(gammaln(p+1)/p)/(2*np.pi*L*L)
        ratio = -np.expm1(logsumexp(log_rows)-log_weyl)/np.sqrt(tau)
        print(d, scale, ratio)
        require(abs(ratio-np.sqrt(np.pi/2)) < 0.25, (d, ratio))

    # Compare an actual translated lattice sum with the limiting Fourier
    # series at a fixed interior phase. Accelerate the latter by polylog.
    with mp.workdps(35):
        theta = mp.mpf("0.3")
        for s in map(mp.mpf, ("0.05", "0.5", "0.95")):
            coeff = 2*mp.re(mp.polylog(1+s, mp.exp(2j*mp.pi*theta)) /
                            (2j*mp.pi)**(1+s))
            require(mp.almosteq(coeff, mp.zeta(-s, theta)/mp.gamma(1+s)), s)
            at_one = 2*mp.re(mp.zeta(1+s)/(2j*mp.pi)**(1+s))
            require(mp.almosteq(at_one, mp.zeta(-s, 1)/mp.gamma(1+s)), s)
            values = []
            for h in (mp.mpf("0.25"), mp.mpf("0.03125")):
                total = mp.fsum((h*(j+theta))**s * mp.exp(-h*(j+theta))
                                for j in range(int(60/h))) * h/mp.gamma(1+s)
                values.append((total-1)/h**(1+s))
            require(abs(values[-1]-coeff) < mp.mpf("0.005"), (s, values, coeff))
            print("order", s, "scaled mesh errors and limit",
                  *(mp.nstr(x, 8) for x in [*values, coeff]))


def check_ball_deformation():
    """Spot checks for the two constructions in the shifted Pólya draft."""
    from scipy.optimize import brentq
    from scipy.special import jv, jvp, yv

    for d in (2, 3, 8, 17):
        a = (d-2)/2
        for ell in (0, 1):
            nu = a+ell
            k = float(mp.besseljzero(nu, d+3))
            require(k*k > (d+2)*(d+4), (d, ell, k))
            for m in ((3,) if ell == 0 else (2, 4)):
                direct = d-1-a + k*jvp(a+m, k)/jv(a+m, k)
                predicted = (-ell if m == ell+1 else
                             -ell-2 + 2*(nu+1)/(4*(nu+1)*(nu+2)/k**2-1))
                require(direct < 0 and abs(direct-predicted) < 1e-9,
                        (d, ell, m, direct, predicted))
    print("Cubic deformation coefficients agree in d = 2, 3, 8, 17")

    # First degree-two radial mode of the 3D shell, before and after dilation.
    nu = 2.5
    k = float(mp.besseljzero(nu, 1))
    for eps in (0.05, 0.025, 0.0125):
        def determinant(t):
            return jv(nu, t)*yv(nu, eps*t) - yv(nu, t)*jv(nu, eps*t)
        root = brentq(determinant, k-0.1, k+0.1)
        gain = (k*k-root**2*(1-eps**3)**(2/3))/eps**3
        require(root > k and 0 < gain < 2*k*k/3, (eps, root, gain))
        print("Shell radius, scaled gain, limit", eps, gain, 2*k*k/3)


def check_radial_comparison():
    """Section 5 of the shifted draft. Test the endpoint variation and tails."""
    import numpy as np
    from scipy.integrate import quad
    from scipy.optimize import brentq
    from scipy.special import jv, yv
    from check_shifted_sectors_shells import frequencies

    errors = []
    for nu, h in ((0.5, 0.2), (4, 0.17), (11.5, 0.28)):
        r = 1-h
        for k in frequencies(nu, r, 0.25):
            def solution(s, x, a):
                return np.sqrt(s)*(jv(nu, x*a)*yv(nu, x*s)
                                   - yv(nu, x*a)*jv(nu, x*s))

            mass = quad(lambda s: solution(s, k, r)**2, r, 1,
                        epsabs=1e-16)[0]
            predicted = 4/(np.pi**2*r*mass)

            def level(a):
                return brentq(lambda x: solution(1, x, a), k-0.1, k+0.1)**2

            step = 1e-6
            measured = (level(r+step)-level(r-step))/(2*step)
            errors.append(abs(measured/predicted-1))
    require(len(errors) >= 6 and max(errors) < 1e-7, errors)
    print("Shell endpoint derivatives, levels and max relative error",
          len(errors), max(errors))

    with mp.workdps(65):
        # Thin shells. Check the Gaussian integral normalization separately.
        for u in (mp.mpf("0.3"), mp.mpf(1), mp.mpf(10)):
            def density(x):
                return mp.sqrt(2*mp.pi)/u * mp.exp(-(mp.pi*x/u)**2/2)
            require(mp.almosteq(mp.quad(density, [0, mp.inf]), 1), u)
            require(0 < mp.fsum(density(j) for j in range(1, 101)) < 1, u)

        # Normalized tail multiplier at the heat scale, including large orders.
        d = 2000
        p = mp.mpf(d)/2
        for sigma in map(mp.mpf, ("0", "0.001", "1", "1000", "1e6", "1e30")):
            n = p+sigma
            log_factor = n+mp.loggamma(n+1)-n*mp.log(n)
            if sigma:
                log_factor += sigma*(mp.log(sigma)-1)-mp.loggamma(sigma+1)
            require(0 < log_factor < mp.log(2*mp.sqrt(d)), (sigma, log_factor))
    print("Thin-shell normalization and Riesz multipliers through order 1e30 pass")


def check_ball():
    """Optional floating-point diagnostics using actual angular mesh and
    approximate Bessel zeros from check_shift_expansion.py, not certificates.
    """
    from math import e, exp
    import numpy as np
    from scipy.integrate import quad
    integral = quad(lambda x: exp(x)*(1-x), -np.inf, 1)[0]
    require(abs(integral-e) < 1e-12, integral)
    print("Integral of K =", integral)
    print("d  sqrt(pi*d)*window  sqrt(pi*d)*kernel/e  e*P/sqrt(pi*d)  P*kernel  log(P*kernel)/t  count cost/d^.2")
    for d in (1000, 10000, 100000, 1000000):
        row = ball_row(d, 8, 4)
        wider = ball_row(d, 11, 6)
        require(max(abs(row-wider)) < 1e-7, (d, row, wider))
        require(abs(row[2]-1) < 2/d, (d, row))
        print(d, *(f"{x:.8f}" for x in row))

    # Test the transition separately on the exact arithmetic progression.
    # Work at very large d using Fourier coefficients. Also compare the
    # Fourier sum directly with a spatial sum at the coarsest mesh.
    from scipy.special import gamma
    from check_shift_expansion import XS, KAPPA
    k = np.arange(1, 100001)
    print("Mesh correction / t at phase 1/2, with (sigma-1) log d = 0, 1, 5")
    for log_d in (14, 50, 200, 1000):
        step = 2*np.sqrt(XS)*exp(-log_d/5)
        row = []
        for l in (0, 1, 5):
            s = 1+l/log_d
            # Factor out step^2 before summing so that the correction survives.
            series = (step+2j*np.pi*k)**(-s-1) * step**(s-1)
            value = 2*(series.real * np.where(k % 2, -1, 1)).sum()
            if log_d == 14:
                x = step*(np.arange(200)+0.5)
                total = step*(x**s*np.exp(-x)).sum()/gamma(1+s)
                require(abs((total-1)/step**2-value) < 1e-9, (s, value, total))
            row.append(4*KAPPA*value)
        print(log_d, *(f"{x:.8f}" for x in row))
    print("limits", *(f"{KAPPA/6*exp(-l/5):.8f}" for l in (0, 1, 5)))
    check_count_and_fractional()
    check_ball_deformation()
    check_radial_comparison()


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ball", action="store_true", help="also check the ball mesh with NumPy and SciPy")
    args = parser.parse_args()
    mp.dps = 85
    check_identity()
    check_density()
    if args.ball:
        check_ball()
