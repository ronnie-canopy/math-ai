"""Independent exact checks of Paper 0, 12.6–8, including two negative controls."""

import sympy as s
from sympy.utilities.iterables import partitions


def gaps(*gens):
    # Stop after min(gens) consecutive represented integers.
    seen = {0}
    for k in range(1, 1000):
        if any(k-g in seen for g in gens):
            seen.add(k)
        if all(k-j in seen for j in range(min(gens))):
            return set(range(k))-seen
    raise AssertionError("no conductor")


def main():
    assert gaps(3, 4) == {1, 2, 5} and gaps(3, 4, 5) == {1, 2}
    # Multiplication by y on 1,y,y² for y³-y=z⁴-z.
    z = s.Symbol("z")
    Y = s.Matrix([[0, 0, z**4-z], [1, 0, 1], [0, 1, 0]])
    e = s.eye(3)[:, 0]
    for A, index in [(Y, 1), (2*z*Y, 8*z**3)]:
        assert s.Matrix.hstack(e, A*e, A*A*e).det() == index
    assert Y.subs(z, 0).eigenvals() == {-1: 1, 0: 1, 1: 1}
    # Smooth genus two: v²=1+x⁵, marked point (0,1). Evaluate the
    # canonical pencil at the point and its first jet. No double zero.
    x = s.Symbol("x")
    forms = s.Matrix([1, x])/s.sqrt(1+x**5)
    assert forms.row_join(forms.diff(x)).subs(x, 0).det() == 1
    # Check both directions of beta-set invariance independently.
    count = 0
    for n in range(1, 15):
        for parts in partitions(n):
            lam = sorted([j for j, m in parts.items() for _ in range(m)], reverse=True)
            S = {a+len(lam)-1-i for i, a in enumerate(lam)}
            hooks = {a-j+sum(b > j for b in lam[i+1:]) for i, a in enumerate(lam) for j in range(a)}
            for h in range(2, 9):
                assert all(b < h or b-h in S for b in S) == all(k % h != 0 for k in hooks)
                count += 1
    print("delta 3, relative length 1, index 1 vs 8z³, canonical jets rank 2,", count, "core tests")
    print("ALL PASS")


if __name__ == "__main__":
    main()
