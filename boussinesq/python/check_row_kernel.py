"""Paper 0, kernel proof and coefficient extraction. Compare the scalar kernel
from the jet projector against the theta determinant on a smooth elliptic
curve and exact free Cauchy determinants. Check the cyclic sign independently.
Use a fixed local parameter at infinity. For order 2 the coordinate t on
the torus agrees with kappa only to leading order. Use z=kappa^-2 exactly
for the higher coefficients. No higher genus theta values are tested.
"""

from itertools import permutations

import mpmath as mp
import sympy as sp


def free():
    for p in (2, 3, 4, 5, 7):
        def kernel(t, s, p=p):
            return sum(t**(p-1-i)*s**i for i in range(p))/(t**p-s**p)

        a = list(map(sp.Integer, [1, 2, 3, 4]))
        b = list(map(sp.Integer, [7, 8, 9, 10]))
        det = sp.Matrix([[kernel(t, s) for s in b] for t in a]).det()
        expected = sp.prod((a[i]-a[j])*(b[j]-b[i]) for i in range(4) for j in range(i+1, 4))
        assert det == expected/sp.prod(t-s for t in a for s in b)
        P = sp.Symbol("P")
        k = sp.Symbol("k")
        # p k^(p-1) tr(Pi(P) Pi(Q)) dz(P)/(1-z(P) k^p)^2, Q=1/k.
        trace = sum((P*k)**(i-j) for i in range(p) for j in range(p))/p**2
        assert sp.cancel(p*k**(p-1)*trace*p*P**(p-1)/(1-(P*k)**p)**2 - 1/(1-P*k)**2) == 0
    print("free determinant and generating function, p=2,3,4,5,7 exact")


def elliptic():
    mp.mp.dps = 75
    q = mp.exp(-mp.pi)
    pi = mp.pi

    def theta(t, j=0):
        return pi**j*mp.jtheta(1, pi*t, q, j)

    def E(t):
        return theta(t)/theta(0, 1)

    shift = theta(0, 3)/(3*theta(0, 1))

    def wp(t):
        return (theta(t, 1)/theta(t))**2-theta(t, 2)/theta(t)+shift

    def dp(t):
        return mp.diff(wp, t)

    x = mp.mpf("0.341")
    u, ux = -2*wp(x), -2*dp(x)

    def data(t):
        z, y = wp(t), -dp(t)/2
        return z, -2*y, (y+ux/4)/(z+u/2), (y-ux/4)/(2*y), (z+u/2)/(2*y)

    a = list(map(mp.mpf, ["0.108", "0.226", "0.416", "0.613", "0.773"]))
    b = [v+mp.mpf("0.037") for v in a]
    tab = {t: data(t) for t in a+b}

    def K(t, s):
        z, dz, _, b0, b1 = tab[t]
        return (b0+b1*tab[s][2])*dz/(z-tab[s][0])

    def T(t):
        return theta(x-t)/E(t)

    errors = []

    def compare(val, ref):
        errors.append(abs(val-ref)/max(1, abs(ref)))

    for n in range(1, 6):
        A, B = a[:n], b[:n]
        rhs = theta(x+sum(A)-sum(B))/theta(x)*mp.fprod(T(t) for t in A)/mp.fprod(T(t) for t in B)
        rhs *= mp.fprod(E(A[i]-A[j])*E(B[j]-B[i]) for j in range(n) for i in range(j))
        rhs /= mp.fprod(E(t-s) for t in A for s in B)
        compare(mp.det(mp.matrix([[K(t, s) for s in B] for t in A])), rhs)
        if n >= 2:
            cyclic = (-1)**(n+1)*sum(mp.fprod(K(c[j-1], c[j]) for j in range(n))
                                     for tail in permutations(A[1:]) for c in [(A[0],)+tail])
            compare(cyclic, wp(A[0]-A[1])-wp(x) if n == 2 else -mp.diff(wp, x, n-2))

    # At Q near infinity take y=k^-3 sqrt(1-k^4) for a square lattice
    # rescaled by its real half-period value e, so the radicand is 1-e^2 k^4.
    e = wp(mp.mpf("0.5"))
    z, dz, r, b0, b1 = tab[a[1]]
    ratio = mp.mpf("0.08")
    vals = []
    for j in range(144):
        k = ratio*mp.exp(2j*pi*j/144)
        d = mp.sqrt(1-e**2*k**4)
        Y, Z = d/k**3, k**-2
        w = (Y+ux/4)/(Z+u/2)
        tr = (b0+b1*w)*(Y-ux/4+(Z+u/2)*r)/(2*Y)
        val = 2*k*dz*tr/(1-z*k**2)**2
        # dt_Q/dk=1/d. Integrate by the binomial series in k.
        tq = k*mp.hyp2f1(mp.mpf("0.25"), mp.mpf("0.5"), mp.mpf("1.25"), e**2*k**4)
        ref = -(wp(a[1]-tq)-wp(x))/d
        compare(val, ref)
        vals.append((k, val, ref))
    for s in range(1, 10):
        c, d = [sum(v[i]/v[0]**(s-1) for v in vals)/len(vals) for i in (1, 2)]
        compare(c, d)
        if s == 1:
            compare(c, wp(x)-z)
    print("elliptic determinant N=1..5, cycles N=2..5, s=1..9 Fourier samples, max error", mp.nstr(max(errors), 5))
    assert max(errors) < mp.mpf("1e-48")


def main():
    free()
    elliptic()
    print("ALL PASS")


if __name__ == "__main__":
    main()
