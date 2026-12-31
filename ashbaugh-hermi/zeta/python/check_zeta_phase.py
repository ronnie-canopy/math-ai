"""Jump phase separation for dilation and mode 99. See notes/zeta-phase.md."""

from fractions import Fraction

from check_zeta_collision import certify, system
from check_zeta_jump import arb, disk, jet, pole, run, table, track
from check_zeta_wiggles import moments
from flint import acb_mat, ctx

if not __debug__:
    raise RuntimeError("Enable assertions")
N = 40
data = run()
for w, V in data:
    v = track(w, 4, limit=".85")
    _, p, _, q, _ = jet(v, w)
    V.append((v, -q / p))
B = table(2, N, [pole(k, N) for k in range(1, N // 2 + 1)])


def jump(s):
    def small(z):
        assert abs(z) < arb(".05")
        return sum(B[n][s] * z ** (n - 1) for n in range(s, N + 1)) + disk(
            0, arb(2) ** (1 - N) * arb(".12") ** (s - 2)
        )

    def evaluate(path, second=None):
        w, V = path
        value = w ** (s - 1)
        for j in (2, 3, 4):
            v, p = V[j - 1]
            value -= 2 * p * (second if j == 2 and second is not None else small(v + j))
        return (value + disk(0, arb("1e-7") * arb(".12") ** (s - 2))) / (2 * V[0][1])

    left, mid, right = data
    return evaluate(left, evaluate(mid)) - evaluate(right)


T = moments(2, N)
J = {s: jump(s) for s in range(2, N + 1)}
D = sum(s * 4**s * T[s] * J[s] for s in J)
for i, (_, V) in enumerate(data):
    d1, d2, d3, d4 = [abs(t) for _, t in V]
    assert d1 > (7 if i == 0 else arb(".75"))
    assert d2 < (8 if i == 0 else arb(".25"))
    assert d3 < arb(".1") and d4 < arb(".01")
# The tail estimate covers both D and the two larger weighted sums.
tail = 2 * 41**2 * 4**41 * arb(".05") / arb("5.78") ** 38 * 10 * arb(".41") ** 39
assert tail < arb("1e-14")
D += disk(0, tail)
assert abs(D) > arb(".37")
assert arb("-.02570") < D.real < arb("-.02568")
assert arb(".37576") < D.imag < arb(".37579")
lead = 8 * (J[2] / D).imag
bound = sum(
    s**2 * 4**s * T[s - 1] * abs((J[s] / D).imag) for s in range(3, N + 1)
) + tail / abs(D)
norm = sum(
    s**2 * 4**s * T[s - 1] * abs(J[s] / D) for s in range(3, N + 1)
) + tail / abs(D)
print("D, lead, bound, norm", D, lead, bound, norm)
assert arb(".00022") > lead > arb(".0002") and bound < arb(".00130") and norm < 9
assert abs(J[2] / D) < arb(".5")
assert sum(1 / arb(i) for i in range(1, 102)) > arb("5.18")
# Sharpen the collision inside the original uniqueness box.
c = certify()
ctx.prec = 512
z = [v.mid() for v in c]
for i in range(4):
    f, m = system(*z)
    dz = m.inv() * f
    z = [(v - dz[j, 0]).mid() for j, v in enumerate(z)]
r = arb(2) ** -390
X = [disk(v, r) for v in z]
assert all(v.contains(w) for v, w in zip(c, X))
f, m = system(*z)
L = m.inv()
E = acb_mat([[int(i == j) for j in range(3)] for i in range(3)]) - L * system(*X)[1]
assert sum(abs(E[i, j]) for i in range(3) for j in range(3)) < arb(".5")
assert sum(abs((L * f)[i, 0]) for i in range(3)) < r / 2
alpha = X[2].arg() / arb.pi()
a = Fraction(5613554266451744911610351976373697044769516, 10**43).limit_denominator(
    10**18
)
assert a.denominator > 10**12
assert abs(alpha * a.denominator - a.numerator) < arb("1e-12")
print("Rotation witness", a)
