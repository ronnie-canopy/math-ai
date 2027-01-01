"""Effect of changing the first Riesz mean factor in paper 4, Section 8.

The trial functions and majorant are fixed. The comparison concerns only
this sufficient numerical test. The published inputs are not proved here.
"""
from certify_first_order import KINKS, A, T, ball, polynomials
from flint import arb, ctx


def theta_bounds(x):
    # Opposite Taylor remainders of orders seven and eight for exp(-u),
    # u >= 0, with the excursion moments from Section 8.
    even = 1 + x*(arb(5)/6 + x*(arb(221)/1512 + x*16565/1297296))
    odd = arb(1)/2 + x*(arb(5)/32 + x*(arb(113)/6144 + x*3935/3096576))
    lo = (-x/6).exp()*(even - (2*arb.pi()*x).sqrt()*odd)
    return lo, lo + (-x/6).exp()*x**4*51281261/70396470144


def norm_bounds(gamma, steps=4096):
    # The integrand decreases to zero. The rational factor increases
    # with y = cos(theta)^2 since it equals 2y + 7y/(1+8y).
    step = arb.pi()/(2*steps)
    interior = arb(0)
    for i in range(1, steps):
        c = (step*i).cos()
        y = c*c
        interior += (2*y + 7*y/(1+8*y))*(gamma/c).erfc()
    scale = ball(T).exp()/(16*steps)
    return scale*interior, scale*(interior + arb(25)/9*gamma.erfc())


def margin(C, factor, eta):
    e = arb(1).exp()
    theta_lo, theta_hi = theta_bounds(e**2/(4*C))
    n_lo, n_hi = norm_bounds(e/(4*(2*C).sqrt()))
    cost = factor*sum(ball(c)*ball(v).exp() for c, v in KINKS)
    scale = ball(A)**2/4
    lo = eta - cost*theta_hi - scale*n_hi
    hi = eta - cost*theta_lo - scale*n_lo
    print('C', C.str(6), 'factor', factor.str(8), 'margin bounds', lo.str(9), hi.str(9))
    return lo, hi


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run without -O')
    ctx.prec = 128
    eta = ball(polynomials())
    alt = 2/arb(3).sqrt()
    assert margin(arb(9)/2, arb(1), eta)[0] > 0
    assert margin(arb(3611)/1000, alt, eta)[0] > 0
    assert margin(arb(3615)/1000, alt, eta)[1] < 0
    assert margin(arb(19)/5, alt, eta)[1] < 0
    print('PASS')
