"""Codex. Diagnostics for the two restricted spinor tests in Section 9.

Run with python-flint, numpy, a C++17 compiler, cvxpy and Clarabel. Use --exact to omit
the floating-point SDP. The sweep counts coordinate choices only. No solver
output is used in the hand proofs, and these tests do not settle index eight.
"""
import argparse
import subprocess
import tempfile
from pathlib import Path

import numpy as np


def generators():
    eye = np.eye(8, dtype=np.int64)
    left = np.zeros((8, 8, 8), dtype=np.int64)
    left[0] = eye
    for i in range(1, 8):
        left[i, i, 0], left[i, 0, i] = 1, -1
    for a, b, c in [(1, 2, 3), (1, 4, 5), (1, 7, 6), (2, 4, 6),
                    (2, 5, 7), (3, 4, 7), (3, 6, 5)]:
        for i, j, k in [(a, b, c), (b, c, a), (c, a, b)]:
            left[i, k, j], left[j, k, i] = 1, -1
    zero = 0*eye
    maps = [np.kron(np.block([[zero, x], [-x.T, zero]]), eye) for x in left]
    diagonal = np.block([[eye, zero], [zero, -eye]])
    maps += [np.kron(diagonal, x) for x in left[1:]]
    maps.append(np.eye(128, dtype=np.int64))
    for i, g in enumerate(maps):
        assert np.array_equal(g.T @ g, maps[-1])
        for h in maps[:i]:
            product = g.T @ h
            assert np.array_equal(product, -product.T)
    return np.stack(maps)


def spinor_lines(gamma):
    # b_ij = Gamma_i^* Gamma_j e. These are signed basis vectors for e=e_0.
    tensor = np.einsum('iab,ja->ijb', gamma, gamma[:, :, 0])
    assert np.array_equal(np.sum(tensor**2, axis=2), np.ones((16, 16)))
    return [(i, j, int(abs(tensor[i, j]).argmax()))
            for i in range(16) for j in range(i+1, 16)]


CPP = r"""
#include <algorithm>
#include <iostream>
#include <bitset>
#include <vector>
struct Edge {int i,j,b;};
int main() {
    std::vector<Edge> edges;
    int i,j,b;
    while (std::cin >> i >> j >> b) edges.push_back({i,j,b});
    if (edges.size()!=120) return 1;
    long counts[17]={};
    for (int x=0; x<16; x++) {
        std::vector<int> lines;
        for (auto e: edges) if (x==e.i || x==e.j) lines.push_back(e.b);
        for (unsigned m=0; m<32768; m++) {
            if (std::bitset<15>(m).count()!=7) continue;
            bool active[128]={};
            for (int a=0; a<15; a++) if ((m>>a)&1) active[lines[a]]=true;
            unsigned link[16];
            for (int i=0;i<16;i++) link[i]=1u<<i;
            for (auto e:edges) if (active[e.b]) {
                link[e.i]|=1u<<e.j;
                link[e.j]|=1u<<e.i;
            }
            for (int i=0;i<16;i++) for (int j=0;j<16;j++)
                if ((link[j]>>i)&1) link[j]|=link[i];
            int high=0, shift=0;
            for (int i=0;i<16;i++) {
                int size=std::bitset<16>(link[i]).count();
                high=std::max(high,size);
                if (!(link[i]&((1u<<i)-1)) && size>=2) shift+=size-2;
            }
            if (shift>10) return 2;
            counts[high]++;
        }
    }
    for (int i=0;i<17;i++) if (counts[i]) std::cout<<i<<" "<<counts[i]<<"\n";
}
"""


def sweep(edges):
    data = ''.join(f'{i} {j} {b}\n' for i, j, b in edges)
    with tempfile.TemporaryDirectory() as tmp:
        exe = Path(tmp) / 'sweep'
        subprocess.run(['c++', '-O3', '-std=c++17', '-x', 'c++', '-', '-o', exe],
                       input=CPP, text=True, check=True)
        output = subprocess.check_output([exe], input=data, text=True)
    counts = dict(tuple(map(int, row.split())) for row in output.splitlines())
    assert counts == {8: 11120, 9: 19712, 10: 9408, 11: 31360, 12: 31360}
    print('Coordinate choices by largest block', counts, 'total', sum(counts.values()))


