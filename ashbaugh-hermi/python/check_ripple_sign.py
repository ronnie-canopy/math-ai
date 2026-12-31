"""Interval certificate for the finite angular comparisons in the heat draft.

Python with python-flint and SciPy. SciPy only proposes brackets.
The project check is separate from this proof.
"""
from flint import arb, ctx
from scipy.special import jnp_zeros

if not __debug__:
    raise RuntimeError("Run with assertions enabled")
ctx.prec = 160
pi = arb.pi()
T = arb(9)/2500
c = arb(67)/100
target = arb(19)/10


def derivative(x, j):
    return (x.bessel_j(j-1)-x.bessel_j(j+1))/2


def roots(j, count):
    bounds = []
    prev = arb(j)
    for x in jnp_zeros(j, count):
        mid = arb(round(float(x)*10**6))/10**6
        left, right = mid-arb('0.00001'), mid+arb('0.00001')
        assert left > prev and derivative(left, j)*derivative(right, j) < 0
        bounds.append(left.union(right)**2)
        prev = right
    return bounds


def verify():
    levels = {j: roots(j, 11 if j == 1 else 8) for j in range(1, 15)}
    # The twelfth degree-one eigenvalue is above the eleven brackets.
    assert levels[1][-1] < (11*pi)**2
    # A bracket not containing a zero must fail the sign-change test.
    assert derivative(arb(1), 1)*derivative(arb('1.1'), 1) > 0
    G = levels[1][0]
    assert G > arb('3.389') and G < arb('3.39')
    theta = 2/(G-1)
    assert 2*theta-1 > c
    assert 4/pi.sqrt()*(arb('1.5')/arb(1).exp()+pi.sqrt()*arb(1).erfc()/4) < arb('1.41')
    assert 1-4*(T/pi).sqrt() > arb('.86')
    assert 2*(-arb(9)).exp()/(pi*T).sqrt() < arb('.003')
    assert arb('0.86')+arb('.99')-arb('.003') > arb('1.41')*(1+2*G*(T/pi).sqrt())
    assert 1-2*(-arb(9)).exp() > arb('.999')
    assert 2*(-1/T).exp()/((pi*T).sqrt()*(1-(-1/T).exp())) < arb('.01')
    assert 1/(pi*T).sqrt() < arb('9.41')
    assert 1-c*13**2/(13**2-G) > arb('.31')
    assert 2*(-arb('.0324')*200).exp() < arb('.01')
    for k in (15,16):
        pair = sum((-arb('1.5')*j*j*T).exp() for j in (k-2,k))/2
        assert (1-arb('.30')*pair)/(pi*T).sqrt() < c*(k-1)-arb('.91')
    assert 2*G*(1-theta)+arb('1.41')-c < target
    for j in range(1, 15):
        for u in levels[j]:
            assert u > j*j

    def w_upper(t):
        value = arb(0)
        for u in levels[1][1:]:
            value += 2*(u-G)/(u-1)*(-(u-G)*t).exp()
        a = pi**2*t
        return value+2*(-121*a).exp()/(1-(-23*a).exp())

    def bound(j, left, right):
        # Use the cheaper endpoint of each combined spectral term.
        # right=None denotes the entire half-line from left.
        result = arb(0)
        for i, u in enumerate(levels[j]):
            if j == 1 and i == 0:
                result += 2*G/(G-1)*(1+c*left)
                continue
            r = u-G
            assert r > 0
            mass = 2*u/(u-j*j)
            assert r > c*j*j or r < c*j*j
            end = right if r > c*j*j else left
            point = (-r*end).exp() if end is not None else arb(0)
            result += mass*(point+c*j*j*(1-point)/r)
        return result

    left = T
    count = 0
    minimum = 100
    while True:
        right = left*arb(5)/4 if left < 1 else None
        w = w_upper(left)
        lower = {j: bound(j, left, right) for j in levels}
        for k in range(3, 15):
            margin = (lower[k]+lower[k-2])/2-w
            assert margin > target, (k, left, margin)
            assert margin > arb('2.10')
            minimum = min(minimum, float(margin.lower()))
        count += 1
        if right is None:
            break
        left = right
    print(count, "time intervals including the tail. Smallest lower endpoint", minimum)
    print("PASS")


if __name__ == '__main__':
    verify()
