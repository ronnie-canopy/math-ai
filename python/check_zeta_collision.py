"""Rigorous local collision using Acb interval arithmetic."""

from flint import acb, acb_mat, arb, ctx
from flint import acb_series as S


def jet(v, w):
    z = S([v + 5, 1])
    h = S.hypgeom([], [z], S([-w]))
    g = S.hypgeom([], [z + 1], S([-w])) / z
    for i in range(1, 5):
        h, g = (z - i) * h - w * g, h
    return h[0], h[1], 2 * h[2], -g[0], -g[1]


def system(a, b, u):
    f, v, vv, w, vw = jet(a, b)
    g, p, _, q, _ = jet(u - 1, b)
    return acb_mat([[f], [v], [g]]), acb_mat([[v, w, 0], [vv, vw, 0], [0, q, p]])


def certify():
    ctx.prec = 160
    ctx.cap = 3
    c = [
        acb("-2.69922827387028275", "-0.05417726598248455"),
        acb("-0.58100240230704450", "0.80991281410523453"),
        acb("-0.17775469274318748", "0.91073600575911171"),
    ]
    eps = arb(2) ** -47
    X = [z + acb(arb(0, eps), arb(0, eps)) for z in c]
    f, J = system(*c)
    R = J.inv()
    box = system(*X)[1]
    D = acb_mat([[int(i == j) for j in range(3)] for i in range(3)]) - R * box
    q = sum(abs(D[i, j]) for i in range(3) for j in range(3))
    r = sum(abs((R * f)[i, 0]) for i in range(3))
    print("residual, contraction", r, q)
    assert q < 1 and r + q * eps < eps
    for i, j in [(0, 1), (1, 0), (2, 2), (2, 1)]:
        assert abs(box[i, j]) > 0
    print("radius, phase/pi", abs(X[2]), X[2].arg() / arb.pi())
    return X


def disk(z, r):
    return z + acb(arb(0, r), arb(0, r))


def track(X, k):
    a, b, u = X
    end = 1 if k == 1 else 1 - 2**-32
    t = 0
    dt = 2**-7
    center = acb(-k)
    err = arb(0)
    steps = 0
    while t < end:
        _, v, *_ = jet(center, b * t)
        rad = 2**-6
        while True:
            while dt > end - t:
                dt *= 0.5
            assert dt > 2**-40 and rad > 2**-30
            assert t * 2**50 == int(t * 2**50) and dt * 2**50 == int(dt * 2**50)
            W = b * arb(t + dt / 2, dt / 2)
            D = disk(center, rad)
            _, _, vv, _, vw = jet(D, W)
            q = (abs(vv) * rad + abs(vw) * abs(b) * dt) / abs(v)
            if not q < arb("0.5"):
                rad /= 2
                continue
            if (
                abs(jet(center, b * t)[0]) + abs(jet(center, W)[3]) * abs(b) * dt
            ) / abs(v) + q * rad < rad:
                break
            dt /= 2
        assert err < rad
        t += dt
        z = center
        for _ in range(5):
            F, V, *_ = jet(z, b * t)
            z = (z - F / V).mid()
        err = abs(jet(z, b * t)[0] / v) / (1 - q)
        assert abs(z - center) + err < rad
        previous = center
        center = z
        dt *= 2
        steps += 1

    print(k, steps, center.str(10), err, flush=True)
    if k == 1:
        assert abs(u - 1 - previous) < rad  # also test in last disk
    else:
        assert abs(center - a) + err < 2**-13


def pair(X):
    a, b, _ = X
    r = 2**-13
    W = b * arb(1 - 2**-33, 2**-33)
    f, v, *_ = jet(a, W)
    h = jet(a, b)[2]
    e = abs(jet(disk(a, r), W)[2] - h)
    print("pair", abs(f) + abs(v) * r + e * r * r / 2, abs(h) * r * r / 2)
    assert abs(f) + abs(v) * r + e * r * r / 2 < abs(h) * r * r / 2

    def jac(v, w):
        _, p, q, h, j = jet(v, w)
        return acb_mat([[p, h], [q, j]])

    D = acb_mat([[1, 0], [0, 1]]) - jac(a, b).inv() * jac(disk(a, r), W)
    assert sum(abs(D[i, j]) for i in range(2) for j in range(2)) < 1


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    box = certify()
    pair(box)
    for k in (1, 2, 3):
        track(box, k)
