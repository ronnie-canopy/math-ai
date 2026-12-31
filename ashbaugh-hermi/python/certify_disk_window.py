"""Disk Riesz second variation. SciPy supplies guesses only. All tests use Arb."""

from flint import arb, ctx
from scipy.special import jn_zeros
from check_riesz_threshold import verify

ctx.prec = 160
if not __debug__:
    raise RuntimeError("Enable assertions")
K = 60


def same_sign(m, l, r):
    # No unseen roots between brackets. Mesh below the spacing bound.
    assert r > l
    last = l.bessel_j(m)
    while l < r:
        u = min(l + 2, r)
        assert u - l < arb("2.5")
        value = u.bessel_j(m)
        assert last * value > 0
        l, last = u, value
    assert l == r


def spectrum():
    modes = []
    for m in range(K):
        prev = arb(max(m, 2 if m == 0 else 1))
        for guess in jn_zeros(m, K):
            if guess >= K:
                break
            mid = arb(float(guess))
            eps = arb(2) ** -38
            lo, hi = mid - eps, mid + eps
            assert hi < K and lo > prev and hi - lo < 1
            same_sign(m, prev, lo)
            assert lo.bessel_j(m) * hi.bessel_j(m) < 0
            modes.append((lo.union(hi), m))
            prev = hi
        same_sign(m, prev, arb(K))
    modes.sort(key=lambda item: float(item[0]))
    assert all(k < h for (k, _), (h, _) in zip(modes, modes[1:]))
    return modes


def shifts(k, m):
    # k J'_q / J_q, regularized resonant value 1.
    def ratio(q):
        if q == m:
            return arb(1)
        return q - k * k.bessel_j(q + 1) / k.bessel_j(q)

    values = [ratio(q) for q in range(m + 2 * K + 1)]
    return [
        (1 + int(m > 0)) * k * k * (1 + (values[m + n] + values[abs(m - n)]) / 2)
        for n in range(2, 2 * K + 1)
    ]


def quadratic(modes):
    A = [arb(0) for _ in range(2 * K - 1)]
    B = A.copy()
    levels = [k * k for k, m in modes] + [arb(K * K)]
    ell = []
    for i, (k, m) in enumerate(modes):
        x = levels[i]
        row = shifts(k, m)
        explicit = (
            x * x / 2 - x
            if m == 0
            else (x * x / 4 if m == 1 else -2 * x - x * x / (m * m - 1))
        )
        assert row[0].overlaps(explicit), (m, x, row[0], explicit)
        ell.append((x, explicit, m == 1))
        for j, b in enumerate(row):
            if j == 0:
                continue
            A[j] += b * x + (x * x if j + 2 == 2 * m else 0)
            B[j] += b
            assert A[j] - levels[i + 1] * B[j] < 0, (
                i,
                m,
                j + 2,
                "right",
                A[j] - levels[i + 1] * B[j],
            )
            if i:
                assert A[j] - x * B[j] < 0, (i, m, j + 2, "left", A[j] - x * B[j])
    return ell


def window(ell):
    t = arb("0.3372316 +/- 0.0000001")
    assert t.contains(arb("0.3372315")) and t.contains(arb("0.3372317"))

    def bound(i, lo, hi, depth=0, starts_at_level=True):
        # Affine majorant evaluated at both ends.
        left = right = arb(0)
        for j in range(i + 1):
            x, b, split = ell[j]
            l = lo - x
            if j == i and starts_at_level:
                l = arb(0)
            h = hi - x
            assert l >= 0 and h > 0
            if b < 0:
                left -= b * l ** (1 + t)
                right -= b * h ** (1 + t)
            else:
                assert b > 0
                mid = (l + h) / 2
                scale = mid**t
                val = -b * mid * scale
                slope = -b * (1 + t) * scale
                if split:
                    gain = (1 + t) * x * x * scale
                    val += gain
                    slope += t * gain / mid
                left += val + slope * (l - mid)
                right += val + slope * (h - mid)
        if left < 0 and right < 0:
            return 1
        assert depth < 15, (i, lo, hi, left, right)
        center = (lo + hi) / 2
        return bound(i, lo, center, depth + 1, starts_at_level) + bound(
            i, center, hi, depth + 1, False
        )

    ends = [x for x, _, _ in ell] + [arb(K * K)]
    bins = [bound(i, ends[i], ends[i + 1]) for i in range(2, len(ell))]
    print(sum(bins), "pieces", max(bins), "max per gap")


if __name__ == "__main__":
    modes = spectrum()
    print(len(modes), "levels", flush=True)
    assert len(modes) == 445 and [m for k, m in modes[:3]] == [0, 1, 2]
    a, b, c = [k * k for k, m in modes[:3]]
    assert 5 < a < 6 and 14 < b < 15 and c > 26
    ell = quadratic(modes)
    print("quadratic passed")

    verify()
    window(ell)
