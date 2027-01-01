"""Certified bounds for circles and theta graphs in tex/graph-cycle-cost.tex, Section 6.

A ring or theta graph carries independent uniform phases at its contacts, the inner vertices
of its paths and, for a ring, all vertices. In the triangle case one load is replaced
by a pendant edge ending in three independent loads. N counts eigenvalues below one. The claim is
pi*E[N] - length >= -c*pi/2 for all edge lengths.

E[N] does not decrease when an edge grows. So on a box with lower corner x it is enough that
the value at x minus the sum of the sides is at least -c*pi/2. Adding pi to a length only
changes the sign of its off-diagonal entry, and one sign for each independent cycle suffices.
Boxes are bisected until the test holds. Values are Arb balls, so the result is rigorous.
Use cells open at the lower faces and closed at the upper faces. Stretching all edges
strictly takes even the corner nullspace below one. Every accepted pivot must exclude
zero explicitly. The case "graphs" compares the averages with direct eigenvalue counts.

Run from ashbaugh-hermi, all cases or some: python/check_cycle_blocks.py [theta111 ...]
"""
import sys
from functools import cache
from itertools import product
from multiprocessing import Pool

import numpy as np
from flint import acb, arb, ctx

ctx.prec = 64
PI, I = arb.pi(), acb(0, 1)
START = arb(1)/10      # lengths run over (START, START+pi], so no corner is a pole

# number of contacts on each path between the two end vertices, bound c
CASES = {"triangle": ((0, 1), 73/64), "ring5": ((0, 3), 1.375), "ring6": ((0, 4), 1.625),
         "theta111": ((1, 1, 1), 3.40625), "theta012": ((0, 1, 2), 3.40625),
         "theta112": ((1, 1, 2), 3.65625), "theta022": ((0, 2, 2), 3.65625), "theta013": ((0, 1, 3), 3.65625)}


def argument(q):
    """Argument in [0, pi] of a number with nonnegative imaginary part."""
    assert 0 not in q, q
    return (-I*q).arg()+PI/2


@cache
def edge(j, n):
    """Edge of length START+pi*j/n: cotangent, cosecant, and pi times its half waves minus the length."""
    x = START+PI*j/n
    if x < PI:
        waves = 0
    else:
        assert x > PI and x < 2*PI
        waves = 1
    return x.cot(), x.csc(), PI*waves-x


@cache
def path(lengths):
    """Matrix entries a, b, c at the two ends after averaging and eliminating the contacts."""
    cot, csc, v = edge(*lengths[-1])
    if len(lengths) == 1:
        return acb(cot), acb(cot), acb(-csc), v
    a, b, c, w = path(lengths[:-1])
    q = b+cot+I            # a uniform phase acts as the strength i
    return a-c*c/q, cot-csc*csc/q, c*csc/q, w+v+argument(q)


def value(parts, signs, ring, pendant=None):
    """pi*E[N] minus the length."""
    a = b = acb(I) if ring else acb(0)
    c, v = acb(0), arb(0)
    for lengths, sign in zip(parts, signs):
        p = path(lengths)
        a, b, c, v = a+p[0], b+p[1], c+sign*p[2], v+p[3]
    if pendant is not None:
        cot, csc, w = edge(*pendant)
        pivot = cot+3*I
        a += cot-csc*csc/pivot-I
        v += w+argument(pivot)
    return v+argument(b)+argument(a-c*c/b)


def cover(task):
    """Cover one starting box. Return the number of boxes used."""
    name, signs, first = task
    shape, c = CASES[name]
    ring, floor, leaves = len(shape) == 2, -arb(c)*PI/2, 0
    todo = [first]
    while todo:
        box = todo.pop()
        sides = sum(1/arb(n) for _, n in box)*PI
        parts, k = [], 0
        for m in shape:
            parts.append(box[k:k+m+1])
            k += m+1
        if value(parts, signs, ring, box[-1] if name == "triangle" else None)-sides > floor:
            leaves += 1
            continue
        i = min(range(len(box)), key=lambda e: box[e][1])
        j, n = box[i]
        assert n < 4096, (name, box)
        todo += [box[:i]+((2*j+e, 2*n),)+box[i+1:] for e in (0, 1)]
    return leaves


def graphs(samples=20000):
    """Compare value() with direct counts at random phases on 25 graphs of each kind."""
    rng, worst = np.random.default_rng(5), 0
    for name, (shape, _) in CASES.items():
        for _ in range(25):
            steps = [[int(j) for j in rng.integers(0, 64, m+1)] for m in shape]
            signs = [(-1)**sum(j//32 for j in p) for p in steps]
            extra = int(rng.integers(0, 64)) if name == "triangle" else None
            parts = [tuple((j % 32, 32) for j in p) for p in steps]
            pendant = None if extra is None else (extra % 32, 32)
            expected = float(value(parts, signs, len(shape) == 2, pendant).mid())
            n, contacts, length, pinned = 2, [0, 1] if len(shape) == 2 else [], 0, 0
            matrix = np.zeros((2+sum(shape)+(extra is not None),)*2)
            for m, p in zip(shape, steps):
                stops = [0, *range(n, n+m), 1]
                contacts += stops[1:-1]
                n += m
                for a, b, j in zip(stops, stops[1:], p):
                    x = 0.1+np.pi*j/32
                    length, pinned = length+x, pinned+int(x/np.pi)
                    matrix[[a, b], [a, b]] += 1/np.tan(x)
                    matrix[[a, b], [b, a]] -= 1/np.sin(x)
            if extra is not None:
                x = 0.1+np.pi*extra/32
                length, pinned = length+x, pinned+int(x/np.pi)
                matrix[[0, n], [0, n]] += 1/np.tan(x)
                matrix[[0, n], [n, 0]] -= 1/np.sin(x)
                contacts.remove(0)
                n += 1
            loads = np.zeros((samples, n))
            loads[:, contacts] = 1/np.tan(np.pi*rng.random((samples, len(contacts))))
            if extra is not None:
                loads[:, -1] = (1/np.tan(np.pi*rng.random((samples, 3)))).sum(axis=1)
            count = np.pi*(pinned+(np.linalg.eigvalsh(matrix+loads[:, :, None]*np.eye(n)) < 0).sum(1))
            if count.std() > 0:
                worst = max(worst, abs(count.mean()-length-expected)/count.std()*samples**0.5)
    assert worst < 5
    print(f"PASS graphs: direct counts on {25*len(CASES)} graphs, at most {worst:.1f} standard errors away")


def main():
    for name in sys.argv[1:] or ["graphs", *CASES]:
        if name == "graphs":
            graphs()
            continue
        shape, c = CASES[name]
        edges = sum(shape)+len(shape)+(name == "triangle")
        tasks = [(name, (1, *s), tuple((j, 2) for j in corner))
                 for s in product((1, -1), repeat=len(shape)-1) for corner in product((0, 1), repeat=edges)]
        with Pool(4) as pool:
            leaves = sum(pool.imap_unordered(cover, tasks))
        print(f"PASS {name}: pi*E[N] - length >= -{c}*pi/2, certified on {leaves} boxes", flush=True)


if __name__ == "__main__":
    main()
