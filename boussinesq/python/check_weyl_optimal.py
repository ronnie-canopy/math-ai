"""Certify the two potential inequalities of notes/weyl-optimal.md.

Arb covers whole angle intervals, including the singular segment via its
Fourier formula. Check the signs independently with discrete products
away from the segment. Floating point is only used for diagnostics.
"""

import numpy as np
from flint import acb, arb, ctx


def potential(phi, rho, m):
    d = arb(3) / 20
    v = arb(3).sqrt() / 2
    c = acb(v, arb(1) / 2)
    beta = c.conjugate() ** 2
    y = acb(
        1 + d * (rho + 1 / rho) * phi.cos() / 2, d * (rho - 1 / rho) * phi.sin() / 2
    )
    z = c * y
    assert z.real > 0 and z.imag > 0

    def smooth(a):
        D = y - a
        b = a * d
        S = 1 - (b / D) ** 2
        assert S.real > 0
        H = D * (1 + S.sqrt()) / 2
        u = b / (2 * H)
        assert abs(u) < 1
        return m[0] * abs(H).log() - m[1] * u.real - m[2] * (u * u).real / 2

    direct = (
        m[0] * (d * rho / 2).log()
        - m[1] * phi.cos() / rho
        - m[2] * (2 * phi).cos() / (2 * rho**2)
    )
    return z.real, y.imag, direct + smooth(beta) - smooth(-1) - smooth(-beta)


def certify(m, rho, n=8192):
    assert m[0] > abs(m[1]) + abs(m[2])
    bounds = [1.0, 1.0]
    for i in range(n):
        phi = arb.pi() * arb(2 * i + 1, 1) / n
        x, _, U = potential(phi, arb(1), m)
        a = -(x + U)
        x, h, U = potential(phi, rho, m)
        b = x + U
        assert a > arb(1) / 2000 and b > arb(1) / 2000 and b - h > arb(1) / 2000, (
            i,
            a,
            b,
            b - h,
        )
        bounds[0] = min(bounds[0], float(a.lower()))
        bounds[1] = min(bounds[1], float(b.lower()), float((b - h).lower()))
    print("Segment and ellipse lower bounds (rounded)", bounds)
    flat = [arb(1), arb(0), arb(0)]
    x, _, U = potential(arb(0), arb(1), flat)
    X, _, V = potential(arb.pi(), rho, flat)
    assert U < 0 and V < 0 and -x / U > -X / V
    print("Incompatible flat mass thresholds", -x / U, -X / V)


def discrete(m, rho, n=512):
    r = float(rho)
    a, b, e = map(float, m)
    target = np.pi * (np.arange(n) + 0.5) / n
    theta = target.copy()
    for _ in range(10):
        theta -= (
            a * (theta - target) + b * np.sin(theta) + e * np.sin(2 * theta) / 2
        ) / (a + b * np.cos(theta) + e * np.cos(2 * theta))
    assert (
        np.max(
            abs(a * (theta - target) + b * np.sin(theta) + e * np.sin(2 * theta) / 2)
        )
        < 1e-14
    )
    c = np.exp(1j * np.pi / 6)
    nodes = c * (1 + 0.15 * np.cos(theta))
    nodes = np.r_[nodes, nodes.conjugate()]
    angles = np.linspace(0, 2 * np.pi, 257)
    w = r * np.exp(1j * angles)
    z = c * (1 + 0.075 * (w + 1 / w))[:, None]
    logs = np.log(abs((z - nodes) / (z + nodes.conjugate()))).sum(axis=1) * a / n
    error = max(
        abs(logs[i] - float(potential(arb(phi), rho, m)[2]))
        for i, phi in enumerate(angles)
    )
    assert error < 1e-12
    print("Discrete contour potential error", error)


def contact(x, m):
    """Value, x derivatives, and exterior radial derivative at rho=1."""
    d = arb(4) / 25
    v = arb(3).sqrt() / 2
    beta = acb(arb(1) / 2, -v)
    y = 1 + d * x

    def jet(a):
        F = y - a
        b = a * d
        H = F * (1 + (1 - (b / F) ** 2).sqrt()) / 2
        u = b / (2 * H)
        R = F - b * u
        assert abs(u) < 1
        N = m[0] + m[1] * u + m[2] * u * u
        J = m[0] * abs(H).log() - m[1] * u.real - m[2] * (u * u).real / 2
        return J, N / R, -(m[1] * u + 2 * m[2] * u * u + N * F / R) / (R * R)

    J, T, S = [
        p - q - r for p, q, r in zip(jet(beta), jet(-1), jet(-beta), strict=True)
    ]
    value = v * y + m[0] * (d / 2).log() - m[1] * x - m[2] * (2 * x * x - 1) / 2 + J
    slope = d * (v + T.real) - m[1] - 2 * m[2] * x
    curvature = d * d * S.real - 2 * m[2]
    return value, slope, curvature, T.imag


def obstruction():
    x = -arb(1) / 2
    e = arb(207) / 100000
    f, g = contact(x, [arb(0), arb(0), e])[:2]
    a, b = contact(x, [arb(1), arb(0), e])[:2]
    h, k = contact(x, [arb(0), arb(1), e])[:2]
    a, b, h, k = a - f, b - g, h - f, k - g
    det = a * k - h * b
    assert abs(det) > 0
    m = [(h * g - k * f) / det, (b * f - a * g) / det, e]
    assert m[0] > abs(m[1]) + e
    print("Contact weights", m)
    T_im = contact(x, m)[3]
    radial = (
        m[0]
        + m[1] * x
        + e * (2 * x * x - 1)
        - arb(4) / 25 * (1 - x * x).sqrt() * (arb(3) / 2 + T_im)
    )
    print("Contact derivative", radial)
    assert radial < -arb(1) / 10000
    n = 4096
    for i in range(n):
        t = arb(2 * i + 1 - n, 1) / n
        _, slope, curvature, _ = contact(t, m)
        if i < n // 8:
            assert slope < 0
        elif i >= n * 3 // 8:
            assert slope > 0
        else:
            assert curvature > 0


def main():
    with ctx.workprec(96):
        m = [arb(k) / 10000 for k in (2257, 1123, 23)]
        rho = arb(7) / 5
        certify(m, rho)
        discrete(m, rho)
        obstruction()
    print("ALL PASS")


if __name__ == "__main__":
    main()
