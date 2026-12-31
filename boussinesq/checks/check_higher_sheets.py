"""Orders 4 and 5, notes/higher-sheets.md. Exact algebra only.

Check cyclic sums (including free leading terms), signed quartic ambiguity,
the odd inverse with a bounded jet, two real genus-two Dubrovin flows at
one initial point, critical values, and pair orbits. All coefficients are
exact. The monodromy and the global operator arguments are proofs in the note.
"""
from itertools import combinations, permutations, product

import sympy as sp
from check_green_field import recover
from flint import ctx, fmpq, fmpq_series

y, z, w, s = sp.symbols("y z w s")


def cyclic_checks():
    for p in range(3, 17):
        eye = sp.eye(p)
        shift = eye[1:, :].col_join(eye[:1, :])
        for q in {p//2, (p+1)//2}:
            sums = sum((shift**j for j in range(q)), sp.zeros(p))
            if p % 2:
                assert sums.rank() == p
            else:
                assert p-sums.rank() == q-1
        # At infinity the physical leading coefficient sums are sums of roots of unity.
        cycl = sp.cyclotomic_poly(p, y)
        pairs = {sp.rem(y**i+y**j, cycl, y) for i, j in combinations(range(p), 2)}
        if p == 5:
            assert len(pairs) == 10
            assert -(shift+shift**3)*(eye+shift) == eye-sp.ones(p)
        if p == 4:
            assert len(pairs) == 5  # the two opposite pairs both sum to zero
            assert (eye+shift)*sp.Matrix([1, -1, 1, -1]) == sp.zeros(4, 1)
        for offset in (0, 1):
            intervals = 3 if p % 2 else 4
            for j in range(offset, offset+intervals-2):
                if p % 2 or j % 2:
                    a = next(i for i in range(p) if (2*i+j+1) % p == 0)
                    triangle = [(a+step) % p for step in (-1, 0, 1)]
                    assert {(-b-c) % p for b, c in combinations(triangle, 2)} == {
                        (j+k) % p for k in range(3)}


def quartic():
    u = y-sp.Rational(9, 2)
    curve = sp.expand(u*(u+6)**3 + 343*u**2 - sp.Rational(7, 100) + 21*u*(u+6)*z - z**3)
    assert curve.coeff(y, 3) == 0 and curve.coeff(y, 1) == -63*z-3114
    d = sp.Poly(sp.discriminant(curve, y), z)
    assert d.degree() == 9 and d.is_sqf
    # A trace-free quartet with six different sums. All choices of signs
    # and order for complementary pair representatives give the same two sets.
    f = (-7, -2, 3, 6)
    a = [f[0]+v for v in f[1:]]
    answers = set()
    for perm in permutations(a):
        for sign in product((-1, 1), repeat=3):
            triple = [v*t for v, t in zip(perm, sign, strict=True)]
            h = sum(triple)//2
            answers.add(tuple(sorted([h, *(v-h for v in triple)])))
    assert answers == {f, tuple(sorted(-v for v in f))}


def check_flow(r, mu):
    # F_x and F_xx directly from the two Dubrovin velocities at a gap point.
    assert all(r.subs(y, a) < 0 for a in mu)
    vel = [2*sp.sqrt(-r.subs(y, a))/(a-mu[1-i]) for i, a in enumerate(mu)]
    acc = [vel[i]*(sp.diff(r, y).subs(y, a)*vel[i]/(2*r.subs(y, a))
                   - (vel[i]-vel[1-i])/(a-mu[1-i])) for i, a in enumerate(mu)]
    f = (y-mu[0])*(y-mu[1])
    fx = -sum(vel[i]*(y-mu[1-i]) for i in range(2))
    fxx = 2*vel[0]*vel[1]-sum(acc[i]*(y-mu[1-i]) for i in range(2))
    v = -2*sum(mu)  # no quartic term in either quintic
    assert sp.expand((y-v)*f**2 + f*fxx/2 - fx**2/4-r) == 0
    return f


def recover_quintic(r, f):
    # z=t^-5, y=t^-2 Y, w=f(y)/r'(y); the quintic has no even powers.
    a, b = int(r.coeff(y, 3)), int(r.coeff(y, 1))
    ctx.cap = 81
    t = fmpq_series([0, 1])
    root = fmpq_series([1])
    for _ in range(7):
        den = 5*root**4+3*a*t**4*root**2+b*t**8
        root -= (root**5+a*t**4*root**3+b*t**8*root-1)/den
    assert not (root**5+a*t**4*root**3+b*t**8*root-1).coeffs()
    c, d = [str(sp.expand(f).coeff(y, j)) for j in (1, 0)]
    den = 5*root**4+3*a*t**4*root**2+b*t**8
    branch = t**4*(root**2+fmpq(c)*t**2*root+fmpq(d)*t**4)/den
    assert 5*branch[4] == 1
    # Invert consecutive sums coefficientwise in Q[s]/Phi_5, using only degrees <=76.
    jet = []
    for k in range(77):
        g = sp.Rational(str(branch[k])) * (1+s**(k % 5))
        rec = sp.rem(-g*(s**(k % 5)+s**((3*k) % 5)), sp.cyclotomic_poly(5, s), s)
        assert rec == sp.Rational(str(branch[k]))
        jet.append(fmpq(str(rec)))
    h = fmpq_series(jet)
    result = sp.Poly(sp.resultant(r-z**2, sp.diff(r, y)*w-f, y), w)
    assert result.nth(4) == 0
    # Newton identities on the five rotations, then rational interpolation.
    traces = [None]
    coeff = [fmpq_series([1])]
    for j in range(1, 6):
        power = h**j
        traces.append(fmpq_series([5*power[k] if k % 5 == 0 else 0 for k in range(81)]))
        coeff.append(-sum(coeff[j-i]*traces[i] for i in range(1, j+1))/j)
        data = [sp.Rational(str(coeff[j][5*i])) for i in range(17)]
        assert sp.cancel(recover(data, 8)*result.LC()-result.nth(5-j)) == 0


def plot_orbits():
    """Regenerate the two quintics and one physical pair orbit per group."""
    from pathlib import Path

    import matplotlib.pyplot as plt
    import numpy as np

    ink, grey = "#162a3c", "#596b77"
    fig, panels = plt.subplots(2, 2, figsize=(9, 5.4), width_ratios=[2.5, 1])
    fig.subplots_adjust(left=.06, right=.96, top=.89, bottom=.08, wspace=.15, hspace=.47)
    for (ax, orbit), c, group, color in zip(panels, (4, 5), ("S₅", "D₅"), ("#305ab2", "#007565"), strict=True):
        x = np.linspace(-2.12, 2.12, 500)
        r = np.poly1d([1, 0, -5, 0, c, 0])
        critical = np.sort(r.deriv().r)
        ax.axhline(0, color="#bdc6cf", lw=.9)
        for a, b in ((0, 2), (1, 3)):
            for h in np.unique(r(critical[[a, b]]).round(9)):
                ax.hlines(h, critical[a], critical[b], color=color, ls=":", lw=1)
        ax.plot(x, r(x), color=ink, lw=2)
        ax.scatter(critical, r(critical), s=35, c=color, zorder=3)
        ax.set(xlim=(-2.14, 2.14), ylim=(-4.6, 4.6), yticks=[-2, 0, 2], xticks=range(-2, 3))
        ax.tick_params(length=0, colors=grey, labelsize=9)
        for spine in ax.spines.values():
            spine.set_visible(False)
        ax.set_title(f"R(η) = η⁵ − 5η³ + {c}η", loc="left", color=ink, fontsize=13)
        theta = np.pi/2 - 2*np.pi*np.arange(5)/5
        for i, j in combinations(range(5), 2):
            if c == 4 or j-i in (1, 4):
                orbit.plot(np.cos(theta[[i, j]]), np.sin(theta[[i, j]]), color=color, lw=1.7)
        orbit.scatter(np.cos(theta), np.sin(theta), s=55, color=color, zorder=3)
        orbit.axis("off")
        orbit.set_aspect("equal")
        orbit.set(xlim=(-1.15, 1.15), ylim=(-1, 1.2))
        orbit.set_title(f"{group}  ·  {10 if c == 4 else 5} pairs", color=color, fontsize=13)
    fig.savefig(Path(__file__).resolve().parents[1]/"notes/quintic-orbits.png", dpi=150)
    plt.close(fig)


def main():
    cyclic_checks()
    quartic()
    d5 = y**5-5*y**3+5*y
    s5 = y**5-5*y**3+4*y
    assert sp.expand(d5.subs(y, s+1/s) - s**5 - s**-5) == 0
    for r, expected in [(d5, 5), (s5, 10)]:
        assert sp.Poly(r, y).count_roots() == 5
        disc = sp.Poly(sp.discriminant(r-z**2, y), z)
        assert disc.is_sqf == (expected == 10)
        if expected == 5:
            assert disc.as_expr() == sp.expand(3125*(z**4-4)**2)
            group = [tuple((a*k+b) % 5 for k in range(5)) for a in (-1, 1) for b in range(5)]
        else:
            group = list(permutations(range(5)))
        assert len({frozenset(g[:2]) for g in group}) == expected
        mu = [sp.Rational(-3, 4), sp.Rational(3, 2)]
        f = check_flow(r, mu)
        # Monic coordinates for B and -L are z and y=-eta.
        recover_quintic(r, f.subs(y, -y))
        print(f"{r}: pair orbit {expected}, exact recovery through t^76")
    print("ALL PASS")


if __name__ == "__main__":
    import sys

    main()
    if "--figure" in sys.argv:
        plot_orbits()
