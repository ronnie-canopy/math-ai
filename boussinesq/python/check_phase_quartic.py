"""IX.6.3 extension, #213. A finite-phase counterexample at weight ten.

Check the decaying solution symbolically. Use Arb to evaluate a polynomial
trial and an integrated Taylor majorant on the whole half-line, without
truncation error. The polynomial is itself the trial, not an approximation
in the certificate. Compare against independent quadrature of the cost.
"""
from math import exp, expm1, sin

import sympy as sp
from flint import arb, arb_poly, ctx
from scipy.integrate import quad


def main():
    t, n = sp.symbols("t n", positive=True)
    p = t*(t+9)
    F = (6*p+81)*sp.log(1+9/t)-27*(2*t+9)
    assert sp.simplify(sp.diff(p*F.diff(t), t)-6*F) == 0
    assert sp.factor(6/(n+2)-6/(n+1)+1/n) == (n-1)*(n-2)/(n*(n+1)*(n+2))
    ctx.prec = 256
    log = arb(10).log()
    K = -arb(30)/4*(66*log-141*arb(9)/10-54)/(141*log-297)
    x = arb_poly([0, 1])
    z = arb(9)/10

    def partial(m):
        return arb_poly([0]*3+[z**j*(j-1)*(j-2)/(j*(j+1)*(j+2)) for j in range(3, m+1)])

    # Pointwise enclosures of the exact minimizing profile and its derivative.
    m = 300
    denom = (141*log-297)/81
    lo = partial(m)*(1/denom)
    err = z**(m+1)/((1-z)*denom)
    hi = lo+x**(m+1)*(err/(m+1))
    low = (x*(1-x*z)*lo.derivative()**2).integral()*(arb(3)/4)
    high = (x*(1-x*z)*hi.derivative()**2).integral()*(arb(3)/4)
    quartic = (high*high(1)-low**2*arb("0.5")
               + (arb_poly([high(1)])-low)*hi**2*arb("4.5")-lo**4*arb("3.375"))
    assert quartic[0] == quartic[1] == 0
    bound = 10*quartic.right_shift(2).integral()(1)
    print("quartic upper", bound)
    assert bound < -arb(9)/100

    v = partial(100)
    v = v*(1/v(1))
    beta = (x*(1-x*z)*v.derivative()**2).integral()*(arb(3)/4)
    b = beta(1)
    h = arb(1)/100
    w = v**2*h
    q = beta*h
    major = q-q**2*arb("0.5")+q**3*(arb(1)/6)+(1-q+q**2*arb("0.5"))*(w*arb("4.5")-w**2*arb("3.375")+w**3*(arb(81)/80))
    assert major[0] == major[1] == 0
    upper = (h*b).exp()*10*major.right_shift(2).integral()(1)/h+10*b
    print("K", K, "upper", upper)
    assert upper < arb(78425)/10000 < K

    def cost(x0):
        a = float(q(x0))
        return 10*(-expm1(-a)+2*exp(-a)*sin(.15*float(v(x0)))**2)/x0**2

    numeric = exp(float(h*b))*quad(cost, 0, 1, epsabs=1e-13)[0]*100+10*float(b)
    print("quadrature", numeric)
    assert 0 < float(upper)-numeric < 1e-5
    print("ALL PASS")


if __name__ == "__main__":
    main()
