"""Compare full and growing-mode Gram transforms for Cantor approximations.

The small relative Gram difference is lost at ordinary precision. Use
analytic exponential integrals and check symmetric and one-sided bands.
"""

import mpmath as mp


def centers(depth):
    offsets = [mp.mpf(0)]
    for j in range(1, depth + 1):
        offsets = [x + sign * 2 * mp.power(3, -j) for x in offsets for sign in (-1, 1)]
    return [1 + x / 1000 for x in offsets]


def compare(depth, signs, length):
    frequencies = [sign * s for s in centers(depth) for sign in signs]
    n = len(frequencies)
    omega = mp.expjpi(mp.mpf(2) / 3)
    roots = [
        [
            s * (omega if s > 0 else omega.conjugate()),
            s,
            s * (omega.conjugate() if s > 0 else omega),
        ]
        for s in frequencies
    ]
    phases = [[-1j * k for k in row] for row in roots]
    weights = [[-1 / (3 * k * k * mp.sqrt(n)) for k in row] for row in roots]

    def gram(pure):
        modes = range(1 if pure else 3)
        out = mp.eye(n)
        for i in range(n):
            for j in range(n):
                for a in modes:
                    for b in modes:
                        z = mp.conj(phases[i][a]) + phases[j][b]
                        if pure:
                            integral = mp.exp(length * z) / z
                        else:
                            integral = mp.expm1(length * z) / z if z else length
                        out[i, j] += mp.conj(weights[i][a]) * weights[j][b] * integral
        return out

    def coeff(matrix, pure):
        # Differentiate in x=-length.
        modes = range(1 if pure else 3)

        def jet(j):
            return mp.matrix(
                [
                    [
                        sum(
                            weights[i][a]
                            * (-phases[i][a]) ** j
                            * mp.exp(length * phases[i][a])
                            for a in modes
                        )
                        for i in range(n)
                    ]
                ]
            )

        f, d, h = map(jet, range(3))
        inv = matrix**-1
        A = (f * inv * f.H)[0].real
        B = (d * inv * f.H)[0]
        Bp = (h * inv * f.H + d * inv * d.H)[0] + A * B
        return -3 * (2 * B.real + A * A), -3 * Bp.imag

    T = gram(True)
    S = gram(False)
    if length == 64:
        print("left inverse norm", float(mp.norm(T**-1)))
        assert mp.norm(T**-1) < mp.mpf("1e-20")
    L = mp.cholesky(T) ** -1
    relative = mp.norm(L * (S - T) * L.H)
    q, p = coeff(S, False)
    qg, pg = coeff(T, True)
    error = max(abs(q - qg), abs(p - pg))
    print(n, length, "relative Gram, coefficient gap", float(relative), float(error))
    if len(signs) == 2:
        assert abs(p) < mp.mpf("1e-45")
    else:
        assert abs(p) > mp.mpf("1e-65")
    return relative, error


def intertwining():
    # On a right tail test the Volterra formula on exp(-2x), using
    # closed integrals and independent centered differences.
    freq = centers(2)
    k = [s * mp.expjpi(mp.mpf(2) / 3) for s in freq]

    def evaluate(x):
        g = mp.matrix([[-mp.expj(z * x) / (6 * z * z) for z in k]])
        T = mp.eye(len(k))
        for i, u in enumerate(k):
            for j, v in enumerate(k):
                T[i, j] += 1j * mp.conj(g[i]) * g[j] / (v - mp.conj(u))
        a = g * T**-1
        X = mp.matrix(
            [
                mp.conj(g[i]) * mp.exp(-2 * x) / (2 + 1j * mp.conj(z))
                for i, z in enumerate(k)
            ]
        )
        q = 6 * sum(z.imag * abs(a[i]) ** 2 for i, z in enumerate(k))
        p = 6 * sum(z.real * z.imag * abs(a[i]) ** 2 for i, z in enumerate(k))
        return mp.exp(-2 * x) - (a * X)[0], q, p

    d = mp.mpf("1e-14")
    for x in [-3, 0, 2]:
        u, q, p = evaluate(x)
        l2, l, r, r2 = [evaluate(x + j * d) for j in [-2, -1, 1, 2]]
        du = (r[0] - l[0]) / (2 * d)
        dq = (r[1] - l[1]) / (2 * d)
        d3 = (r2[0] - 2 * r[0] + 2 * l[0] - l2[0]) / (2 * d**3)
        residual = 1j * (d3 + q * du + dq * u / 2) - p * u + 8j * u
        assert abs(residual) < mp.mpf("1e-22")


def interpolation():
    for n in (12, 40, 100):
        length = 14 * n + 13
        assert length / 2 + (2 * n + 2) * mp.pi < length
        assert (3 * length / mp.pi) ** n / mp.factorial(n) < 40**n
        for radius, rate in [(mp.mpf(".25"), ".011"), (mp.mpf("2.75"), ".12")]:
            size = radius * length / 1000
            assert mp.exp(size) * size ** (n + 1) / mp.factorial(n + 1) < mp.power(
                rate, n
            )


def main():
    with mp.workdps(135):
        interpolation()
        intertwining()
        for signs in [(1,), (-1, 1)]:
            a = compare(2, signs, 12)
            b = compare(2, signs, 64)
            assert max(b) < mp.mpf("1e-12") and max(b) < max(a)
        compare(3, (-1, 1), 50)
    print("ALL PASS")


if __name__ == "__main__":
    main()
