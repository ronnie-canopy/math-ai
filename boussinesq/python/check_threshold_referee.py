"""Referee test for #127 and #129 in physical coordinates.

Compute the diagonal from three outgoing columns and a unit source.
No square-solution gauge, model integral, flux pairing or scaled endpoint
equation enters the solve. QR keeps the right plane independent. Differentiate
the resulting diagonal by centered differences and compare the quadratic
roots with a direct left jet and the actual two tails. Very small energies
make the matching matrix and the quadratic ill-conditioned.
"""

from itertools import pairwise

import numpy as np
import sympy as sp
from scipy.integrate import quad, solve_ivp


def potential(x, skew):
    # w=(1+x^2)^(-1/8) exp(skew atan x)
    a = (skew-x/4)/(1+x*x)
    return -4*((-.25-2*x*a)/(1+x*x)+a*a)


def transfer(z, skew, start, end, columns):
    def rhs(x, state):
        u, v, t = state.reshape(3, -1)
        q = potential(x, skew)/2
        return np.stack([v, t-q*u, -1j*z*u-q*v]).ravel()

    sol = solve_ivp(rhs, (start, end), columns.ravel(), method="DOP853",
                    rtol=5e-13, atol=1e-16)
    assert sol.success
    return sol.y[:, -1].reshape(columns.shape)


def outgoing(z, skew, cut):
    root = (-1j*z)**(1/3)
    modes = root*np.exp(2j*np.pi*np.arange(3)/3)
    jets = np.stack([np.ones(3), modes, modes**2])
    result = []
    for sign, block in ((-1, jets[:, :1]), (1, jets[:, 1:])):
        steps = np.linspace(sign*cut/abs(root), 0., int(cut)+1)
        for x, y in pairwise(steps):
            block = np.linalg.qr(transfer(z, skew, x, y, block))[0]
        result.append(block)
    return np.column_stack(result)


def diagonal(jets):
    # right - left = -i e3. Coefficients of the last two columns
    # absorb the minus sign after moving the right jet to the left.
    weights = np.linalg.solve(jets, np.array([0., 0., 1j]))
    return jets[0, 0]*weights[0]


def reconstruct(e, skew, jets, step):
    points = step*np.arange(-4, 5)
    # The full determinant is constant by Liouville. Evaluate it once
    # to avoid amplifying a fresh rounding error at every stencil point.
    det = np.linalg.det(jets)

    def eval_at(x):
        J = transfer(1j*e, skew, 0., x, jets) if x else jets
        return 1j*J[0, 0]*(J[0, 1]*J[1, 2]-J[0, 2]*J[1, 1])/det

    g = np.array([eval_at(x) for x in points])
    coeff = np.polynomial.polynomial.polyfit(points/step, g/g[4], 8)
    total = coeff[1]/step
    product = (2*coeff[2]/step**2+potential(0., skew)-1j/g[4])/3
    slopes = np.sort_complex(np.roots([1., -total, product]))[::-1]
    err = max(abs(slopes[0]-jets[1, 0]/jets[0, 0]), max(abs(slopes.imag)))
    estimate = 3*(slopes.real-2*skew)**2/(np.pi*e)
    truth = np.exp(2*np.pi*skew*np.array([-1., 1.]))
    return err, max(abs(estimate/truth-1))


def boundary(e, skew):
    # Independent finite part with physical substitution y=sinh(t).
    def mass(s):
        amp = np.exp(2*np.pi*s)
        corr = quad(lambda t: np.expm1(-8*s*np.arctan(np.exp(-t))), 0, 45)[0]
        return amp*(np.log(2)+corr-2/3*np.log(2/(3*np.sqrt(amp))))

    c = 2/3*np.exp(2*np.pi*skew*np.array([-1., 1.]))
    k = (np.log(2)-3*np.euler_gamma)/2
    shift = (mass(skew)+mass(-skew)+sum(c*(k-.5*np.log(c)))
             + np.pi/2*np.sqrt(c.prod()))/c.mean()
    expected = np.log(1/e)+shift+1j*np.pi/2
    g = diagonal(outgoing(e, skew, 32))
    return abs(-1/(e*g*c.mean())-expected)


def jet_jump(n):
    # Local coefficient jets of a formally symmetric operator with both
    # real and imaginary lower orders. Polynomials can be cut off outside
    # the test interval. Use the concomitant and source derivatives separately.
    x, z = sp.symbols("x z", real=True)
    h = [sp.S.Zero]*(n+1)
    h[n] = sp.I
    for j in range(1, n-1):
        f = (x+j)**(j+1)*(sp.I if j % 2 else 1)
        h[j] += f
        for k in range(j+1):
            h[k] += sp.binomial(j, k)*f.diff(x, j-k)
    B = sp.zeros(n)
    for j in range(1, n+1):
        for m in range(j):
            for k in range(m+1):
                B[k, j-1-m] += (-1)**m*sp.binomial(m, k)*h[j].diff(x, m-k)/sp.I
    assert (B-B.conjugate().T).expand() == sp.zeros(n)
    A = sp.zeros(n)
    for k in range(n-1):
        A[k, k+1] = 1
    for k in range(n):
        A[n-1, k] = ((z if k == 0 else 0)-h[k])/sp.I
    # Differentiate U(x,t)e_n with respect to t before setting t=x.
    columns = [sp.eye(n)[:, -1]]
    for _ in range(n-1):
        v = columns[-1]
        columns.append((v.diff(x)-A*v).expand())
    assert (B*sp.Matrix.hstack(*columns)).expand() == sp.eye(n)
    print("all jump columns verified for order", n)


def main():
    for n in (5, 7):
        jet_jump(n)
    # Free diagonal at z=i from the outgoing exponentials.
    r = np.exp(2j*np.pi*np.arange(3)/3)
    assert abs(diagonal(np.stack([np.ones(3), r, r*r]))-1j/3) < 1e-14
    for e in (1e-3, 1e-5, 1e-7):
        for skew in (-.16, .16):
            jets = outgoing(1j*e, skew, 24)
            other = outgoing(1j*e, skew, 32)
            assert abs(diagonal(jets)/diagonal(other)-1) < 1e-6
            errors = [reconstruct(e, skew, jets, h) for h in (.01, .02)]
            bracket = boundary(e, skew)
            print("energy", e, "skew", skew, "slope and tail errors",
                  np.max(errors, axis=0), "bracket error", bracket)
            assert max(x for x, _ in errors) < 1e-5
            if e == 1e-7:
                assert bracket < .001
                assert max(y for _, y in errors) < .01
    print("ALL PASS")


if __name__ == "__main__":
    main()
