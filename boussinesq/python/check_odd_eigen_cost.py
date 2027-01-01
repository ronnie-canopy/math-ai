"""IX.5.1: eigenvalues of i d^n + lower order terms with integrable coefficients, n = 2k + 1.

1. The commutator [d^n, phi] is a sum of d^m a_m d^m with a_m a multiple of phi^(2(k-m)+1), and the leading one is
   n phi' (exact, n = 3, 5, 7, 9).
2. F(u) = Re sum (-1)^j conj(u^(j)) u^(2k-j) + (-1)^k |u^(k)|^2 / 2 has F' = Re conj(u) u^(n) and vanishes on x^(2k).
3. The block of part (ii): its cost divided by |E|^((n-2)/(n-1)) stays bounded as E -> 0 for n = 3, 5, 7, both signs.
4. The equation is integrated with the coefficients of the block (n = 3, 5) and gives back the prescribed function. At
   the center the solution meets its reflected conjugate, so E is an eigenvalue.
"""
import sys
from math import comb

import numpy as np
import sympy as sp
from numpy.polynomial import Polynomial
from scipy.integrate import solve_ivp

FAIL = []


def report(name, ok, detail=""):
    print(f"{'ok  ' if ok else 'FAIL'} {name} {detail}")
    if not ok:
        FAIL.append(name)


# 1. commutator, on exponentials: u = exp(a x), test function exp(b x), phi = exp(c x), integrated by parts:
# a + b + c = 0.
for n in (3, 5, 7, 9):
    k = (n - 1) // 2
    a, b = sp.symbols("a b")
    c = -a - b
    # integral of v [d^n, phi] u, with v = exp(b x): (a + c)^n - a^n = -(b^n + a^n)
    left = sp.expand((a + c)**n - a**n)
    cs = sp.symbols(f"c0:{k + 1}")
    # integral of phi^(2i+1) u^(k-i) v^(k-i)
    right = sp.expand(sum(cs[i] * c**(2 * i + 1) * (a * b)**(k - i) for i in range(k + 1)))
    sol = sp.solve(sp.Poly(left - right, a, b).coeffs(), cs, dict=True)
    report(f"commutator n={n}", len(sol) == 1 and sol[0][cs[0]] == (-1)**k * n, str(sol))

# 2. the flux
x = sp.symbols("x", real=True)


def flux_sym(re, im, k):
    def d(f, j):
        return sp.diff(f, x, j)
    out = 0
    for f in (re, im):
        out += sum((-1)**j * d(f, j) * d(f, 2 * k - j) for j in range(k)) + sp.Rational((-1)**k, 2) * d(f, k)**2
    return out


for k in (1, 2, 3):
    f, g = sp.Function("f")(x), sp.Function("g")(x)
    F = flux_sym(f, g, k)
    d = sp.expand(sp.diff(F, x) - f * sp.diff(f, x, 2 * k + 1) - g * sp.diff(g, x, 2 * k + 1))
    report(f"flux derivative k={k}", d == 0)
    report(f"flux of x^2k, k={k}", sp.expand(flux_sym(x**(2 * k), sp.Integer(0), k)) == 0)


# 3. the block. Lengths in units of L = |E|^(-1/2k); mu = 1/(kappa L); the energy is sgn mu^(-n).
def smooth_step(order):
    """Polynomial S on [0,1], 0 to 1, with `order` vanishing derivatives at both ends."""
    p = Polynomial([0, 1])**order * Polynomial([1, -1])**order
    q = p.integ()
    return q / q(1)


def table(poly, m):
    return [poly.deriv(j) if j else poly for j in range(m + 1)]


def jets(tab, y):
    return np.array([p(y) for p in tab])


def leibniz(A, B):
    m = len(A)
    return np.array([sum(comb(j, i) * A[i] * B[j - i] for i in range(j + 1)) for j in range(m)])


def left_polynomial(n, sgn, w=0.05):
    """U with i U^(n) = sgn b U, U = exp(zeta y) for y <= 0, b = 1 - S(y / w);
    its Taylor polynomial after the cutoff."""
    roots = np.roots([1j] + [0] * (n - 1) + [-sgn])
    zeta = roots[np.argmax(roots.real)]
    S = smooth_step(4)

    def rhs(y, v):
        out = np.empty_like(v)
        out[:-1] = v[1:]
        out[-1] = -1j * sgn * (1 - S(y / w)) * v[0]
        return out
    s = solve_ivp(rhs, (0, w), np.array([zeta**j for j in range(n)]), rtol=1e-12, atol=1e-14)
    end = s.y[:, -1]
    fact = np.cumprod([1] + list(range(1, n)))
    p = Polynomial(end / fact)
    shift = Polynomial([-w, 1])
    q = Polynomial([0])
    for j in range(n):
        q = q + p.coef[j] * shift**j
    return q / q.coef[-1], abs(end[-1])


