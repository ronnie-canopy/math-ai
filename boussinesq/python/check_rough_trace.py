"""Paper I: traces for bounded p (jump in p, variable q_1), the endpoint of the one-sided theorem, and the constant 2/3.

Independent of check_weyl_review.py: here G_H comes from integrating the equation, not from the kernel formula.
Jets are the modified ones, (u, u', u'' + q_1 u/2), so that q_1 needs no derivative.
"""
import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.linalg import expm

FORM = np.array([[0, 0, 1], [0, -1, 0], [1, 0, 0]], dtype=complex)


def matrix(lam, q, p):
    return np.array([[0, 1, 0], [-q/2, 0, 1], [-1j*(lam+p), -q/2, 0]], dtype=complex)


def line(lam, q, p, side):
    """Modified jet at 0 of the solution decaying at -infinity (side -1) or +infinity (side 1)."""
    length = 38/(np.sqrt(3)/2*abs(lam)**(1/3))

    def rhs(t, y):  # t runs from 0 to length, x = side (length - t)
        x = side*(length-t)
        return -side*(matrix(lam, q(x), p(x)) @ y) - rate*y
    rate = np.sqrt(3)/2*abs(lam)**(1/3)
    s = solve_ivp(rhs, (0, length), np.array([1, .3-.2j, .1+.4j]), rtol=1e-11, atol=1e-13, method="DOP853")
    return s.y[:, -1]/s.y[0, -1]


def green(lam, q, left, right):
    a = line(lam, q, left, -1)
    b = line(np.conj(lam), q, right, 1)
    return 1j/(b.conj() @ FORM @ a)


def kernel(r):
    """K in real form."""
    return (np.exp(-np.sqrt(3)*r)-2*np.exp(-np.sqrt(3)*r/2)*np.cos(1.5*r+np.pi/3))/(np.pi*np.sqrt(3)*r)


def traces():
    def q(x):
        return 1.5*np.cos(3*x)+.7*np.sin(x+1)

    def left(x):
        return -2+np.sin(4*x)

    def right(x):
        return 5+2*np.sin(3*x)
    nodes, weights = np.polynomial.legendre.leggauss(16)
    print("     R     integral   kernel formula   times R^(2/3)   odd trace")
    scaled = []
    for radius in (30., 300., 3000., 30000.):
        k = radius**(1/3)
        total = 0
        for t, w in zip(nodes, weights):
            mu = radius*np.exp(1j*np.pi*(t+1)/2)
            z = (-1j*mu)**(1/3)
            f = np.log(green(mu, q, left, right)/(1j/3/z**2))
            total += w*np.pi/2*(f*1j*mu).imag
        value = -total/np.pi
        model = quad(lambda r, k=k: kernel(r)*(left(-r/k)+right(r/k)), 1e-9, 45, limit=400)[0]
        odd = np.log(green(1j*radius, q, left, right)*3/1j*k**2).real*k**2
        scaled.append((value-model)*k**2)
        print(f"{radius:7.0f} {value:12.7f} {model:12.7f} {scaled[-1]:14.5f} {odd:12.6f}")
    assert max(map(abs, scaled)) < 1.5
    assert abs(value-1) < 3e-2 and abs(odd-q(0)/3) < 2e-2      # (a+b)/3 = 1


def endpoint():
    c, amp = .8, 1.3
    q = 3*c*c

    def monodromy(lam, x0, flat):
        out = np.eye(3, dtype=complex)
        n = 200
        for j in range(n):                                     # midpoint pieces, one period
            x = x0+(j+.5)/n
            out = expm(matrix(lam, q, 0 if flat else amp*np.cos(2*np.pi*x))/n) @ out
        return out

    def diagonal(lam, x0, flat):
        ev, er = np.linalg.eig(monodromy(lam, x0, flat))
        grow = np.argmax(abs(ev))
        return 1j*er[0, grow]*np.linalg.inv(er)[grow, 2]
    top = 2*c**3+amp
    for h in (1e-3, 1e-5, 1e-7):
        per = max(abs(diagonal(top+1j*h, x, False)) for x in np.arange(8)/8)
        con = abs(diagonal(2*c**3+1j*h, 0., True))
        print(f"h={h:.0e}  periodic p: sup|G| = {per:.6f}   constant p: |G| sqrt(12ch) = {con*np.sqrt(12*c*h):.6f}")
        assert per < 2 and abs(con*np.sqrt(12*c*h)-1) < 20*np.sqrt(h)
    # The channel stays single strictly below the endpoint, and not far below.
    counts = [int(np.sum(abs(abs(np.linalg.eigvals(monodromy(top-d, 0., False)))-1) < 1e-7)) for d in (0, .3, .9, 1.5)]
    print("unimodular multipliers at top - (0, .3, .9, 1.5):", counts)
    assert counts[:2] == [1, 1] and counts[-1] == 3


def not_sharp():
    """q_1 = 0 on (-l, l), q_1 = -n outside, p = 0: |G(0,0,ih)| h^(2/3) exceeds the free value 1/3."""
    def value(half, n):
        def outer(lam, side):
            ev, er = np.linalg.eig(matrix(lam, -n, 0))
            j = np.argmax(-side*ev.real)
            y = expm(-side*matrix(lam, 0, 0)*half) @ er[:, j]
            return y/y[0]
        a, b = outer(1j, -1), outer(-1j, 1)
        return abs(1/(b.conj() @ FORM @ a))
    assert abs(value(1., 0)-1/3) < 1e-12
    # First order in q_1 on [a, b], from the equation, against the kernel exp(-3s/2) cos(sqrt(3)s/2)/3.
    for a, b in ((0., 1.), (1., 2.), (2., 3.5)):
        eps = 1e-5
        jet = np.array([1, -1, 1], dtype=complex)            # exp(-s) solves the equation at -ih, h = 1
        chi = expm(-matrix(-1j, 0, 0)*a) @ expm(-matrix(-1j, eps, 0)*(b-a)) @ (jet*np.exp(-b))
        psi = np.array([1, 1, 1], dtype=complex)
        g = 1j*np.conj(chi[0])/(chi.conj() @ FORM @ psi)
        slope = np.log(abs(g)*3)/eps
        exact = quad(lambda s: np.exp(-1.5*s)*np.cos(np.sqrt(3)/2*s)/3, a, b)[0]
        assert abs(slope-exact) < 1e-4, (slope, exact)
    best = max((value(x, n), x, n) for x in np.arange(.5, 5, .05) for n in (.1, 1, 10, 100, 1e4))
    print(f"largest |G| h^(2/3) found: {best[0]:.5f} at half-width {best[1]:.2f}, q_1 = -{best[2]:g} outside (bound 0.412)")
    assert 1/3 < best[0] < .412


if __name__ == "__main__":
    traces()
    endpoint()
    not_sharp()
    print("ALL PASS")
