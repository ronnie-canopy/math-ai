"""Certified: the even coefficients of part H of check_scattering.py have an eigenvalue (discussion after Proposition
IV.2.2).

q_1 = s beta(x/a), p = 2 beta(x/a), a = 3/2, beta(t) = exp(1 - 1/(1 - t^2)) for |t| < 1 and 0 otherwise.
For even coefficients D(lam) = 0 if and only if r = Re psi_x(0)/psi(0) = 0 and w = Im psi_xx(0)/psi(0) = 0 (where psi(0)
!= 0), with psi = e^(zeta x) for x <= -a. The script proves, by the Krawczyk test in ball arithmetic (python-flint,
arb), that F(lam, s) = (r, w) has exactly one zero in a small box around (-19.5957892927,
36.0844744518), and that psi(0) != 0 on the box.

The differential equation is solved rigorously in the jets v = (u, u_x, u_xx + q_1 u/2) of Part IV, (eq:canonical):
    v' = M v,  M = [[0, 1, 0], [-q_1/2, 0, 1], [-i(lam + p), -q_1/2, 0]],
together with the derivatives of v in lam and s (9 components),
with the start v(-a) = (1, zeta, zeta^2) (the factor e^(-zeta a) does not change the ratios).
  * On [-a, -a + delta] the coefficients are below beta(-1 + delta/a) (about 1e-21):
    the solution is the free one there up to a Gronwall bound.
  * On [-a + delta, 0]: Taylor steps. On the strip |Re t| < 1, Re 1/(1 - t^2) = (Re 1/(1+t) + Re 1/(1-t))/2 > 0,
    so |beta| <= e. On a disc of radius R in the strip every entry of M is bounded,
    the rows of the 9 x 9 matrix add up to at most K, and Cauchy's estimate gives ||M_j|| <= K R^-j (maximum norm).
    Then the Taylor coefficients y_k of the solution satisfy ||y_k|| <= ||y_0|| binom(KR + k - 1, k) R^-k (majorant u' =
    K u / (1 - t/R)), which bounds the tail after N terms at h < R.
"""

from math import comb

from flint import acb, arb, ctx

ctx.prec = 212

A = arb(3) / 2
DELTA = arb(1) / 64  # dyadic, so that x is exact; delta/a = 1/96, beta < 1e-20 on [-a, -a + delta]
N_TERMS = 50
KR = 6  # upper bound on K * R
RHO = 0.25  # h / R
P_COEF = {"t": arb(2)}  # p = t beta(x/a); t = 2 in the main example, t = 0 in the second


def beta_series(x0: arb, n: int) -> list[arb]:
    """Taylor coefficients in tau = x - x0 of beta((x0 + tau)/a), |x0| < a."""
    t0 = x0 / A
    c0, c1, c2 = 1 - t0 * t0, -2 * t0 / A, -1 / (A * A)  # 1 - t^2 = c0 + c1 tau + c2 tau^2
    f = [1 / c0]
    for k in range(1, n + 1):
        f.append(-(c1 * f[k - 1] + (c2 * f[k - 2] if k >= 2 else 0)) / c0)
    g = [1 - f[0]] + [-fk for fk in f[1:]]  # exponent 1 - 1/(1 - t^2)
    ex = [g[0].exp()]
    for k in range(1, n + 1):
        ex.append(sum((j * g[j] * ex[k - j] for j in range(1, k + 1)), arb(0)) / k)
    return ex


def rhs_coeffs(y: list[list[acb]], b: list[arb], lam: arb, s: arb, k: int) -> list[acb]:
    """(sum_j M_j y_(k-j)) for the augmented system; y[m] = Taylor coefficient m of the 9 components."""
    out = [acb(0)] * 9
    i = acb(0, 1)
    for j in range(k + 1):
        yy = y[k - j]
        bj = b[j]
        lj = lam if j == 0 else arb(0)
        q = s * bj / 2  # q_1 / 2
        pp = P_COEF["t"] * bj
        v1, v2, v3, l1, l2, l3, s1, s2, s3 = yy
        add = [
            v2 if j == 0 else acb(0),
            -q * v1 + (v3 if j == 0 else acb(0)),
            -i * (lj + pp) * v1 - q * v2,
            l2 if j == 0 else acb(0),
            -q * l1 + (l3 if j == 0 else acb(0)),
            -i * (lj + pp) * l1 - q * l2 - (i * v1 if j == 0 else acb(0)),
            s2 if j == 0 else acb(0),
            -q * s1 + (s3 if j == 0 else acb(0)) - bj / 2 * v1,
            -i * (lj + pp) * s1 - q * s2 - bj / 2 * v2,
        ]
        out = [o + a_ for o, a_ in zip(out, add, strict=True)]
    return out


