"""Explicit high order witness for Section 15 of the oscillations paper."""

from check_zeta_jump import disk, jet, points, pole, table, track
from check_zeta_phase import X, alpha
from check_zeta_wiggles import moments
from flint import acb, arb, ctx
from flint import acb_series as S

if not __debug__:
    raise RuntimeError("Enable assertions")
a, b, u = X
_, _, vv, fw, _ = jet(a, b)
_, gv, _, gw, _ = jet(u - 1, b)
K = (-2 * u * gv * fw / (gw * vv)).sqrt() / 2
assert K.real > arb(".37")
ctx.prec = 180


def accurate(z, seed):
    w = acb(*seed)
    for _ in range(4):
        h, _, _, g, _ = jet(z - 1, w)
        w = (w - h / g).mid()
    return points(z, (w.real, w.imag))


left = accurate(a + 2, ("-0.40569593880372473", "-0.000014461268783877"))
mid = accurate(left[1][1][0] + 2, ("0.3424991538579336", "0.06945440679416388"))
right = accurate(a + 3, ("0.3427618602157103", "-0.06948181543254555"))


def extended(v, w):
    z = S([v + 8, 1])
    h = S.hypgeom([], [z], S([-w]))
    g = S.hypgeom([], [z + 1], S([-w])) / z
    for i in range(1, 8):
        h, g = (z - i) * h - w * g, h
    return h[0], h[1], -g[0]


for w, V in (left, mid, right):
    v = track(w, 4, limit=".85")
    _, p, _, q, _ = jet(v, w)
    V.append((v, -q / p))
    for k in (5, 6):
        v = acb(-k)
        for _ in range(6):
            h, hv, _ = extended(v, w)
            v = (v - h / hv).mid()
        rad = arb("1e-18")
        box = disk(v, rad)
        h, hv, _ = extended(v, w)
        _, g, t = extended(box, w)
        assert abs(box + k) < arb(".1")
        assert abs(h / hv) < rad / 2 and abs(1 - g / hv) < arb(".5")
        V.append((box, -t / g))
N = 54
T = moments(2, N)
# Improve the high moments by summing twenty angular sectors.
for s in range(11, N + 1):
    T[s] = arb(0)
for l in range(20):
    t = [arb(0), 1 / (4 * arb(l + 1))]
    for s in range(2, N + 1):
        t.append(sum(t[i] * t[s - i] for i in range(1, s)) / (l + s))
        if s >= 11:
            T[s] += (2 if l else 1) * t[s]
for s in range(11, N + 1):
    T[s] += arb(0).union(arb(19) ** (2 - 2 * s) / (4 * (s - 1)))
B = table(2, N, [pole(k, N) for k in range(1, N // 2 + 1)])
Y = {s: s * 4**s * T[s] for s in T}
C = {n: sum(row[s] * Y[s] for s in row) for n, row in B.items()}


def evaluate(path, second=None):
    w, V = path
    val = sum(y * w ** (s - 1) for s, y in Y.items())
    for k in range(2, 7):
        v, p = V[k - 1]
        z = v + k
        if k == 2 and second is not None:
            t = second
        else:
            assert abs(z) < arb(".05")
            t = sum(c * z ** (n - 1) for n, c in C.items()) + disk(0, arb(2) ** (3 - N))
        val -= 2 * p * t
    return (val + disk(0, arb("2e-13"))) / (2 * V[0][1])


JD = evaluate(left, evaluate(mid)) - evaluate(right)
print("JD", JD.str(20))
print("A", (JD * K).str(20), (JD * K).arg().str(20))
ctx.prec = 512
A = JD * K
# Direct interval verification. No assumption on rationality of alpha.
n = 10**32 + 528944866096479009
assert arb(".14") < abs(A) < arb(".15")
phase = A.arg() + arb.pi() / 2 - n * alpha * arb.pi()
phase -= 2 * arb.pi() * ((phase / (2 * arb.pi())).mid() + arb(".5")).floor()
assert arb("1.9e-11") < phase < arb("2.1e-11")
print(n, phase)
# Majorants used in the endpoint recursion.
assert 20 / arb(".09") * (arb(".001") * arb(".026") ** 3) ** 2 * arb(".82") ** 7 / (
    1 - arb(".026") ** 2
) < arb("2e-14")
assert 2 * arb(".8") * 55 * (4 / arb("5.78")) ** 53 * arb(".41") ** 54 < arb("1e-25")
print("Explicit phase passed")
