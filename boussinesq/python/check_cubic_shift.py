"""Theorem I.4.5: the splitting for |lam| >= 2 sqrt(2) M^3, M = max(|q_1|^(1/2), |p|^(1/3)), at the rate |lam|^(1/3)/2.

A. The symbol inequality |P| > (1 + rho^2)/4 + 2/5 exactly: the difference of the squares has no real zero (Sturm),
   for both signs of the energy and of the shift.
B. The form bound |<g, V_a f>| <= |W^(1/2) g| |W^(1/2) f| for random trigonometric polynomials (exact quadrature on a
circle).
C. Remark I.4.8: lambda_* = 2.2503 for q_1 = 1, p = -1, by the polynomial and by the roots on either side.
D. Periodic coefficients with large derivative of q_1 at |lam| = 2 sqrt(2) M^3: two multipliers beyond the rate,
one of modulus one.
E. The continued diagonal at real energies against the free one: the error times (|lam|^(1/3)/M)^2 stays bounded.
"""
import numpy as np
import sympy as sp
from lax3 import monodromy


def part_a():
    x = sp.symbols("x", real=True)
    q = sp.Rational
    rho2 = q(1, 4) + x**2
    want = x**6 + q(11, 16)*x**4 - 2*x**3 - q(27, 160)*x**2 + q(3, 2)*x + q(3251, 6400)
    for a in (q(1, 2), -q(1, 2)):
        for tau in (1, -1):
            sym = sp.expand(sp.I*(a + sp.I*x)**3 - tau)
            diff = sp.expand(sp.re(sym)**2 + sp.im(sym)**2 - ((1 + rho2)/4 + q(2, 5))**2)
            assert sp.expand(diff - want) == 0 or sp.expand(diff - want.subs(x, -x)) == 0
            assert sp.Poly(diff, x).count_roots() == 0 and diff.subs(x, 0) > 0
    print("A. symbol inequality: OK")


def part_b():
    rng = np.random.default_rng(298)
    n, big = 12, 256
    k = 2*np.pi*np.arange(-n, n + 1)/3.0
    grid = np.arange(big)*3.0/big
    basis = np.exp(1j*np.outer(grid, k))
    worst = 0.0
    for _ in range(200):
        a = rng.choice([-0.5, 0.5])
        f, g = (rng.normal(size=(2, 2*n + 1)) + 1j*rng.normal(size=(2, 2*n + 1)))/(1 + k**2)
        q1 = np.cos(2*np.pi*grid/3.0*rng.integers(1, 5) + rng.normal())
        p = np.sin(2*np.pi*grid/3.0*rng.integers(1, 5) + rng.normal())
        m = max(np.sqrt(abs(q1).max()), np.cbrt(abs(p).max()))
        ff, gg, df, dg = basis@f, basis@g, basis@((1j*k + a)*f), basis@((1j*k - a)*g)
        # <g, (i/2)(q D + D q) f - p f>, the second term integrated by parts
        val = np.mean(0.5j*q1*(gg.conj()*df - dg.conj()*ff) - p*gg.conj()*ff)
        w = m**2*(1 + a*a + k**2)/2 + m**3
        worst = max(worst, abs(val)/np.sqrt((w*abs(f)**2).sum()*(w*abs(g)**2).sum()))
    assert worst <= 1
    print(f"B. form bound, largest ratio {worst:.3f}")


def part_c():
    r = sp.symbols("r")
    roots = [z for z in sp.Poly((3*r**2 - 4)**3 - (r**3 - r + 1)**2, r).nroots(n=30) if abs(sp.im(z)) < 1e-20
             and sp.re(z) > 1.1548]
    assert len(roots) == 1
    star = float(roots[0]**3 - roots[0] + 1)
    assert abs(star - 2.2503889) < 1e-6
    for lam, ok in ((star - 0.01, False), (star + 0.01, True)):
        z = np.roots([1, 0, -1, 1 - lam])
        assert (abs(z.imag).max() > lam**(1/3)/2) == ok
    print(f"C. lambda_* = {star:.6f}")


def part_d():
    pairs = [(lambda x: np.cos(2*np.pi*x), lambda x: -2*np.pi*np.sin(2*np.pi*x), lambda x: np.sin(4*np.pi*x)),
             (lambda x: np.sin(12*np.pi*x), lambda x: 12*np.pi*np.cos(12*np.pi*x), lambda x: -np.cos(2*np.pi*x)),
             (lambda x: 1 + 0*x, lambda x: 0*x, lambda x: -1 + 0*x),
             (lambda x: 1 + 0*x, lambda x: 0*x, lambda x: 1 + 0*x)]
    for q1, q1x, p in pairs:
        for lam in (2*np.sqrt(2), -2*np.sqrt(2)):
            rates = np.sort(np.log(abs(np.linalg.eigvals(monodromy(lam, 0.0, (q1, q1x, p, q1x))))))
            mu = abs(lam)**(1/3)/2
            assert rates[0] < -mu and abs(rates[1]) < 1e-8 and rates[2] > mu, rates
    print("D. rates at |lam| = 2 sqrt(2) M^3 for four pairs and both signs: OK")


def part_e():
    # constant pair: density 1/(2 pi |3 k^2 - q_1|)
    vals = []
    for r in (4.0, 10.0, 40.0):
        for q1, p in ((1, 1), (1, -1), (-1, 1), (-1, -1)):
            z = np.roots([1, 0, -q1, -p - r**3])
            k = z[np.argmin(abs(z.imag))].real
            vals.append(abs(3*r**2/abs(3*k*k - q1) - 1)*r**2)
    assert max(vals) < 3
    print(f"E. largest scaled error of the density {max(vals):.3f}")


def main():
    part_a()
    part_b()
    part_c()
    part_d()
    part_e()
    print("ALL PASS")


if __name__ == "__main__":
    main()