def bound(z: acb | arb) -> float:
    """An upper bound for |z| as a float (rounded up generously)."""
    return float(abs(z).upper()) * (1 + 1e-12) + 1e-300


def taylor_step(y0: list[acb], x0: arb, hx: arb, radius: arb, kbound: arb, lam: arb, s: arb) -> list[acb]:
    """One Taylor step from x0 to x0 + hx (hx an exact ball), with the majorant bound for the tail."""
    assert 0 < hx < radius < A - abs(x0) and kbound * radius <= KR
    b = beta_series(x0, N_TERMS)
    ys = [y0]
    for k in range(N_TERMS):
        r = rhs_coeffs(ys, b, lam, s, k)
        ys.append([c / (k + 1) for c in r])
    hh = hx
    out = [acb(0)] * 9
    for k in range(N_TERMS, -1, -1):  # Horner
        out = [o * hh + c for o, c in zip(out, ys[k], strict=True)]
    # tail bound from the majorant
    # Majorize every coefficient by the integer-exponent series (1-t/R)^(-KR).
    # The successive ratios decrease, including when the actual K*R is below 1.
    u0 = max(abs(c).upper() for c in y0)
    rho = hx / radius
    term = u0 * comb(KR + N_TERMS, N_TERMS + 1) * rho ** (N_TERMS + 1)
    ratio = rho * (KR + N_TERMS + 1) / (N_TERMS + 2)
    assert ratio < 1
    tail = (term / (1 - ratio)).upper()
    return [c + acb(arb(0, tail), arb(0, tail)) for c in out]


def solve(lam: arb, s: arb, verbose: bool = False) -> list[acb]:
    """Enclosure of the 9 components at x = 0, for all (lam, s) in the given balls."""
    zeta = (acb(0, -1) * lam) ** (arb(1) / 3)  # principal root: Re > 0 for real lam
    dz = acb(0, -1) / (3 * zeta * zeta)
    x1 = -A + DELTA
    ex = (zeta * DELTA).exp()
    free = [ex, ex * zeta, ex * zeta * zeta]
    dfree = [dz * (DELTA * free[0]), dz * (DELTA * free[1] + ex), dz * (DELTA * free[2] + 2 * ex * zeta)]
    y = free + dfree + [acb(0)] * 3
    # Gronwall on [-a, x1]
    lam_b, s_b, zb, dzb = (abs(c).upper() for c in (lam, s, zeta, dz))
    tb = abs(P_COEF["t"]).upper()
    kfull = (lam_b + (s_b / 2 + tb + 0.5) * arb(1).exp() + 2).upper()
    t1 = x1 / A
    qbar = ((s_b / 2 + tb + 0.5) * (1 - 1 / (1 - t1 * t1)).exp()).upper()
    d = DELTA
    ytil = (zb*d).exp() * (1 + zb + zb**2 + dzb * (d * (1 + zb + zb**2) + 1 + 2 * zb))
    err = (qbar * ytil * d * (kfull*d).exp()).upper()
    y = [c + acb(arb(0, err), arb(0, err)) for c in y]
    if verbose:
        print(f"   [-a, -a + delta]: coefficients below {float(qbar):.1e}, Gronwall error {float(err):.1e}")
    x = x1
    steps = 0
    while True:
        dist = float((A + x).lower()) if float(x.mid()) < 0 else float((A - x).lower())
        radius = min(0.9 * dist, (KR - 1e-10) / float(kfull))
        h = RHO * radius
        last = float(x.mid()) + h >= 0
        hx = -x if last else arb(h)  # the last step ends exactly at 0
        assert float(hx.upper()) <= RHO * radius * 1.0001
        y = taylor_step(y, x, hx, arb(radius), kfull, lam, s)
        steps += 1
        x = x + hx
        if last:
            break
    assert x == 0, x  # exact: all step lengths are dyadic
    if verbose:
        print(f"   {steps} Taylor steps of {N_TERMS} terms; widest component at x = 0: {max(float(c.rad()) for c in y):.1e}")
    return y


def conditions(y: list[acb], s: arb) -> tuple[list[arb], list[list[arb]], acb]:
    v1, v2, v3, l1, l2, l3, s1, s2, s3 = y
    u0, u1, u2 = v1, v2, v3 - s * v1 / 2
    du = {"lam": (l1, l2, l3 - s * l1 / 2), "s": (s1, s2, s3 - s * s1 / 2 - v1 / 2)}
    f = [(u1 / u0).real, (u2 / u0).imag]
    jac = [[arb(0), arb(0)], [arb(0), arb(0)]]
    for col, key in enumerate(("lam", "s")):
        d0, d1, d2 = du[key]
        jac[0][col] = ((d1 * u0 - u1 * d0) / (u0 * u0)).real
        jac[1][col] = ((d2 * u0 - u2 * d0) / (u0 * u0)).imag
    return f, jac, u0


