"""Exploratory controls for notes/local-transport.md, continuum case.

Exact differential identities with SymPy. Free Gaussian, then a smooth step
from 0 to 2 followed by a long plateau. This is a finite modification of the
example (the remote tail is immaterial on this grid). A Fourier split step
in a periodic box checks momentum, escape, and the weighted double integral
of the force. No finite test detects the infinite sequence of slow phases.
The free comparison is to the exact continuum evolution. Check boundary
mass, energy error and step halving separately from the physical residual.
"""

import numpy as np
import sympy as sp
from scipy.fft import fft, ifft


def algebra():
    x = sp.symbols("x", real=True)
    v, f, a, k = [sp.Function(name)(x) for name in "Vfak"]

    def h(g):
        return -g.diff(x, 2) + v * g

    double = -h(h(a * f)) + 2 * h(a * h(f)) - a * h(h(f))
    expected = -4 * (a.diff(x, 2) * f.diff(x)).diff(x) - (a.diff(x, 4) + 2 * a.diff(x) * v.diff(x)) * f
    assert sp.expand(double - expected) == 0
    force = 8 * h(f) - (8 * v + 4 * x * v.diff(x)) * f
    assert sp.expand(expected.subs(a, x**2).doit() - force) == 0

    phase = sp.Function("theta")(x)
    wave = sp.Function("F")(phase)
    u = wave / sp.sqrt(k)
    q = k.diff(x, 2) / (2 * k**3) - 3 * k.diff(x)**2 / (4 * k**4)
    residual = (u.diff(x, 2) + k**2 * u).subs(phase.diff(x), k).doit()
    assert sp.simplify(residual / k**sp.Rational(3, 2) - wave.diff(phase, 2) - (1 - q) * wave) == 0

    e1, e2 = sp.symbols("E1 E2")
    wr = (f * a.diff(x) - f.diff(x) * a).diff(x)
    assert sp.expand(wr.subs({f.diff(x, 2): (v-e1)*f, a.diff(x, 2): (v-e2)*a}) - (e1-e2)*f*a) == 0
    print("Double commutator, virial, Liouville transform and Wronskian exact")


def slow_phases():
    # Avoid forming exp(exp(theta)) in floating point.
    r = np.geomspace(1e-3, 1e3, 200)
    for theta in [0, np.pi / 2, 3*np.pi/2]:
        for j in [1, 2, 3]:
            angle = theta + 2*np.pi*j
            length = np.exp(angle)  # log(T+e)
            offset = np.log1p(np.log(r + (1-r)*np.exp(1-length)) / length)
            err = np.max(np.abs(np.sin(theta + offset) - np.sin(theta)))
            assert err <= 7.1 / length
            assert np.max(np.abs(np.cos(theta + offset) / (length*np.exp(offset)))) <= 1/(length-7)
    print("Three phases and three scales on [0.001T,1000T] pass")


def transition(x):
    # The standard smooth cutoff exp(-1/s)/(exp(-1/s)+exp(-1/(1-s))).
    s = np.clip((x - 32) / 16, 1.e-5, 1-1.e-5)
    value = 1 + np.tanh((1/(1-s) - 1/s) / 2)
    slope = value * (2 - value) * (s**-2 + (1-s)**-2) / 32
    return value, slope


def packet(dt):
    n, dx, t_end = 2**14, 0.2, 320
    x = (np.arange(n) - n//2) * dx
    k = 2 * np.pi * np.fft.fftfreq(n, dx)
    v, dv = transition(x)
    psi = np.exp(-x*x/64 + 2j*x)
    psi /= np.linalg.norm(psi)
    initial = psi.copy()
    energy = 4 + 1 / 64
    assert abs((np.abs(psi)**2 * x*x).sum() - 16) < 1.e-12
    kick = np.exp(-0.5j*dt*v)
    drift = np.exp(-1j*dt*k*k)
    force = 8*v + 4*x*dv
    integral = 0.0
    steps = round(t_end / dt)
    leakage = 0.0
    for j in range(steps+1):
        t = j * dt
        prob = np.abs(psi)**2
        integral += (0.5 if j == 0 else 1) * dt * (t_end-t) * (prob * force).sum()
        if j % 100 == 0:
            leakage = max(leakage, (prob[np.abs(x) > 1500]).sum())
        if j == steps:
            break
        psi = kick * ifft(drift * fft(kick * psi))
    print("max boundary mass", leakage, "residual left", prob[x < 48].sum())
    assert leakage < 5.e-9
    assert abs(prob.sum()-1) < 1.e-10
    assert prob[x < 48].sum() < 1.e-5
    e_final = (prob * v).sum() + (k*k * np.abs(fft(psi))**2).sum()/n
    speed_sq = (prob * (x/t_end)**2).sum()
    error = abs(speed_sq - (4*energy + (16-integral)/t_end**2))
    free = ifft(np.exp(-1j*t_end*k*k)*fft(initial))
    free_sq = (np.abs(free)**2 * (x/t_end)**2).sum()
    # Box wrap-around only affects a small Gaussian tail on the free flight.
    assert abs(free_sq - 4*energy - 16/t_end**2) < 2.e-5
    assert abs(speed_sq - 4*(energy-2)) < 0.3
    print(f"dt={dt:g}  <X^2>/T^2 free={free_sq:.7f}  step={speed_sq:.7f}  "
          f"virial residual={error:.3g}  energy error={abs(e_final-energy):.3g}")
    return speed_sq, error, abs(e_final-energy)


def main():
    algebra()
    slow_phases()
    coarse = packet(0.1)
    fine = packet(0.05)
    assert fine[1] < 0.4 * coarse[1] and fine[1] < 1.e-3, (coarse, fine)
    assert abs(fine[0] - coarse[0]) < 2.e-3 and fine[2] < 1.e-4
    print("ALL PASS")


if __name__ == "__main__":
    main()
