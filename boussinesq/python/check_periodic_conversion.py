"""IV.6.3. Test Bloch conversion and packet growth on a cell of length one.

Sort by phase on a small arc only. In ordinary jets the physical flux
has the opposite sign to lax3.b_matrix. Compare constant dispersion and
a smooth periodic pair, with and without a bump. Use separate Fourier
grids for the incident and reflected packets, including the Jacobian.
"""
import numpy as np
from lax3 import b_matrix, constant, monodromy, rhs
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline


def periodic():
    return (lambda x: 3+.32*np.cos(2*np.pi*x), lambda x: -.64*np.pi*np.sin(2*np.pi*x),
            lambda x: .23*np.sin(2*np.pi*x), lambda x: 0.)


def bump(x):
    r = (x-.5)/.42
    return 1.4*np.exp(1-1/(1-r*r)) if abs(r) < 1 else 0.


def scattering(e, pot, layer):
    m = monodromy(e, 0., pot)
    roots, vec = np.linalg.eig(m)
    assert abs(abs(roots)-1).max() < 2e-10
    order = np.argsort(np.angle(roots))
    k = np.angle(roots[order])
    v = vec[:, order]/vec[0, order]
    flux = -v.conj().T@b_matrix(pot[0](0))@v
    speeds = flux.diagonal().real
    assert np.array_equal(np.sign(speeds), [1, -1, 1])
    t = monodromy(e, 0., layer)
    g = np.exp(-1j*k[:, None])*np.linalg.solve(v, t@v)
    s = np.linalg.solve(np.column_stack([np.eye(3)[:, 0], -g[:, 1], np.eye(3)[:, 2]]),
                        np.column_stack([g[:, 0], -np.eye(3)[:, 1], g[:, 2]]))
    assert abs(s.conj().T@np.diag(abs(speeds))@s-np.diag(abs(speeds))).max() < 2e-9
    # S is diagonal precisely when the cell transfer is diagonal here.
    if layer is pot:
        assert abs(s-np.eye(3)).max() < 2e-10
    else:
        assert abs(abs(s[1, 1])**2+sum(abs(s[[0, 2], 1])**2*speeds[[0, 2]])/abs(speeds[1])-1) < 1e-9
    return k, v, s, speeds


def sample(e, pot, layer):
    k, v, s, speeds = scattering(e, pot, layer)
    sol = solve_ivp(rhs, (0., 1.), v.ravel(), args=(-1j*e, pot), t_eval=np.arange(9)/8,
                    rtol=2e-12, atol=1e-13, method="DOP853")
    assert sol.success
    profile = sol.y[:3, :-1].T
    return k, profile, s[1, 0], speeds


def packets():
    pot = periodic()
    layer = (*pot[:2], lambda x: pot[2](x)-bump(x), pot[3])
    energies = np.linspace(-1.35, .35, 97)
    ks, u, amp, flux = map(np.array, zip(*(sample(e, pot, layer) for e in energies), strict=True))
    deriv = CubicSpline(energies, ks)(energies, 1)
    err = abs(flux*deriv-np.mean(abs(u)**2, axis=1)).max()
    assert err < 1e-4
    k, q = ks[:, 0], ks[:, 1]
    sigma = CubicSpline(k, q)
    curvature = sigma(k, 2)
    assert min(abs(curvature)) > .01 and min(abs(amp)) > .01
    print("flux identity error, min curvature and reflection", err, min(abs(curvature)), min(abs(amp)))
    size = 32768
    grid = np.arange(size)*(2*np.pi/size)-np.pi
    ki = grid[(grid > k[0]) & (grid < k[-1])]
    qo = grid[(grid > q[-1]) & (grid < q[0])]
    inverse = CubicSpline(q[::-1], k[::-1])
    ko = inverse(qo)

    def window(z):
        return np.sin(np.pi*(z-k[0])/(k[-1]-k[0]))**4

    incoming = CubicSpline(k, u[:, :, 0])(ki)*window(ki)[:, None]
    reflected = CubicSpline(k, amp[:, None]*u[:, :, 1])(ko)*(window(ko)*abs(inverse(qo, 1)))[:, None]

    def field(freq, data, phase):
        values = np.zeros((size, 8), complex)
        values[np.rint(freq*size/(2*np.pi)).astype(int)] = data*np.exp(1j*phase[:, None])
        return np.fft.fftshift(np.fft.ifft(values, axis=0), axes=0)

    for p in (1, 2, 4, np.inf):
        ratios = []
        for n in (512, 1024, 2048, 4096):
            f = field(ki, incoming, -n*ki if p <= 2 else n*sigma(ki))
            r = field(qo, reflected, -n*ko if p <= 2 else n*qo)
            out = (f+r)[:size//2]
            ratios.append(np.linalg.norm(out.ravel(), p)/np.linalg.norm(f.ravel(), p))
        exponent = np.log2(ratios[-1]/ratios[-2])
        print("p, exterior ratios, final exponent", p, np.round(ratios, 4), exponent)
        assert abs(exponent-abs(1/p-.5)) < .08


def main():
    for pot in (constant(3.), periodic()):
        for e in (-.9, 0., .3):
            k, _, _, _ = scattering(e, pot, pot)
            if pot[0](0) == 3:
                assert abs(k**3-3*k-e).max() < 1e-10
    packets()
    print("ALL PASS")


if __name__ == "__main__":
    main()