def inverse2(m: list[list[float]]) -> list[list[float]]:
    det = m[0][0] * m[1][1] - m[0][1] * m[1][0]
    return [[m[1][1] / det, -m[0][1] / det], [-m[1][0] / det, m[0][0] / det]]


def certify(lam: arb, s: arb, t: int) -> tuple[arb, arb]:
    P_COEF["t"] = arb(t)
    print(f"\n== p = {t} beta(x/a): Newton steps at points (ball arithmetic, midpoints)")
    for it in range(3):
        f, jac, _ = conditions(solve(lam, s), s)
        y = inverse2([[float(c.mid()) for c in row] for row in jac])
        dl = y[0][0] * float(f[0].mid()) + y[0][1] * float(f[1].mid())
        ds = y[1][0] * float(f[0].mid()) + y[1][1] * float(f[1].mid())
        lam, s = arb((lam - arb(dl)).mid()), arb((s - arb(ds)).mid())
        print(f"   {it}: |F| = {max(bound(c) for c in f):.1e}, lam = {lam.mid().str(16)}, s = {s.mid().str(16)}")
    # The displayed decimal centers in IV.2.2 define the exact boxes.
    # The Newton iterates locate them but are not used as proof centers.
    center = {2: ("-19.5957892927443", "36.0844744517989"),
              0: ("-17.7844363743995", "35.6870660321345")}[t]
    lam, s = map(arb, center)
    r = arb("1e-12")
    f_mid, jac_mid, _ = conditions(solve(lam, s, verbose=True), s)
    box_l, box_s = lam + arb(0, r), s + arb(0, r)
    _, jac_box, u0_box = conditions(solve(box_l, box_s), box_s)
    ymat = inverse2([[float(c.mid()) for c in row] for row in jac_mid])
    ya = [[arb(c) for c in row] for row in ymat]
    radius_vec = [arb(0, r), arb(0, r)]
    assert abs(ya[0][0]*ya[1][1] - ya[0][1]*ya[1][0]) > 0
    kraw = []
    for i in range(2):
        term = -(ya[i][0] * f_mid[0] + ya[i][1] * f_mid[1])
        for j in range(2):
            c = (arb(1) if i == j else arb(0)) - (ya[i][0] * jac_box[0][j] + ya[i][1] * jac_box[1][j])
            term += c * radius_vec[j]
        kraw.append(term)  # K(X) - midpoint
    print(f"   psi(0) on the box: |psi(0)| >= {float(abs(u0_box).lower()):.3e} (with psi = e^(zeta (x + a)) for x <= -a)")
    assert abs(u0_box) > arb("0.6" if t == 2 else "0.59")
    for name, kk in zip(("lam", "s"), kraw, strict=True):
        print(f"   Krawczyk: K(X) - mid in [{float(kk.lower()):.3e}, {float(kk.upper()):.3e}] for {name}; box radius {float(r):.0e}")
        assert abs(kk) < arb("1e-13") < r
    print(f"   CERTIFIED: exactly one (lam, s) with D(lam) = 0 in lam = {center[0]} +- {float(r):.0e},"
          f" s = {center[1]} +- {float(r):.0e}")
    return lam, s


def cross_check() -> None:
    """The enclosures against the floating-point solver of check_scattering.py, at a few points."""
    import check_scattering as cs
    worst = 0.0
    for lam, s, t in ((-5.0, 30.0, 2), (12.0, 10.0, 0), (-19.6, 36.08, 2)):
        P_COEF["t"] = arb(t)
        y = solve(arb(lam), arb(s))
        ref = cs.jet_at_zero(lam=lam, pot=cs.even_family(s=s, t=float(t)))  # jets (u, u', u'') from (1, zeta, zeta^2)
        mine = [complex(c.mid()) for c in (y[0], y[1], y[2] - arb(s) * y[0] / 2)]
        worst = max(worst, max(abs(a_ - b_) / abs(b_) for a_, b_ in zip(mine, ref, strict=True)))
        assert all(float(c.rad()) < 1e-12 for c in y[:3])
    print(f"== the enclosures agree with the floating-point solver of check_scattering.py to {worst:.1e} (relative)")
    assert worst < 1e-9


def main() -> None:
    cross_check()
    certify(arb("-19.5957892927"), arb("36.0844744518"), 2)
    certify(arb("-17.7844363744"), arb("35.6870660321"), 0)
    print("\nALL PASS: for p = 2 beta and for p = 0 there are s for which lam is an eigenvalue of H (for p = 0 also -lam)")


if __name__ == "__main__":
    main()
