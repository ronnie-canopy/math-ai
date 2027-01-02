"""Dispersion 2.3. Compare the positive cubic formula with Bloch eigenvalues.

Recover the zero solution from the original Fourier matrix, then solve the
scalar elliptic equation in x. The t-average uses dx/w. At the critical
point c=0 replace the singular solve by z=1. Test constant, untuned,
sign-changing and critical potentials. A positive constant of the
opposite sign is outside the theorem and defeats the positive-cell test.
"""
import numpy as np
from check_flat_dispersion import fourier
from scipy.linalg import eigh

L = 2*np.pi
X = L*np.arange(1024)/1024


def coefficients(q, size=34, critical=False):
    hat = np.fft.fft(q)[:2*size+1]/len(q)
    m = np.arange(-size, size+1)
    modes = np.exp(1j*np.outer(X, m))
    values, vec = eigh(fourier(0, hat, [], size))
    j = np.argmin(abs(values))
    u = vec[:, j]
    u = u*np.exp(-1j*np.angle(u[size]))
    w = (modes@u).real
    assert np.min(w) > .05
    u *= np.mean(1/w)
    w, wx, wxx = ((modes@(u*(1j*m)**r)).real for r in range(3))
    c = wx**2-2*w*wxx-q*w**2
    assert np.ptp(c) < 1e-6 and np.min(c) > -1e-7
    c = np.mean(c)
    mass = np.mean(w*w)
    if critical:
        assert abs(c) < 1e-8
        z = np.ones_like(w)
        c = 0.
    else:
        assert c > 0
        # Divide by w to use the symmetric weak form in x.
        mat = modes.conj().T@((c/w)[:, None]*modes)
        grad = modes*(1j*m)
        mat += grad.conj().T@(w[:, None]*grad)
        z = (modes@np.linalg.solve(mat, modes.conj().T@(c*w*w/mass))).real
    assert min(z) > 0 and abs(np.mean(z/w)-1) < 1e-9
    predicted = np.array([c, np.mean(z**3/w)])/mass
    ks = np.linspace(.012, .096, 8)
    band = [eigh(fourier(k, hat, [], size), eigvals_only=True, subset_by_index=(j, j))[0] for k in ks]
    observed = np.polynomial.polynomial.polyfit(ks**2, band/ks, 4)[:2]
    assert np.max(abs(predicted-observed)) < 3e-6
    return predicted, observed, mass


def main():
    y = 1+.12*np.cos(X)+.04*np.sin(2*X)
    edge = 4*(.12*np.cos(X)+.16*np.sin(2*X))/y
    for name, q in [('constant', -1.4+0*X), ('negative', -1.6+.3*np.sin(2*X)+.6*np.cos(X)),
                    ('changing', edge-.15), ('critical', edge), ('free', 0*X)]:
        a, b, mass = coefficients(q, critical=name in ('critical', 'free'))
        print(f'{name}: slope {a[0]:.8g}, cubic {a[1]:.9g}, error {max(abs(a-b)):.2g}')
        assert a[1] >= 1/mass-1e-10
        if name in ('constant', 'free'):
            assert abs(a[1]-1) < 1e-11
        elif name == 'critical':
            assert abs(a[1]-np.mean(1/y**2)**-2/np.mean(y**4)) < 1e-9
        else:
            assert a[1] > 1/mass+1e-6
    assert np.min(edge-.15) < 0 < np.max(edge-.15)
    try:
        coefficients(.3+0*X)
    except AssertionError:
        print('outside class: negative c rejected')
    else:
        raise AssertionError('wrong sign accepted')
    print('ALL PASS')


if __name__ == '__main__':
    main()
