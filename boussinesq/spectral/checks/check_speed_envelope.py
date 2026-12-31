"""Check the proposed bound in notes/speed-envelope.md against Bloch theory.

Use exact constant and period-two extremizers and an interior point of
a period-three band. Sample other periods from the monodromy trace and
its energy derivative. A closed gap can have zero trace derivative, so
use interior energies only. Independently normalize a Bloch eigenvector
to unit current to check the exact remainder and two-step stability.
All potentials have unit hopping.
"""

import math

import numpy as np
import sympy as sp


def envelope(a: float) -> float:
    return math.sqrt(4 - a**2) if a <= math.sqrt(2) else 2 / a


def exact() -> None:
    e, x = sp.symbols("E x", real=True)
    u = sp.Symbol("u", positive=True)

    def discriminant(potential: tuple) -> sp.Expr:
        m = sp.eye(2)
        for v in potential:
            m = sp.Matrix([[e - v, -1], [1, 0]]) * m
        return sp.expand(sp.trace(m))

    assert discriminant((0,)) == e
    d = discriminant((-u, -2 / u))
    assert d.subs(e, 0) == 0
    assert sp.simplify(4 / d.diff(e).subs(e, 0) - 2 / ((u + 2 / u) / 2)) == 0
    assert discriminant((-x, 0, x)) == sp.expand(e**3 - (3 + x**2) * e)
    assert 1.5 < envelope(2 / 3) < 2
    # Deform one site in three copies of a two-site extremizer.
    d6 = discriminant((-1-x, -2, -1, -2, -1, -2))
    assert d6.subs(e, 0) == -2 * x and d6.diff(e).subs(e, 0) == -9 - x
    v6 = 12 * sp.sqrt(1-x**2) / (9+x)
    v3 = 6 / (3+x**2)
    assert sp.limit((4/v6 - (9+x)/3) / x**2, x, 0) == sp.Rational(3, 2)
    assert sp.limit((4/v3 - v3 - (2*x/3)**2/v3) / x**2, x, 0) == sp.Rational(10, 9)


def check_remainder(e, potential, top, bottom, speed, a) -> None:
    """Monodromy acts on (phi_0, phi_{-1}). Use either orientation of the current."""
    trace = top[:, 0] + bottom[:, 1]
    root = np.sqrt(4 - trace**2)
    phi = np.sqrt(abs(top[:, 1]) / root)
    prev = phi * ((trace + 1j * root) / 2 - top[:, 0]) / top[:, 1]
    weights, errors = [], []
    for value in potential:
        nxt = (e - value) * phi - prev
        weights.append(abs(phi)**2)
        errors.append((phi.conj() * (nxt - prev)).real**2 / weights[-1])
        phi, prev = nxt, phi
    g = np.array(weights)
    m = g.mean(axis=0)
    t = (1 / g).mean(axis=0)
    r = np.mean(errors, axis=0)
    second = np.mean((abs(e - potential[:, None]) * g - a / t)**2 / g, axis=0)
    assert np.allclose(speed * m, 1, atol=1e-8, rtol=1e-8)
    assert np.max(abs(4 * m - t - a**2 / t - r - second) / m) < 1e-7
    deficit = 4 / speed - np.where(speed >= a, speed + a**2 / speed, 2 * a)
    assert np.all(r <= deficit + 1e-7 * m)
    d = np.maximum(0, deficit)
    b = np.minimum(1, a / speed)
    defect = np.array(errors) + ((abs(e - potential[:, None])*g-b)**2
                                 + (1-b*b)*(1-speed*g)**2) / g
    assert np.max(abs(defect.mean(axis=0) - deficit) / m) < 1e-7
    scale = 2 + 2 * max(abs(potential))
    bound = (4 + 66 * scale) * np.sqrt(scale * d)
    change = np.roll(potential, 2) - potential
    assert np.all(np.sqrt(np.mean(change**2)) <= bound + 1e-8)
    # Pointwise inequality before taking expectations.
    rhs = ((scale + 2*np.sqrt(scale))*(defect**0.5 + np.roll(defect, 2, axis=0)**0.5)
           + 64*scale**1.5*np.roll(defect, 1, axis=0)**0.5)
    assert np.all(abs(change[:, None]) <= rhs + 1e-8)


def main() -> None:
    exact()
    rng = np.random.default_rng(20261218)
    tested = 0
    best = 0.0
    energies = np.linspace(-5, 5, 2001)
    for p in range(1, 10):
        for _ in range(16):
            potential = rng.uniform(-2, 2, p)
            # Propagate the two columns together, and differentiate the recurrence.
            top = np.tile([1.0, 0.0], (len(energies), 1))
            bottom = np.tile([0.0, 1.0], (len(energies), 1))
            dt, db = np.zeros_like(top), np.zeros_like(bottom)
            for value in potential:
                q = energies[:, None] - value
                dt, db = top + q * dt - db, dt
                top, bottom = q * top - bottom, top
            trace = top[:, 0] + bottom[:, 1]
            derivative = dt[:, 0] + db[:, 1]
            inside = abs(trace) < 2 - 1e-7
            if not inside.any():
                continue
            speed = p * np.sqrt(4 - trace[inside] ** 2) / abs(derivative[inside])
            a = abs(energies[inside, None] - potential).mean(axis=1)
            check_remainder(energies[inside], potential, top[inside], bottom[inside], speed, a)
            ratio = speed / np.array([envelope(x) for x in a])
            assert np.max(ratio) <= 1 + 1e-9
            tested += len(ratio)
            best = max(best, float(ratio.max()))
    assert tested > 10000 and abs(best - 1) < 1e-9
    print(f"{tested} interior points, max speed/bound {best:.12g}")
    print("ALL PASS")


if __name__ == "__main__":
    main()
