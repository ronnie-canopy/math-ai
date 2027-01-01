"""Check VI's block deficit with Wronskian-normalized lattice and continuum waves.
Test a reflectionless diagonal with an atom, where integrating the full measure
instead of its density over a window would lose mass. No mixed hull is simulated.
"""
import numpy as np
from scipy.integrate import quad, solve_ivp


def block(phi, weights, kernel):
    mass = weights @ abs(phi)**2
    osc = abs(weights @ (phi**2))
    assert abs(mass**2-osc**2-0.5*weights @ (kernel**2) @ weights) < 1e-8
    split = len(phi)//2
    assert osc <= sum(abs(weights[s] @ (phi[s]**2)) for s in (slice(split), slice(split, None)))+1e-10


def lattice():
    # Free and two-frequency recurrences. Independent impulse solutions.
    n = 24
    j = np.arange(n)
    for lam in (0, 0.27):
        a = 1+0.1*lam*np.sin(j)
        b = lam*np.cos(j*np.sqrt(2))
        phi = np.zeros(n, complex)
        phi[:2] = [1, 0.3-0.5j/a[0]]
        wave = np.zeros((n, n))
        for k in range(1, n):
            wave[k-1, k] = 1/a[k-1]
            if k >= 2:
                phi[k] = ((0.6-b[k-1])*phi[k-1]-a[k-2]*phi[k-2])/a[k-1]
                wave[:k-1, k] = ((0.6-b[k-1])*wave[:k-1, k-1]-a[k-2]*wave[:k-1, k-2])/a[k-1]
        block(phi, np.ones(n), wave-wave.T)
        if not lam:
            angle = np.arccos(0.3)
            assert np.max(abs(phi-np.cos(j*angle)+0.5j*np.sin(j*angle)/np.sin(angle))) < 1e-13


def continuum():
    x, w = np.polynomial.legendre.leggauss(40)
    x = 2*(x+1)
    for lam in (0, 0.5):
        def rhs(t, y, lam=lam):
            v = lam*(np.cos(t)+np.cos(t*np.sqrt(2)))-2
            return [y[1], v*y[0], y[3], v*y[2]]
        c, _, s, _ = solve_ivp(rhs, (0, 4), [1, 0, 0, 1], t_eval=x, rtol=1e-12, atol=1e-14).y
        kernel = np.outer(c, s)-np.outer(s, c)
        phi = 2*c+(0.7+0.25j)*s
        if not lam:
            assert np.max(abs(kernel-np.sin(np.sqrt(2)*(x[None, :]-x[:, None]))/np.sqrt(2))) < 1e-10
        block(phi, 2*w, kernel)


def atom():
    # F(z)=i(1-c/(z+1))/sqrt(z), density on the positive ray and atom c at -1.
    for c in (0.2, 0.99):
        for z in (1j, 2+0.01j, -1+0.05j):
            val = quad(lambda u, c=c, z=z: 2*(1-c/(1+u*u))/(u*u-z)/np.pi, 0, np.inf,
                       complex_func=True, epsabs=1e-11, epsrel=1e-11)[0]-c/(1+z)
            assert abs(val-1j*(1-c/(1+z))/np.sqrt(z)) < 1e-9


def main():
    lattice()
    continuum()
    atom()
    print("ALL PASS")


if __name__ == "__main__":
    main()
