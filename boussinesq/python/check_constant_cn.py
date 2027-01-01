"""Theorem VII.2.2 (odd order n = 2k + 1) with an explicit constant: the cone argument of the proof of Theorem I.4.5.

With M <= 1 (scaling), T = |lam|^(2/n): the perturbation in the coordinates w = DVv has norm at most
    delta = (sum_{m=1}^{n-1} T^-m)^(1/2)       (V / sqrt(n) is unitary; only the last row of D^-1 A D is not zero),
and the shift by mu = (1/2) sin(pi/n) |lam|^(1/n) leaves the gap gamma = mu. So:
    C_n = T_n^(n/2), T_n the positive root of sum_{m=1}^{n-1} T^-m = (1/4) sin^2(pi/n) T        (delta < gamma),
The same threshold guarantees no zeros for n >= 7, and 9/8 of it for n = 5 (n = 3: Theorem I.4.9).
    For comparison the former bound was
    Z_n = the same with sin(pi/n) f, f = rho0 / (1 + rho0^2), rho0 = 1 / (1 + 2 sqrt(k))    (phi has no zeros).
For n = 3 they are 4.4440 and 23.293. Theorem I.4.9 excludes zeros from 1 + 2/(3 sqrt 3).

A. The roots, certified in ball arithmetic (the polynomial changes sign between the rounded values), for n = 3 ... 11.
B. The norm identity ||V^-1 D^-1 A D V|| = |last row of D^-1 A D| for random data, n = 5, 7.
C. Periodic operators of order 5 and 7 (check_odd_order.symmetric_operator), with M computed on a grid:
   at lam = +-C_n M^n, k multipliers outside the unit circle, one on it, k inside, and sign B(phi, phi) = (-1)^k;
   at both thresholds sample |phi| on a period.
D. Weighted component bounds that exclude zeros: order five from (9/8) C_5 M^5, orders seven and up from C_n M^n.
   An earlier exact quadratic form for order five on all of |lam| > C_5 M^5 is kept as an independent test.
E. Cauchy averages of the continued diagonal for orders five and seven. Sort by
   modulus on both arcs. Selecting the lower resolvent would exchange the center.
"""

import math

import mpmath as mp
import numpy as np
import sympy as sp
from check_odd_order import symmetric_operator, trig
from flint import arb, ctx

ctx.prec = 200
mp.mp.dps = 40


def poly_value(n: int, fac: arb, t: arb) -> arb:
    """T^(n-1) (sum_{m=1}^{n-1} T^-m - (fac sin(pi/n) / 2)^2 T): decreasing through its one positive root."""
    s = (arb.pi() / n).sin()
    return sum((t**j for j in range(n - 1)), arb(0)) - (fac * s / 2) ** 2 * t**n


def constants(n: int) -> tuple[float, float]:
    k = (n - 1) // 2
    out = []
    for kind in ("C", "Z"):
        if kind == "C":
            fac_mp, fac = mp.mpf(1), arb(1)
        else:
            r0 = 1 / (1 + 2 * mp.sqrt(k))
            fac_mp = r0 / (1 + r0**2)
            r0a = 1 / (1 + 2 * arb(k).sqrt())
            fac = r0a / (1 + r0a**2)
        root = mp.findroot(lambda t, fac_mp=fac_mp: sum(t ** (-m) for m in range(1, n))
                           - (fac_mp * mp.sin(mp.pi / n) / 2) ** 2 * t, 10)
        val = root ** (mp.mpf(n) / 2)
        up = float(mp.nstr(val * (1 + mp.mpf("1e-6")), 8))  # rounded up
        lo = float(mp.nstr(val * (1 - mp.mpf("1e-6")), 8))
        # certify: positive at lo^(2/n), negative at up^(2/n), so the root lies between
        t_up, t_lo = arb(up) ** (arb(2) / n), arb(lo) ** (arb(2) / n)
        assert poly_value(n, fac, t_lo) > 0 and poly_value(n, fac, t_up) < 0
        # one sign change of the coefficients: one positive root, and the polynomial is negative beyond it
        out.append(up)
    return out[0], out[1]


