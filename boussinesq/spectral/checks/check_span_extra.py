"""Additional finite field certificates beyond the small full-collision grid."""
from math import gcd

from check_span_large import kernel
from check_span_uniform import rank


def main():
    kernel(17, 52)
    for n, r in ((25, 25), (30, 10), (25, 30)):
        rank(n, r, [gcd(n, r)-1])
    print("ALL PASS")


if __name__ == "__main__":
    main()
