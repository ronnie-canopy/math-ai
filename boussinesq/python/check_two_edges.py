"""Cross-check #359 against #360 at both regular thresholds.

Take the compact perturbation and the incoming spectral integral from #359.
Compute the odd outgoing coefficients independently with lax3, in ordinary
derivative coordinates. The cutoff in #359 is flat at both edges.
"""
from math import gamma

import numpy as np
from check_background_scattering import A, C, coefficients, kernel, waves
from check_threshold_rank import change, modes
from lax3 import rhs
from scipy.integrate import solve_ivp

params = np.array([.7, 1.5, -1.1])
points = (-.3, .45)


def outer(sign, s):
    def coeff(x):
        q, dq, p = coefficients(x, params)
        return C-2*q, -2*dq, -p
    pot = (lambda x: coeff(x)[0], lambda x: coeff(x)[1], lambda x: coeff(x)[2], lambda x: 0.)
    energy, _, slow, _ = modes(False, sign, s)
    sol = solve_ivp(rhs, (-A, A), np.eye(3, dtype=complex).ravel(), args=(-1j*energy, pot),
                    t_eval=[*points, A], method="DOP853", atol=3e-14, rtol=2e-13)
    assert sol.success
    x, y, transfer = change@sol.y.T.reshape(-1, 3, 3)@change.conj().T
    # p(bar s)* is the transpose of p(s) for these constant tails.
    row = np.array([slow[2]-C, slow[1], 1])@transfer
    return -1j*(x[0]@slow)*np.linalg.solve(y.T, row)[2]/(row@slow)


def slow_limits():
    """At the upper edge, channels 0 and 2 exchange roles. Test both directly."""
    for edge, direction, right, fast in ((0., 1, 0, 2), (np.pi/3, -1, 2, 0)):
        slow = [1, right]
        errors = []
        for angle in (.002, .001, .0005):
            k, s, _ = waves(edge+direction*angle, params)
            v = abs(3*k**2-C)
            assert abs(s.conj().T@np.diag(v)@s-np.diag(v)).max() < 1e-7
            block = s[np.ix_(slow, slow[::-1])]
            errors.append([abs(block+np.eye(2)).max(), abs(s[fast, slow]).max()])
        # Inward derivative with respect to distance in theta from either edge.
        _, other, _ = waves(edge-direction*angle, params)
        avg = (s+other)/2
        derivative = (s[fast, fast]-other[fast, fast])/(2*angle*avg[fast, fast])
        predicted = -np.linalg.norm(avg[slow, fast])**2/np.sqrt(3)
        errors = np.array(errors)
        print("edge, slow and fast defects, derivative, prediction", edge, errors, derivative, predicted)
        assert np.all(errors[1:] < .55*errors[:-1])
        assert abs(derivative-predicted) < 1e-3


def main():
    assert C == 3
    slow_limits()
    times = np.array([80., 120., 160., 200., 320., 400., 480., 560., 640.])
    actual = kernel(params, times, points)*times**1.5
    first = np.zeros_like(actual)
    second = np.zeros_like(actual)
    circle = .08*np.exp(2j*np.pi*np.arange(24)/24)
    for sign in (1, -1):
        values = np.array([outer(sign, s) for s in circle])
        for j, term in ((1, first), (3, second)):
            coeff = np.mean(values/circle**j)
            nu = 1+j/2
            term += np.exp(1j*sign*(2*times-np.pi*nu/2))*gamma(nu)*coeff/(np.pi*1j)
    err1 = abs(actual-first)
    err2 = abs(actual-first-second/times)
    print("t, scaled kernel, absolute errors at one and two terms", times, actual, err1, err2)
    # Absolute errors of t^(3/2) K should be O(1/t) and O(1/t^2).
    # The second coefficient is large. At t=80 it still matters greatly.
    assert np.max(err1*times) < 60
    assert np.max(err2*times**2) < 3000
    assert np.all(err2 < err1)
    assert np.all(err2[times >= 320] < .2*err1[times >= 320])
    print("PASS")


if __name__ == "__main__":
    main()
