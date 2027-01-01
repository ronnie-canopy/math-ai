"""lead_1_unequal_channels.tex, Sections 1 and 6: the Dirac oscillator beside a free channel.

D_k = [[i d, x, k f], [x, -i d, 0], [k f, 0, i d]], f = exp(4 - 1/(x(1-x))) on (0, 1).
A. The first block has the eigenvalues 0, +-sqrt(2), +-2, +-sqrt(6): zeros of the matching determinant.
B. For k > 0 the scattering phase theta(E) of the free channel is defined at every tested energy, |a_+| = |a_-|,
   and near a former eigenvalue it decreases by 2 pi (after the slow background phase):
   one bound state becomes one winding.
C. The width of the change is k^2 |int f u_1 e^{iEx} dx|^2 up to relative errors of the order k^2 (golden rule).
D. The formula P(a, b) = (v, Xv), v = S^{-1}(a - Y^* b), S = 1 - Y^* X,
   for the projection onto a graph along the complement of another one;
   and the invariance of the flux of the transfer matrix from 0 to 1 at real energies.
E. Zero-energy change of variables for integrable R outside local L^2. Compare direct transfer
   with the weighted equation to 2e-10, including a noncommuting regular term.
Not tested: the operator domain, limiting absorption or the spectral theorems themselves.
"""
import sys

import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.linalg import expm
from scipy.optimize import brentq, curve_fit
from scipy.special import eval_hermite, factorial

FAIL = []
JI = np.diag([1.0, -1.0, 1.0])
X0 = 9.0


def report(name, ok, note=''):
    print(('PASS ' if ok else 'FAIL ') + name + (': ' + note if note else ''))
    if not ok:
        FAIL.append(name)


def f(x):
    return np.exp(4 - 1 / (x * (1 - x))) if 0 < x < 1 else 0.0


def rhs(x, y, E, k):
    m = np.array([[E, -x, -k * f(x)], [-x, E, 0], [-k * f(x), 0, E]])
    return (-1j * JI @ m @ y.reshape(3, -1)).ravel()


def flow(y, a, b, E, k):
    s = solve_ivp(rhs, (a, b), np.asarray(y, complex).ravel(), args=(E, k), method='DOP853', rtol=1e-12, atol=1e-13,
                  max_step=0.1 if k else np.inf)
    return s.y[:, -1].reshape(3, -1)


def dirac(E, side):
    """The solution of the first block that decays at the given end, at x = 0 or 1, times a constant.
    For large |x| the solutions are close to (1, i) exp(-x^2/2) and (1, -i) exp(x^2/2). Inwards the first one grows."""
    v = np.array([1.0, 1j, 0.0])                                      # y1' = -i(E y1 - x y2), y2' = i(E y2 - x y1)
    x, end = side * X0, (1.0 if side > 0 else 0.0)
    y = v
    for t in np.linspace(x, end, 13)[1:]:
        y = flow(y, x, t, E, 0.0)[:, 0]
        y, x = y / np.linalg.norm(y), t
    return y


def det_block(E):
    left = flow(dirac(E, -1), 0, 1, E, 0.0)[:, 0]
    right = dirac(E, 1)
    d = left[0] * right[1] - left[1] * right[0]
    return left, right, d


def exact_amplitude(m):
    """Independent quadrature using normalized Hermite functions at E = sqrt(2m)."""
    def hermite(j, x):
        return np.pi**(-0.25) * np.exp(-x*x/2) * eval_hermite(j, x) / np.sqrt(2**j * factorial(j))

    def integrand(x):
        u = hermite(0, x) / np.sqrt(2) if m == 0 else (hermite(m, x) + 1j * hermite(m-1, x)) / 2
        return f(x) * u * np.exp(1j * np.sqrt(2*m) * x)

    return quad(integrand, 0, 1, complex_func=True, epsabs=1e-13, epsrel=1e-13)[0]


def phase(E, k):
    """a_+/a_-: match T(left space) with the right space at x = 1."""
    T = flow(np.eye(3), 0, 1, E, k)
    ul, ur = dirac(E, -1), dirac(E, 1)
    m = np.column_stack([T @ ul, T @ np.array([0, 0, 1.0]), -ur])[:2]     # components 1, 2 of the difference vanish
    c = np.linalg.svd(m)[2][-1].conj()
    out = T[2] @ (c[0] * ul + c[1] * np.array([0, 0, 1.0]))
    return out * np.exp(1j * E) / c[1]


def turn(E, e, G, c0, c1):
    return 2 * np.arctan2(E - e, G / 2) + c0 + c1 * E


def contraction(rng, p, q):
    z = rng.normal(size=(q, p)) + 1j * rng.normal(size=(q, p))
    return 0.9 * z / np.linalg.norm(z, 2)


def check_integrable():
    """x=t^4 makes R=x^(-3/4) C + x B regular after multiplication by dx/dt."""
    j = np.diag([2., -1., 3.])
    ji = np.linalg.inv(j)
    c = np.array([[0, 1j, 2], [-1j, 1, 0], [2, 0, 0]]) / 8
    b = np.array([[2., 0, 1], [0, 0, 3], [1, 3, 1]]) / 4
    eye = np.eye(3, dtype=complex)
    z = 0.7 + 0.2j
    for scale in (0, 1):
        def ode(t, data, scale=scale):
            u, w, direct = data.reshape(3, 3, 3)
            dx = 4*t**3
            r = 4*c + 4*scale*t**7*b
            return np.array([1j*ji@r@u, -1j*z*dx*ji@u.conj().T@u@w,
                             1j*ji@(r-z*dx*eye)@direct]).ravel()

        sol = solve_ivp(ode, (0, 1), np.tile(eye.ravel(), 3), method='DOP853',
                        rtol=1e-12, atol=1e-14, t_eval=np.linspace(0, 1, 21))
        assert sol.success
        errors = []
        for t, data in zip(sol.t, sol.y.T):
            u, w, direct = data.reshape(3, 3, 3)
            errors.extend([np.linalg.norm(u.conj().T@j@u-j), np.linalg.norm(u@w-direct)])
            if scale == 0:
                errors.append(np.linalg.norm(u-expm(4j*t*ji@c)))
        report(f'E integrable coefficient, regular term {scale}', max(errors) < 2e-10, f'{max(errors):.1e}')


