"""Exact check of the worst per-coordinate error of the trial frequency."""
from fractions import Fraction as Q

from audit_heat_explicit import exp_bounds, log_bounds


def run():
    y = Q(3, 2)
    v = Q('1.6218186750997374')
    # e^(-2v) and e^(-2y)
    a, b = exp_bounds(2*v, 35)
    c, d = exp_bounds(2*y, 35)
    assert c > 20 and exp_bounds(Q(4))[1] < 60
    # log(sinh v/sinh y) minus (v^2-y^2)/(2y)
    base = -(v-y)**2/(2*y)
    lower = base + log_bounds((1-1/a)/(1-1/d), 10)[0]
    upper = base + log_bounds((1-1/b)/(1-1/c), 10)[1]
    # Tangent quadratic for the maximization at fixed y.
    residual = max(abs(1+2/(e-1)-v/y) for e in (a, b))
    upper += y*residual**2/2
    assert Q('0.00631913239453') < lower <= upper < Q('0.00631913239454')
    assert exp_bounds(Q('0.00631913239454'), 8)[1] < Q('1.00634')
    assert exp_bounds(Q(1, 7200), 6)[1] < Q('1.00014')
    print("Maximum log error certified in (0.00631913239453, 0.00631913239454)")
    print("PASS")


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Assertions required")
    run()
