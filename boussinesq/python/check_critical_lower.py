"""Part IX.3.5. Weighted two-state trace inequality and changing scale.

A continuous mesh in the position of an attractive point interaction is
certified by Arb. The mass is piecewise quadratic. Between corners we use
a Taylor recurrence with a Cauchy tail, including the derivative. The
second test checks the independent variable-scale flux identity.
"""
from functools import lru_cache

import sympy as sp
from flint import arb, ctx


def identities():
    x = sp.Symbol("x")
    f, v, h, u = (sp.Function(j)(x) for j in ("f", "v", "h", "u"))
    # For complex data apply separately to each real part.

    def d(y):
        return sp.diff(y, x)

    def energy(b, w):
        return 3*b*d(w)**2+d(b)*d(w**2)
    assert sp.expand(energy(1/f**2, f*v)-3*d(v)**2+d(d(f))/f*v**2-d(d(f)*v**2/f)) == 0
    # ds = dx/h, w = sqrt(h)*u, psi = h'/2
    psi = d(h)/2
    kinetic = h*d(sp.sqrt(h)*u)**2
    assert sp.expand(3*kinetic-energy(h**2, u)-(5*psi**2+h*d(psi))*u**2
                     + d(h*psi*u**2)) == 0
    assert sp.simplify(h**2*d(d(sp.log(h)))-2*h*d(psi)+4*psi**2) == 0


def poly(c, t):
    a = c[-1]
    for b in reversed(c[:-1]):
        a = a*t+b
    return a


def segment(y, dy, a, b, lam):
    # f=a+bt. On |t|<=1, |f|<=6. The max norm of (y,y'/50)
    # grows by at most exp(50) on a radius since |lam|<=165.
    assert abs(a) + abs(b) < 6 and abs(lam) <= 165
    assert abs(y) < 100 and abs(dy) < 5000
    c = [y, dy]
    for j in range(119):
        val = a*a*c[j]
        if j:
            val += 2*a*b*c[j-1]
        if j >= 2:
            val += b*b*c[j-2]
        c.append(-lam*val/(3*(j+1)*(j+2)))
    # Both tails for |t| <= 0.28 after degree 120.
    r = arb(28)/100
    assert 100*arb(50).exp()*122*r**120/(1-r)**2 < arb("1e-38")
    err = arb(0, arb("1e-38"))

    def value(t):
        assert abs(t) <= r
        return poly(c, t)+err

    def end(t):
        return value(t), poly([j*z for j, z in enumerate(c)][1:], t)+err

    return value, end


@lru_cache(None)
def shooting(lam):
    # y'' = -lam*f^2*y/3, y(0)=0, y'(0)=1, [y']=-[f']*y/(3f).
    f = [arb(j)/100 for j in (5, 100, 83, 100, 5)]
    lengths = [arb(j)/100 for j in (23, 27, 27, 23)]
    slopes = [(f[j+1]-f[j])/lengths[j] for j in range(4)]
    y, dy = arb(0), arb(1)
    pieces = []
    for j in range(4):
        if j:
            dy -= (slopes[j]-slopes[j-1])*y/(3*f[j])
        v, end = segment(y, dy, f[j], slopes[j], lam)
        pieces.append(v)
        y, dy = end(lengths[j])
        if j == 1:
            half = y
    return pieces, y, half


def characteristic(lam, x, j):
    fn, y1, _ = shooting(lam)
    return y1-12*fn[j](x-arb([0, 23][j])/100)*fn[3-j](arb([23, 50][j])/100-x)


def certify():
    ctx.prec = 160
    assert shooting(165)[2] > 0
    # lambda choices from a finite list. Each accepted cell is tested
    # as a closed interval, including both sides of each corner.
    count = 0
    used = []
    for i in range(5000):
        j = int(i >= 2300)
        x = arb(2*i+1, 1)/20000
        choices = [used[-1] if used else 80, *range(80, 166)]
        for lam in choices:
            if characteristic(-lam, x, j) > 0 and characteristic(lam, x, j) < 0:
                if not used or lam != used[-1]:
                    used.append(lam)
                count += 1
                break
        else:
            raise AssertionError((i, used))
    print(count, "closed intervals,", len(used), "runs", used)
    assert count == 5000


if __name__ == "__main__":
    identities()
    certify()
    print("ALL PASS")
