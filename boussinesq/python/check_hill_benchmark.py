"""Benchmark: the projector method of paper 2, applied to second-order Hill operators, against known results.

The checks of paper 2 compute the diagonal Green's function from the monodromy matrix and the spectral projector
onto the Floquet solutions that decay at +infinity. Here the same method is applied to H = -d^2 + V, where the
answers are classical:
 0. sign of the projector formula on the free operator: G(x, x, E) = i / (2 sqrt E), Im sqrt E > 0;
 1. Lame, n = 1, V = 2 wp(x + omega_3): G(x, x, E)^2 = -(E + wp(x + omega_3))^2 / (4 (E + e1)(E + e2)(E + e3))
    (the finite-gap formula G = (E - mu(x)) / (2 sqrt R(E)), Dirichlet point mu(x) = -wp(x + omega_3));
 2. xi(E, x) = arg G(x, x, E + i0) / pi equals 1/2 on the bands and 0 or 1 in the gaps, jumping at mu(x)
    (Gesztesy and Simon, "The xi function", Acta Math. 176 (1996));
    the n = 2 counterpart of Proposition 5.2(iii) of paper 2;
 3. the trace formula of Gesztesy and Simon, V(x) = E_0 + int_{E_0}^inf (1 - 2 xi(E, x)) dE, for the Mathieu
    potential V = 3 cos 2 pi x (not finite-gap), with xi computed by the projector method.
"""

import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

RT = {"rtol": 1e-12, "atol": 1e-14}


def monodromy(vfun, per, E, x0):
    def rhs(x, v):
        return [v[1], (vfun(x) - E) * v[0]]

    cols = [solve_ivp(rhs, [x0, x0 + per], v0, **RT).y[:, -1] for v0 in ([1 + 0j, 0], [0, 1 + 0j])]
    return np.array(cols).T


def green(vfun, per, E, x0, sign):
    m = monodromy(vfun, per, E, x0)
    ev, er = np.linalg.eig(m)
    j = int(np.argmin(abs(ev)))  # decays at +infinity
    q = np.outer(er[:, j], np.linalg.inv(er)[j, :])
    return sign * q[0, 1]


print("0. free operator")
E = 0.7 + 0.4j
q01 = green(lambda x: 0.0, 1.0, E, 0.0, 1)
exact = 1j / (2 * np.sqrt(E))
sign = 1 if abs(q01 - exact) < abs(q01 + exact) else -1
print(f"   Q_12 = {q01:.10f}, i/(2 sqrt E) = {exact:.10f}  -> G = {sign:+d} Q_12")
assert abs(sign * q01 - exact) < 1e-9

# ---------------------------------------------------------------- 1, 2: Lame
e1, e2, e3 = 1.2, -0.2, -1.0
g2 = -4 * (e1 * e2 + e1 * e3 + e2 * e3)
sol = solve_ivp(lambda x, v: [v[1], 6 * v[0] ** 2 - g2 / 2], [0, 10], [e3, 0.0], dense_output=True,
                events=lambda x, v: v[1] if x > 1e-6 else 1.0, **RT)
per = 2 * sol.t_events[0][0]


def W(x):
    return sol.sol(x % per)[0]


def lame(x):
    return 2 * W(x)


print(f"1. Lame n = 1, e = {e1}, {e2}, {e3}: G^2 against -(E + W)^2 / (4 (E + e1)(E + e2)(E + e3))")
worst = 0
for E in (0.3 + 0.2j, -0.5 + 0.1j, 2.0 + 1.0j, -1.5 + 0.05j):
    for x0 in (0.0, 0.4, 1.0):
        g = green(lame, per, E, x0, sign)
        rhs = -((E + W(x0)) ** 2) / (4 * (E + e1) * (E + e2) * (E + e3))
        worst = max(worst, abs(g**2 - rhs) / abs(rhs))
        assert g.imag > 0
print(f"   largest relative difference over 12 points: {worst:.1e}")
assert worst < 1e-8

print("2. xi for Lame: bands [-e1, -e2] and [-e3, inf), gap (-e2, -e3) with the jump at mu(x) = -W(x)")
for x0 in (0.0, 0.4, 1.0):
    mu = -W(x0)
    row = []
    for E in (-1.5, -1.0, -0.5, 0.0, 0.5, 0.9, 1.1, 2.0, 5.0):
        xi = np.angle(green(lame, per, E + 1e-7j, x0, sign)) / np.pi
        if E < -e1:
            want = 0.0
        elif E < -e2 or E > -e3:
            want = 0.5
        else:
            want = 1.0 if E < mu else 0.0
        row.append(f"{xi:.4f}")
        if abs(E - mu) > 1e-3:
            assert abs(xi - want) < 1e-4, (x0, E, xi, want)
    print(f"   x = {x0}: mu = {mu:+.4f}  xi = {' '.join(row)}")

