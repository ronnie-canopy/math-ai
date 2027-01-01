"""Direct necessary-condition audit for Lotfi Hermi. Run with python-flint."""
from functools import lru_cache
from math import sqrt

from flint import arb, ctx, fmpq

if not __debug__:
    raise RuntimeError("Enable assertions")
ctx.prec = 200


def f(n, d=1):
    return arb(fmpq(n, d))


def larger(x, y):
    return arb(y) if arb(y) > x else arb(x)


def disk_roots():
    # Signs on a unit grid and dyadic bisection, no root proposals.
    out = []
    for ell in range(45):
        sign = 1
        for m in range(max(2, ell), 45):
            if sign*arb(m+1).bessel_j(ell) > 0:
                continue
            assert sign*arb(m+1).bessel_j(ell) < 0
            lo, hi = arb(m), arb(m+1)
            for _ in range(23):
                mid = (lo+hi)/2
                val = sign*mid.bessel_j(ell)
                if val > 0:
                    lo = mid
                else:
                    assert val < 0
                    hi = mid
            if not out:
                assert hi**2 < f(57832, 10000)
            out.append((lo**2, 1 if ell == 0 else 2))
            sign *= -1
    return out


def disk(t):
    # Above 45^2 retain 1/10 of time and use the free heat bound.
    return sum(n*(-t*x).exp() for x, n in roots)+(-t*2025*9/10).exp()*5/(2*t)


Z, H = f(47, 20), f(801, 1000)


@lru_cache(None)
def fourier(j):
    # Convex trapezoid bounds. The choice of c need not be optimal.
    a = f(j, 400)
    b = (1-a).sqrt()
    B = float(b)
    total = arb(0)
    N = 1536
    step = Z/N
    for i in range(N):
        l, u = i*step, (i+1)*step
        R = sqrt(float((l+u)/2))
        plain = Z-(l+u)/2
        if R <= B or i == 0:
            total += plain
            continue
        C = max(0, (1-B*R)/(R-B))
        p = float(Z-l)/.8009
        if 1+2*B*C+C*C < p*(1+C/B):
            t = p/(2*B)-B
            C = max(0, t+sqrt(max(0, t*t+p-1)))
        c = f(round(10**9*C), 10**9)
        A = 1+2*b*c+c*c
        assert c >= 0 and (Z-l)*(1+c/b) < H*A
        trap = A*((Z-l)/(l.sqrt()+c)**2+(Z-u)/(u.sqrt()+c)**2)/2
        total += trap if trap < plain else plain
    return total*step


def check(k, M, x):
    # Integrate full baseline, then use the increase forced by dispersion.
    h = (-3*x).exp()
    base = (-x).exp()+h*(3*x+4)/(9*x)
    avail = disk(x/M)-k*base
    if k < 22:
        assert avail < 0
        return

    def J(t):
        return (-x*(1+t)).exp()-(-x).exp()*(1-x*t)
    K = h*(1+3*x+9*x*x/2)/(9*x)
    assert avail < k*f(56, 1000)*(K+J(2)/4)
    best = []
    for j in range(241):
        L = f(399-j, 400) if j < 240 else f(0)
        U = f(400-j, 400)
        # Eliminate impossible ground states before Fourier quadrature.
        if K*L*L+J(-L) > avail:
            continue
        p = Z-1-M*fourier(j)/(4*k)
        assert p < Z
        delta = larger(0, p/(H*(1-p/Z)))
        D = larger(4*k*delta**2, L*L+larger(0, 2*k*delta-U)**2/(k-1))
        # For a nonnegative remainder use a lower endpoint, even near zero.
        rem = D-L*L
        tail = J(rem.sqrt()) if rem > 0 else arb(0)
        margin = K*D+J(-L)+tail-avail
        best.append((float(margin), j))
        assert margin > 0, (k, j, str(margin))
    print(k, min(best) if best else "heat only")


def high():
    # Use a uniform mesh for the second multiplier.
    y = f(13, 9)
    assert 9*((-y).exp()-1+y) > 3*f(16, 9)
    for j in range(400, 1800):
        l, r = f(j, 300), f(j+1, 300)
        assert 2*l/(5*(4+l))+9*r*(-13*r/12).exp()/10 > f(2, 9)+8/(135*l)
    assert f(12, 50) > f(2, 9)+f(8, 810)
    for k, correction in [(29, f(355, 100)), (33, f(37832, 10000))]:
        z = 4*k+arb(k).sqrt()
        t = 13/(36*z)
        deficit = (2/(9+48*z).sqrt()+18*(t/arb.pi()).sqrt()*(1-t/2))/10
        assert z-z*z*(1-deficit)/(8*k) > 2*k+correction


if __name__ == "__main__":
    high()
    roots = disk_roots()
    print(len(roots), "disk roots before multiplicity")
    xs = [172, 136, 119, 109, 102, 97, 94, 91, 89, 87, 85, 84, 83, 82, 81, 81, 80, 80, 79, 79]
    for k in range(2, 29):
        x = f(xs[k-2], 100) if k <= 21 else f(780 if k <= 23 else 775 if k == 24 else 760, 1000)
        check(k, 2*k+(f(37832, 10000) if k <= 25 else f(355, 100)), x)
    for k in range(26, 33):
        x = f(76 if k <= 28 else 74, 100)
        t = x/(2*k+f(37832, 10000))
        h = (-3*x).exp()
        base = (-x).exp()+h*(3*x+4)/(9*x)
        curvature = (h-(-x).exp()*(1-2*x))/4
        assert disk(t)/k < base+f(56, 1000)*(curvature+h*(1/(9*x)+f(1, 3)+x/2))
    print("PASS")
