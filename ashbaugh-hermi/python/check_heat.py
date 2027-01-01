"""Numerical consistency checks for the heat trace draft. Run with Python and mpmath."""
import mpmath as m

m.mp.dps = 75
pi, e = m.pi, m.e


def log_bound(u, y):
    return u*u/(2*y)-m.log(2*m.sinh(u))


def check(u):
    y = u*m.tanh(u)
    t = y/(pi*e)
    a = 1/m.expm1(2*u)
    entropy = (1+a)*m.log1p(a)-a*m.log(a)
    f = log_bound(u, y)
    assert abs(f-(entropy-2*y*(a+m.mpf('0.5'))**2)) < 1e-55
    assert f < min(log_bound(k*u, y) for k in [m.mpf('.99'), m.mpf('1.01')])
    rate = -(f+m.log(4*pi*t)/2)/t
    assert rate > pi*e/6
    # Exact interval spectrum, with a Gaussian integral bounding the tail.
    n = int(m.ceil(8/m.sqrt(t)))
    b = pi*pi*t
    trace = m.fsum(m.exp(-b*j*j) for j in range(1, n+1))
    assert trace+m.exp(-b*n*n)/(2*b*n) < m.exp(f)
    return rate


def shell(d, u):
    """Direct trial-space lower bound, using integer angular momentum."""
    a = 1/m.expm1(2*u)
    l = int(d*a)
    radius = m.exp(m.loggamma(1+m.mpf(d)/2)/d)/m.sqrt(pi)
    width = m.root(d, 3)**(-1)
    angular = (l+m.mpf(d-2)/2)**2-m.mpf('0.25')
    energy = ((pi/width)**2+angular/(1-width)**2)/radius**2
    mult = (2*l+d-2)*m.binomial(l+d-3, l)/(d-2)
    y = u*m.tanh(u)
    lower = (m.log(mult)-energy*y/(pi*e))/d
    return log_bound(u, y)-lower


def check_airy():
    alpha = -m.airyaizero(1)
    prev = None
    for nu in (4, 12, 36, 108):
        a = nu**2-m.mpf('0.25')
        val = (m.besseljzero(nu, 1)**2-a)/(2*a)**(m.mpf(2)/3)
        assert val > alpha
        if nu > 4:
            assert val < prev
        prev = val
    for d in (4, 7, 20):
        u = m.mpf('0.7')
        total = m.fsum((2*j+d-2)*m.binomial(j+d-3, j)/(d-2) *
                       m.exp(-u*(2*j+d-2)) for j in range(220))
        assert abs(total*(2*m.sinh(u))**d/(2*m.sinh(2*u))-1) < 1e-55
    y = m.mpf('1e-14')
    u = m.findroot(lambda v: v*m.tanh(v)-y, m.sqrt(y))
    scaled = -(log_bound(u, y)+m.log(4*y/e)/2)/y
    assert abs((scaled-1/m.mpf(6))/y-1/m.mpf(45)) < 1e-14
    x = (30*m.root(2, 3)*alpha)**(m.mpf(3)/5)
    assert abs(x/45+alpha*m.root(2/x**2, 3)-x/18) < 1e-65
    print("Airy minimizer and correction", float(x), float(x/18))


def check_more():
    # Rectangular boxes of volume one. Bound the unsummed interval tails.
    for lengths in [(2, m.mpf('0.5')), (2, 1, m.mpf('0.5')), (1,)*8]:
        for u in map(m.mpf, ['0.2', '1', '2']):
            y = u*m.tanh(u)
            trace = m.mpf(1)
            for length in lengths:
                b = pi*y/(e*length**2)
                n = int(m.ceil(12/m.sqrt(b)))
                trace *= m.fsum(m.exp(-b*j*j) for j in range(1, n+1))+m.exp(-b*n*n)/(2*b*n)
            assert m.log(trace) < len(lengths)*log_bound(u, y)

    # Check the finite angular factor and Airy argument in the joint scale.
    for d in (10**8, 10**12, 10**16):
        for tau in (2, m.power(d, m.mpf('0.6'))):
            y = m.mpf(tau)/d
            u = m.findroot(lambda z: z*m.tanh(z)-y, m.sqrt(y))
            b = y/(e*m.gamma(1+m.mpf(d)/2)**(m.mpf(2)/d))
            w = b*m.power(2*(u/b)**2, m.mpf(2)/3)
            pref = m.log(2*m.sinh(2*u)/m.sqrt(2))+u*u/b-d*u*u/(2*y)
            assert abs(pref-m.log(8*pi*tau)/2) < 10*(y*m.log(d)+m.log(d)**2/d)
            assert abs(w-m.cbrt(2*tau)) < 5*m.cbrt(tau)*(y+m.log(d)/d)
    print("Box spectra and excursion scaling passed")


if __name__ == '__main__':
    check_more()
    check_airy()
    rates = [check(m.power(10, m.mpf(i)/4)) for i in range(-12, 9)]
    assert min(rates)-pi*e/6 < 1e-6
    print('minimum sampled rate', float(min(rates)), 'limit', float(pi*e/6))
    for u in map(m.mpf, ['0.2', '0.7', '1', '2']):
        gaps = [shell(10**j, u) for j in [2, 4, 6, 8, 10]]
        assert all(x > y > 0 for x, y in zip(gaps, gaps[1:]))
        print('u', u, 'log gap per dimension', *[float(x) for x in gaps])
    print('ALL PASS')
