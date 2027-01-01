"""Codex. Disk spectral truncations and ellipse checks for (Circle) and (Disk)."""
import numpy as np
from check_large_shakes import AIRY, disk
from scipy.integrate import quad


def disk_tests(top, radial):
    E, spin, X = disk(top, radial)

    def frozen(q):
        return np.linalg.eigvalsh(np.diag(E)-q*X)[0]

    rows = []
    for nu, q in [(2., 20.), (2., 80.), (2., 200.), (2., 320.),
                  (4., 24.), (8., 96.), (12., 216.)]:
        rotating = np.linalg.eigvals(np.diag(E+1j*nu*spin)-q*X)
        j = np.argmin(rotating.real)
        assert abs(rotating[j].imag) < 1.e-7
        value = rotating[j].real
        Q = q-nu**2/2
        eq = frozen(Q)
        base = frozen(q)
        # Shifted lower bound, unshifted upper bound and the Airy estimate.
        assert eq-nu**2/4 <= value <= base+nu**2/4
        assert base <= value and eq+Q >= AIRY*Q**(2/3)
        # Full rate minus string contribution divided by Q^(2/3).
        airy = (value+q-nu**2/4)/Q**(2/3)
        rows.append((value-base, airy))
    return np.array(rows)


def ellipse(b):
    def h(t):
        return np.hypot(np.cos(t), b*np.sin(t))

    def speed(t):
        return h(t+np.pi/2)

    def integrate(f):
        return quad(f, 0., 2*np.pi, epsabs=1.e-11, epsrel=1.e-11)[0]

    perimeter = integrate(speed)
    assert abs(integrate(h)-perimeter) < 1.e-10
    arc = integrate(lambda t: (b/speed(t)**3)**1.5*speed(t))
    angle = integrate(lambda t: h(t)**1.5/b)
    assert abs(arc-angle) < 1.e-10
    return arc*np.sqrt(perimeter/(2*np.pi))/(2*np.pi)


if __name__ == '__main__':
    ratios = [ellipse(b) for b in (1., .9, .7, .5, .3)]
    assert abs(ratios[0]-1) < 1.e-12 and min(np.diff(ratios)) > 0
    coarse, fine = disk_tests(9, 12), disk_tests(13, 18)
    print('Disk results', fine)
    print('Largest mesh difference', np.max(abs(coarse-fine)))
    assert np.all(np.diff(fine[:4, 0]) > 0) and fine[3, 0] < 1.
    assert np.max(abs(coarse-fine)) < .01
    print('PASS')


def cycle(n):
    """Compare Floquet decay with optimal graph current and its continuity."""
    from scipy.integrate import solve_ivp
    c = np.linspace(.4, 1.5, n)
    gradient = np.eye(n)-np.roll(np.eye(n), -1, axis=0)
    L = gradient.T @ (c[:, None]*gradient)

    def potential(t):
        return .8*np.sin(2*np.pi*(t-np.arange(n)/n))

    def H(t):
        return L+np.diag(potential(t))

    def flow(rhs, times, start):
        out = solve_ivp(rhs, times, start, dense_output=True, method="DOP853",
                        rtol=1e-12, atol=1e-14)
        assert out.success
        return out.sol
    M = flow(lambda t, x: (-H(t)@x.reshape(n, n)).ravel(),
             (0, 1), np.eye(n).ravel())(1).reshape(n, n)

    def perron(A):
        w, v = np.linalg.eig(A)
        k = np.argmax(w.real)
        return w[k].real, abs(v[:, k].real)
    r, u = perron(M)
    _, w = perron(M.T)
    w /= u@w
    rate = -np.log(r)
    f = flow(lambda t, x: rate*x-H(t)@x, (0, 1), u)
    g = flow(lambda t, x: H(t)@x-rate*x, (1, 0), w)

    def energy(t):
        a, b = f(t), g(t)
        p = a*b
        j = c*(a*np.roll(b, -1)-b*np.roll(a, -1))
        dp = a*(H(t)@b)-b*(H(t)@a)
        assert np.max(abs(dp+gradient.T@j)) < 1e-12
        assert abs(p.sum()-1) < 1e-10
        m = 2*c*np.sqrt(p*np.roll(p, -1))
        return (p@potential(t)+c@(gradient@np.sqrt(p))**2
                + sum(j*np.arcsinh(j/m)-np.hypot(j, m)+m))
    error = abs(quad(energy, 0, 1, epsabs=1e-11)[0]-rate)
    assert error < 1e-10
    return error


if __name__ == '__main__':
    print("Cycle errors", [cycle(n) for n in (3, 5, 8)])
