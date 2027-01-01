"""xi = 1/2 on the spectrum of multiplicity three of H = i L_3, for a periodic potential with no curve.

Setting (paper 2, Section 5): q_1 real, q_0 = i p with p real, both smooth and 1-periodic, so H = i L_3 is self-adjoint:
    H u = i u''' + i q_1 u' + (i/2) q_1' u - p u.
Lagrange form: for H u = lam u and H v = mu v,
    (lam - conj(mu)) u conj(v) = i d/dx B(u, v),   B(u, v) = u'' conj(v) - u' conj(v') + u conj(v'') + q_1 u conj(v).
In terms of the jets (u, u', u'') it is the Hermitian matrix [[q_1, 0, 1], [0, -1, 0], [1, 0, 0]], of signature (1, 2).

Tested:
 1. Proposition 5.2(i): the Floquet multipliers at conj(lam) are 1 / conj(multipliers at lam),
    and for Im lam > 0 exactly one multiplier lies outside the unit circle.
 2. Proposition 5.2(ii): G_H(x, x, lam) = i psi_-(x, lam) conj(chi_+(x, conj(lam))) / B(psi_-, chi_+),
    where psi_- is the Floquet solution at lam that decays at -infinity and chi_+ the one at conj(lam) that decays at
    +infinity. Compared with the projector formula for the resolvent (whose sign was fixed on the free operator).
 3. Proposition 5.2(iii): where the three multipliers are distinct and of modulus one, the Floquet solutions are
    B-orthogonal, exactly one has B(psi, psi) > 0, G_H(x, x, lam + i0) = i |psi(x)|^2 / B(psi, psi) for that one,
    and xi(lam, x) = 1/2 for every x.
 4. Outside that set xi is not 1/2 (printed, for contrast).
 5. The integral behind the remark on fractional powers: int_0^inf t^(1/3) / (1 + t^2) dt = pi / sqrt(3).
"""

import mpmath as mp
import numpy as np
from scipy.integrate import solve_ivp

TWO_PI: float = 2 * np.pi
EPS: float = 1e-7


def q1(x: float) -> float:
    return 12 + 2 * np.cos(TWO_PI * x) + np.sin(2 * TWO_PI * x)


def dq1(x: float) -> float:
    return -2 * TWO_PI * np.sin(TWO_PI * x) + 2 * TWO_PI * np.cos(2 * TWO_PI * x)


def p(x: float) -> float:
    return 1.5 * np.sin(TWO_PI * x) + 0.5 * np.cos(2 * TWO_PI * x) + 0.3


def rhs(x: float, v: np.ndarray, z: complex) -> np.ndarray:
    # L_3 psi = z psi with q_0 = i p:  psi''' = (z - i p - q_1'/2) psi - q_1 psi'
    a = np.array([[0, 1, 0], [0, 0, 1], [z - 1j * p(x) - 0.5 * dq1(x), -q1(x), 0]], dtype=complex)
    return (a @ v.reshape(3, 3)).ravel()


def floquet(lam: complex, x0: float) -> tuple[np.ndarray, np.ndarray]:
    """Multipliers and jets (psi, psi', psi'') at x0 of the Floquet solutions of H psi = lam psi."""
    s = solve_ivp(rhs, (x0, x0 + 1.0), np.eye(3, dtype=complex).ravel(), args=(-1j * lam,), rtol=1e-12, atol=1e-13,
                  method="DOP853")
    return np.linalg.eig(s.y[:, -1].reshape(3, 3))


def lagrange_form(u: np.ndarray, v: np.ndarray, x0: float) -> complex:
    """B(u, v) from the jets of u and v at x0."""
    b = np.array([[q1(x0), 0, 1], [0, -1, 0], [1, 0, 0]], dtype=complex)
    return complex(np.conj(v) @ b @ u)


def green_projector(lam: complex, x0: float) -> complex:
    """G_H(x0, x0, lam) from the projector on the solutions that decay at +infinity (as in check_trace_xi.py)."""
    ev, er = floquet(lam=lam, x0=x0)
    inv = np.linalg.inv(er)
    # Entry (1,3) of the projector. For Im lam > 0 exactly one multiplier lies outside the unit circle; near the real
    # axis another is within rounding error of it, so take the two that are not the largest.
    grow = int(np.argmax(np.abs(ev)))
    q13 = sum(er[0, j] * inv[j, 2] for j in range(3) if j != grow)
    return complex(-1j * q13)


