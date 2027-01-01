"""The critical example of mean-determinant.md (#233), (12)-(15), on the differential operator, n = 3.

H = i(d^3 + 4Q d + 2Q') with Q from upper-exponent.md at d = 1/4 has the solutions y^2, yv, v^2 at energy zero.
The imaginary part N(L) of the Green matrix at i/L, in this basis at x = 0,
agrees to O(1/L) with F for the special dual tests of critical-jet-review.md.
Predicted: L N_22 = (3/64) log L + O(1) (this is (14), with 2|d|^2 kappa = 2*(1/16)*(3/8)),
N_11 bounded above and below, L/N_00 = (3/4) log L + O(1), and N comparable to its diagonal.
Finite differences of the bounded remainder need not tend to zero. Slope checks are diagnostics only.
"""
import numpy as np
import sympy as sp

D = 0.25
B = np.diag([1., -1, 1])[:, ::-1]
INV = np.linalg.inv(B)


def potential(x):
    """Q = 1 - A''/A + 2(A'/A) tan x for A = (1+h^2)^(-D/2), h = x + sin(2x)/2."""
    h, h1, h2 = x+np.sin(2*x)/2, 1+np.cos(2*x), -2*np.sin(2*x)
    w = 1+h*h
    p = -D*h*h1/w                                        # A'/A
    dp = -D*((h1*h1+h*h2)/w-2*h*h*h1*h1/w**2)
    return 1-dp-p*p-2*D*h*np.sin(2*x)/w                 # (A'/A) tan x = -D h sin(2x)/w


def rhs(q, z, y):
    """Jet (u, u', u''+2Qu) of i(u'''+4Qu'+2Q'u) = z u, for a batch of z."""
    a, b, c = y[..., 0, :], y[..., 1, :], y[..., 2, :]
    return np.stack([b, c-2*q*a, -2*q*b-1j*z[:, None]*a], axis=-2)


def plane(z, side, reach, step):
    """Solutions decaying at side*infinity, at x = 0, started at reach/|z| from the constant operator."""
    n = np.ceil(reach/abs(z)/step).astype(int)
    frames = []
    for w in z:
        g = np.array([[0, 1, 0], [-2, 0, 1], [-1j*w, -2, 0]])
        ev, vec = np.linalg.eig(g)
        frames.append(vec[:, np.sort(np.argsort(side*ev.real)[:int((side*ev.real < 0).sum())])])
    y = np.array(frames)
    top = n.max()
    q = potential(side*np.arange(2*top+1)*step/2)
    h = -side*step
    for i in range(top, 0, -1):
        on = n >= i
        v, w = y[on], z[on]
        k1 = rhs(q[2*i], w, v)
        k2 = rhs(q[2*i-1], w, v+h/2*k1)
        k3 = rhs(q[2*i-1], w, v+h/2*k2)
        k4 = rhs(q[2*i-2], w, v+h*k3)
        y[on] = v+h/6*(k1+2*k2+2*k3+k4)
        if i % 100 == 0:
            y = np.linalg.qr(y)[0]
    return y


def imaginary_green(lengths, reach, step):
    z = 1j/np.array(lengths, float)
    right, left = plane(z, 1, reach, step), plane(z, -1, reach, step)
    out = []
    basis = np.diag([1., 1, 2])                          # jets of y^2, yv, v^2 at zero
    for a, b in zip(right, left, strict=True):
        m = np.hstack([a, b])
        p = m@np.diag([1]*a.shape[1]+[0]*b.shape[1])@np.linalg.inv(m)
        g = (INV@(np.eye(3)-p.conj().T)-p@INV)/2
        assert np.abs(g-g.conj().T).max() < 1e-7*np.abs(g).max()
        w = np.linalg.inv(basis)
        out.append(w@g@w.T)
    return np.array(out)


def poisson_error():
    """Check both exact kernel deficits at and away from the interval edge."""
    x = sp.symbols("x", nonnegative=True)
    p = 1/(1+x)
    gain = 4/(4+x)-p
    # x = (t/r)^2. The factored remainders show the sharp constant 5/3.
    assert sp.cancel(5*gain/3-(1-p)-x*(1-x)/((4+x)*(1+x))) == 0
    assert sp.cancel(5*gain/3-p-4*(x-1)/((4+x)*(1+x))) == 0
    assert sp.integrate(sp.cos(x)**4, (x, 0, sp.pi))/sp.pi == sp.Rational(3, 8)


def main():
    poisson_error()
    # independent test of Q: y = A cos x solves y'' + Qy = 0
    x, e = np.linspace(-9, 9, 41), 1e-3

    def y(t):
        return (1+(t+np.sin(2*t)/2)**2)**(-D/2)*np.cos(t)

    second = (-y(x+2*e)+16*y(x+e)-30*y(x)+16*y(x-e)-y(x-2*e))/(12*e*e)
    assert np.abs(second+potential(x)*y(x)).max() < 1e-7
    lengths = [8, 16, 32, 64, 128]
    n = imaginary_green(lengths, 40, 0.05)
    # the sign is proved in notes/critical-jet-review.md, so positivity is a test
    assert all(np.linalg.eigvalsh(m).min() > 0 for m in n)
    coarse = imaginary_green(lengths[:3], 30, 0.1)
    print("change with step and reach", np.abs(coarse/n[:3]-1)[:, [0, 1, 2], [0, 1, 2]].max())
    diag = n[:, [0, 1, 2], [0, 1, 2]].real
    log = np.log(np.array(lengths, float))
    slope = np.diff(np.array(lengths)*diag[:, 2])/np.diff(log)
    first = 1/np.array(lengths)*diag[:, 0]
    recip = np.diff(1/first)/np.diff(log)
    print("L N_22, slope in log L:", slope.round(5), " predicted", 3/64)
    print("N_11:", diag[:, 1].round(4))
    print("log increments of L/N_00:", recip.round(4), " predicted leading coefficient 3/4")
    corr = [np.linalg.eigvalsh(m/np.sqrt(np.outer(d, d))).min() for m, d in zip(n, diag, strict=True)]
    print("least eigenvalue of N scaled by its diagonal:", np.round(corr, 3))
    assert abs(slope[-1]-3/64) < .03*3/64
    assert diag[:, 1].max()/diag[:, 1].min() < 1.5
    assert recip.min() > 0 and recip[1:].max()/recip[1:].min() < 1.5
    assert abs(recip[-1]-0.75) < .03*0.75
    assert min(corr) > .05
    print("ALL PASS")


if __name__ == "__main__":
    main()
