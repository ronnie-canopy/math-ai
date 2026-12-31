"""Checks for notes/collision-asymptotic.md, using the elliptic phase itself.

Shift the squared-energy discriminant before locating the central edge.
Resolve the inverse wp on the imaginary half-period by vectorized bisection.
A mesh detects pairwise crossings, not necessarily distinct energies. It is
only a numerical check. The uniform bound on triple points is analytic.
"""
import numpy as np
import sympy as sp
from check_two_pole_bands import DELTA, G2, G3, K, T, lattice


def exact():
    v, y, d, t, h = sp.symbols("v y d t h")
    shifted = sp.Poly(DELTA.subs(T, 4*K**3 + v*K**2), K)
    assert shifted.degree() == 6
    assert sp.expand(shifted.LC() + 1728*(v**3-36*G2*v-432*G3)) == 0
    assert sp.expand((y+d)**3-3*(y*y-d*d)*(y+d)-(4*y**3-6*(y*y-d*d)*y+4*d**3)) == 0
    assert sp.expand(4*((-t-h)/2)**2 + 4*((h-t)/2)**2 + 4*t**2 - (6*t**2+2*h**2)) == 0
    # Two Rolle steps eliminate the undifferentiated phases x and y.
    z = sp.Symbol("z")
    x, y = [sp.Function(name)(z) for name in ("x", "y")]
    f, g = x.diff(z), y.diff(z)
    slope = g/f
    reduced = sp.diff((x*f+y*g)/f, z)/slope.diff(z)
    assert sp.cancel(reduced-y-(f+g*slope)/slope.diff(z)) == 0
    # Trace on the model cubic, including the first energy-dependent term.
    x, p = sp.symbols("x p")
    poly = p**3-3*p-x
    z = 2*p*sp.invert(p**2-1, poly, p)

    def trace(expr):
        a, _, c = [sp.rem(expr, poly, p).coeff(p, j) for j in range(3)]
        return sp.cancel(3*a+6*c)
    assert trace(p*z) == 6
    assert trace(z**2*(4-x*x)) == 24
    assert trace(p*z**3*(4-x*x)) == 72
    return sp.Poly(shifted.as_expr(), v)


def phases(R, size, shifted, count):
    ks, la, eta, g2, g3 = lattice(size)
    k = R*R
    coeffs = [float(v.subs({K: k, G2: g2, G3: g3})) for v in shifted.all_coeffs()]
    roots = np.roots(coeffs)
    assert np.isreal(roots).all()
    edge = np.sqrt(4*k**3+min(roots)*k**2)
    # Small energy makes the third root unbounded. The missing point has
    # a removable phase. Start just to the right and cluster near the edge.
    E = edge*np.sin(np.linspace(1e-4, np.pi/2-0.12/R, count))
    y = np.array([np.sort(np.roots([-8*e, -4*(3*k*k-g2), 12*k*e, e*e+4*(4*k**3-g2*k-g3)])) for e in E])
    assert np.isreal(y).all()
    W = E[:, None]/2-2*y**3+3*k*y
    target = k-y**2
    # At the right edge the two negative roots nearly coincide. Solve in
    # v = R(y+R) to preserve k-y^2 and the orientation of the vertical lift.
    for idx in np.flatnonzero(E > R**3):
        h = (E[idx]-2*R**3)/R
        coeff = [-8*h/k-16, 4*g2/k+24*h+36*k, -8*g2-12*h*k, h*h*k-4*g3]
        v = np.sort(np.roots(coeff))[:2]
        assert np.isreal(v).all()
        y[idx, :2] = -R+v/R
        W[idx, :2] = h*R/2-3*R*v+6*v**2/R-2*v**3/R**3
        target[idx, :2] = 2*v-v**2/k
    lo, hi = np.zeros_like(y), np.full_like(y, size/2)
    for _ in range(65):
        t = (lo+hi)/2
        val = -eta-(np.pi/np.sinh(np.pi*t))**2
        for j, a in zip(ks[:16], la[:16], strict=True):
            val -= 8*np.pi**2*j*a*np.cosh(2*np.pi*j*t)
        lo, hi = np.where(val < target, t, lo), np.where(val < target, hi, t)
    imag = np.pi/np.tanh(np.pi*t)
    for j, a in zip(ks[:16], la[:16], strict=True):
        imag -= 4*np.pi*a*np.sinh(2*np.pi*j*t)
    # The representative of a changes by tau at the half period.
    theta = np.unwrap(y+np.sign(W)*imag, axis=0)
    assert np.max(abs(theta.sum(axis=1))) < 1e-5
    assert np.max(abs((theta**2).sum(axis=1)-6*k)) < 100
    x = E/R**3
    bulk = x < 1.5
    predicted = 24*(eta**2-g2/12)/(4-x[bulk]**2)
    observed = k*((theta[bulk]**2).sum(axis=1)-6*k-12*eta)
    error = np.max(abs(observed-predicted))*k
    assert error < 5000, (R, size, error)
    # Columns are labelled by y, which stays ordered between branch points.
    gaps = (theta[:, [0, 0, 1]]-theta[:, [1, 2, 2]])/(2*np.pi)
    hits = np.abs(np.diff(np.floor(gaps), axis=0)).sum(axis=1).cumsum()
    # The model H = p2-p1 simplifies to 2 sqrt(3) R sin(arccos(L/2)/3).
    gap = 2*np.sqrt(3)*R*np.sin(np.arccos(np.minimum(E/(2*R**3), 1))/3)
    discrepancy = hits - (gap[0]-gap[1:])/np.pi
    # For every mesh subinterval the error is the difference of two prefix errors.
    assert np.ptp(np.r_[0, discrepancy]) < 8
    return 2*hits[-1]


def main():
    shifted = exact()
    for size in (0.9, 1.3):
        for R in (12, 24, 48, 96):
            hits = phases(R, size, shifted, 1024)
            expected = 2*np.sqrt(3)*R/np.pi
            print(size, R, hits, round(expected, 3))
            assert abs(hits-expected) < 12
    print("ALL PASS shifted edges, phase identities, Rolle reduction and sampled pair counts")


if __name__ == "__main__":
    main()
