"""One-sided odd-order propagation. Test the shifted polynomial extrema,
the saddle value, inverse square root kernel singularity, and a cubic
periodic minimum. Finite fibres do not certify infinite-volume spectrum.
"""
import numpy as np
from scipy.optimize import minimize_scalar


def constant_case(n):
    angle = np.pi/(n-1)
    m = 1.1
    t = (m/n)**(1/(n-1))
    s = t*np.sin(angle)
    z = t*np.exp(-1j*angle)
    delta = (n-1)*m*s/n
    assert abs(n*z**(n-1)+m) < 1e-12
    critical = z**n + m*z
    assert abs(critical.imag+delta) < 1e-12
    stationary = s/np.tan(angle*np.arange(1, n-1)) - 1j*s
    assert abs(max((stationary**n + m*stationary).imag)+delta) < 1e-12
    # Integrate the shifted rational symbol by upper residues.
    samples = []
    for eps in (1e-3, 1e-5, 1e-7):
        roots = np.roots([1]+[0]*(n-2)+[m, -critical-1j*eps])
        above = roots[roots.imag > -s]
        samples.append(np.sqrt(eps)*abs(np.sum(1/(n*above**(n-1)+m))))
    limit = 1/np.sqrt(2*abs(n*(n-1)*z**(n-2)))
    assert abs(samples[-1]/limit-1) < 0.003
    assert abs(samples[-1]-limit) < abs(samples[0]-limit)


def periodic():
    modes = np.arange(-8, 9)
    for eps in (0.03, 0.003):
        def band(k, eps=eps):
            x = 2*np.pi*modes + k
            off = np.diag(np.full(len(x)-1, -eps**2/2), 1)
            return np.linalg.eigvalsh(np.diag(x**3-eps*x)+off+off.T)[8]

        center = np.sqrt(eps/3)
        result = minimize_scalar(band, bounds=(center/2, 1.5*center), method="bounded")
        assert abs(result.x/center-1) < 0.002
        step = center/10
        curvature = (band(result.x-step)+band(result.x+step)-2*result.fun)/step**2
        assert abs(curvature/(6*center)-1) < 0.01


def main():
    for n in (3, 5, 7, 9, 11):
        constant_case(n)
    periodic()
    print("ALL PASS")


if __name__ == "__main__":
    main()
