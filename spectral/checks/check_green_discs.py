"""Part I.4.2 and I.4.5. Continue the upper kernel through each real tail.

Check Cauchy's formula across both axes of approach by periodic transfers,
including points below the spectrum where reselecting the decaying modes
would return the other resolvent. Compare the constant example with its
cubic root and a smooth periodic example with the free density derivative.
For a discontinuous periodic p use exact layer transfers. The checks are
floating point samples, not enclosures of the discs.
"""

import numpy as np
from lax3 import constant, g0, monodromy, zeta_plus
from scipy.linalg import expm


def layer(lam, p, length):
    a = np.array([[0, 1, 0], [0, 0, 1], [-1j * (lam + p), -1, 0]])
    return expm(length * a)


def kernel(lam, case):
    # Source at 0. All transfers start at 0, to the right of a jump in case 2.
    if case == 2:
        m = layer(lam, -1, 0.1) @ layer(lam, 1, 0.1)
        right, left = layer(lam, 1, 0.03), layer(lam, -1, -0.03)
    else:
        pot = constant(1, -1) if case == 0 else (
            lambda x: 0.5 + 0.02 * np.cos(10 * np.pi * x),
            lambda x: -0.2 * np.pi * np.sin(10 * np.pi * x),
            lambda x: 0.25 * np.sin(10 * np.pi * x), lambda x: -25 * np.pi**2 * np.sin(10 * np.pi * x))
        m, right, left = (monodromy(lam, 0, pot, length) for length in (0.2, 0.03, -0.03))
    vals, jets = np.linalg.eig(m)
    j = np.argmax(abs(vals))
    u = 1j * jets[:, j] * np.linalg.inv(jets)[j, 2]
    out = np.array([u[0], (left @ u)[0], (right @ (u - [0, 0, 1j]))[0]])
    if case == 0:
        roots = np.roots([1, 0, 1, 1j * (lam - 1)])
        k = roots[np.argmax(roots.real)]
        assert abs(out[0] - 1j / (3 * k**2 + 1)) < 1e-11
    return out


def main():
    angles = np.exp(2j * np.pi * np.arange(24) / 24)
    worst = 0.0
    for case in range(3):
        for sign in (-1, 1):
            errors = []
            for energy in (4.45, 80, 640, 5120):
                e = sign * energy
                r = abs(zeta_plus(e))
                radius = 0.85 * (np.sqrt(3) / 4 * r - np.hypot(1 / r, 1 / r**2)) * r**2
                assert radius > 0
                circle = np.array([kernel(e + radius * w, case) for w in angles])
                center = kernel(e, case)
                err = np.max(abs(circle.mean(axis=0) - center)) * r**2
                worst = max(worst, err)
                assert err < 2e-9, (case, e, err)
                assert center[0].imag > 0
                if energy > 5:
                    deriv = (circle[:, 0] / angles).mean() / radius
                    free = -2 * g0(e) / (3 * e)
                    errors.append(abs(deriv.imag / free.imag - 1) * r**2)
                    assert deriv.imag * sign < 0 and errors[-1] < 2
                    if case == 0:
                        k = max(np.roots([1, 0, 1, 1j * (e - 1)]), key=lambda x: x.real)
                        assert abs(deriv + 6 * k / (3 * k**2 + 1)**3) < 1e-10 * abs(free)
            print(f"case {case}, sign {sign:+}, scaled relative density derivative errors", np.round(errors, 5))
    print(f"Max scaled Cauchy error {worst:.2e}")
    print("ALL PASS")


if __name__ == "__main__":
    main()
