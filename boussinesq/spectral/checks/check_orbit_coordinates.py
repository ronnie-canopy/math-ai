"""Nonlinear coordinates in notes/orbit-coordinates.md.

Solve the scaled jet equation backwards over one period in batches of origins,
using the determinant of three evaluation rows. Forward integration loses both
small multipliers. Tests: exact first variation and its inverse, constants,
finite mode of Isospectral I vs a Jordan block, translations, and inversion
on a two-frequency family. Grid quadrature and ODE errors are numerical.
"""
import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp

W = np.exp(2j * np.pi / 3)
T = 2 * np.pi / np.sqrt(3)


def exact():
    t = sp.symbols("t", positive=True)
    w = (-1 + sp.I * sp.sqrt(3)) / 2
    a, b, d, u = sp.symbols("a b delta u", nonzero=True)
    det = (b / (3 * (w**2*t)**2) * (-1/u) + a*u / (3*(w*t)**2)
           - sp.I*d*(1/(3*(w**2*t)**2) - 1/(3*(w*t)**2)))
    assert sp.simplify(det.subs(d, (w*a*u - w**2*b/u)/sp.sqrt(3))) == 0
    q, p = sp.symbols("q p")
    plus, minus_bar = t*q/2 - sp.I*p, t*q/2 + sp.I*p
    assert sp.simplify((plus + minus_bar)/t - q) == 0
    assert sp.simplify((minus_bar - plus)/(2*sp.I) - p) == 0


def profile(data):
    def coeff(x):
        k = 2j*np.pi*np.arange(1, len(data)+1)
        e = np.exp(x[:, None]*k)
        return tuple(2*(e@v).real for v in (data[:, 0], k*data[:, 0], data[:, 1]))
    return coeff


def active(x):
    k = 2*np.pi
    c, s = np.cos(k*x), np.sin(k*x)
    return -3*k*k*(1+2*c)/(2+c)**2, 6*k**3*s*(1-c)/(2+c)**3, 0.


def matrix(n, coeff, x, delta):
    t = T*n

    def rhs(s, flat):
        f = flat.reshape(len(x), 3, 3)
        q, dq, p = coeff(x-s)
        a = -t + (1j*(delta+p)+dq/2)/t**2
        g = np.empty_like(f)
        g[:, 0] = -t*f[:, 1]
        g[:, 1] = -t*f[:, 2]
        g[:, 2] = a[:, None]*f[:, 0]+(q/t)[:, None]*f[:, 1]
        return (g-t*f/2).ravel()

    init = np.tile(np.eye(3, dtype=complex), (len(x), 1, 1))
    sol = solve_ivp(rhs, (0, 1), init.ravel(), method="DOP853", atol=2e-14, rtol=2e-12)
    assert sol.success
    return sol.y[:, -1].reshape(init.shape)


def orbit(n, coeff, x):
    def fun(d):
        m = matrix(n, coeff, x, d)
        r, s = m[:, 0], (m@m)[:, 0]
        return r[:, 1]*s[:, 2] - r[:, 2]*s[:, 1]

    d = np.zeros(len(x), complex)
    for _ in range(9):
        f = fun(d)
        step = f*1e-4/(fun(d+1e-4)-f)
        d -= step
        if max(abs(step)) < 2e-9:
            return d
    raise AssertionError((n, step))


def read(data, shift=0., size=16):
    x = np.arange(size)/size
    out = []
    for n in range(1, len(data)+1):
        d = orbit(n, profile(data), x+shift)
        c = np.fft.fft(d)/size
        a = np.sqrt(3)*c[n]/W
        bbar = (-np.sqrt(3)*c[-n]/W**2).conjugate()
        out.append([(a+bbar)/(T*n), (bbar-a)/(2j)])
        assert max(abs(d-d.mean())) <= 1.4*(abs(c[n])+abs(c[-n])) + 1e-9
    return np.array(out)


def main():
    exact()
    x = np.arange(20)/20
    for n in (1, 2, 5):
        t = T*n
        q, p = .3, -.2
        s = np.sqrt(t*t-4*q/3)
        const = orbit(n, lambda y, q=q, p=p: (0*y+q, 0*y, p), x)
        assert max(abs(const-(-p+1j*(s*(s*s+q)-t**3)))) < 2e-8
        m = matrix(n, active, x, np.zeros(len(x)))
        # Scalar close block iff M satisfies the square-free quadratic.
        r = (-1)**n
        defect = abs((m-r*np.eye(3))@(m-np.exp(-1.5*t)*np.eye(3))).max()
        print(n, "defect", defect)
        if n == 1:
            assert defect > .01
        else:
            assert defect < 2e-9 and max(abs(orbit(n, active, x))) < 2e-8
    data = np.array([[.14+.08j, -.2+.3j], [-.05+.06j, .09-.11j]])
    h = .183
    target = read(data)
    phase = np.exp(2j*np.pi*h*np.arange(1, 3))[:, None]
    assert abs(read(data, h)-phase*target).max() < 1e-8
    assert abs(read(data, size=32)-target).max() < 1e-8
    err = abs(target-data).max()
    ratio = err/abs(read(data/2)-data/2).max()
    assert 3.7 < ratio < 4.3 and err > 1e-5
    guess = target.copy()
    for _ in range(5):
        guess += target-read(guess)
    final = abs(guess-data).max()
    print("quadratic ratio", ratio, "inverse error", err, "->", final)
    assert final < 2e-8
    print("ALL PASS")


if __name__ == "__main__":
    main()
