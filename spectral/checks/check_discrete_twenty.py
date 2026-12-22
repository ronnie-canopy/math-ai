"""Period-three inverse problem, a real example and the positive jump rates.

Verify the Bloch determinant for all 20 factorizations mod 1229. Over the
reals isolate the sextic roots in rational intervals by sign changes and
bound all off-diagonal coefficients using rational interval arithmetic.
No signs are inferred from a modular or rounded floating point test.
Separately check transition kernels on a ring of 21 sites in double precision.
For both possible positive Bloch multipliers compare return moments on an
interval with no boundary contact. A ring would allow unwanted winding paths.
"""

from fractions import Fraction
from itertools import combinations

import numpy as np
import sympy as sp
from scipy.linalg import expm

z, w = sp.symbols("z w")
prime = 1229
F = w**3-(z**3+5*z**2-16*z-51)*w**2+(27*z+179)*w+6
a = z**2+z-10
k = 12
T = (z**3+19*z**2+20*z-204)*(z**3+14*z**2+9*z-112)
roots = (139, 146, 444, 798, 925, 1202)


def bloch(b, c, d):
    M = sp.Matrix([[b[0], 1+d[0]/w, c[0]/w], [c[1], b[1], 1+d[1]/w],
                   [w+d[2], c[2], b[2]]])
    h = z*sp.eye(3)-M
    return sp.expand(-w**2*h.det()), sp.expand(w*h[1:, 1:].det())


def mod(f):
    return sp.Poly(f, z, modulus=prime)


def inverse(value):
    return pow(int(value), -1, prime)


def recover_mod(triple):
    f = mod(sp.prod(z-v for v in triple))
    rem = f.rem(mod(a))
    slope = int(rem.nth(1))
    b = -int(rem.nth(0))*inverse(slope) % prime
    q = (f*(k*inverse(slope))-mod(k*(z-b))).exquo(mod(a))
    return b, int(q.nth(1)) % prime, int(q.eval(b)) % prime, slope


def modular_check():
    det, minor = bloch([-4, -3, 2], [5, 5, 4], [1, 3, 2])
    assert sp.expand(det-F) == 0 and sp.expand(minor-w*a+k) == 0
    assert sp.cancel(F.subs(w, k/a)*a**3/k-T/2) == 0
    assert sp.expand(F-(w-1)*(w**2-(27*z+185)*w-6)-w**2*F.subs(w, 1)) == 0
    for i, x in enumerate([-18, -15, -10, -4, -sp.Rational(15, 4), sp.Rational(5, 2), sp.Rational(8, 3)]):
        assert (-1)**i*T.subs(z, x) > 0
    assert sp.isprime(prime)
    assert mod(T) == mod(sp.prod(z-v for v in roots))
    disc = mod(sp.discriminant(F, w))
    assert disc.degree() == 9 and disc.is_sqf and disc.gcd(mod(T)).degree() == 0
    assert mod(T).gcd(mod(a)).degree() == 0
    neighbors = set()
    certificate_values = []
    cert = 1
    for triple in combinations(roots, 3):
        b2, d0, v0, slope = recover_mod(triple)
        b1, d2, v1, _ = recover_mod(set(roots)-set(triple))
        cert = cert*slope % prime
        c2 = (b1*b2+10) % prime
        c0, c1, d1 = [v*inverse(c2) % prime for v in (v0, v1, k)]
        det, minor = bloch([-4, b1, b2], [c0, c1, c2], [d0, d1, d2])
        assert sp.Poly(det-F, z, w, modulus=prime).is_zero
        assert sp.Poly(minor-w*a+k, z, w, modulus=prime).is_zero
        neighbors.add(b1)
        certificate_values.append(b2)
    assert len(neighbors) == 20 and cert == 993
    assert certificate_values == [700, 961, 2, 1119, 154, 215, 1024, 875, 1106, 985,
                                  243, 122, 353, 204, 1013, 1074, 109, 1226, 267, 528]
    print("product of slopes", cert, "mod", prime, "and 20 distinct b1")


class Box:
    def __init__(self, lo, hi=None):
        self.lo = Fraction(lo)
        self.hi = self.lo if hi is None else Fraction(hi)
        assert self.lo <= self.hi

    def __add__(self, other):
        return Box(self.lo+other.lo, self.hi+other.hi)

    def __mul__(self, other):
        vals = [x*y for x in (self.lo, self.hi) for y in (other.lo, other.hi)]
        return Box(min(vals), max(vals))

    def inv(self):
        assert self.lo*self.hi > 0
        return Box(1/self.hi, 1/self.lo)

    def sign(self):
        assert self.lo*self.hi > 0
        return 1 if self.lo > 0 else -1


def side(boxes):
    x, y, v = boxes
    e1 = x+y+v
    e2 = x*y+x*v+y*v
    e3 = x*y*v
    slope = Box(11)+e1+e2
    coord = (Box(10)*(Box(1)+e1)+e3)*slope.inv()
    d = Box(k)*slope.inv()
    return coord, d, d*(coord+Box(-1)*(e1+Box(1)))


