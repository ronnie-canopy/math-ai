"""Numerical audit of the low-dimensional rates and the Fourier multiplier in Section 3 of
heat-trace-bound.tex. Floating point, written independently of check_heat_slices.py. Not a proof.
"""
from mpmath import besseljzero, e, exp, gamma, log, mp, mpf, nstr, pi, quad, sqrt

mp.dps = 25


def R(d):
    return gamma(1+mpf(d)/2)**(mpf(1)/d)/sqrt(pi)


S = mpf(11)/80
worst = 10
for d in range(2, 41):
    r = R(d)
    M = 2*r**2/((d+1)*(d+2))
    L = (mpf(d)**2/4+2*d)/r**2
    c = min(1/(e*M), log(.5+S/M)/S, L-d/(2*S))
    # ground state of the ball lies above the trial bound L
    l1 = besseljzero(mpf(d)/2-1, 1)**2/r**2
    assert l1 >= L and 2*M < S and r**2 <= mpf(d)/6+mpf(10)**-20
    if d <= 14:
        # reflected bound against exp(-ct), direct quadrature
        g = min(-log(1-quad(lambda x: d*(1-x)**(d-1)*exp(-(r*x)**2/t), [0, .05, .2, 1]))/(c*t)
                for t in [mpf(k)/400 for k in range(1, 56)])
        worst = min(worst, g)
        assert c > pi*e*d/6 and g >= 1
        print(d, nstr(c, 6), nstr(pi*e*d/6, 6), c > pi*e*d/6, 'min ratio', nstr(g, 5))
print('worst', nstr(worst, 6))
for d in (1, 2, 5, 20, 200):
    for k2 in (.1, 1, 5, 30, 200):
        sh = 2+mpf(d)/2
        m = quad(lambda y: y**(sh-1)*exp(-y)/gamma(sh)/(1+(d+2)*k2/(12*y)), [0, sh/2, sh, 2*sh, 8*sh+60])
        assert m >= 1/(1+mpf(k2)/6)-mpf(10)**-12 >= exp(-mpf(k2)/4)-mpf(10)**-12
print('multiplier ok')
