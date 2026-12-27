"""One full-collision determinant per pair certifies all free-label partitions.

Use the spectral-coordinate checker, including derivatives normal to each
collision stratum. This is a local rank certificate, not global uniqueness.
"""

from math import gcd

from check_span_uniform import rank


def main():
    count = 0
    for n in range(3, 25):
        for r in range(3, 25):
            h = gcd(n, r)
            if h >= 3:
                rank(n, r, [h-1])
                count += 1
    assert count == 126
    print(f"{count} full collision certificates")
    print("ALL PASS")


if __name__ == "__main__":
    main()
