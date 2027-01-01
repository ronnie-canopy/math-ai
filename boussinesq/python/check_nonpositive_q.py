"""I.5.2. Convexity, boundary Weyl lines and density for q_1 <= 0.

Check a negative constant, the zero-frequency step cusp by solving the
jump directly, and periodic ordinary jets including energies between the
two tails. At the free cubic collision, use the limiting line. The
finite tests do not detect singular continuous spectrum.
"""

import lax3
import numpy as np
import sympy as sp


def convexity():
    q, p, a, b = sp.symbols('q p a b', real=True)
    i = sp.I
    n = sp.Matrix([[0, 1, 0], [-q/2, 0, 1], [-i*(a+i*b+p), -q/2, 0]])
    form = sp.Matrix([[0, 0, 1], [0, -1, 0], [1, 0, 0]])
    e = sp.diag(1, 0, 0)
    d = n.H*e+e*n
    assert n.H*d+d*n == form+sp.diag(-q, 3, 0)
    assert (n.H*form+form*n-2*b*e).applyfunc(sp.expand).is_zero_matrix


def jet(r):
    return np.array([1., r, r*r])


def step():
    # p=0 to the left, p=1 to the right. At zero take the left
    # limiting vector (1,0,0). The right plane has two distinct roots.
    def jump(z):
        r = lax3.zeta_plus(z)
        t = lax3.zeta_plus(z+1)
        omega = np.exp(2j*np.pi/3)
        mat = np.column_stack((-jet(r), jet(omega*t), jet(omega**2*t)))
        return np.linalg.solve(mat, np.array([0., 0., -1j]))[0]

    zero = jump(0.)
    assert abs(zero.imag-.5) < 1e-13
    for h in (.1, .001, 1e-5):
        sigma = (1+h**3)**(1/3)
        density = 2*jump(h**3).imag
        assert abs(density-1/(h*h+h*sigma+sigma*sigma)) < 1e-12
        assert abs((density-1)/h+1) < 2*h
    ratios = [abs(jump(1j*eps)-zero)/eps**(1/3) for eps in (1e-6, 1e-9, 1e-12)]
    assert all(.98 < v < 1.02 for v in ratios)
    return ratios[-1]


def periodic():
    # p changes sign. Include q=0 identically, with no strict negativity.
    tau = 2*np.pi
    worst = 0.
    for qscale in (0., 1.):
        pot = (lambda x, k=qscale: k*(np.cos(tau*x)-1),
               lambda x, k=qscale: -k*tau*np.sin(tau*x),
               lambda x: 2*np.sin(tau*x), lambda x: -2*tau*tau*np.sin(tau*x))
        for energy in (-2., -1., 0., .4, 1., 2.):
            for x in np.arange(5)/5:
                q = pot[0](x)
                ev, v = lax3.floquet(energy, x, pot)
                assert abs(ev[0]) > 1.001 and abs(ev[2]) < .999
                a, b = v[:, 0]/v[0, 0], v[:, 2]/v[0, 2]
                assert a[1].real > 0 > b[1].real
                pair = lax3.lagrange_form(a, b, q)
                norm = -lax3.lagrange_form(v[:, 1], v[:, 1], q).real
                assert pair.real > 0 and norm > 0
                # The diagonal reaches about 130 at zero when q=0. Reintegrate
                # more tightly for an absolute test and keep a relative check
                # of the default projector, whose integrator uses rtol=1e-11.
                baseline = lax3.green_monodromy(energy, x, pot)
                vals, vec = np.linalg.eig(lax3.monodromy(energy, x, pot, rtol=4e-14))
                j = np.argmax(abs(vals))
                g = 1j*vec[0, j]*np.linalg.inv(vec)[j, 2]
                assert g.imag > 0 and abs(g-baseline) < 3e-9*abs(g)
                worst = max(worst, abs(g-1j/pair), abs(2*g.imag-abs(v[0, 1])**2/norm),
                            abs(2*pair.real-abs(a[1]-b[1])**2))
    assert worst < 1e-8
    return worst


def main():
    convexity()
    # For q=-1 and p=0 the real root at zero has unit velocity.
    g = lax3.green_monodromy(0., 0., lax3.constant(-1., 0.))
    assert abs(g-.5j) < 1e-10
    print(f'ALL PASS step ratio {step():.6f}, periodic error {periodic():.3g}')


if __name__ == '__main__':
    main()
