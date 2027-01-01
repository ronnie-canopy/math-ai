"""Two-site flips in Part V. Find joint zeros of the right Weyl solution
by backward propagation through a smooth compact bump. Compare the free
roots with the perturbed ones and close the two-site determinant with a
tighter solve. Forward propagation contaminates the decaying plane with
the growing root, so remove the real exponential and integrate backwards.
These finite tests do not establish the asymptotic theorem.
"""

import numpy as np
from lax3 import constant, monodromy
from scipy.integrate import solve_ivp
from scipy.optimize import root

W = np.exp(2j*np.pi/3)
FRAME = np.vander([1, W, W**2], increasing=True).T
INVERSE = np.linalg.inv(FRAME)


def value(r: complex, scale: float, tol: float = 2e-11) -> complex:
    """Scaled canonical jets with the common exponential removed, sites 0 and 1."""
    def ode(x, y):
        bump = scale*np.exp(4 - 1/(x*(1-x))) if 0 < x < 1 else 0.
        q, p = bump*(1+x), bump*(2-x)
        a, b, _ = FRAME @ y
        return (r*np.array([1.5, W+0.5, W**2+0.5])*y
                + INVERSE @ [0., -q*a/(2*r), -q*b/(2*r) - 1j*p*a/r**2])

    sol = solve_ivp(ode, (1., 0.), [0j, 1+0j, -1+0j], method="DOP853", atol=tol/20, rtol=tol)
    assert sol.success
    return sum(sol.y[:, -1])


def green_pair(z: complex, pot) -> np.ndarray:
    """Match the jump (0,0,-i) on the line at a source in a period-one model."""
    mult, y = np.linalg.eig(monodromy(z, 0., pot, rtol=2e-13))
    stable = abs(mult) < 1
    assert stable.sum() == 2
    jump = y[0] * np.linalg.solve(y, [0., 0., -1j])
    diagonal = jump[stable].sum()
    assert abs(diagonal + jump[~stable].sum()) < 1e-10
    return np.array([[diagonal, -(jump[~stable]/mult[~stable]).sum()],
                     [(jump[stable]*mult[stable]).sum(), diagonal]])


def free_flip() -> None:
    """Equation (example) of Part V with the two consecutive zeros 0 and 1."""
    r = 2*np.pi/np.sqrt(3)

    def q(x):
        c = np.cos(2*np.pi*x+np.pi/3)
        return 9*r*r*(2*c-1)/(2-c)**2

    def dq(x):
        t = 2*np.pi*x+np.pi/3
        c = np.cos(t)
        return -36*np.pi*r*r*(1+c)*np.sin(t)/(2-c)**3

    assert abs(dq(0) + 12*r**3) < 1e-10
    pot = (q, dq, lambda x: 0., None)
    error = max(np.max(abs(green_pair(z, pot) - green_pair(z, constant())))
                for z in (1j, 1+2j, -3+0.5j, 4+5j))
    print(f"two-site Green matrix error {error:.3g}")
    assert error < 1e-8


def main() -> None:
    free_flip()
    last = 0
    for n in (2, 4, 8, 16):
        center = 2*np.pi*n/np.sqrt(3)
        assert abs(value(center, 0.)) < 5e-9

        def residual(data):
            y = value(complex(*data), 1.)
            return [y.real, y.imag]

        ans = root(residual, [center, 0.], tol=1e-11)
        r = complex(*ans.x)
        nu = (r**3).real
        error = abs(value(r, 1., tol=2e-13))
        assert error < 1e-8 and abs(r-center)*center < 2 and nu > last
        assert abs(r.imag) > 1e-6
        last = nu
        print(f"n={n}, r={r:.8f}, scaled displacement {abs(r-center)*center:.5g}, residual {error:.3g}")
    print("ALL PASS")


if __name__ == "__main__":
    main()
