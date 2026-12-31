"""IV.5.4. Tests for the construction, not a numerical absence-of-eigenvalues test.

Rebuild an IV.2.8 example, check the two real directions of a one-sided
variation against matching by ODE integration, and compute the defect of
the cutoff on exact exponential tails. Do not propagate a numerical
eigenfunction to a distant cutoff: the growing mode pollutes the result.
"""
import numpy as np
from check_even_control import bump, find, jet, make, roots, solve
from scipy.integrate import quad


def variation():
    for k in (.6, 1., 1.6):
        z, w, d = roots(k**3)
        frame = np.column_stack([jet(x) for x in (z, w, d)])
        entries = []
        for center in (-.75, -.25):
            def pulse(x, center=center):
                return bump((x-center)/.1)

            def channel(t, pulse=pulse, k=k, z=z, frame=frame):
                v = solve(k**3, lambda point: t*pulse(point), jet(z)*np.exp(-z), -1., 0., [-.85, -.65, -.35, -.15])
                coords = np.linalg.solve(frame, v)  # solve normalizes each jet
                return coords[1]/coords[0]
            diff = (channel(.0001)-channel(-.0001))/.0002
            value = quad(lambda x, pulse=pulse, z=z, w=w: pulse(x)*np.exp((z-w)*x),
                         center-.1, center+.1, complex_func=True, epsabs=1e-12)[0]
            pred = -(z+w)*value/(6*w*w)
            print(diff, pred, abs(diff-pred))
            assert abs(diff-pred) < 1e-7
            entries.append(pred)
        det = abs((entries[0].conjugate()*entries[1]).imag)
        print("momentum and real area", k, det)
        assert det > 1e-5


def leakage():
    fit = find([(1., 1.)], 2, 2)
    q, left, cuts, amps, _ = make(fit.x)
    z, w, d = roots(1.)
    transfer = solve(1., q, jet(z), left, -left, cuts)
    coeff = np.linalg.solve(np.column_stack([jet(x) for x in (z, w, d)]), transfer)
    assert min(amps) > 0 and max(abs(coeff[:2])) < 1e-7
    print("matching error", max(abs(coeff[:2])))
    # A C^2 cutoff on a unit transition gives an H^3 test function.
    poly = np.polynomial.Polynomial([1., 0., 0., -10., 15., -6.])
    a, b, c = (poly.deriv(j) for j in (1, 2, 3))
    assert max(abs(a(0)), abs(b(0)), abs(a(1)), abs(b(1))) == 0
    previous = None
    for r in (4., 8., 12., 16.):
        def integrand(x, r=r):
            return abs(np.exp(d*(x+r))*(3*d*d*a(x)+3*d*b(x)+c(x)))**2
        defect = np.sqrt(quad(integrand, 0., 1., epsabs=1e-19)[0])
        if previous is not None:
            assert abs(defect/previous-np.exp(-2*np.sqrt(3))) < 1e-11
        previous = defect
        print("tail length and defect", r, defect)
    for delta in (.1, .01, .001):
        width = np.cbrt(1+delta)-np.cbrt(1-delta)
        assert .66 < width/delta < .68


def main():
    variation()
    leakage()
    print("ALL PASS")


if __name__ == "__main__":
    main()
