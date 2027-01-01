"""Independent endpoint checks for Theorem 5 in tex/polya-low-eigenvalues.tex.
Run python3 python/verify_nine.py with python-flint and assertions enabled.
"""
from flint import arb, ctx, fmpq
from verify_low import cut, levels

ctx.prec = 192
pi = arb.pi()


def check_nine():
    p = arb(9)/2
    r2 = (1+p).gamma()**arb(fmpq(2, 9))/pi
    K = arb(9)**p
    w = p*19/20
    t = w/(4*pi**2*r2*9)
    trace = sum(mult*(-t*z/r2).exp() for mult, z in levels(9))
    trace += (-(t/2)*cut**2/r2).exp()/(2*pi*t)**p
    u = 2*w/p
    phi = ((-w).exp()*u.gamma_lower(3) + u**2*(w+u).gamma_upper(3+p)/(w+u)**(2+p))/2
    print('d=9 ratio bound', K*phi/trace)
    assert K*phi > trace*arb(fmpq(10027, 10000))


def uniform():
    d = 200
    om = arb(4)/5
    B = om*arb(2).exp()/2
    A = B/((d*pi).root(d)*(arb(1)/(3*d**2)).exp())**2
    eta = 1-arb(1)/198**2
    lo, hi = A.root(3)*eta, B.root(3)*eta
    pre = 2*(pi*B).sqrt()*(-A/6+3*B/(2*d)+B/(4*d*d)+B/(12*(1-B/(6*d)))).exp()

    # Gamma log convexity between s=0 and s=m bounds the moment
    # by the product at integer m >= s. Use the worst beta in each factor.
    def g(s):
        m = 1
        while not s < m:
            m += 1
        assert s >= 0 and 2*m < d-2
        result = arb(1)
        for j in range(1, m+1):
            result *= arb(d)/(d-1-2*j)
        a = d-2-2*m
        return result*(1+(2*B*(a+1)/(pi*a)).sqrt()/d)

    def alpha(j):
        # Phase lower bound from notes/proof-options.md
        return ((3*pi*(4*j-1)/8)**2).root(3)

    J = 6
    head = sum((-lo*alpha(j)).exp()*g(2*hi*alpha(j)/3) for j in range(1, J+1))
    h = hi*alpha(J+1)/2
    sigma = lo/4
    theta = 1/(2*(pi*sigma).sqrt())
    tail = (-3*lo*alpha(J+1)/4).exp()*(1+theta)*(1+1/sigma)*g(h+1)
    lower = 2*arb(-2).exp()*(1-(-103*(om-1-om.log())).exp())
    print('d>=200 ratio bound', lower/(pre*(head+tail)))
    assert lower > pre*(head+tail)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    check_nine()
    uniform()
