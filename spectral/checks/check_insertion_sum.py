"""Part V, prop:insertionsum. Signed mass at aligned cuts, Bloch normalization and total mass.

Compare the endpoint overlap with Claude's independent period sum and height derivative.
Free case and a three-channel constant example by direct quadrature in wave number.
The periodic total uses a fitted tail, so it is corroboration only. The exact rank-one
identity is the endpoint version of Gesztesy--Teschl (1996), (2.8), with ends exchanged.
Run in spectral/checks. Double precision. Do not divide by a Floquet wave near a node.
"""
import lax3
import numpy as np
from explore_insertion_offset import TP, Y, make, sum_rule
from scipy.integrate import quad, simpson, solve_ivp


def channels():
    for c, seed in [(0., 2.), (3., 3.)]:
        roots = np.roots([1, 0, -c, -seed])
        kap = roots[np.argmax(roots.imag)]
        assert kap.imag > 0
        # -dm = |int_0^infty exp(i(k-conj kap)x) dx|^2 / S.
        def weight(k, kap=kap):
            return 2*kap.imag / (TP*abs(k-kap)**2)

        a = np.sqrt(c/3)
        pieces = [quad(weight, lo, hi, epsabs=1e-12)[0]
                  for lo, hi in ((-np.inf, -a), (-a, a), (a, np.inf))]
        assert abs(sum(pieces)-1) < 1e-11
        if c:
            assert min(pieces) > 0.01
            assert len([x for x in np.roots([1, 0, -c, -0.4]) if abs(x.imag) < 1e-10]) == 3
        print(f"c={c:g} branch integrals {pieces}")


def periodic():
    pot = (lambda x: -0.6 + 0.4*np.cos(TP*x), lambda x: -0.4*TP*np.sin(TP*x),
           lambda x: 0.3*np.sin(TP*x)-0.2, lambda x: -0.3*TP**2*np.sin(TP*x))
    q = pot[0](Y)
    offsets, excess, _, _, _ = make(pot, q, 2.)

    def wave(e, seed=False):
        m = solve_ivp(lax3.rhs, [0, 1], np.eye(3, dtype=complex).ravel(), args=(-1j*e, pot),
                      method="DOP853", t_eval=Y, rtol=1e-12, atol=1e-14).y.reshape(3, 3, -1)
        vals, v = np.linalg.eig(m[:, :, -1])
        j = np.argmin(abs(vals)) if seed else np.argmin(abs(abs(vals)-1))
        return vals[j], np.einsum("ait,i->at", m, v[:, j])

    nu, fj = wave(2., True)
    f = fj[0]
    mass = simpson(abs(f)**2, x=Y)/(1-abs(nu)**2)
    for energy in (-2., 0.6, 1., 3.):
        mu, uj = wave(energy)
        u, ux, uxx = uj[:, 0]
        flux = (2*uxx*u.conjugate()).real-abs(ux)**2+q[0]*abs(u)**2
        overlap = simpson(f.conj()*uj[0], x=Y)/(1-mu*nu.conjugate())
        want = -abs(overlap)**2/mass/abs(flux)
        h = 1e-5
        deriv = (offsets(energy+1j*h)[1]-offsets(energy-1j*h)[1])/(2*h)
        actual = [excess(energy, alpha*mass)[0] for alpha in (0.7, 3.)]
        err = max(abs(z/want-1) for z in [deriv]+actual)
        print(f"E={energy:g} predicted dm/abs(b)={want:.9f}, relative error {err:.3g}")
        assert err < 1e-5
    total = sum_rule(pot, q, 2.)
    print(f"periodic integral with fitted tail {total:.7f}")
    assert abs(total+1) < 5e-4


def main():
    channels()
    periodic()
    print("ALL PASS")


if __name__ == "__main__":
    main()
