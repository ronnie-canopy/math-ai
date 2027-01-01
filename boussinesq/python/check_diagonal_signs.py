"""Recovery III: exact diagonals of separated skew bumps differ exponentially little, at the stated rate.

L = D^n + (b D + D b)/2, D = -i d/dx, b = sum of signed bumps phi(x - 3l), phi = A y(1-y) on [0,1].
The difference of the normalized diagonals at the midpoint of the gap between two bumps whose relative sign
changes is compared with 8 s c^2 n^-3 h^(2n-4) times a double Laplace integral, s = sin(pi/n), c = cos(pi/n).
The Green function comes from power series for the two decaying subspaces, not from the perturbation series.
"""
import mpmath as mp

mp.mp.dps = 130


def step(n, h, amp, y0, length):
    """Transfer of (u, ..., u^(n-1)) in t over `length`; b = amp y(1-y), y = y0 + h t (amp = 0: gap)."""
    b = [h ** (n - 1) * amp * v for v in (y0 * (1 - y0), h * (1 - 2 * y0), -h * h)]
    db = [b[1], 2 * b[2]]
    top = (-1) ** (n // 2)  # D^n = top * d^n
    out = mp.matrix(n, n)
    terms = 90
    for col in range(n):
        a = [mp.mpc(0)] * (terms + n)
        a[col] = 1 / mp.factorial(col)
        for k in range(terms):
            r = a[k]
            for i in range(min(3, k + 1)):
                r += -1j * b[i] * (k - i + 1) * a[k - i + 1]
            for i in range(min(2, k + 1)):
                r += -0.5j * db[i] * a[k - i]
            fac = mp.mpf(1)
            for i in range(1, n + 1):
                fac *= k + i
            a[k + n] = -top * r / fac
        for row in range(n):
            out[row, col] = mp.fsum(
                a[k] * mp.ff(k, row) * length ** (k - row) for k in range(row, terms + n))
    return out


def transfer(n, h, amp, y_from, y_to):
    pieces = max(1, int(mp.ceil(abs(y_to - y_from) / h / 2)))
    dy = (y_to - y_from) / pieces
    m = mp.eye(n)
    for i in range(pieces):
        m = step(n, h, amp, y_from + i * dy, dy / h) * m
    return m


def diagonal(n, h, signs, amp):
    """R_h(x, 0) at the midpoint x = 2 of the gap [1, 3]; bumps at 3l for l = -1, 0, 1, 2."""
    roots = [mp.expjpi(mp.mpf(2 * k + 1) / n) for k in range(n)]
    right = [1j * w for w in roots if w.imag > 0]
    left = [1j * w for w in roots if w.imag < 0]

    def basis(rates):
        return mp.matrix([[r ** i for r in rates] for i in range(n)])

    one, zero = mp.mpf(1), mp.mpf(0)
    gap, half = transfer(n, h, zero, zero, 2 * one), transfer(n, h, zero, zero, one)
    gap_back, half_back = transfer(n, h, zero, 2 * one, zero), transfer(n, h, zero, one, zero)
    um = basis(left)
    um = transfer(n, h, signs[0] * amp, zero, one) * um
    um = half * (transfer(n, h, signs[1] * amp, zero, one) * (gap * um))
    up = basis(right)
    up = transfer(n, h, signs[3] * amp, one, zero) * up
    up = half_back * (transfer(n, h, signs[2] * amp, one, zero) * (gap_back * up))
    m = mp.matrix(n, n)
    for i in range(n):
        for j in range(n // 2):
            m[i, j], m[i, j + n // 2] = up[i, j], -um[i, j]
    for j in range(n):  # scale the columns
        size = max(abs(m[i, j]) for i in range(n))
        for i in range(n):
            m[i, j] /= size
    rhs = mp.matrix(n, 1)
    rhs[n - 1] = (-1) ** (n // 2)
    sol = mp.lu_solve(m, rhs)
    return mp.fsum(m[0, j] * sol[j] for j in range(n // 2))


def predicted(n, h, amp):
    s, c = mp.sinpi(mp.mpf(1) / n), mp.cospi(mp.mpf(1) / n)
    lap = mp.quad(lambda y: amp * y * (1 - y) * mp.exp(-2 * s * y / h), [0, 0.25, 1])
    return 8 * s * c * c / mp.mpf(n) ** 3 * h ** (2 * n - 4) * lap ** 2 * mp.exp(-4 * s / h)


def main():
    for order, kappas in ((4, (3, 6, 12)), (6, (3, 6, 9))):
        errors = []
        for kappa in kappas:
            h, amp = mp.mpf(1) / kappa, mp.mpf(3)
            base = diagonal(order, h, (1, 1, 1, 1), amp)
            flipped = diagonal(order, h, (-1, -1, -1, -1), amp)
            assert abs(base - flipped) < mp.mpf(10) ** -30, "transposition"
            ratio = (base - diagonal(order, h, (1, 1, -1, -1), amp)) / predicted(order, h, amp)
            far = abs(base - diagonal(order, h, (1, 1, 1, -1), amp)) / predicted(order, h, amp)
            errors.append(abs(ratio - 1))
            print(f"n={order} kappa={kappa}: ratio {mp.nstr(ratio, 10)}, far sign change {mp.nstr(far, 3)}")
            assert far < 0.05
        assert errors[-1] < 0.02 and errors[-1] < errors[0]
    print("PASS")


if __name__ == "__main__":
    main()
