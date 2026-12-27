"""Test ORIGINAL YV center positions after proposing triangular labels.
Only the proposal uses floats. Every lattice edge is checked in ball arithmetic.
"""
from itertools import combinations
from math import isqrt

from check_little_rows import orders
from flint import acb, arb, ctx


def mesh(n, q):
    roots = q.complex_roots()
    assert len(roots) == q.degree() and all(m == 1 for _, m in roots)
    z = [r for r, _ in roots]
    w = acb(-1, arb(3).sqrt())/2
    axes = (acb(1), w.conjugate(), w)
    scale = arb(n).root(3)
    hints = [complex(r+r.conjugate()**2/(25*scale**2)) for r in z]
    labels = [[] for _ in z]
    for axis in axes:
        direction = complex(axis).conjugate()
        order = sorted(range(len(z)), key=lambda i: -(hints[i]*direction).real)
        for j, i in enumerate(order):
            labels[i].append(n-1-(isqrt(8*j+1)-1)//2)
    grid = {tuple(t): r for t, r in zip(labels, z, strict=True)}
    assert len(grid) == len(z) and all(sum(t) == n-1 for t in grid)
    edges = 0
    for t, r in grid.items():
        for i, j in combinations(range(3), 2):
            if t[j] == 0:
                continue
            u = list(t)
            u[i] += 1
            u[j] -= 1
            ratio = (grid[tuple(u)]-r)*scale/(axes[i]-axes[j])
            assert ratio.real > arb(9)/5
            assert abs(ratio) < arb(7)/2
            assert 6*abs(ratio.imag) < ratio.real
            edges += 1
    assert edges == 3*n*(n-1)//2
    return edges


def main():
    ctx.prec = 96
    print(sum(mesh(n, q) for n, q in orders(40)), "edges verified")
    print("ALL PASS")


if __name__ == "__main__":
    main()