# ---------------------------------------------------------------- 3: Mathieu, trace formula
A = 3.0


def mathieu(x):
    return A * np.cos(2 * np.pi * x)


print("3. Mathieu V = 3 cos 2 pi x: V(x) = E_0 + int (1 - 2 xi) dE, xi from the projector method")
# band edges, independently of the monodromy: periodic and antiperiodic eigenvalues from Hill's Fourier matrix
# (basis e^{i pi j x}, j even for periodic, odd for antiperiodic; diagonal (pi j)^2, off-diagonal A/2)


def fourier_eigs(parity, size=401):
    js = np.arange(-size, size + 1)
    js = js[js % 2 == parity]
    mat = np.diag((np.pi * js) ** 2) + np.diag(np.full(len(js) - 1, A / 2),
                                               1) + np.diag(np.full(len(js) - 1, A / 2), -1)
    return np.linalg.eigvalsh(mat)


ev = np.sort(np.concatenate([fourier_eigs(0), fourier_eigs(1)]))
E0 = ev[0]
# gaps 1..5; first-order perturbation theory gives width_n ~ 2 (A/2)^n / prod_{k=1}^{n-1} ((pi n)^2 - (pi (n - 2k))^2),
# which reproduces gaps 2..5 to three digits and puts gap 6 near 1e-11, below the rounding of the eigenvalues
gaps = [(ev[2 * k - 1], ev[2 * k]) for k in range(1, 6)]


def width_estimate(n):
    return 2 * (A / 2) ** n / np.prod([(np.pi * n) ** 2 - (np.pi * (n - 2 * k)) ** 2 for k in range(1, n)])


for n in range(2, 6):
    assert abs((gaps[n - 1][1] - gaps[n - 1][0]) / width_estimate(n) - 1) < 0.01
print("   perturbative widths of gaps 2..6:", ", ".join(f"{width_estimate(n):.2e}" for n in range(2, 7)))
print(f"   E_0 = {E0:.10f}; {len(gaps)} gaps (Fourier matrix), widths "
      + ", ".join(f"{b - a:.2e}" for a, b in gaps))
for x0 in (0.0, 0.15, 0.37):
    total = E0
    for a, b in gaps[:4]:  # gap 5 (width 1.1e-8) is below what the double-precision projector resolves
        # in a gap G is real: xi = 1 where G < 0, 0 where G > 0; G changes sign once, at the Dirichlet point
        def gval(E, x0=x0):
            return green(mathieu, 1.0, E, x0, sign).real

        # sample inside the gap: within ~1e-9 of an edge the two multipliers nearly coincide and the sign of G is
        # not reliable in double precision
        ts = a + (b - a) * np.linspace(0.002, 0.998, 51)
        gs = [gval(t) for t in ts]
        changes = [i for i in range(50) if gs[i] < 0 < gs[i + 1]]
        assert len(changes) <= 1 and not any(gs[i] > 0 > gs[i + 1] for i in range(50)), (a, b)
        if changes:
            i = changes[0]
            mu = brentq(gval, ts[i], ts[i + 1], xtol=1e-14)
        else:
            mu = a if gs[0] > 0 else b  # no sign change inside: mu within 0.002 (b - a) of an edge
        total += (b - mu) - (mu - a)  # xi = 1 on (a, mu): 1 - 2 xi = -1; xi = 0 on (mu, b): +1
    print(f"   x = {x0:4.2f}: E_0 + sum over gaps = {total:+.10f}   V(x) = {mathieu(x0):+.10f}   "
          f"difference {total - mathieu(x0):.1e}")
    assert abs(total - mathieu(x0)) < gaps[4][1] - gaps[4][0] + 1e-9  # omitted gaps 5, 6, ...: |contribution| <= width
# xi = 1/2 on the bands (n = 2 counterpart of Proposition 5.2(iii)), at the band midpoints
mids = [(E0 + gaps[0][0]) / 2] + [(gaps[i][1] + gaps[i + 1][0]) / 2 for i in range(len(gaps) - 1)]
dev = max(abs(np.angle(green(mathieu, 1.0, E + 1e-7j, 0.15, sign)) / np.pi - 0.5) for E in mids)
print(f"   xi = 1/2 at {len(mids)} band midpoints, x = 0.15: largest deviation {dev:.1e}")
assert dev < 1e-5
print("PASS")
