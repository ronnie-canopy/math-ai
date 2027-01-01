"""Finite tests for VII.5.10, the two-frequency cell construction.

Test the unperturbed matched jet, all three independent real controls,
and the sign and size of the energy derivative including exterior jets.
Simultaneously correct several sites of a finite irrational orbit for
prescribed energies. Real null lines have THREE coordinates. Inverting
a long transfer in double precision is unstable, so propagate in both
directions through one core at a time and renormalize at every gap.
These are numerical tests on finite windows, not the infinite induction.
"""

import numpy as np
from lax3 import monodromy
from scipy.integrate import quad, solve_ivp

ALPHA = (np.sqrt(5.)-1)/2
J = np.array([[0., 0., 1.], [0., -1., 0.], [1., 0., 0.]])


def profile(x):
    if abs(x) >= 1:
        return -np.sign(x), 0., 0.
    s = x/(1-x*x)
    g = -np.tanh(s)
    h = 1/np.cosh(min(abs(s), 100.))**2
    return g, -h*(1+x*x)/(1-x*x)**2, h


def free(E):
    # Eigenvalues of the free jet matrix, in growing/oscillatory/decaying order.
    r = np.roots([1., 0., -1., 1j*E])
    r = r[np.argsort(-r.real)]
    V = np.array([np.ones(3), r, r*r-.5])
    B = V.conj().T @ J @ V
    V[:, 1] /= np.sqrt(-B[1, 1].real)
    V[:, 0] /= np.sqrt(2.)
    V[:, 2] *= np.sqrt(2.)/B[0, 2]
    assert np.max(abs(V.conj().T @ J @ V-J)) < 1.e-12
    return V, r


def cores(E, controls):
    # Batch the ODE integrations at many real energies and controls.
    a, b, c = controls.T

    def rhs(x, Y):
        g, dg, h = profile(x)
        q = -.5*(-2*dg-g*g+a*h)
        p = h*(b+c*x)
        u, v, w = Y.reshape(-1, 3, 3).transpose(1, 0, 2)
        return np.stack((v, w+q[:, None]*u,
                         q[:, None]*v-1j*(E+p)[:, None]*u), axis=1).ravel()

    start = np.tile(np.eye(3, dtype=complex), (len(a), 1, 1))
    sol = solve_ivp(rhs, (-1., 1.), start.ravel(), method="DOP853",
                    rtol=1.e-11, atol=1.e-13, max_step=.035)
    assert sol.success
    return sol.y[:, -1].reshape(-1, 3, 3)


def chart(y):
    u, z = y[:2]/y[2]
    assert abs(2*u.real-abs(z)**2) < 1.e-8
    return np.array([z.real, z.imag, u.imag])


def bare(E, control):
    V, _ = free(E)
    F = cores(np.array([E]), control[None, :])[0]
    assert np.linalg.norm(F.conj().T @ J @ F-J) < 2.e-9
    return np.linalg.solve(V, F @ V[:, 0])


def background():
    # Independent monodromy in ordinary jets versus the exterior basis.
    pot = (lambda x: -1., lambda x: 0., lambda x: 0., lambda x: 0.)
    S = np.eye(3)
    S[2, 0] = -.5
    for E in (-.01, 0., .012):
        V, r = free(E)
        M = S @ monodromy(E, 0., pot, 2.) @ np.linalg.inv(S)
        assert np.linalg.norm(M @ V-V*np.exp(2*r)) < 2.e-10


def local():
    base = np.zeros(3)
    assert np.linalg.norm(bare(0., base)-[0., 0., 1.]) < 1.e-10
    h = 1.e-5
    jac = np.column_stack([(chart(bare(0., h*b))-chart(bare(0., -h*b)))/(2*h)
                           for b in np.eye(3)])
    de = (chart(bare(h, base))-chart(bare(-h, base)))/(2*h)
    # Incident exponential has amplitude 1/sqrt(2) at the left edge.

    def density(x):
        return .5*np.exp(2*quad(lambda s: profile(s)[0], -1., x, epsabs=1.e-12)[0])
    norm = .5+quad(density, -1., 1.)[0]
    print("control singular values", np.linalg.svd(jac, compute_uv=False))
    print("energy slope and negative total mass", de[-1], -norm)
    assert abs(de[-1]+norm) < 1.e-7
    assert np.linalg.svd(jac, compute_uv=False).min() > .01
    return jac, de


def simultaneous(jac, de):
    # A short orbit segment. Outside the central arc close the loop transversely.
    idx = np.arange(-20, 21)
    t = (idx*ALPHA+.513) % 1-.5
    inside = np.flatnonzero(abs(t) < .11)
    slope = .02
    target = np.zeros((len(t), 3))
    target[:, 0] = np.clip((abs(t)-.06)/.05, 0, 1)*.025
    raw = np.clip((.5-abs(t))/.39, 0, 1)*np.clip(t, -.11, .11)
    controls = (target-np.outer(raw*slope, de)) @ np.linalg.inv(jac).T
    steps = 10.
    energies = slope*t[inside]
    free_data = [free(z) for z in energies]

    def match():
        data = cores(np.repeat(energies, len(t)), np.tile(controls, (len(inside), 1)))
        values, growth = [], []
        for k, (F, j) in enumerate(zip(data.reshape(len(inside), len(t), 3, 3), inside, strict=True)):
            V, r = free_data[k]
            A = np.linalg.inv(V) @ F @ V
            u, w = np.eye(3)[0], np.eye(3)[2]
            right, left = np.exp(2*steps*r), np.exp(-2*steps*r)
            for B in A[:j]:
                u = right*(B @ u)
                growth.append(np.log(abs(u[0])))
                u = u/u[0]
            for B in A[j+1:][::-1]:
                w = left*np.linalg.solve(B, w)
                growth.append(np.log(abs(w[2])))
                w = w/w[2]
            values.append(chart(A[j] @ u)-chart(w)-target[j])
        return np.array(values), min(growth)

    before, _ = match()
    for _ in range(6):
        err, _ = match()
        controls[inside] -= err @ np.linalg.inv(jac).T
    final, growth = match()
    print(f"{len(inside)} simultaneous matches, {sum(abs(t[inside]) < .06)} zero targets,"
          f" residual {np.max(abs(before)):.3g} -> {np.max(abs(final)):.3g},"
          f" minimum log gain {growth:.4f}")
    assert growth > 1 and np.max(abs(final)) < 1.e-9


def cuts():
    n, m = 72, 1292
    for _ in range(4):
        assert abs((n*ALPHA) % 1-.5) < .2/n
        assert 17*n < m < 19*n
        # All translates of a return with distance <= 1.e-4/n
        # have room for the symmetric window before any next-level cut.
        a = np.arange(-n, n+1)*ALPHA
        assert np.min(abs(a % 1-.5)) > 1/m+1.e-4/n
        # The annuli between the old and new cut need OLD-level cuts.
        assert abs((n*ALPHA) % 1-.5) > 1/m
        assert 1/(3*m) > 1.e-4/n
        n, m = m, 18*m-n


def main():
    background()
    cuts()
    simultaneous(*local())
    print("ALL PASS")


if __name__ == "__main__":
    main()