def real_check():
    starts = [-17139, -12577, -4505, -3780, 2356, 2642]
    intervals = [Box(Fraction(i, 1000), Fraction(i+1, 1000)) for i in starts]
    for r in intervals:
        assert T.subs(z, r.lo)*T.subs(z, r.hi) < 0
    positive = []
    for t in combinations(range(6), 3):
        b2, d0, v0 = side([intervals[i] for i in t])
        b1, d2, v1 = side([intervals[i] for i in range(6) if i not in t])
        c2 = b1*b2+Box(10)
        jump = [d0, d2, c2, Box(k)*c2.inv(), v0*c2.inv(), v1*c2.inv()]
        if min(x.sign() for x in jump) > 0:
            positive.append("".join(str(i+1) for i in t))
    print("positive triples:", positive)
    assert positive == ["".join(str(i) for i in t) for t in combinations(range(1, 7), 3)
                        if sum(i >= 5 for i in t) == 1]
    return positive


def lifted_walk(b, c, d, lam, multiplier):
    # h_{3q+r} = multiplier**q * h_r. Compute the rates using only one cell.
    M = np.zeros((3, 3))
    for i in range(3):
        for j, x in zip([1, 0, -1, -2], [1, b[i], c[i], d[i]], strict=True):
            q, r = divmod(i+j, 3)
            M[i, r] += x*multiplier**q
    eig, V = np.linalg.eig(M)
    idx = np.argmax(eig.real)
    assert abs(eig[idx]-lam) < 1e-9
    h = V[:, idx].real
    assert np.min(h/h[0]) > 0
    cell = M*h[None, :]/h[:, None]-lam*np.eye(3)
    stationary = np.linalg.solve(cell.T+np.ones((3, 3)), np.ones(3))
    drift = 0.
    A = np.zeros((61, 61))
    for n in range(-30, 31):
        i = n % 3
        for j, x in zip([1, 0, -1, -2], [1, b[i]-lam, c[i], d[i]], strict=True):
            q, r = divmod(i+j, 3)
            rate = x*multiplier**q*h[r]/h[i]
            if -30 <= n+j <= 30:
                A[n+30, n+j+30] = rate
            if 0 <= n < 3:
                drift += stationary[i]*rate*j
    assert abs(np.linalg.matrix_power(A, 3)[30, 33]-multiplier) < 1e-8
    v = np.eye(61)[30]
    moments = []
    for _ in range(12):
        v = v @ A
        moments.append(v[30])
    return moments, drift


def walk_check(positive):
    # A finite periodic ring checks the indexing of the transform. Equality
    # on the infinite lattice follows from the fibre identity, not the ring.
    rs = np.sort(np.roots(np.array(sp.Poly(T, z).all_coeffs(), float)))
    assert np.isrealobj(rs)

    def values(group):
        f = np.poly(rs[group])
        _, r = np.polydiv(f, [1, 1, -10])
        b = -r[1]/r[0]
        q, _ = np.polydiv((12/r[0])*f-[0, 0, 12, -12*b], [1, 1, -10])
        return b, q[0], np.polyval(q, b)

    kernels, exits, tilted = [], [], []
    moments, drifts = [], []
    for triple in positive:
        b2, d0, v0 = values([i for i in range(6) if str(i+1) in triple])
        b1, d2, v1 = values([i for i in range(6) if str(i+1) not in triple])
        c2 = b1*b2+10
        b, c, d = [-4, b1, b2], [v0/c2, v1/c2, c2], [d0, 12/c2, d2]
        M = np.zeros((21, 21))
        for j in range(21):
            M[j, [j, (j+1) % 21, j-1, j-2]] = b[j % 3], 1, c[j % 3], d[j % 3]
        eig, V = np.linalg.eig(M)
        pos = np.argmax(eig.real)
        h = V[:, pos].real
        assert np.min(h/h[0]) > 0
        Q = M*h[None, :]/h[:, None]-eig[pos].real*np.eye(21)
        assert np.max(abs(Q.sum(axis=1))) < 1e-10
        lam = eig[pos].real
        B = 27*lam+185
        second = (B+np.sqrt(B**2+24))/2
        for m in (1., second):
            values_at_zero, drift = lifted_walk(b, c, d, lam, m)
            moments.append(values_at_zero)
            drifts.append(drift)
        exits.append(-Q[1, 1])
        kernels.append([expm(t*Q)[::3, ::3] for t in [0.03, 0.4, 2.0]])
        # Tilt displacement on the infinite line, including jumps across a cell boundary.
        rates = []
        for theta in (-0.2, -0.03, 0.1, 0.25):
            cell = np.zeros((3, 3))
            for j in range(3):
                for r in (-2, -1, 0, 1):
                    cell[j, (j+r) % 3] += Q[j, j+r]*np.exp(theta*r)
            rates.append(max(np.linalg.eigvals(cell).real))
        tilted.append(rates)
    error = np.max(abs(np.array(kernels)-kernels[0]))
    gap = np.min(np.diff(sorted(exits)))
    assert error < 1e-10 and gap > 1e-4
    assert np.max(abs(np.array(tilted)-tilted[0])) < 1e-10
    assert len(moments) == 24 and np.max(abs(np.array(moments)/moments[0]-1)) < 1e-10
    assert max(drifts[::2]) < 0 < min(drifts[1::2])
    assert np.max(np.ptp(np.reshape(drifts, (-1, 2)), axis=0)) < 1e-10
    for m, drift in zip((1., second), drifts, strict=False):
        slope = (-3*w*F.diff(w)/F.diff(z)).subs({z: lam, w: m})
        assert abs(float(slope)-drift) < 1e-10
    print(f"24 walks: second multiplier {second:.8f}, drifts {drifts[0]:.8f}, {drifts[1]:.8f}")
    print(f"ring: max visible error {error:.2e}, minimum exit-rate gap {gap:.3g}")


def main():
    modular_check()
    walk_check(real_check())
    print("ALL PASS")


if __name__ == "__main__":
    main()
