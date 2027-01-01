"""Continuum spectral cuts and the finite-gap position correction.
Check operator ordering in arbitrary genus by the stationary polynomial identity.
Test the high-energy modulation bound on free and variable periodic fibres,
the bounded-energy spread constant and separated block averaging. Finite
matrices here do not certify gaps of an infinite-volume operator.
"""
import numpy as np
import sympy as sp


def order():
    x, z = sp.symbols("x z")
    q = sp.Function("q")(x)
    f = sp.Function("F")(x, z)
    fx = sp.diff(f, x)
    fz = sp.diff(f, z)
    # [H,B+C d] on Hu=zu, B_x=F+F_zxx/2 and C=-F_z.
    bx = f+sp.diff(fz, x, 2)/2
    c = -fz
    scalar = -sp.diff(bx, x)-2*sp.diff(c, x)*(q-z)-c*sp.diff(q, x)
    deriv = -2*bx-sp.diff(c, x, 2)
    stationary = sp.diff(f, x, 3)-4*(q-z)*fx-2*sp.diff(q, x)*f
    assert sp.simplify(scalar-fx+sp.diff(stationary, z)/2) == 0
    assert sp.simplify(deriv+2*f) == 0
    # For two gaps, -2H d instead of -2d H adds 2q' to M.
    u = sp.Function("u")(x)

    def h(v):
        return -sp.diff(v, x, 2)+q*v
    assert sp.simplify(2*(sp.diff(h(u), x)-h(sp.diff(u, x)))-2*sp.diff(q, x)*u) == 0


def modulation():
    modes = np.arange(-46, 47)
    x = 2*np.pi*np.arange(512)/512
    for amplitude in (0, 1):
        q = amplitude*(np.cos(x)+0.3*np.cos(3*x))
        qhat = np.fft.fft(q)/len(x)
        pot = qhat[(modes[:, None]-modes[None, :]) % len(x)]
        for k in (10, 18, 25):
            eta = 1.0
            # Integer carrier k is built into the periodic part of the wave.
            wave = np.exp(1j*(k*x-amplitude*(np.sin(x)+0.1*np.sin(3*x))/(2*k)))
            vec = np.fft.fft(wave)[modes % len(x)]/len(x)
            assert abs(np.linalg.norm(vec)-1) < 1e-12
            masses = []
            for sign in (-1, 1):
                shift = sign*eta/(2*k)
                h = np.diag((modes+shift)**2)+pot
                e, w = np.linalg.eigh(h)
                error = np.linalg.norm(h@vec-(k*k+sign*eta)*vec)
                if not amplitude:
                    assert abs(error-shift**2) < 1e-11
                assert error < eta/4
                masses.append(np.linalg.norm(w[:, (e > 4)&(e < k*k)].conj().T@vec)**2)
            assert masses[0]-masses[1] >= 7/8


def cuts():
    # Extremal density and a variable positive separated block.
    x, a = sp.symbols("x a", positive=True)
    assert sp.integrate(a*x**2, (x, -1/(2*a), 1/(2*a))) == 1/(12*a**2)
    rng = np.random.default_rng(147)
    c = rng.normal(size=(13, 8))+1j*rng.normal(size=(13, 8))
    norm = np.linalg.norm(c, 2)
    freq = rng.uniform(2, 8, (13, 1))-rng.uniform(0, 1, (1, 8))
    for start in (-4, 0, 12.5):
        for length in (4, 13, 99):
            avg = c*np.exp(1j*start*freq)*np.expm1(1j*length*freq)/(1j*length*freq)
            assert np.linalg.norm(avg, 2) <= 2*norm/length
            assert np.linalg.norm(c-avg, 2) >= (1-2/length)*norm


def concentration():
    # log |g(ir)/g(i)| for Krein phase constant on each interval.
    # The worst phase equals 1 on the right, 0 on the left outside Z.
    for r in (0.5, 0.01, 1e-7):
        def primitive(t, r=r):
            return 0.5 * np.log((t*t + r*r)/(t*t + 1))

        a = np.array([-np.inf, -2, -0.1, 0, 0.03, 1, np.inf])
        weights = np.diff([primitive(t) if np.isfinite(t) else 0 for t in a])
        support = np.array([False, True, False, True, False, True])
        loss = 0.5 * np.sum(abs(weights[support]))
        for phase in (np.arange(6)/6, (a[:-1] >= 0).astype(float)):
            phase[support] = 0.5
            assert np.log(r) + weights @ phase <= -loss + 1e-13
        assert abs(np.log(r) + weights @ phase + loss) < 1e-13
        # Free edge g(z)=i/(2 sqrt(z)), Z=(0,infinity), exact equality.
        edge = sum(weights[3:])/2
        assert np.isclose(r * abs(1j/(2*np.sqrt(1j*r))), 0.5*np.exp(-edge))
        # Full reflectionless set gives a linear bound in r.
        assert np.isclose(np.exp(-np.sum(abs(weights))/2), r, atol=1e-15)


def main():
    order()
    modulation()
    cuts()
    concentration()
    print("ALL PASS")


if __name__ == "__main__":
    main()
