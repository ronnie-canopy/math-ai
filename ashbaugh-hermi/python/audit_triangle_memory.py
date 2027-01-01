"""Independent numerical diagnostics for the triangle and reflecting-disk passages."""
import mpmath as m


def interval_triangle(t):
    """Volume-one interval. Reduce the triangle to its two ordered spacings."""
    def g(s, x):
        return m.exp(-x*x/(4*s))/m.sqrt(4*m.pi*s)
    # For total span r integrate the middle point from 0 to r.
    s = t/3
    edge = 6*m.sqrt(4*m.pi*t)*m.quad(
        lambda r: (1-r)*g(s, r)*g(2*s, r)*m.erf(r/m.sqrt(8*s)), [0, 1])
    width = 2*m.sqrt(t/9)

    def star(z):
        return ((m.erf(z/width)+m.erf((1-z)/width))/2)**3
    center = 2*m.quad(star, [-m.inf, -width, 0, width, m.mpf('.5')])
    heat = m.sqrt(4*m.pi*t)*m.nsum(lambda j: m.exp(-m.pi**2*j*j*t), [1, m.inf])
    rate = -m.log(center)/t
    assert abs(center-edge) < m.mpf('1e-29')
    assert heat < center and rate > 4*m.pi*m.e/27
    return float(abs(center-edge)), float(rate)


def boundary(j, s):
    z = m.sqrt(s)
    return 1/(j+z*m.besseli(j+1, z)/m.besseli(j, z))


def rate_coefficients(t, modes, degree):
    """Invert along a Talbot contour. Differentiate via transform initial data."""
    # One contour for every transform, using mpmath's fixed Talbot rule.
    from mpmath.calculus.inverselaplace import FixedTalbot
    rule = FixedTalbot(m.mp)
    old = m.mp.dps
    try:
        rule.calc_laplace_parameter(t, degree=degree)

        def values(s):
            a = boundary(1, s)
            cprime = (2*a-2)/s
            row = [(cprime+m.mpf('.5'))/s, cprime]
            for k in modes:
                q = (1-a)**2-s*a+sum((j*(1-a)-s*a)**2*boundary(abs(j), s)
                                       for j in (k, 2-k))/2
                row.extend([(s+q)/s**2, q/s])
            return row
        rows = [values(s) for s in rule.p]
        result = [rule.calc_time_domain_solution(list(col), t, manual_prec=True)
                  for col in zip(*rows)]
        c, cp = result[:2]
        return [(vp*c-v*cp)/c**2 for v, vp in zip(result[2::2], result[3::2])]
    finally:
        m.mp.dps = old


def main():
    m.mp.dps = 42
    for t in [m.mpf('.01'), m.mpf('.1'), m.e/(4*m.pi)]:
        print('triangle t, absolute difference, observed rate', float(t), *interval_triangle(t))
    for d in (2, 3, 5, 10):
        # For unit radius the degree-one regular radial solution is
        # r**(1-d/2) I_{d/2}(kr). Its logarithmic derivative fixes Q.
        errors = []
        for k in (100, 1000, 10000):
            nu = m.mpf(d)/2
            Q = d/(1+k*m.besseli(nu+1, k)/m.besseli(nu, k))
            residual = k*(k*Q-d)
            errors.append(abs(residual-d*(d-1)/2))
        assert errors[2] < errors[1] < errors[0] and errors[2] < m.mpf('.02')
        print('ball d, curvature residual, expected', d, float(residual), d*(d-1)/2)
    modes = [3, 4, 10, 24, 50]
    for t in map(m.mpf, ['.02', '.2', '1']):
        low = rate_coefficients(t, modes, 32)
        high = rate_coefficients(t, modes, 50)
        err = max(abs(x-y) for x, y in zip(low, high))
        assert err < m.mpf('1e-11') and min(high) > 0
        print('time, derivatives, max degree difference', float(t),
              [float(v) for v in high], float(err))


if __name__ == '__main__':
    main()
