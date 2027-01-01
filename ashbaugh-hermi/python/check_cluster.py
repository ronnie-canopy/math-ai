"""Exact scalar checks for notes/cluster-gap.md. No spectral claims tested."""
from check_moments import Q, atan_inv, exp_sum, polynomials


def check():
    # First two inequalities are strict rational bounds on e and pi.
    e = Q("2.719")
    assert exp_sum(Q(1), 10)+Q(12, 11*39916800) < e
    pi = Q("3.14159265")
    assert 16*atan_inv(5, 9)-4*atan_inv(239, 4) > pi
    C = Q("2.03")
    x = Q(".9099822")
    assert 4*C*x < exp_sum(Q(2), 18)
    E, O = polynomials(x, 16)
    from math import isqrt
    scale = 10**12
    root = Q(isqrt(int(2*pi*x*scale**2)), scale)
    assert root**2 < 2*pi*x and O > 0
    a = 2-x/6
    upper = (E-root*O)*(exp_sum(a, 20)+2*a**21/51090942171709440000)/2
    assert 0 < upper < Q("1.0003995")
    print("Heat multiplier upper bound", float(upper))
    assert (exp_sum(Q(2), 18)+2*Q(2**19, 121645100408832000))*Q("1.0003995") < e**2
    delta = Q(".0004")
    assert 2*delta+6*e*Q(".02") < Q(".328") < Q(".36") < 8/(3*e**2)
    delta, s, u = Q(".00002"), Q(".06"), Q(".0045")
    assert u*u > delta
    n = Q("1.01")
    # n - 2 sqrt(n delta) > 1, and the function increases for n >= 1.
    assert (n-1)**2 > 4*n*delta
    v = Q(".0045")
    assert v*v > n*delta
    cost = 2*(v+e*u)+2*(s*n+2*v)+4*(4*delta/s**2+e*u)
    assert cost < Q(".32") < Q(".35") < 8*(1-2*v)**2/(3*e**2)
    print("Both cluster margins passed")


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Enable assertions")
    check()