print("== 1, 2: complex lam. Multipliers at conj(lam), and the formula with the Lagrange form")
worst_pair, worst_green = 0.0, 0.0
for lam in (0.7 + 0.4j, -3 + 0.2j, 9 + 1j, 25 + 0.5j, -40 + 2j):
    for x0 in (0.0, 0.31, 0.77):
        ev, er = floquet(lam=lam, x0=x0)
        ev_c, er_c = floquet(lam=np.conj(lam), x0=x0)
        outside = [j for j in range(3) if abs(ev[j]) > 1]
        inside_c = [j for j in range(3) if abs(ev_c[j]) < 1]
        assert len(outside) == 1 and len(inside_c) == 1
        worst_pair = max(worst_pair, max(min(abs(1 / np.conj(r) - ev_c)) / abs(1 / r) for r in ev))
        psi, chi = er[:, outside[0]], er_c[:, inside_c[0]]
        formula = 1j * psi[0] * np.conj(chi[0]) / lagrange_form(u=psi, v=chi, x0=x0)
        direct = green_projector(lam=lam, x0=x0)
        assert direct.imag > 0
        worst_green = max(worst_green, abs(formula - direct) / abs(direct))
print(f"   largest relative difference of the multipliers from 1/conj: {worst_pair:.1e}")
print(f"   largest relative difference of the two formulas for G_H: {worst_green:.1e}")
assert worst_pair < 1e-7 and worst_green < 1e-7

print("\n== 3, 4: real lam. Number of multipliers of modulus one, and xi")
x_points = (0.0, 0.31, 0.77)
rows: list[tuple[float, int, float]] = []
worst_formula, worst_orth = 0.0, 0.0
for lam in np.concatenate([np.linspace(-14, 14, 29), [-30.0, -20.0, 20.0, 30.0, 60.0]]):
    ev, _ = floquet(lam=complex(lam), x0=0.0)
    on_circle = int(np.sum(np.abs(np.abs(ev) - 1) < 1e-7))
    distinct = min(abs(ev[i] - ev[j]) for i in range(3) for j in range(i)) > 1e-3
    xis = []
    for x0 in x_points:
        g = green_projector(lam=complex(lam, EPS), x0=x0)
        xis.append(np.angle(g) / np.pi)
        if on_circle == 3 and distinct:
            ev0, er0 = floquet(lam=complex(lam), x0=x0)
            gram = np.array([[lagrange_form(u=er0[:, i], v=er0[:, j], x0=x0) for i in range(3)] for j in range(3)])
            diag = np.real(np.diag(gram))
            scale = np.sqrt(np.abs(np.outer(diag, diag)))
            worst_orth = max(worst_orth, float(np.max(np.abs(gram - np.diag(np.diag(gram))) / scale)))
            assert np.max(np.abs(np.imag(np.diag(gram)))) < 1e-8 * np.max(np.abs(diag))
            positive = [j for j in range(3) if diag[j] > 0]
            assert len(positive) == 1, "exactly one Floquet solution has B(psi, psi) > 0"
            formula = 1j * abs(er0[0, positive[0]]) ** 2 / diag[positive[0]]
            worst_formula = max(worst_formula, abs(formula - g) / abs(g))
    rows.append((float(lam), on_circle, float(max(abs(xi - 0.5) for xi in xis))))
    if on_circle != 3 or abs(lam) in (0.0, 7.0, 14.0):
        print(f"   lam = {lam:6.1f}  multipliers of modulus one: {on_circle}  xi at x = 0, 0.31, 0.77: {np.round(xis, 6)}")
three = [r for r in rows if r[1] == 3]
one = [r for r in rows if r[1] == 1]
print(f"   {len(three)} values of lam with three multipliers of modulus one, {len(one)} with one")
print(f"   largest |xi - 1/2| on the first set: {max(r[2] for r in three):.1e}; smallest on the second: {min(r[2] for r in one):.3f}")
print(f"   largest relative difference of i |psi|^2 / B(psi, psi) from G_H(lam + i0): {worst_formula:.1e}")
print(f"   largest relative B(psi_j, psi_k), j != k: {worst_orth:.1e}")
assert len(three) >= 20 and len(one) >= 4 and len(three) + len(one) == len(rows)
assert max(r[2] for r in three) < 1e-5 and min(r[2] for r in one) > 0.01
assert worst_formula < 1e-5 and worst_orth < 1e-6

print("\n== 5: int_0^inf t^(1/3) / (1 + t^2) dt = pi / sqrt(3)")
val = mp.quad(lambda t: t ** (mp.mpf(1) / 3) / (1 + t**2), [0, 1, mp.inf])
print(f"   integral = {mp.nstr(val, 15)},  pi / sqrt(3) = {mp.nstr(mp.pi / mp.sqrt(3), 15)}")
assert abs(val - mp.pi / mp.sqrt(3)) < mp.mpf(10) ** -12
print("\nALL PASS")
