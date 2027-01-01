"""Standalone Arb verification of the first three rows of Theorem 4.
Only integer and rational inputs. Run with assertions enabled.
"""
from math import factorial

from flint import arb, ctx, fmpq

if not __debug__:
    raise RuntimeError("Run this certificate without -O or PYTHONOPTIMIZE")

ctx.prec = 192
cut = 90


def levels(d):
    # J_nu is positive up to nu. Scan in steps of two,
    # starting at the exact order. Spacing exceeds pi by Sturm comparison.
    for l in range(cut):
        nu = arb(l-1)+arb(d)/2
        weight = (2*l+d-2)*factorial(l+d-3)//(factorial(l)*factorial(d-2))
        left, s = nu, 1
        while left < cut:
            right = left+2
            val = right.bessel_j(nu)
            assert val > 0 or val < 0
            if s*val < 0:
                a, b = left, right
                for _ in range(22):
                    mid = (a+b)/2
                    v = s*mid.bessel_j(nu)
                    assert v > 0 or v < 0
                    if v > 0:
                        a = mid
                    else:
                        b = mid
                yield weight, a*a
                s = -s
            left = right


def verify(d, goal):
    p = arb(d)/2
    r2 = (p+1).gamma()**arb(fmpq(2, d))/arb.pi()
    roots = list(levels(d))
    # For omitted levels lambda >= cut^2/R^2 use Kac at t/2.
    waiting = set(range(1, goal+1))
    P = {k: 4*arb.pi()*(k*(p+1).gamma())**arb(fmpq(2, d)) for k in waiting}
    for j in range(15, 301):
        t = arb(j)/2500
        trace = sum(m*(-t*v/r2).exp() for m, v in roots)
        trace += (-t*cut**2/(2*r2)).exp()/(2*arb.pi()*t)**p
        for k in sorted(waiting):
            w = t*P[k]
            b = 2*w/p
            # Integrate the quadratic part by lower incomplete gamma.
            phi = ((-w).exp()*b.gamma_lower(3)
                   + b*b*(w+b).gamma_upper(p+3)/(w+b)**(p+2))/2
            if k*phi > trace:
                waiting.remove(k)
        if not waiting:
            print(d, goal, 'verified up to grid index', j)
            return
    raise ArithmeticError(sorted(waiting))


if __name__ == '__main__':
    for pair in [(4, 14), (5, 50), (6, 196)]:
        verify(*pair)
