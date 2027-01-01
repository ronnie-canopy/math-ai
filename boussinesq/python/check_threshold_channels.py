"""A2 cross-check at both edges for D^3 - 3D + V, endpoint phase convention.

Free propagation, smooth real potential by integration, and a synthetic
flux-preserving transfer with nontrivial resonant ratio. The last tests
the algebra only. Columns are incident slow left, slow right and fast left.
Avoid solving exactly at a repeated root. Absolute tolerance 2e-7 allows
for conditioning proportional to inverse root separation in the resonant case.
"""
import numpy as np
from scipy.integrate import solve_ivp

B = np.array([[-3., 0., 1.], [0., 1., 0.], [1., 0., 0.]])


def jet(k):
    return np.array([1., k, k*k])


def transfer(energy, edge, kind):
    if kind == "model":
        tau = 1.7*np.exp(.37j)
        u = jet(edge)
        v = np.array([0., 1., 2*edge])-u/(6*edge)
        frame = np.column_stack([u, v, jet(-2*edge)])
        return frame@np.diag([tau, 1/tau.conjugate(), tau.conjugate()/tau])@np.linalg.inv(frame)

    def rhs(x, y):
        potential = 0. if kind == "free" or abs(x) >= 1 else 2*np.exp(1-1/(1-x*x))
        a = np.array([[0, 1, 0], [0, 0, 1], [energy-potential, 3, 0]])
        return (1j*a@y.reshape(3, 3)).ravel()

    sol = solve_ivp(rhs, (-1, 1), np.eye(3, dtype=complex).ravel(), method="DOP853", rtol=3e-13, atol=1e-14)
    assert sol.success
    return sol.y[:, -1].reshape(3, 3)


def scatter(edge, kind, s, raw=False):
    u = edge*np.sqrt(1-s*s/3)
    kp, km, kf = u+edge*s, u-edge*s, -2*u
    t = transfer((kf**3-3*kf).real, edge, kind)
    rp, rm, f = map(jet, (kp, km, kf))
    out = np.column_stack((t@rm, -rp, -f))
    inc = np.column_stack((-t@rp, rm, -t@f))
    a = np.linalg.solve(out, inc)
    if raw:
        return a[:, 2]
    if np.iscomplex(s):
        assert kp.imag > 0 > km.imag
        return a[2, 2]
    scale = np.sqrt(abs(3*np.array([kp, km, kf])**2-3))
    return a*scale[[1, 0, 2], None]/scale[None, :]


def main():
    for edge in (-1., 1.):
        for kind in ("free", "layer", "model"):
            t = transfer(-2*edge, edge, kind)
            assert abs(t.conj().T@B@t-B).max() < 2e-10
            p = jet(edge)
            tau = (t@p)[0]
            if kind == "layer":
                assert np.linalg.norm(t@p-tau*p) > .1
                limit = -np.eye(2)
            else:
                assert np.linalg.norm(t@p-tau*p) < 1e-10
                b = abs(tau)**2
                limit = np.array([[1-b, 2*tau.conjugate()], [2*tau, b-1]])/(1+b)
            for r in (1e-2, 1e-3, 1e-4):
                a = scatter(edge, kind, r)
                closed = scatter(edge, kind, 1j*edge*r)
                assert abs(a.conj().T@a-np.eye(3)).max() < 2e-7
                assert abs(abs(closed)-1) < 2e-7
                assert abs(a[:2, :2]-limit).max() < 40*r
                assert abs(a[2, :2]).max() < 10*np.sqrt(r)
                assert abs(a[2, 2]-closed) < 40*r
            # Fast incidence. Estimate the linear coefficient on the open side
            # and the phase change on the closed side from symmetric quotients.
            step = .0005
            plus = scatter(edge, kind, step, raw=True)
            minus = scatter(edge, kind, -step, raw=True)
            left, right, fast = (plus+minus)/2
            gamma = (abs(left)**2+abs(right)**2)/3
            assert abs((plus[2]-minus[2])/(2*step*fast)+gamma) < 3e-5
            f1 = scatter(edge, kind, 1j*edge*step)
            f2 = scatter(edge, kind, 2j*edge*step)
            f3 = scatter(edge, kind, 3j*edge*step)
            slope = np.angle((f2/f1)**3/(f3/f1))/step
            # 3(phi(2h)-phi(h))-(phi(3h)-phi(h)) still contains a quadratic term.
            slope -= .5*np.angle(f3*f1/f2**2)/step
            assert abs(slope+edge*gamma) < 5e-5
            if kind == "layer":
                assert gamma > .001
            print(edge, kind, "slow block error", abs(a[:2, :2]-limit).max())
    print("ALL PASS")


if __name__ == "__main__":
    main()
