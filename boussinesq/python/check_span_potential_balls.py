"""Certify Claude's part C and D candidates with complex interval arithmetic.
The sampled moments and forcing are taken as exact binary inputs. Nonzero
edges use exact fifths times roots of unity. No FFT enters the certificate.
"""
from math import comb, prod

import numpy as np
from check_span_potential import System
from flint import acb, acb_mat, acb_poly, arb, ctx


# Candidate generation follows Claude's check_span_potential.py.
def candidates(args):
    n, r = args
    s = System(n, r)
    rng = np.random.default_rng(10*n+r)

    def params():
        nodes = np.exp(2j*np.pi*rng.random(2*n+2))*(0.7+0.5*rng.random(2*n+2))
        mass = rng.normal(size=2*n+2)+1j*rng.normal(size=2*n+2)
        nu = np.array([np.sum(mass*nodes**j) for j in range(s.width)])
        return nu, np.exp(2j*np.pi*rng.random())

    base = params()

    def merge(old, new):
        out = list(old)
        for q in new:
            if not out or min(np.max(abs(q-o)) for o in out) > 1e-6*(1+np.max(abs(q))):
                out.append(q)
        return np.array(out)

    v = np.zeros((0, s.dim), complex)
    batch = 400 if s.want < 200 else 1000
    loops = 0
    while len(v) < s.want and loops < 60:        # Newton iterations from random starts
        start = (rng.normal(size=(batch, s.dim))+1j*rng.normal(size=(batch, s.dim)))*rng.uniform(0.2, 1.2, (batch, 1))
        with np.errstate(all="ignore"):
            for _ in range(8):
                start, err = s.newton(start, *base, 0.0, steps=6)
                start = start[np.isfinite(err)]
            start, err = s.newton(start, *base, 0.0, steps=2)
        v = merge(v, start[np.isfinite(err) & (err < 1e-12)])
        loops += 1
    assert len(v) == s.want, (n, r, len(v), s.want)
    return s, v, base


def certify(n, r, nu, eps, edge, guess):
    # Direct coefficients in z. The rows are ordered by the variable they differentiate.
    widths = [0]+[((r+1-i)*n+r-1)//r for i in range(1, r+1)]
    indices = [(i, j) for i in range(1, r+1) for j in range(widths[i])]
    size = len(indices)

    def system(y):
        pol = [acb_poly([1])]
        offset = 0
        for i in range(1, r+1):
            w = widths[i]
            coeff = y[offset:offset+w]
            if i == r:
                coeff = coeff+[edge]  # nonzero only for n=r here
            pol.append(acb_poly(coeff))
            offset += w
        log = [acb_poly([])]
        inv = [pol[0]]
        for i in range(1, r+1):
            log.append(pol[i]-sum((log[j]*pol[i-j]*j for j in range(1, i)), acb_poly([]))*(acb(1)/i))
            inv.append(-sum((pol[j]*inv[i-j] for j in range(1, i+1)), acb_poly([])))

        def moment(f, j):
            return sum((c*nu[j+l] for l, c in enumerate(f.coeffs())), acb(0))

        g = acb_mat([[moment(log[r+1-i], j)-(eps if i == 1 and j == n-1 else 0)]
                     for i, j in indices])
        jac = acb_mat([[moment(inv[r+1-i-k], j+l) if i+k <= r+1 else acb(0)
                        for k, l in indices] for i, j in indices])
        return g, jac

    x = [acb(complex(z)) for z in guess]
    for _ in range(2):
        f, jac = system(x)
        step = jac.solve(f)
        x = [(v-step[i, 0]).mid() for i, v in enumerate(x)]
    if (n, r) == (3, 6) and abs(guess[n-1]) < 1e-9:
        # An invariant box with a unique root certifies exact evenness.
        x = [acb(0) if i % 2 else value for (i, _), value in zip(indices, x, strict=True)]
    f, jac = system(x)
    # Krawczyk map with fixed midpoint preconditioner. Strict containment
    # gives existence and the row sums give an explicit contraction.
    c = jac.inv()
    rad = 2.0**-65
    unit = acb(arb(0, rad), arb(0, rad))
    box = [v+unit for v in x]
    _, wide = system(box)
    ident = acb_mat([[int(i == j) for j in range(size)] for i in range(size)])
    rem = ident-c*wide
    move = c*f
    for i in range(size):
        # Complex multiplication on the real and imaginary coordinates.
        bound = sum(abs(rem[i, j].real)+abs(rem[i, j].imag) for j in range(size))
        assert abs(move[i, 0])+rad*bound < rad
    return box


def main():
    ctx.prec = 160
    for n, r in [(3, 3), (4, 3), (4, 4), (5, 4), (3, 6)]:
        s, v, base = candidates((n, r))
        nu = [acb(complex(x)) for x in base[0]]
        eps = acb(complex(base[1]))
        count = prod(comb(r, j*r//n) for j in range(1, n))
        assert count == len(v)
        for marked in range(1+int(n == r)):
            boxes = []
            for i in range(n if marked else 1):
                q = v
                if marked:
                    for t in np.linspace(0, 1, 41)[1:]:
                        q, _ = s.newton(q, *base, 0.2*t*np.exp(2j*np.pi*i/n), steps=4)
                edge = (acb(0, 2)*arb.pi()*i/n).exp()/5 if marked else acb(0)
                boxes.extend(certify(n, r, nu, eps, edge, x) for x in q)
            theta = [box[n-1] for box in boxes]
            if (n, r) == (3, 6):
                even = [box for box in boxes if box[n-1].contains(0)]
                assert len(even) == 9
                assert all(any(not x.overlaps(y) for x, y in zip(a, b, strict=True))
                           for j, a in enumerate(even) for b in even[:j])
                assert all(x.mid() == 0 for box in even for i in (1, 3, 5)
                           for x in box[s.off[i-1]:s.off[i]])
                theta = [a for a in theta if not a.contains(0)]
                assert len(theta) == 216
            assert all(not a.overlaps(b) for j, a in enumerate(theta) for b in theta[:j])
            print(n, r, marked, len(theta), flush=True)
    print("ALL PASS")


if __name__ == "__main__":
    main()
