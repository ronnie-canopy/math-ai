"""#321. Continue the slow coordinate to the opposite real-energy edge.

Check the flux in a nonzero constant background and its pairing by root
algebra. A perturbation invisible in one Born coordinate leaves a quadratic
signal there. Following the slow root on the original edge would instead
select the unpaired oscillating root.
"""
import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp


def exact():
    a, b = sp.symbols("a b", real=True)
    q = 3*b**2-a**2
    d = a+sp.I*b
    p = -a+sp.I*b
    h = -2*sp.I*b

    def flux(x, y):
        return (x.conjugate()**2+y**2-x.conjugate()*y+q).expand()
    assert flux(d, d) == flux(p, p) == flux(d, h) == flux(p, h) == 0
    assert flux(d, p) == (3*d.conjugate()**2+q).expand()
    assert flux(h, h) == -a**2-9*b**2
    assert sp.simplify(abs(flux(d, p))**2-4*a*a*(a*a+9*b*b)) == 0


def experiment(sign, q0, p0):
    k = 2.0
    # The label omega^sign is slow on the opposite side of the positive z axis.
    z = k*np.exp(sign*1j*np.pi/6)
    lam = -sign*k**3
    free = z*np.exp(sign*2j*np.pi*np.arange(3)/3)
    roots = np.roots([1, 0, q0, 1j*(lam+p0)])
    ix = np.argmin(abs(roots[None, :]-free[:, None]), axis=1)
    assert len(set(ix)) == 3
    d, p, h = roots[ix]
    assert d.real > 0 and abs(p+d.conjugate()) < 1e-12 and abs(h.real) < 1e-12
    V = np.array([[1, r, r*r] for r in (d, p, h)]).T
    J = np.array([[q0, 0, 1], [0, -1, 0], [1, 0, 0]])
    G = V.conj().T@J@V
    assert abs(G[0, 1]-(3*d.conjugate()**2+q0)) < 1e-12
    signals = []
    for eps in (0.08, 0.04, 0.02):
        def rhs(x, y, eps=eps):
            q = eps*(x+1)**2*x**2
            dq = eps*2*(x+1)*x*(2*x+1)
            dp = sign*dq/(2*np.sqrt(3))
            return [y[1], y[2], -(q0+q)*y[1]-(0.5*dq+1j*(lam+p0+dp))*y[0]]
        sol = solve_ivp(rhs, (-1., 0.), V[:, 0], method="DOP853", rtol=3e-14, atol=1e-15)
        assert sol.success
        v = np.linalg.solve(V, sol.y[:, -1])
        slow, other = v[1:]/v[0]
        assert abs(2*(G[0, 1]*slow).real+G[2, 2]*abs(other)**2) < 1e-12
        assert abs(other)**2 <= 2*abs(G[0, 1]/G[2, 2])*abs(slow)+1e-13
        signals.append([abs(slow), abs(other)])
    if q0 == p0 == 0:
        ratios = np.array(signals[:-1])/signals[1:]
        print("halving ratios", sign, ratios)
        assert np.max(abs(ratios-[4, 2])) < 0.04


def main():
    exact()
    for sign in (-1, 1):
        experiment(sign, 0., 0.)
        experiment(sign, 0.7, -0.4)
    print("ALL PASS")


if __name__ == "__main__":
    main()
