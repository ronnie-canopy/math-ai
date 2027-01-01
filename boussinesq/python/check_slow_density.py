"""Slow threshold in notes/slow-density.md.

Integrate the scaled Weyl equation in log T from two remote cuts.
Compare the endpoint derivatives, finite part, and boundary density for
divergent and convergent fourth-power masses. Avoid forming exp(2 log R).
"""

import numpy as np
import sympy as sp
from scipy.integrate import quad, solve_ivp
from scipy.optimize import brentq

K = (np.log(2)-3*np.euler_gamma)/2


def ell(s, beta):
    # T=exp(s), Q=1/(sqrt(1+T^2)*(1+log sqrt(1+T^2))^beta).
    h = .5*np.logaddexp(0., 2*s)
    return np.exp(s-h)/(1+h)**beta


def endpoint(log_r, beta, phase, cut, profile=None):
    def weight(s):
        return ell(s, beta) if profile is None else profile(s)

    scale = weight(log_r)
    end = log_r+np.log(cut)
    k = (phase*weight(end)/(cut*scale))**(1/3)

    def rhs(s, y):
        t = np.exp(s-log_r)
        return [t*y[1], t*y[2], -phase*weight(s)/scale*y[0]]

    sol = solve_ivp(rhs, (end, -42.), [1., -k, k*k], method="DOP853",
                    rtol=3e-12, atol=1e-14, max_step=.6)
    assert sol.success
    return sol.y[1:, -1]/sol.y[0, -1]


def inverse(log_energy, betas, factors):
    # Two separate T coordinates. Compare at the same physical radius.
    # Here Q=c/(1+T^4)^(1/4)/(1+log(1+T^4)/4)^beta away from the core
    # would have a mismatch at T=0 for unequal c. Use a common smooth
    # profile Q(T/c) instead, so both values at the origin are one.
    tails, slopes, heights = [], [], []
    for beta, factor in zip(betas, factors, strict=True):
        def scale(s, beta=beta, factor=factor):
            h = .25*np.logaddexp(0., 4*(s-np.log(factor)))
            return np.exp(s-h)/(1+h)**beta

        log_r = brentq(lambda s, scale=scale: 2*s+np.log(scale(s))-log_energy,
                       1., log_energy)
        b = scale(log_r)
        for phase in (1j, 1.):
            r, z = endpoint(log_r, beta, phase, 240., scale)
            if phase == 1.:
                slopes.append(r.real*np.sqrt(b))
            else:
                heights.append((r*np.sqrt(b), z*b))

        def radius(s, scale=scale):
            return quad(lambda t: np.exp((2*t-log_energy)/3)*scale(t)**(1/3),
                        -45., s, epsabs=1e-10)[0]-1.5

        end = brentq(radius, 1., log_energy)
        tails.append(1.5*np.exp((log_energy-2*end)/3)*scale(end)**(2/3))

    (r, z), (s, h) = heights
    # h_energy*D and h_energy*|G| at a real boundary point.
    g = 1j/np.conj(z+h+r*s)
    total = 6*g.imag/(np.pi*abs(g)**2)
    diff = (slopes[1]-slopes[0])*np.sqrt(3/np.pi)
    recovered = ((np.sqrt(2*total-diff**2)+np.array([diff, -diff]))/2)**2
    err = max(abs(recovered-tails))/sum(tails)
    split = 3/np.pi*np.square(slopes)
    relative = max(abs(split/np.array(tails)-1))
    print("inverse", betas, log_energy, "error / total", err, "split relative", relative)
    if log_energy == 288.:
        assert relative < .03
    return err


def identities():
    # Diagonal recovery and the bilinear square test of sym-power-review.
    x, q = sp.symbols("x q")
    y, z = (sp.Function(name)(x) for name in ("y", "z"))
    u = y*z
    dy, dz = y.diff(x), z.diff(x)
    b = y.diff(x, 2)*z+y*z.diff(x, 2)-dy*dz+q*u
    assert sp.expand(u.diff(x, 2)+q*u-b-3*dy*dz) == 0
    flux = 2*u*u.diff(x, 2)-u.diff(x)**2+q*u**2
    flux = flux.subs({v.diff(x, 2): -q*v/4 for v in (y, z)})
    assert sp.expand(flux+(y*dz-dy*z)**2) == 0
    g = 2*x-sp.sin(2*x)
    h = 1+g*g
    remainder = (-h*h*sp.cot(x)).diff(x)+16*g*h*sp.sin(x)*sp.cos(x)-h*h/sp.sin(x)**2
    assert sp.trigsimp(remainder) == 0


def main():
    identities()
    for beta in (0., 1., 2.):
        for log_r in (12., 36., 108.):
            scale = ell(log_r, beta)
            mass = quad(ell, -42., log_r, args=(beta,), points=[0.],
                        epsabs=1e-12, epsrel=1e-12)[0]
            for phase in (1j, np.exp(.6j)):
                r, z = endpoint(log_r, beta, phase, 200.)
                high = endpoint(log_r, beta, phase, 320.)
                assert max(abs(high-[r, z])) < 1e-7
                slope = abs(r+np.sqrt(phase*np.pi/2))
                fp = abs(z/phase-mass/scale-K+.5*np.log(phase))
                if phase == 1j:
                    assert abs(2*z.real-abs(r)**2) < 1e-8
                    denom = scale*np.conj(2*z+r*r)
                    ratio = (1/denom).real/np.pi*8*mass**2/scale
                    print("beta", beta, "log R", log_r, "slope and finite part errors",
                          slope, fp, "density ratio", ratio)
                if beta == 0:
                    assert max(slope, fp) < 2e-4
                elif log_r == 108:
                    assert max(slope, fp) < .1
    for betas in ((1., 1.), (0., 1.)):
        errors = [inverse(log_e, betas, (.6, 1.8)) for log_e in (32., 96., 288.)]
        assert errors[-1] < .03 and errors[-1] < errors[0]
    print("ALL PASS")


if __name__ == "__main__":
    main()
