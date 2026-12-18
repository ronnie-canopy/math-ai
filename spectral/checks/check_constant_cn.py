"""Theorem III.3.2 (odd order n = 2k + 1) with an explicit constant: the cone argument of the proof of Theorem I.4.5.

With M <= 1 (scaling), T = |lam|^(2/n): the perturbation in the coordinates w = DVv has norm at most
    delta = (sum_{m=1}^{n-1} T^-m)^(1/2)       (V / sqrt(n) is unitary; only the last row of D^-1 A D is not zero),
and the shift by mu = (1/2) sin(pi/n) |lam|^(1/n) leaves the gap gamma = mu. So:
    C_n = T_n^(n/2), T_n the positive root of sum_{m=1}^{n-1} T^-m = (1/4) sin^2(pi/n) T        (delta < gamma),
    Z_n = the same with sin(pi/n) f, f = rho0 / (1 + rho0^2), rho0 = 1 / (1 + 2 sqrt(k))    (phi has no zeros).
For n = 3 they are 4.4440 and 23.293 (Theorem I.4.5).

A. The roots, certified in ball arithmetic (the polynomial changes sign between the rounded values), for n = 3 ... 11.
B. The norm identity ||V^-1 D^-1 A D V|| = |last row of D^-1 A D| for random data, n = 5, 7.
C. Periodic operators of order 5 and 7 (check_odd_order.symmetric_operator), with M computed on a grid: at lam = +-C_n M^n,
   k multipliers outside the unit circle, one on it, k inside, and sign B(phi, phi) = (-1)^k; at +-Z_n M^n, |phi| has no
   zeros on a period.
"""

import math

import mpmath as mp
import numpy as np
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
        root = mp.findroot(lambda t, fac_mp=fac_mp: sum(t ** (-m) for m in range(1, n)) - (fac_mp * mp.sin(mp.pi / n) / 2) ** 2 * t, 10)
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
        print(f"   n = {n:2d}: C_n = {c:.6g}   no zeros of phi from Z_n = {z:.6g}   T_n - 2n/pi = {c ** (2 / n) - 2 * n / math.pi:.3f}")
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
        for lam in (z * m**n, -z * m**n):
            ev, er, _ = op.floquet(lam + 0j, 0.0)
            grid = np.linspace(0, 1, 801)
            vals = op.transfer(lam + 0j, 0.0, 1.0, er[:, k:k + 1], t_eval=grid)[0, 0]
            ratio = float(np.min(np.abs(vals)) / np.max(np.abs(vals)))
            print(f"   n = {n}, lam = {lam:+.4g}: min |phi| / max |phi| over a period = {ratio:.4f}")
            assert ratio > 0.5


def main() -> None:
    table = part_a()
    part_b()
    part_c(table)
    print("ALL PASS")


if __name__ == "__main__":
    main()
