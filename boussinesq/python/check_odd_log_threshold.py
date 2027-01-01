"""VII.2.2 extension, notes/odd-log-threshold.md. Certify example thresholds
with Arb, check both shifts from free roots and test a periodic symmetric
operator by direct integration. The sum of suprema must follow integration
of each component. A monodromy sample does not prove spectral type.
"""
from fractions import Fraction

import numpy as np
from flint import arb, ctx
from scipy.integrate import solve_ivp


def thresholds(n):
    sine = (arb.pi()/n).sin()
    gaps = [2*(arb.pi()*j/n).sin()/sine for j in range(1, n//2+1)]
    g = 1 + sum(1/(d-1)+1/(d+1) for d in gaps)
    s = 2*sum(1/(d-arb(1)/2) for d in gaps)
    h = s + (max(2, s))
    assert h > g
    for sign in (-1, 1):
        roots = np.exp(1j*(2*np.pi*np.arange(n)-sign*np.pi/2)/n)
        for shift in (-1, 1):
            rates = 2*roots.real/float(sine)-shift
            assert abs(sum(1/abs(rates))-float(g)) < 2e-10
            assert np.count_nonzero(rates > 0) == (n-shift)//2
    return [((1+(1+8*c/(n*sine)).sqrt())/2)**2 for c in (g, h)] + [2/sine]


def multiplier(n):
    # Exact inequalities used to enclose n asin(sin(pi/n)/(2 rho)).
    assert arb(2)**(arb(1)/3) < arb(4)/3
    assert Fraction(3, 16)*Fraction(4, 3)**2 == Fraction(1, 3)
    assert (arb(3)/2).sqrt() < arb(5)/4
    assert 9*arb(3).sqrt()/16 > arb.pi()/6
    # Both shifts and both signs by conjugation and reflection.
    y = np.linspace(-2, 2, 40001)
    z = np.sin(np.pi/n)/2 + 1j*y
    ratio = abs(1j*z**n-1)/np.maximum(1, abs(z)**n)
    assert min(ratio) > 0.5
    return min(ratio)


def uniform_diagonal():
    """The constants in the proof of VII.2.2(iii): 2 pi n J <= 13 and 2 (6/5) (13/(2 pi)) 2 < 10.
    Then the exact density of the operators with symbol k^n + c k^(n-2), c = +-1,
    at r = 4 M and above against the bound 10 (M/r)^2."""
    a5 = (arb.pi()/10).sin()
    assert 2/(1-4*a5**2).sqrt() < arb("2.6") and 2/(1-a5**2).sqrt() < arb("2.2") and a5 < arb("0.31")
    assert arb(16)/3*arb(3).sqrt() < arb("9.3") and 2*arb(3).sqrt() < arb("3.5")
    assert arb(16)/9*(arb(5)/8+arb("2.6")*5/4) < 7 and arb("2.2")*5/4 < 3
    assert arb("31.2")/arb.pi() < 10
    for n in (3, 5, 7, 9, 11, 21, 51):
        a = np.sin(np.pi/(2*n))
        y = np.linspace(-8, 8, 400001)
        rho = np.hypot(a, y)
        weight = np.maximum(.5, rho)**(n-2)
        assert n*np.trapezoid(weight/abs(1j*(a+1j*y)**n-1)**2, y) < 13
        for r in (4., 6., 20.):
            for c in (-1, 1):
                # k^n + c k^(n-2) = r^n, density proportional to 1/(derivative of the symbol). Scaled: k = r x.
                x = 1.
                for _ in range(60):
                    x -= (x**n+c*x**(n-2)/r**2-1)/(n*x**(n-1)+c*(n-2)*x**(n-3)/r**2)
                ratio = n/(n*x**(n-1)+c*(n-2)*x**(n-3)/r**2)
                assert abs(ratio-1) < 10/r**2


def periodic(sign, amplitude, t):
    # H = i (d^11 + d^9) + amplitude cos(2 pi x), M = 1, T = 4 or 6.5.
    n = 11
    r = np.sqrt(t)
    z = r*np.exp(1j*(2*np.pi*np.arange(n)-sign*np.pi/2)/n)
    v = (z[None, :]/r)**np.arange(n)[:, None]
    col = v.conj().T[:, -1]/n

    def ode(x, flat):
        row = -v[-2]/r + 1j*amplitude*np.cos(2*np.pi*x)*v[0]/r**(n-1)
        return ((np.diag(z)+np.outer(col, row))@flat.reshape(n, n)).ravel()

    sol = solve_ivp(ode, (0, 1), np.eye(n, dtype=complex).ravel(), method="DOP853",
                    rtol=2e-12, atol=1e-14, t_eval=np.linspace(0, 1, 101))
    assert sol.success
    mats = sol.y.T.reshape(-1, n, n)
    vals, vecs = np.linalg.eig(mats[-1])
    rates = np.log(abs(vals))
    mu = r*np.sin(np.pi/n)/2
    assert sum(rates > mu) == sum(rates < -mu) == n//2
    idx = np.argmin(abs(rates))
    assert abs(rates[idx]) < 1e-10
    assert np.min(abs(v[0]@mats@vecs[:, idx])) > 0.5
    if not amplitude:
        roots = np.roots([1, 0, 1]+[0]*(n-3)+[1j*sign*r**n])
        assert max(min(abs(vals-np.exp(a))) for a in roots) < 2e-10


def main():
    ctx.prec = 128
    for n in (3, 5, 7, 9, 11, 13, 21, 51, 101):
        g, h, old_lower = thresholds(n)
        if n >= 7:
            assert g < old_lower
        if n >= 11:
            assert h < old_lower
        if n == 11:
            assert g < 4.67 and h < 6.39 and old_lower > 7.09
        if n == 101:
            assert g < 6.44 and h < 9.82 and old_lower > 64.30
        print(n, float(g), float(h), float(old_lower), multiplier(n))
    uniform_diagonal()
    for sign in (-1, 1):
        for amplitude in (0, 1):
            for t in (4, 6.5):
                periodic(sign, amplitude, t)
    print("ALL PASS")


if __name__ == "__main__":
    main()
