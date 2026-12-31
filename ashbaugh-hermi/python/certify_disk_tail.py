"""Arb endpoint test for the disk's second Fourier mode. Run without -O."""

import certify_disk_window as disk
from flint import arb, ctx

ctx.prec = 800


def check(K=400):
    old = disk.K
    try:
        disk.K = K
        modes = disk.spectrum()
    finally:
        disk.K = old
    levels = [k * k for k, m in modes] + [arb(K * K)]
    A = B = positive = negative = arb(0)
    W = moment = arb(0)
    n1 = 0
    residuals = []
    C = (arb.const_euler() - arb(2).log()) / 2 - arb(1) / 4
    last = 0
    for i, (k, m) in enumerate(modes):
        x, y = levels[i : i + 2]
        b = (
            x * x / 2 - x
            if m == 0
            else (x * x / 4 if m == 1 else -2 * x - x * x / (m * m - 1))
        )
        weight = (
            arb(1) / 2 if m == 0 else (arb(1) / 4 if m == 1 else -arb(1) / (m * m - 1))
        )
        W += weight
        moment += weight * x
        n1 += int(m == 1)
        if 320**2 <= x < 153600:
            D = x * W - moment - n1
            residuals.append((D - x * x.log() / 4 - C * x) / k + arb(1) / 2)
        A += b * x + (x * x if m == 1 else 0)
        B += b
        u, v = A - x * B, A - y * B
        if x < 300:
            last = i
            positive += (y - x) * max(arb(0), u.upper(), v.upper())
        else:
            assert x > 300 and u < 0 and v < 0, (x, u, v)
            if y < 400:
                negative -= (y - x) * max(u.upper(), v.upper())
        if y > 3600:
            assert u + x * x * x.sqrt() / 40 < 0 and v + y * y * y.sqrt() / 40 < 0, (
                x,
                u,
                v,
            )
    assert levels[last + 1] < 400 and positive < 130000 and negative > 15000000
    print(len(modes), "levels, cutoff", K * K)
    print("split", levels[last + 1], "early upper", positive, "later saving", negative)
    if residuals:
        assert all(-arb("0.0181") < v < arb("0.0120") for v in residuals)
        print(
            "residual range",
            min(float(v) for v in residuals),
            max(float(v) for v in residuals),
        )
    print("PASS")


if __name__ == "__main__":
    check()