def part_a() -> dict[int, tuple[float, float]]:
    print("A. constants (certified enclosures, rounded up):")
    table = {}
    for n in (3, 5, 7, 9, 11):
        c, z = constants(n)
        table[n] = (c, z)
        print(f"   n = {n:2d}: C_n = {c:.6g}   former Z_n = {z:.6g}   T_n - 2n/pi = {c ** (2 / n) - 2 * n / math.pi:.3f}")
    assert abs(table[3][0] - 4.444046) < 1e-5 and abs(table[3][1] - 23.29364) < 1e-4
    return table


def part_b() -> None:
    rng = np.random.default_rng(3)
    worst = 0.0
    for n in (5, 7):
        for _ in range(5):
            zeta = complex(rng.normal(), rng.normal()) * 3
            om = np.exp(2j * np.pi / n)
            d = np.diag([zeta**b for b in range(n)])
            v = np.array([[om ** (a * b) for b in range(n)] for a in range(n)])
            a = np.zeros((n, n), dtype=complex)
            a[n - 1, : n - 1] = rng.normal(size=n - 1) + 1j * rng.normal(size=n - 1)
            x = np.linalg.inv(d) @ a @ d
            lhs = np.linalg.norm(np.linalg.inv(v) @ x @ v, 2)
            rhs = np.linalg.norm(x[n - 1])
            worst = max(worst, abs(lhs - rhs) / rhs)
    print(f"B. ||V^-1 D^-1 A D V|| = |last row of D^-1 A D| to {worst:.1e}")
    assert worst < 1e-12


def operators():
    op5 = symmetric_operator(
        n=5,
        odd={3: trig(0.2, [(0.3, 1, "cos")]), 1: trig(-0.3, [(0.4, 1, "sin"), (0.2, 2, "cos")])},
        even={1: trig(0.1, [(0.2, 1, "sin")]), 0: trig(0.2, [(0.5, 1, "cos")])},
    )
    op7 = symmetric_operator(
        n=7,
        odd={5: trig(0.1, [(0.2, 1, "cos")]), 3: trig(-0.2, [(0.2, 1, "sin")]), 1: trig(0.3, [(0.3, 1, "cos")])},
        even={2: trig(0.1, [(0.1, 1, "sin")]), 0: trig(0.2, [(0.4, 1, "sin")])},
    )
    return op5, op7


def m_of(op) -> float:
    xs = np.linspace(0, 1, 4001)
    return max(float(np.max(np.abs(op.coeff(j, 0)(xs)))) ** (1 / (op.n - j)) for j in range(op.n - 1)) * (1 + 1e-6)


def part_c(table: dict[int, tuple[float, float]]) -> None:
    print("C. periodic operators of order 5 and 7 at lam = +-C_n M^n and +-Z_n M^n:")
    for op in operators():
        n, k = op.n, (op.n - 1) // 2
        m = m_of(op)
        c, z = table[n]
        for lam in (c * m**n, -c * m**n):
            ev, er, _ = op.floquet(lam + 0j, 0.0)
            mods = np.abs(ev)
            assert np.all(mods[:k] > 1 + 1e-6) and abs(mods[k] - 1) < 1e-7 and np.all(mods[k + 1:] < 1 - 1e-6), mods
            bphi = (er[:, k].conj() @ op.bmatrix(0.0) @ er[:, k]).real
            assert np.sign(bphi) == (-1) ** k
            print(f"   n = {n}, M = {m:.4f}, lam = {lam:+.4g}: |rho| = {np.round(mods, 4)}, sign B(phi, phi) = {int(np.sign(bphi)):+d}")
        for lam in (c * m**n, -c * m**n, z * m**n, -z * m**n):
            ev, er, _ = op.floquet(lam + 0j, 0.0)
            grid = np.linspace(0, 1, 801)
            vals = op.transfer(lam + 0j, 0.0, 1.0, er[:, k:k + 1], t_eval=grid)[0, 0]
            ratio = float(np.min(np.abs(vals)) / np.max(np.abs(vals)))
            print(f"   n = {n}, lam = {lam:+.4g}: min |phi| / max |phi| over a period = {ratio:.4f}")
            assert ratio > 0.5


