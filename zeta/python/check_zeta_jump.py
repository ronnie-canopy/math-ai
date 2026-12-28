"""Noncancellation of the first inverse columns under the large-radius hypothesis."""

from check_zeta_collision import certify, disk, jet, pair
from check_zeta_inverse import pole, table
from flint import acb, arb


def track(b, k, end=1, limit="0.93"):
    t = 0
    dt = 2**-7
    center = acb(-k)
    err = arb(0)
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
            if not q < arb("0.5") or not abs(center + k) + rad < arb(limit):
                rad /= 2
                continue
            if (
                abs(jet(center, b * t)[0]) + abs(jet(center, W)[3]) * abs(b) * dt
            ) / abs(v) + q * rad < rad:
                break
            dt /= 2
        assert abs(center + k) + rad < arb(limit)
        assert err < rad
        t += dt
        z = center
        for _ in range(5):
            F, V, *_ = jet(z, b * t)
            z = (z - F / V).mid()
        err = abs(jet(z, b * t)[0] / v) / (1 - q)
        assert abs(z - center) + err < rad
        center = z
        dt *= 2

    return disk(center, err)


def argument(z, seed):
    w = acb(*seed)
    r = arb("1e-9")
    f, _, _, g, _ = jet(z - 1, w)
    q = abs(1 - jet(z - 1, disk(w, r))[3] / g)
    assert q < 1 and abs(f / g) + q * r < r
    return disk(w, abs(f / g) / (1 - q))


def points(z, seed):
    w = argument(z, seed)
    assert abs(w) < arb(".41")
    v = [track(w, k, limit="0.85") for k in (1, 2, 3)]
    print("args", w.str(10), [(v[i] + i + 1).str(10) for i in range(3)])
    assert (v[0] + 1 - z).contains(0)
    assert abs(v[0] - (z - 1)) < arb("1e-6")
    assert abs(jet(disk(z - 1, arb("1e-6")), w)[1]) > 0
    V = []
    for root in v:
        _, p, _, q, _ = jet(root, w)
        V.append((root, -q / p))
    return w, V


def run():
    a, b, _u = box = certify()
    pair(box)
    assert abs(b) < 1
    for k in (1, 2, 3):
        track(b, k, 1 if k == 1 else 1 - 2**-32)
    left = points(a + 2, ("-0.40569593880372473", "-0.000014461268783877"))
    mid = points(left[1][1][0] + 2, ("0.3424991538579336", "0.06945440679416388"))
    right = points(a + 3, ("0.3427618602157103", "-0.06948181543254555"))
    return left, mid, right


def jumps(data):
    N = 26
    roots = [pole(k, N) for k in range(1, N // 2 + 1)]
    for d in (2, 3, 4):
        s = 2 if d < 4 else 3
        B = table(d, N, roots)

        def mult(v, d=d):
            return (2, 2 * v, v * v)[d - 2]

        def small(z, B=B, s=s):
            assert abs(z) < arb(".05")
            return sum(B[n][s] * z ** (n - 1) for n in range(s, N + 1)) + disk(
                0, arb(2) ** (1 - N)
            )

        def evaluate(path, second=None, mult=mult, small=small, s=s):
            w, V = path
            value = w ** (s - 1)
            for j in (2, 3):
                v, p = V[j - 1]
                arg = second if j == 2 and second is not None else small(v + j)
                value -= p * mult(v) * arg
            v, p = V[0]
            return (value + disk(0, arb(".003"))) / (p * mult(v))

        left, mid, right = data
        jump = evaluate(left, evaluate(mid)) - evaluate(right)
        print(d, jump.str(6))
        assert abs(jump.imag) > arb("0.1")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    jumps(run())
