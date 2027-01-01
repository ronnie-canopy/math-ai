"""An explicit order-five double eigenvalue with one coefficient.

Start at the step parameters from check_one_coefficient.py. Use independent
real equations in a normalized isotropic chart, and interval arithmetic
for the derivative of the full half transfer (without re-normalizing at
each step). No numerical cut on singular values is used for existence.
"""
from flint import acb, acb_mat, arb, arb_mat, ctx


def rows(a, first, stop):
    return acb_mat([[a[i, j] for j in range(2)] for i in range(first, stop)])


def functions(p):
    # Two left-decaying roots of z^5=-i. Quasi-jet as in (oddcanonical).
    im = acb(0, 1)
    q = acb_mat([[(im*arb.pi()*s*j/10).exp() for s in (-1, 3)] for j in range(5)])
    deriv = []
    for height, width in zip(p[::2], p[1::2], strict=True):
        g = acb_mat([[0 if j != i+1 else 1 for j in range(5)] for i in range(5)])
        g[4, 0], g[3, 0], g[4, 1] = -im, -height, -height
        # The off-diagonal block of this exponential differentiates the height.
        block = acb_mat(10, 10)
        for i in range(5):
            for j in range(5):
                block[i, j] = block[i+5, j+5] = g[i, j]*width
        block[3, 5] = block[4, 6] = -width
        e = block.exp()
        t, dt = [acb_mat([[e[i, j+b] for j in range(5)] for i in range(5)]) for b in (0, 5)]
        deriv = [t*d for d in deriv]+[dt*q, g*t*q]
        q = t*q
    # Reflection is ordinary conjugation in D=-i*derivative coordinates.
    phase = acb_mat([[(-im)**j if j == i else 0 for j in range(5)] for i in range(5)])
    q = phase*q
    inv = rows(q, 0, 2).inv()
    z = q*inv

    def coord(v):
        return [v[i, j].imag for i, j in [(2, 0), (2, 1), (4, 0), (3, 1), (4, 1)]]

    cols = []
    for w in deriv:
        d = phase*w
        cols.append(coord((d-z*rows(d, 0, 2))*inv))
    return arb_mat([[v] for v in coord(z)]), arb_mat(cols).transpose()


def solve():
    ctx.prec = 640
    p = [arb(v).mid() for v in ("-12.7033867335463", "0.777977438904802", "20.4057729337905", "1.13147740069701",
                                "-44.9642245831736", "1.20869923748687", "299.147623681692", "0.49753446020073")]
    free = [0, 1, 3, 5, 7]

    def square(j):
        return arb_mat([[j[r, c] for c in free] for r in range(5)])

    initial = list(p)
    for _ in range(6):
        f, j = functions(p)
        step = square(j).solve(f)
        for i, k in enumerate(free):
            p[k] = (p[k]-step[i, 0]).mid()
    f, j = functions(p)
    b = square(j).inv()
    b = arb_mat([[b[i, k].mid() for k in range(5)] for i in range(5)])
    delta = arb("1e-80")
    box = [v+arb(0, delta) if i in free else v for i, v in enumerate(p)]
    _, jac = functions(box)
    post = b*square(jac)
    lip = [sum(abs(int(i == k)-post[i, k]) for k in range(5)) for i in range(5)]
    shift = [abs(v) for v in (b*f).entries()]
    print("Lipschitz", sum(lip).str(6), "center displacement", sum(shift).str(6))
    print([v.str(24) for v in p])
    assert all(abs(u-v) < arb("1e-7") for u, v in zip(initial, box, strict=True))
    assert all(w > 0 for w in box[1::2])
    assert sum(lip) < arb("1e-42") and sum(shift) < arb("1e-150")
    assert 2*sum(abs(a)*b for a, b in zip(box[::2], box[1::2], strict=True)) < 480


if __name__ == "__main__":
    solve()
    print("ALL PASS")
