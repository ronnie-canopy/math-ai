"""Exact pinned shear orbits for period five and span [-5,1]. See notes/gemini-v3-review.md."""

from collections import defaultdict
from math import comb, factorial

from sympy import Integer, Matrix, eye, zeros


def returns(h, b, count=12):
    """Propagate paths on the infinite lattice, keeping the site, including winding."""
    n = h.rows
    paths = {0: 1}
    moments = []
    for _ in range(count):
        following = defaultdict(int)
        for site, weight in paths.items():
            i = site % n
            following[site+1] += weight
            for j in range(i-n, i+1):
                a = h[i, j] if j >= 0 else b[i, j+n]
                following[site+j-i] += weight*a
        paths = following
        moments.append(paths[0])
    return moments


def cyclic_check(n, r):
    """Check each pinned swap on a multi-site cycle at two exact Bloch parameters."""
    from math import gcd, prod

    h = gcd(n, r)
    data = {(j, k): (1 if k == 1 else 2+j+(r+k)**2)
            for j in range(n) for k in range(-r, 2)}

    def pencil(w):
        m = zeros(n)
        for (j, k), value in data.items():
            winding, col = divmod(j+k, n)
            m[j, col] += value*w**winding
        return m

    def products():
        return [prod(data[j, -r] for j in range(i, n, h)) for i in range(h)]

    for i in range(1, h-1):
        sites = list(range(i, n, h))
        mat = zeros(len(sites))
        for row, j in enumerate(sites):
            mat[row, row] += data[j+1, -r]
            mat[row, sites.index((j-r) % n)] -= data[j, -r]
        x = mat.inv()*Matrix([data[j, 1-r] for j in sites])
        shear = zeros(n)
        for j, value in zip(sites, x):
            assert value != 0
            shear[j+1, j] = 1/value
        before = products()
        after = []
        for w in (Integer(2), Integer(-3)):
            after.append((eye(n)-shear)*pencil(w)*(eye(n)+shear))
        original = data.copy()
        for j in sites:
            t, u = shear[j+1, j], shear[(j-r) % n+1, (j-r) % n]
            assert data[j+1, -r]*u == t*(data[j, -r]+data[j, 1-r]*u)
        for j, k in original:
            t = shear[j, j-1]
            v = (j+k) % n
            u = shear[(v+1) % n, v]
            data[j, k] += (u*original.get((j, k+1), 0)
                           - t*original.get(((j-1) % n, k+1), 0)
                           - t*u*original.get(((j-1) % n, k+2), 0))
        before[i], before[i+1] = before[i+1], before[i]
        assert products() == before
        assert after == [pencil(Integer(w)) for w in (2, -3)]
    print(f"period {n}, backward span {r}, cycle products swapped")


def main():
    for n_test, r_test in ((10, 5), (12, 8), (6, 9)):
        cyclic_check(n_test, r_test)
    n = 5
    b = Matrix([[2, 4, 1, 3, 7], [0, 3, 2, 5, 1], [0, 0, 5, 3, 8],
                [0, 0, 0, 7, 4], [0, 0, 0, 0, 11]])
    h = Matrix(n, n, lambda i, j: 2*i+j+1 if j <= i else int(j == i+1))
    corner = zeros(n)
    corner[-1, 0] = 1
    target = returns(h, b)
    seen = {}
    stack = [eye(n)]
    edges = 0
    while stack:
        s = stack.pop()
        inv = s.inv()
        u = inv*b*s
        order = tuple(u.diagonal())
        if order in seen:
            assert seen[order] == s
            continue
        seen[order] = s
        a = inv*h*s
        assert u.is_upper and order[0] == 2
        assert s.row(0) == eye(n).row(0) and s.col(0) == eye(n).col(0)
        assert inv*corner*s == corner
        assert all(a[i, j] == int(j == i+1) for i in range(n) for j in range(i+1, n))
        assert returns(a, u) == target
        for i in range(1, n-1):
            assert u[i, i+1] != 0
            step = eye(n)
            step[i+1, i] = (u[i+1, i+1]-u[i, i])/u[i, i+1]
            stack.append(s*step)
            edges += 1
    assert len(seen) == factorial(n-1) and edges == 72
    g = n*(n-1)//2
    assert comb(2*g, g) % len(seen) == 4
    print(f"{len(seen)} orders, {edges} swaps, {len(target)} exact return moments")
    print(f"{comb(2*g, g)} mod {len(seen)} = 4")
    print("ALL PASS")


if __name__ == "__main__":
    main()
