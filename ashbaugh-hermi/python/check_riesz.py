"""Diagnostics for berezin-volume-shift.tex. Requires mpmath. Tests are not proofs."""
from itertools import product

import mpmath as m

m.mp.dps = 45
pi, e = m.pi, m.e


def slice_test():
    # L=1, unscaled slice mass 4/3. The two transitions are x=2 and 3.
    for x in [m.mpf(k)/20 for k in range(1, 101)] + [m.mpf('0.001'), m.mpf(100)]:
        def integrand(u):
            a, b = u*(2-u), (x-u)*(2+x-u)
            return a*b/(a+b) if a+b else 0
        exact = 3*m.quad(integrand, [0, min(x, 2)])/4
        bound = x*x*(4-x)/16 if x <= 2 else 1-1/x if x <= 3 else 1-1/(x-1)**2
        assert exact >= bound >= x*x/(x*x+5)


def constants(d):
    p = m.mpf(d)/2
    radius = m.gamma(1+p)**(m.mpf(1)/d)/m.sqrt(pi)
    z = max(pi*e*d/2, m.mpf(d)**2/2, d*pi*pi/(4*radius**2))
    if d <= 2:
        loss = 1/(1+10*radius*m.sqrt(z/(d+4)))
    else:
        B = 100*radius**2*d/((d-2)*(d+4))
        loss = 1/m.sqrt(1+B*z/d**2)
        if d <= 8:
            assert B < [17, 12, 10, 9, 9, 8][d-3]
        else:
            assert B < 9
    assert z*loss/((p+1)*d) > m.mpf(1)/3
    if d >= 9:
        assert pi*e/6-p/(p+1) > m.mpf(4)/11
    if d <= 100:
        assert m.gammainc(p+3, p+2, m.inf, regularized=True) > m.mpf('0.5')
    return float(z*loss/((p+1)*d))


def cube(d):
    # Unit cube spectrum including multiplicities.
    for z in [10*d, 30*d, 100*d, 175*d]:
        actual = sum(max(0, z-pi**2*sum(i*i for i in k))
                     for k in product(range(1, 1+int(m.sqrt(z)/pi)), repeat=d))
        p = m.mpf(d)/2
        classical = (4*pi)**(-p)/m.gamma(p+2)
        assert actual <= classical*(z-m.mpf(d)/3)**(1+p)


def mixtures():
    # Verify the Gaussian and exponential mixture for a fixed chi length.
    for x in [m.mpf('0.2'), 1, 5]:
        val = m.quad(lambda s: m.exp(-s)*m.erf(x*m.sqrt(s)), [0, m.inf])
        assert abs(val-x/m.sqrt(1+x*x)) < 1e-35
    for d in (3, 4, 10, 30):
        for q in (1, 3, 10):
            p = m.mpf(d)/2
            val = m.quad(lambda s: (1+q/(2*s))**(-m.mpf('0.5')) *
                         s**(p-1)*m.exp(-s)/m.gamma(p), [0, m.inf])
            assert val >= 1/m.sqrt(1+m.mpf(q)/(d-2))


if __name__ == '__main__':
    slice_test()
    mixtures()
    print("Minimum sampled high-energy coefficient", min(constants(d) for d in range(1, 1001)))
    for d in range(1, 5):
        cube(d)
    print("ALL PASS")
