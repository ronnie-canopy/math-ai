"""Enclose the threshold in Theorem 3 of polya-low-eigenvalues.tex with Arb.

SciPy only proposes root brackets. All sign, gap, tail and threshold
comparisons are made with python-flint real balls.
"""
from flint import arb, ctx, fmpq
from scipy.special import ai_zeros

if not __debug__:
    raise RuntimeError("Run this certificate without -O or PYTHONOPTIMIZE")

ctx.prec = 128
pi = arb.pi()


def brackets():
    # y(x)=Ai(-x) satisfies y''+x*y=0. Consecutive zeros in [a,b]
    # have spacing >= pi/sqrt(b) by the Dirichlet Poincare inequality.
    end = arb(0)
    sign = 1
    assert end.airy_ai() > 0
    for guess in -ai_zeros(72)[0]:
        n = round(float(guess)*10**10)
        lo, hi = (arb(fmpq(n+j, 10**10)) for j in (-4, 4))
        assert lo > end and hi > lo
        assert sign*(-lo).airy_ai() > 0 and sign*(-hi).airy_ai() < 0
        # Same signs in the gap exclude one zero. Spacing excludes two.
        mid = (end+lo)/2
        assert sign*(-mid).airy_ai() > 0
        assert (mid-end)*mid.sqrt() < pi
        assert (lo-mid)*lo.sqrt() < pi
        assert (hi-lo)*hi.sqrt() < pi
        yield lo, hi
        sign = -sign
        end = hi


def residual(c, roots):
    x = arb(2).exp()/(4*c)
    t = (2*x).root(3)
    low = sum((-t*b).exp() for a, b in roots)
    high = sum((-t*a).exp() for a, b in roots)
    # Neumann unit intervals with potential replaced by its left endpoint.
    # For s=t/4 this bounds the Airy trace by a product of geometric
    # and Gaussian sums, using an integral after the zero Neumann mode.
    s = t/4
    trace = (1+1/(2*(pi*s).sqrt()))/(1-(-s).exp())
    high += (-(t-s)*roots[-1][1]).exp()*trace
    factor = (-x/6).exp()*(8*pi*x).sqrt()
    return tuple(factor*q-2*arb(-2).exp() for q in (low, high))


if __name__ == "__main__":
    roots = list(brackets())
    for n in (20288589, 20288590):
        c = arb(fmpq(n, 10**7))
        low, high = residual(c, roots)
        print(c, low, high)
        assert high < 0 if n == 20288589 else low > 0
    print("2.0288589 < C_* < 2.0288590")
    print("ALL PASS")
