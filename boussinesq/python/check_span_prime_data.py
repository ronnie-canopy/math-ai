"""Verify span_prime.json with standard Python and no quotient construction.
Coefficients are low degree first. Check U'=U H' through degree r-1
in F_p[X]/f, where H_{b+1},...,H_{r-1} vanish and H_r=X.
"""
import json
from math import comb, isqrt
from pathlib import Path

P = 1000003


def remainder(a, f):
    out = [v % P for v in a]
    inv = pow(f[-1], -1, P)
    while len(out) >= len(f):
        c = out[-1]*inv % P
        start = len(out)-len(f)
        for j, y in enumerate(f):
            out[start+j] = (out[start+j]-c*y) % P
        out.pop()
    while out and not out[-1]:
        out.pop()
    return out


def verify(r, d, record):
    f, *coords = record
    size = comb(r, d)//r
    assert len(coords) == d-1 and len(f) == size+1 and f[-1] == 1 and f[0] % P
    a, b = f, [(i*w) % P for i, w in enumerate(f) if i]
    while b:
        a, b = b, remainder(a, b)
    assert len(a) == 1
    u = [[1], [1], *coords]+[[]]*(r-d)
    deriv = [[]]
    for i in range(1, r+1):
        row = [0]*(2*size)
        for j, w in enumerate(u[i]):
            row[j] = i*w
        for j in range(1, i):
            for k, v in enumerate(deriv[j]):
                for l, w in enumerate(u[i-j]):
                    row[k+l] -= v*w
        deriv.append(remainder(row, f))
    assert not any(deriv[r-d+1:r])
    assert deriv[r] == remainder([0, r], f)


def main():
    assert all(P % i for i in range(2, isqrt(P)+1))
    data = json.loads(Path(__file__).with_name("span_prime.json").read_text())
    for r in (3, 5, 7, 11, 13):
        assert len(data[str(r)]) == r-2
        for d in range(2, r):
            verify(r, d, data[str(r)][d-2])
    print("ALL PASS")


if __name__ == "__main__":
    main()
