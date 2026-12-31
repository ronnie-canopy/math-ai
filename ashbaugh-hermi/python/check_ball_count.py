"""Floating-point test of the logarithmic term for the ball count in notes/ball-airy-referee.md.

log N(dE) should equal d h(a) - alpha u (2dc)^(1/3) + ((uc - 1)/2) log d + O(1). The O(1) part
oscillates because the angular degree is an integer, so it is averaged over nearby dimensions.
"""
from concurrent.futures import ProcessPoolExecutor

import numpy as np
from check_ball_airy import ALPHA, K, log_count


def remainder(item):
    a, d = item
    c, u = 2 * a + 1, np.log1p(1 / a) / 2
    h = (1 + a) * np.log1p(a) - a * np.log(a)
    value = log_count(d, d * K * c * c / 2)
    return value - d * h + ALPHA * u * (2 * d * c)**(1 / 3) - (u * c - 1) / 2 * np.log(d)


if __name__ == "__main__":
    dims = [400 * 4**i for i in range(6)]
    with ProcessPoolExecutor(6) as pool:
        for a in (0.1, 0.5, 2.0):
            mean = []
            for d in dims:
                near = [d + 2 * i * max(1, d // 800) for i in range(20)]
                mean.append(np.mean(list(pool.map(remainder, [(a, n) for n in near]))))
            slope = np.diff(mean) / np.log(4)
            print(f"a={a}: mean remainder", np.round(mean, 3), "change per unit of log d", np.round(slope, 3))
            assert abs(slope[-1]) < 0.15
    print("PASS")
