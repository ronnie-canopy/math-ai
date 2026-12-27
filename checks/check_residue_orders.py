"""Paper 0, after 7.4. Exact variable-coefficient residue test.

Compare the Bell and adjoint recursion with truncated pseudodifferential
multiplication. Check triangular recovery independently by offsetting the
new coefficient by one. Include the final computed index in the loop.
"""
import sympy as sp
from check_higher_order import residues, rf_series, x


def main():
    for p in (2, 3, 5, 6, 7):
        u = [sp.Integer(j+1)*x**2+(j-p)*x+(-1)**j for j in range(p-1)]+[0, 1]
        n = 8
        _, k = rf_series(u, p, n+1)
        r = residues(u, p, n)
        for s in range(1, n+1):
            assert sp.expand(k[s+1]-r[s]) == 0
            if s % p == 0:
                assert k[s+1] == 0
            if s < p:
                v = u.copy()
                v[p-s-1] += 1
                _, other = rf_series(v, p, s+1)
                assert other[:s+1] == k[:s+1]
                assert sp.expand(other[s+1]-k[s+1]) == sp.Rational(s, p)
        print(f"order {p} through s={n}")
    print("ALL PASS")


if __name__ == "__main__":
    main()