def matrix_controls(gamma):
    """Rational spinor frames, two PSD tests in every harmonic degree.

    Signed Walsh columns are normalized by sqrt(128). Products of two
    columns have rational entries. Use Python integers before squaring
    commutators and FLINT determinants for the final strict inequalities.
    """
    import random

    from flint import fmpz_mat

    def positive(mat):
        for r in range(1, 17):
            if fmpz_mat(mat[:r, :r].tolist()).det() <= 0:
                return False
        return True

    def checks(frame, d):
        assert np.array_equal(frame.T @ frame, d*np.eye(8, dtype=int))
        maps = (gamma @ frame).transpose(2, 1, 0).astype(object)
        rotations = maps[0].T @ maps[1:]
        # Common denominator 4*d**4.
        den = 4*d**4
        eye = np.eye(16, dtype=int).astype(object)
        a = 4*d*d*sum(j.T @ j for j in rotations)
        b = c = 0
        for i in range(7):
            for j in range(i+1, 7):
                h = 2*d*(maps[i+1].T @ maps[j+1])
                comm = rotations[i] @ rotations[j]-rotations[j] @ rotations[i]
                b += (h+comm).T @ (h+comm)
                c += h.T @ h+comm.T @ comm
        return (positive(3*den*eye-a), positive(24*den*eye-4*a-b),
                positive(108*den*eye-13*a-c))

    # The octonion block passes by the invariant subspace proof, even
    # though it fails the first of the two sufficient inequalities.
    control = checks(np.eye(128, dtype=int)[:, :8], 1)
    assert not control[1]
    print('Octonion block strict tests (A, first, second)', control)
    rng = random.Random(314159)
    table = {}
    mixed = random.Random(42)
    for amplitude in (1, 2, 3, 4):
        for _ in range(8):
            frame = amplitude*np.eye(128, dtype=int)[:, :8]
            for i, row in enumerate(mixed.sample(range(8, 128), 8)):
                frame[row, i] = 1
            key = checks(frame, amplitude**2+1)
            table[key] = table.get(key, 0)+1
    print('Mixed frames, strict tests (A, first, second)', table)
    table = {}
    for width in (8, 16, 32, 64, 128):
        for trial in range(8):
            frame = np.zeros((128, 8), dtype=int)
            rows = rng.sample(range(128), width)
            for i, row in enumerate(rows):
                sign = rng.choice([-1, 1])
                frame[row] = [sign*(-1)**((i & j).bit_count()) for j in range(8)]
            key = checks(frame, width)
            table[key] = table.get(key, 0)+1
    print('Signed Walsh frames, strict tests (A, first, second)', table)
    assert sum(table.values()) == 40 and table.get((True, True, True), 0) > 0


def plane_controls(edges, exact):
    if not exact:
        import cvxpy as cp
    for plane in ({0, 1}, {0, 8}):
        for n in (14, 60, 124):
            weights = np.zeros(128, dtype=np.int64)
            for i, j, b in edges:
                weights[b] += (0, n//2, n*n)[len({i, j} & plane)]
            diagonal = weights[weights > 0]
            # A rank-seven projection maximizes the linear objective by
            # selecting the seven largest entries. Compare with its SDP.
            target = int(sum(sorted(diagonal)[-7:]))
            assert target == n*(n+(6 if 1 in plane else 3))
            print('Plane', sorted(plane), 'degree', n, 'exact', target)
            if not exact:
                k = len(diagonal)
                p = cp.Variable((k, k), symmetric=True)
                prob = cp.Problem(cp.Maximize((diagonal/n) @ cp.diag(p)),
                                  [p >> 0, np.eye(k)-p >> 0, cp.trace(p) == 7])
                val = prob.solve(solver='CLARABEL')
                assert prob.status == 'optimal' and abs(n*val-target) < .001
                print('  Clarabel', n*val)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run with assertions enabled.')
    args = argparse.ArgumentParser(description=__doc__)
    args.add_argument('--exact', action='store_true')
    options = args.parse_args()
    gamma = generators()
    matrix_controls(gamma)
    edges = spinor_lines(gamma)
    sweep(edges)
    plane_controls(edges, options.exact)