def main():
    check_integrable()
    # A
    base = det_block(0.7)[2]
    base /= abs(base)

    def real(E):
        return (det_block(E)[2] / base).real
    imag = max(abs((det_block(E)[2] / base).imag) for E in (0.3, 1.1, 1.9, 2.3))
    ev = [brentq(real, a, b, xtol=1e-12) for a, b in ((-0.4, 0.5), (1.2, 1.6), (1.8, 2.2), (2.3, 2.6))]
    err = max(abs(a - b) for a, b in zip(ev, (0, 2 ** .5, 2, 6 ** .5)))
    report('A eigenvalues of the oscillator', err < 1e-8 and imag < 1e-8, f'error {err:.1e}')
    # B, C
    worst_mod, rows = 0.0, []
    for E0 in (0.0, 2 ** .5, 2.0):
        xs = np.linspace(-X0, X0, 1801)
        u = np.zeros((3, xs.size), complex)
        i1 = np.searchsorted(xs, 1.0 - 1e-12)
        # integrate the decaying solutions inwards, so that each branch is stable
        a = solve_ivp(rhs, (-X0, 1.0), [1.0, 1j, 0], args=(E0, 0.0), method='DOP853', rtol=1e-12, atol=1e-60,
                      t_eval=xs[:i1 + 1])
        b = solve_ivp(rhs, (X0, 1.0), [1.0, 1j, 0], args=(E0, 0.0), method='DOP853', rtol=1e-12, atol=1e-60,
                      t_eval=xs[:i1 - 1:-1])
        ya, yb = a.y, b.y[:, ::-1]
        u[:, :i1 + 1] = ya / ya[0, -1]
        u[:, i1:] = yb / yb[0, 0]
        dx = xs[1] - xs[0]
        u /= np.sqrt((abs(u) ** 2).sum() * dx)
        amp = sum(f(x) * u[0, j] * np.exp(1j * E0 * x) for j, x in enumerate(xs)) * dx
        delta = abs(abs(amp) - abs(exact_amplitude(round(E0**2 / 2))))
        report(f'C Hermite amplitude at {E0:.4f}', delta < 1e-9, f'{delta:.1e}')
        for k in (0.4, 0.2):
            gam = k ** 2 * abs(amp) ** 2
            # fit: phase = background * (E - e + i G/2)/(E - e - i G/2) or its inverse
            grid = E0 + gam * np.linspace(-60, 60, 41)
            grid = np.sort(np.r_[grid, E0 + gam * np.linspace(-4, 4, 41)])
            s = np.array([phase(E, k) for E in grid])
            worst_mod = max(worst_mod, abs(abs(s) - 1).max())
            th = np.unwrap(np.angle(s))
            # resonance position and width from the largest derivative: theta' = +-(G)/((E-e)^2+G^2/4), maximum 4/G
            sg = np.sign(th[-1] - th[0])
            p, _ = curve_fit(turn, grid - E0, sg * th, p0=[0, gam, sg * th.mean(), 0.0],
                             x_scale=[gam, gam, 1, 1 / gam], method='trf')
            res = abs(turn(grid - E0, *p) - sg * th).max()
            rows.append((E0, k, p[0], abs(p[1]), gam, res, th[-1] - th[0]))
    print('   E0      k     shift       width       golden rule  misfit    change of theta')
    for r in rows:
        print('   {:.4f}  {:.1f}  {:+.3e}  {:.4e}  {:.4e}  {:.1e}  {:+.4f}'.format(*r))
    report('B unitarity of the phase', worst_mod < 1e-8, f'{worst_mod:.1e}')
    report('B winding 2 pi', all(r[5] < 0.02 and -6.4 < r[6] < -6.1 for r in rows))
    rel = [abs(r[3] / r[4] - 1) for r in rows]
    report('C golden rule, error of order k^2',
           all(rel[2 * i + 1] < 0.4 * rel[2 * i] + 2e-4 for i in range(3)) and max(rel) < 0.1,
           ' '.join(f'{x:.1e}' for x in rel))
    # D
    rng = np.random.default_rng(1)
    worst = 0.0
    for p, q in ((1, 2), (2, 3), (2, 5), (3, 4)):
        X, Y = contraction(rng, p, q), contraction(rng, p, q)
        J = np.diag([1.0] * p + [-1.0] * q)
        V, U = np.vstack([np.eye(p), X]), np.vstack([np.eye(p), Y])
        w = rng.normal(size=p + q) + 1j * rng.normal(size=p + q)
        v = np.linalg.solve(np.eye(p) - Y.conj().T @ X, w[:p] - Y.conj().T @ w[p:])
        worst = max(worst, abs(U.conj().T @ J @ (w - V @ v)).max())
    T = flow(np.eye(3), 0, 1, 1.3, 0.4)
    inv = abs(T.conj().T @ JI @ T - JI).max()
    report('D projection formula and flux', worst < 1e-12 and inv < 1e-9, f'{worst:.1e} {inv:.1e}')
    print('ALL PASS' if not FAIL else f'{len(FAIL)} FAILED')
    return 1 if FAIL else 0


if __name__ == '__main__':
    sys.exit(main())
