"""V.5.10 mixed endpoint estimate, no continuation in x.
Check the free pure fast solution, a slow negative control and the
linearized projective equation at a smooth nonanalytic layer. Solve
the normalized transfer then cancel the slow component at the right.
Limit the exponential range for subtraction in double precision.
"""
import numpy as np
from scipy.integrate import solve_ivp

w = np.exp(2j*np.pi/3)
roots = np.array([1, w, w**2])
v = np.vstack((np.ones(3), roots, roots**2))


def layer(s):
    # Smooth bumps on adjacent dyadic intervals, flat at every join.
    if s <= 1e-4:
        return 0.
    a = 2.**np.floor(np.log2(s))
    x = s/a - 1
    return np.exp(-.1/a + 4 - 1/(x*(1-x))) if 0 < x < 1 else 0.


def test(theta, radius, free):
    z = radius*np.exp(1j*theta)
    rates = z*(roots[1:]-1)
    slow = rates.real.argmax()
    fast = 1-slow
    gap = np.sqrt(3)*abs(z.imag)
    assert abs(rates[slow].real-rates[fast].real-gap) < 1e-12

    def rhs(s, y):
        t = y[:2]
        m = y[2:].reshape(2, 2)
        a = np.zeros((3, 3), complex)
        if not free:
            a[2, :2] = [-1j*(.4+layer(s))/z**2, -1/z]
        b = v.conj().T@a@v/3
        dt = rates*t+b[1:, 0]+b[1:, 1:]@t-t*(b[0, 0]+b[0, 1:]@t)
        e = b[1:, 1:]-np.eye(2)*(b[0, 0]+b[0, 1:]@t)-np.outer(t, b[0, 1:])
        dm = (np.diag(rates-rates[slow])+e)@m
        return np.r_[dt, dm.ravel()]

    grid = np.linspace(0, 1, 201)
    sol = solve_ivp(rhs, (0, 1), np.r_[0j, 0j, np.eye(2).ravel()], method="DOP853",
                    t_eval=grid, rtol=1e-12, atol=2e-15, max_step=.01)
    assert sol.success
    m = sol.y[2:].T.reshape(-1, 2, 2)
    assert abs(m[-1, slow, slow]) > .9
    for eps in (.3*gap, .92*gap):
        initial = np.ones(2, complex)
        initial[slow] = (np.exp(-eps)-m[-1, slow, fast])/m[-1, slow, slow]
        x = m@initial
        assert np.max(abs(x[-1])) <= 1.05*np.exp(-eps)
        weight = np.exp(np.minimum(gap*grid, eps))
        assert np.max(abs(x)*weight[:, None]) < 1.08
        # Middle normalization at h=.2, also valid when the weight saturates later.
        assert np.max(abs(x[40]))*np.exp(gap*.1) < 1.08*np.exp(-gap*.1)
        if free:
            assert np.max(abs(abs(x[:, fast])-np.exp(-gap*grid))) < 1e-11
            assert abs(initial[slow]-np.exp(-eps)) < 1e-13


def main():
    for theta in (-.31, .24):
        for radius in (12, 24, 40):
            for free in (True, False):
                test(theta, radius, free)
    print("Both directions, two terminal rates, free and dyadic layers: ALL PASS")


if __name__ == "__main__":
    main()