def part_d() -> None:
    q = sp.Rational
    a = sp.diag(7, q(52, 5), -1, -q(1, 3), -q(1, 3))
    p = sp.ones(5) / 5
    d = sp.diag(2, q(323, 100), 0, -2, -q(323, 100))
    assert 1 + sp.sqrt(5) > q(323, 100)
    for sign in [1, -1]:
        order = [0, 1, 2, 3, 4] if sign == 1 else [3, 4, 2, 0, 1]
        form = a.extract(order, order)
        mat = 2 * form * (sign * d - q(23, 20) * sp.eye(5)) - form * p * form / 2 - 2 * (sp.eye(5) - p)
        mat = mat.extract(order, order)
        minors = [mat[:j, :j].det() for j in range(1, 6)]
        print(f"D. n=5, sign {sign:+}, leading minors {minors}")
        assert minors == [q(27, 5), q(74528, 625), q(3836, 3125), q(9604, 46875), q(76839, 390625)]
    assert 4 * sum(1 / (a[j, j] + a[j + 3, j + 3]) for j in range(2)) < 1
    # Order five, sigma = 1/2: d = 2, 1 + sqrt 5 > 3.236, each twice; theta^2 = (8/9)^(4/5),
    # compared after a fifth power.
    assert 1 + sp.sqrt(5) > q(3236, 1000)
    b5 = [1 / (q(2) - q(1, 2)), 1 / (q(3236, 1000) - q(1, 2))] * 2
    total5 = sum(t**2 for t in b5) + max(q(2), sum(b5))**2
    assert total5 < q(5418, 1000) and q(5418, 1000)**5 * q(8, 9)**4 < 5**5
    print(f"   n=5, bracket {float(total5):.6f}, times (8/9)^(4/5): {float(total5) * (8 / 9)**0.8:.5f} < 5")
    for n, lower, upper in [(7, [200, 360, 449], 687), (9, [200, 375, 506, 575], 836)]:
        x = q(22, 7 * n)
        c = 2 * (1 - x**2 / 2 + x**4 / 24 - x**6 / 720)
        ds = [0, 2]
        for _ in lower[1:]:
            ds.append(c * ds[-1] - ds[-2])
        # The polynomials for d2,d3,d4 increase with 2 cos(pi/n) on [1.8,2].
        assert c > q(9, 5)
        assert all(d >= q(j, 100) for d, j in zip(ds[1:], lower, strict=True))
        weights = [1 / (q(b, 100) - q(3, 7)) for b in lower] * 2
        total = sum(t**2 for t in weights) + max(q(7, 3), sum(weights))**2
        print(f"   n={n}, bound {float(total):.8f} < {n}")
        assert total < q(upper, 100) < n
    base = arb.pi()**2 / 12
    assert (arb(14) / 11)**2 * base < arb("1.34") and 6 * base / 11 < arb("0.45")
    logterm = (44 / arb.pi()).log() + arb("0.45")
    assert logterm > arb(7) / 3 and logterm**2 + arb("1.34") < 11 and 2 * logterm / 11 < 1


def part_e(table) -> None:
    phases = np.exp(2j * np.pi * np.arange(16) / 16)
    worst = 0.0
    for op in operators():
        n, k = op.n, op.n // 2
        m = m_of(op)
        cut = k + int(k % 2 == 0)

        def diagonal(lam, op=op, cut=cut):
            _, jets, _ = op.floquet(lam, 0.0)
            return -1j * (jets[0, cut:] @ np.linalg.inv(jets)[cut:, -1])

        for sign in [-1, 1]:
            e = 2 * sign * table[n][0] * m**n
            r = abs(e)**(1 / n)
            delta = math.sqrt(sum((m**(n-j) / r**(n-1-j))**2 for j in range(n-1)))
            radius = 0.75 * r**(n-1) * (0.5 * math.sin(math.pi/n) * r - delta)
            assert radius > 0
            center = diagonal(e)
            circle = np.array([diagonal(e + radius * w) for w in phases])
            err = abs(circle.mean() / center - 1)
            worst = max(worst, err)
            assert center.imag > 0 and err < 1e-7, (n, sign, err)
            # A constant scalar term translates the free diagonal.
            s0 = sum(np.cos(2*np.pi*j/n) for j in range(n) if np.cos(2*np.pi*j/n) < 0)
            power = -(n-1)/n
            shift = 0.25
            free = -1j * s0 / n * (-1j*(e - shift))**power
            vals = -1j * s0 / n * (-1j*(e + radius*phases - shift))**power
            assert abs(((vals / phases).mean() / radius) / (power * free / (e - shift)) - 1) < 1e-10
    print(f"E. maximum relative mean value error {worst:.2e}")


def main() -> None:
    part_d()
    table = part_a()
    part_b()
    part_c(table)
    part_e(table)
    print("ALL PASS")


if __name__ == "__main__":
    main()
