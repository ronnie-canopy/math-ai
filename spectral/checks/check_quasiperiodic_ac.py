"""Part III.3.5. Finite checks of transfer and recurrence estimates.

Use integer forward differences for the most singular Jordan case. Test the
modulus separation of periodic transfers in scaled jets against the free
solution, and the torus shift along an actual third-order quasiperiodic ODE.
Numerical tolerances allow for growth of the forward solution. These tests
cannot establish an infinite iteration or absolute continuity.
"""
import math

import numpy as np
from lax3 import monodromy
from scipy.integrate import solve_ivp
from scipy.linalg import expm


def jordan(n, length):
    # Compact packet Y=(b, Db,...,D^(n-1)b), D the forward difference.
    # The defect for a single Jordan block is exactly D^n b in the last slot.
    b = [0]*(n+1)+[(length**2-j*j)**n for j in range(-length, length+1)]+[0]*(n+1)
    cols = [b]
    for _ in range(n):
        prev = cols[-1]
        cols.append([v-u for u, v in zip(prev, prev[1:]+[0])])
    for j in range(len(b)-1):
        for k in range(n):
            assert cols[k][j+1]-cols[k][j] == cols[k+1][j]
    mass = [sum(c[j]**2 for c in cols[:-1]) for j in range(len(b))]
    d2 = sum(v*v for v in cols[-1])/sum(mass)
    peak = max(mass)/sum(mass)
    # Split the unit circle at angular distance h=d^(1/n). The actual
    # inverse of the Jordan symbol is a sum of n powers of (e^it-1)^-1.
    h = d2**(1/(2*n))
    assert h < 1
    bound = math.sqrt(h/math.pi)+n*(math.pi/2)**n*math.sqrt(h/(math.pi*(2*n-1)))
    assert peak <= bound**2
    return math.sqrt(d2), peak, peak/h


def periodic(n):
    # H = i D^n + V. Scale the j-th derivative by r^(-j), E = r^n.
    r = 3.
    free = r*np.eye(n, k=1, dtype=complex)
    free[-1, 0] = -1j*r
    roots = np.exp(1j*(2*np.pi*np.arange(n)-np.pi/2)/n)
    logs = np.sort(r*roots.real)
    assert np.allclose(np.sort(np.log(abs(np.linalg.eigvals(expm(free))))), logs, atol=1e-11, rtol=0)
    halfgap = min(np.diff(logs))/2
    assert 0.4/r**(n-1) < halfgap

    def ode(x, flat):
        a = free.copy()
        a[-1, 0] += 0.4j*math.cos(2*math.pi*x)/r**(n-1)
        return (a@flat.reshape(n, n)).ravel()

    sol = solve_ivp(ode, (0., 1.), np.eye(n, dtype=complex).ravel(),
                    method='DOP853', rtol=1e-12, atol=1e-14)
    assert sol.success
    eig = np.linalg.eigvals(sol.y[:, -1].reshape(n, n))
    assert max(abs(np.sort(np.log(abs(eig)))-logs)) < halfgap
    assert abs(np.prod(eig)-1) < 1e-10


def shifted():
    alpha = math.sqrt(2)-1

    def pot(t, eps):
        return (lambda x: 0.5*math.sin(2*math.pi*x),
                lambda x: math.pi*math.cos(2*math.pi*x),
                lambda x: eps*math.cos(2*math.pi*(alpha*x+t)),
                lambda x: -2*math.pi*alpha*eps*math.sin(2*math.pi*(alpha*x+t)))

    worst = 0.
    for e in (0., 0.7, -1.1):
        base = monodromy(e, 0., pot(0., 0.))
        for t in (0.1, 0.25, 0.8):
            def cell(eps, e=e, t=t):
                return monodromy(e, 0., pot(t, eps))

            m = cell(0.01)
            two = monodromy(e, 0., pot(t, 0.01), period=2.)
            err = np.linalg.norm(two-monodromy(e, 0., pot(t+alpha, 0.01))@m)
            worst = max(worst, err)
            ratio = np.linalg.norm(cell(0.005)-base)/np.linalg.norm(m-base)
            assert 0.49 < ratio < 0.51
    assert worst < 1e-9
    return worst


def main():
    for n in (3, 5, 7):
        periodic(n)
        a, b = (jordan(n, length) for length in (64, 128))
        assert 0.95 < a[0]/b[0]/2**n < 1.05
        assert 0.95 < a[1]/b[1]/2 < 1.05
        print(n, 'normalized peak', a[2], b[2])
    print(f'ALL PASS: orders 3,5,7. Max shift error {shifted():.3g}')


if __name__ == '__main__':
    main()