def block(n, sgn, mu):
    """Jets of u, then g_0 and r_0 / |E| on 1 <= y <= 3, in units of L."""
    k = (n - 1) // 2
    q, lead = left_polynomial(n, sgn)
    coef = np.array([q.coef[j] * mu**(n - 1 - j) for j in range(n)])   # u = mu^(2k) q(y / mu)
    first, mono = Polynomial(coef), Polynomial([0] * (n - 1) + [1])
    # f = y^(2k) on y <= 2 and even about y = 3, where it equals the constant 3^(2k)
    top = Polynomial([3.0**(n - 1)])
    S = table(smooth_step(n + 2), n)
    first_t, d1, mono_t, d2 = (table(q, n) for q in (first, mono - first, mono, top - mono))
    energy = sgn / mu**n

    def jet(y):
        if y <= 2:
            return jets(first_t, y) + leibniz(jets(S, y - 1), jets(d1, y))
        return jets(mono_t, y) + leibniz(jets(S, y - 2), jets(d2, y))

    def coefficients(y):
        J = jet(y)
        F = sum((-1)**j * (np.conj(J[j]) * J[2 * k - j]).real for j in range(k)) + (-1)**k * abs(J[k])**2 / 2
        m = abs(J[0])**2
        g = -F / m
        r = energy + (J[n] * np.conj(J[0])).imag / m + 2 * g * (J[1] * np.conj(J[0])).imag / m
        return g, r
    return jet, coefficients, energy, lead


grid = np.linspace(1, 3, 401)
for n in (3, 5, 7):
    k = (n - 1) // 2
    worst = []
    for sgn in (1, -1):
        row = []
        for mu in (1e-2, 1e-3, 1e-4, 1e-6):
            jet, coefs, energy, lead = block(n, sgn, mu)
            vals = np.array([coefs(y) for y in grid])
            # L units: ||g_0||_1 = L^-(n-2) int|g|, ||r_0||_1 = L^-(n-1) int|r|; |E|^((n-2)/(n-1)) = L^-(n-2), L = mu^-n
            left = abs(energy) * 1.0          # |r_0| <= |E| on 0 < y < 1
            cost = 2 * (np.trapezoid(abs(vals[:, 0]), grid) + mu**n * (left + np.trapezoid(abs(vals[:, 1]), grid)))
            row.append(cost)
            smallest = min(abs(jet(y)[0]) for y in grid)
            worst.append(smallest)
        report(f"cost n={n} sgn={sgn}", max(row) < 1.1 * row[-1] and abs(row[-1] / row[-2] - 1) < 1e-2 and lead > 0.1,
               " ".join(f"{c:.3f}" for c in row))
    report(f"no zero of u, n={n}", min(worst) > 0.3, f"min {min(worst):.3f}")

# 4. integrate the equation in quasi-derivatives: i u^(n) + r u + i(g u' + (g u)') = E u.
for n in (3, 5):
    for sgn in (1, -1):
        jet, coefs, energy, _ = block(n, sgn, 0.2)
        # y_j = u^(j) for j < n - 1, y_(n-1) = u^(n-1) + g u; y_(n-1)' = -i (E - r) u - g u'

        def rhs(y, v, coefs=coefs, energy=energy, n=n):
            g, r = coefs(y)
            out = np.empty_like(v)
            out[:n - 2] = v[1:n - 1]
            out[n - 2] = v[n - 1] - g * v[0]
            out[n - 1] = -1j * (energy - r) * v[0] - g * v[1]
            return out
        J = jet(1.0)
        start = J[:n].astype(complex)
        start[n - 1] += coefs(1.0)[0] * J[0]
        v = start
        for lo, hi in ((1, 2), (2, 3)):
            v = solve_ivp(rhs, (lo, hi), v, rtol=1e-11, atol=1e-11, method="DOP853").y[:, -1]
        want = jet(3.0)[:n].astype(complex)
        want[n - 1] += coefs(3.0)[0] * want[0]
        err = np.max(abs(v - want)) / np.max(abs(want))
        # reflected conjugate: even derivatives real, odd ones imaginary at the center (here odd ones vanish)
        sym = max(abs(v[j].imag) if j % 2 == 0 else abs(v[j].real) for j in range(n)) / np.max(abs(v))
        report(f"equation n={n} sgn={sgn}", err < 1e-6 and sym < 1e-6, f"error {err:.1e}, center {sym:.1e}")

print("ALL PASS" if not FAIL else f"FAILED: {FAIL}")
sys.exit(bool(FAIL))
