"""#296. Golden frequency threshold. Check scalar certificates, both signs
of the free symbol, constant lower examples and periodic monodromy at the
endpoint. Pointwise comparison must use squared powers before Plancherel.
Finite tests cannot certify spectral type.
"""
import numpy as np
import sympy as sp
from flint import arb, ctx
from scipy.integrate import solve_ivp


def certificates():
    ctx.prec = 128
    assert 4*(3*(arb(2)/3).asin()-arb.pi()/2) < arb(8)/3
    x = sp.symbols('x', real=True)
    phi = (1+sp.sqrt(5))/2
    assert sp.simplify(phi**2-phi-1) == 0
    assert phi**(-2) < sp.Rational(9, 16)
    assert 1-sp.Rational(3, 4)**5 > sp.Rational(3, 4)
    # The cubic real part and its extrema.
    f = sp.expand(sp.re(sp.I*(sp.Rational(1, 2)+sp.I*x)**3))
    assert sp.factor(f+sp.Rational(1, 4)) == (2*x-1)**2*(x+1)/4
    for n in (3, 5, 7, 13, 21, 51, 101):
        g = (1+arb(5).sqrt())/2
        delta = sum(g**(-j) for j in range(2, n+1))
        assert delta < 1 and (1-delta-g**(1-n)).contains(0)
        y = np.linspace(-2, 2, 30001)
        for a in (-1, 1):
            z = a*np.sin(np.pi/(2*n))+1j*y
            rho = abs(z)
            budget = sum(float(g)**(j-n)*rho**(2*j) for j in range(n-1))
            for sign in (-1, 1):
                p = abs(1j*z**n-sign)
                envelope = np.where(rho >= 1, rho**(n-1), np.maximum(.75, rho))
                assert min(p/envelope) > 1-1e-12
                assert max(budget/p**2) < 1


def lower():
    ctx.prec = 192
    for c, t, n in [(1.4, 1.5, 21), (1.59, 1.60, 801), (1.61, 1.615, 3001)]:
        x = arb(str(t))
        value = x**n-(x**(n-1)-1)/(x-1)
        assert value < -(arb(str(c))**n)
        print("order", n, "excludes", c)


def periodic(n, sign, r=(1+5**.5)/2):
    # H = i d^n + i d^(n-2) + 0.7 cos(2 pi x). M = 1.
    m = np.diag(np.full(n-1, r, dtype=complex), 1)
    m[-1, -2] = -1/r

    def rhs(x, y):
        m[-1, 0] = -1j*(sign*r-.7*np.cos(2*np.pi*x)/r**(n-1))
        return (m@y.reshape(n, n)).ravel()

    sol = solve_ivp(rhs, (0, 1), np.eye(n, dtype=complex).ravel(),
                    method='DOP853', rtol=1e-12, atol=1e-14)
    assert sol.success
    rates = np.log(abs(np.linalg.eigvals(sol.y[:, -1].reshape(n, n))))
    gap = r*np.sin(np.pi/(2*n))
    assert sum(rates > gap) == sum(rates < -gap) == n//2
    assert min(abs(rates)) < 1e-10


def main():
    certificates()
    lower()
    for n in (3, 5, 7, 11, 17):
        for sign in (-1, 1):
            periodic(n, sign)
    print("ALL PASS")


if __name__ == "__main__":
    main()
