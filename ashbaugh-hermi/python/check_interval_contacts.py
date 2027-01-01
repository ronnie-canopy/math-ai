"""Enclose contacts 2 through 5 by the argument in notes/interval-monotonicity.md.

Uses python-flint for ball arithmetic. The analytic proof gives the shape
on each time interval and the ordering in the power independently.
"""
from flint import arb as A
from flint import ctx


def bounds(j, m, y):
    """Enclose D_j at one point via the binomial bounds of Section 5."""
    if not (2 <= j <= 5 and m/j >= 75 and A('.002') < y < A('.008')
            and j/(16*m) < y < j/m):
        raise ValueError("outside the proved range")
    h = A(1).exp()/(6*A.pi()*j*j)

    def term(i):
        a = (A(i)-A('.5'))/m
        return h**i * y**a * (1-a).gamma()

    total, residual, c = term(0), A(1), A(1)
    for i in range(1, 17):
        c = c*abs(2*i-3)/(2*i)
        residual -= c
        total -= c*term(i)
    baseline = j*total - (j-1) - (-y).exp()
    tail = A('1e-50')
    return (baseline - j*residual*term(17) - tail,
            baseline + 2*j*y*h**m + tail)


def check(j, left, right, center):
    a, b, y = map(A, (left, right, center))
    step = A('1e-9')
    low, high = bounds(j, a, y)
    side = [bounds(j, a, t) for t in (y-step, y+step)]
    # Convexity confines the minimum between the two outer samples.
    # Extend the opposite secant to bound the loss on each half.
    margins = [2*low - top for _, top in side]
    neg = bounds(j, b, y)[1]
    if not (a < b and all(val > high for val, _ in side)
            and all(v > 0 for v in margins) and neg < 0):
        raise ArithmeticError((j, low, high, side, margins, neg))
    print(j, left, right, "lower margins", margins, "upper witness", neg)
    if j in (2, 5):
        # Trap the larger root M of the leading equation in Corollary 5.6.
        # (1-tol)*b < M < a implies 0 < (m_j-M)/m_j < tol.
        tol = A('.014' if j == 2 else '.003')
        h = A(1).exp()/(6*A.pi())
        start = (1-tol)*b

        def residual(m):
            return h*m/(j*j) - (2*m/j).log() - 1 + A.const_euler()

        if not (start > j*j/h and residual(start) < 0 < residual(a)):
            raise ArithmeticError("relative error in the large root", j)
        print("  leading equation relative error below", '1.4%' if j == 2 else '0.3%')


if __name__ == "__main__":
    ctx.prec = 160
    check(2, '152.9886433549', '152.9886433550', '.0067967935355')
    check(3, '372.5005376968', '372.5005376969', '.0041027536423')
    check(4, '698.7194535067', '698.7194535069', '.0028944943891')
    check(5, '1136.2949071558', '1136.2949071560', '.00221676412917')
    print("PASS")
