"""Paper V.3.3–4 insertion data. Verify the normalized right masses by
quadrature, the analytic Jacobian against differences, global contraction
and simultaneous reconstruction. Use solves for both tails to avoid
subtraction near 1. The quadrature uses constant-background solitons.
"""
import numpy as np
from scipy.integrate import quad_vec


def gram(k, x):
    f = np.exp(1j*k*x)
    return 1j*np.outer(f, f.conj())/(k[:, None]-k.conj())


def readings(g, s):
    b = np.exp(s/2)
    a = g*np.outer(b, b)
    eye = np.eye(len(g))
    l = np.linalg.solve(eye+a, eye)
    k = np.linalg.solve(eye+a, a)
    right, left = np.diag(k).real, np.diag(l).real
    off = abs(k)**2
    np.fill_diagonal(off, 0)
    jac = eye-off/(left*right)[:, None]
    return np.log(right/left), jac


def test(g, s):
    scale = np.sqrt(np.diag(g).real)
    gamma = np.linalg.eigvalsh(g/np.outer(scale, scale))[0]
    assert gamma > 0
    target, jac = readings(g, s)
    eye = np.eye(len(g))
    assert np.linalg.norm(eye-jac, np.inf) <= 1-gamma+1e-10
    step = 2e-5
    numeric = np.column_stack([(readings(g, s+step*v)[0]-readings(g, s-step*v)[0])/(2*step) for v in eye])
    assert abs(numeric-jac).max() < 3e-7
    guess = target-2*np.log(scale)
    for _ in range(2000):
        update = target-readings(g, guess)[0]
        guess += update
        if abs(update).max() < 1e-11:
            break
    assert abs(guess-s).max() < 1e-8


def main():
    rng = np.random.default_rng(357)
    x = .27
    for u in (np.array([.6]), np.array([-.56, .31, 1.4])):
        k = u+1j*np.sqrt(3)*abs(u)
        s = np.linspace(-1., 2., len(k))
        g = gram(k, x)
        test(g, s)

        def density(y, k=k, s=s):
            v = np.exp(1j*k*y)
            h = np.linalg.solve(gram(k, y)+np.diag(np.exp(-s)), v)
            return abs(h)**2*np.exp(-s)

        integral, err = quad_vec(density, x, np.inf, epsabs=1e-11, epsrel=1e-11)
        assert err < 1e-9
        assert abs(np.log(integral/(1-integral))-readings(g, s)[0]).max() < 1e-9
        if len(k) == 1:
            assert abs(readings(g, s)[0]-s-np.log(g[0, 0])).max() < 1e-12
    for size in (2, 4, 8):
        for _ in range(12):
            b = rng.normal(size=(size, size))+1j*rng.normal(size=(size, size))
            g = b@b.conj().T + .4*np.eye(size)
            test(g, rng.uniform(-12, 12, size))
    # A singular Gram matrix destroys strict contraction in the limit.
    g = np.ones((2, 2))
    assert np.linalg.norm(np.eye(2)-readings(g, np.full(2, 12.))[1], np.inf) > .9999
    print("Quadrature, log odds, 36 positive matrices and singular control: ALL PASS")


if __name__ == "__main__":
    main()
