"""Certificate for notes/absorbing-all-ripples.md. Every ripple k >= 3 on the absorbing disk.

The proof needs no search over time. Ball arithmetic encloses finitely many Bessel values and sums.
A floating point comparison with the Laplace inversion in check_absorbing_ripples.py tests the identity (I).
"""
from flint import arb, ctx
from scipy.special import jn_zeros

if not __debug__:
    raise SystemExit("Enable assertions")
ctx.prec = 200
PI = arb.pi()


def zero(m, guess):
    """Bracket for a positive zero of J_m near guess."""
    lo, hi = (arb(round(guess * 10**8) + s) / 10**8 for s in (-3, 3))
    assert lo.bessel_j(arb(m)) * hi.bessel_j(arb(m)) < 0
    for _ in range(90):
        mid = arb(((lo + hi) / 2).mid())
        if lo.bessel_j(arb(m)) * mid.bessel_j(arb(m)) < 0:
            hi = mid
        elif mid.bessel_j(arb(m)) * hi.bessel_j(arb(m)) < 0:
            lo = mid
        else:
            break
    return lo.union(hi)


Z0 = zero(0, jn_zeros(0, 1)[0])
LAM = Z0**2
DEGREE_ONE = [zero(1, x)**2 for x in jn_zeros(1, 60)]
GAP = DEGREE_ONE[0] - LAM
THETA = 4 * DEGREE_ONE[0] / GAP**2


def least_growth():
    """Lower bound for sigma'(t) over all t >= 0, from the single sum (S)."""
    total = THETA**2 * GAP
    for z in DEGREE_ONE[1:]:
        d = z - LAM
        w = 4 * z / d
        extra = 8 * w * LAM / d**2 * (d - GAP) / d - GAP * w**2 / d**2
        total -= w**2 / (arb(1).exp() * d)
        if not extra < 0:
            total -= extra
    # Degree-one roots beyond the last are at least pi apart. W decreases in the root.
    last = DEGREE_ONE[-1]
    d, w = last - LAM, 4 * last / (last - LAM)
    rest = 1 / (PI * last.sqrt() * (1 - LAM / last))        # bounds the sum of 1/Delta over the rest
    return total - rest * (w**2 / arb(1).exp() + 8 * w * LAM / d)


def mode(m):
    """D_m(0), K_m(0), E1_m(0), E2_m(0) from the Riccati equation at the first eigenvalue."""
    f = m - Z0 * Z0.bessel_j(arb(m + 1)) / Z0.bessel_j(arb(m))
    f1 = (m * m - LAM - f * f) / (2 * LAM)
    f2 = (-1 - 2 * f * f1 - 2 * f1) / (2 * LAM)
    f3 = (-2 * f1**2 - 2 * f * f2 - 4 * f2) / (2 * LAM)
    return f, -f1, -f2 / 2, -f3 / 6


def signs():
    """The facts used for every j: tau' > 0, a_1 > 0 and a positive second variation at time zero."""
    assert 2 * THETA + GAP / (2 * LAM) > 2
    assert LAM < 8                      # gives a_1 > 0 for every j, by a polynomial identity in the note
    spread = arb(1) / 3 - 2 / (3 * LAM)
    for j in range(2, 16):
        _, up, down, _, n = coefficients(j)
        kp, km = mode(j + 1), mode(j - 1)
        initial = (kp[1] + km[1]) / 16 + up**2 * kp[3] + down**2 * km[3] - (up * kp[2] + down
                                                                            * km[2]) / 2 - n * spread / (16 * LAM)
        assert initial > 0
    j = arb(16)
    assert arb(1) / 16 - spread / 8 - j / (2 * (j * j - 1 - LAM)) > 0


def coefficients(j):
    p = mode(j)[0]
    up, down = (p - j) / 2, (p + j) / 2
    a1 = up * mode(j + 1)[1] + down * mode(j - 1)[1] - arb(1) / 2
    nu = (mode(j + 1)[0] + mode(j - 1)[0]) / 4 - p / 2
    n = LAM + p * p - j * j
    assert (a1 + nu).contains(0) and a1 > 0 and n > 0 and up < 0 and down > 0
    return p, up, down, a1, n


def uniform_margin(j, sigma):
    """j times the lower bound of step 4, valid for all times."""
    _, up, down, _, _ = coefficients(j)
    kp, km = mode(j + 1), mode(j - 1)
    gain = sigma * (kp[1] + km[1]) / 16
    loss = up**2 * (kp[2] - GAP * kp[3]) + down**2 * (km[2] - GAP * km[3])
    loss += down * GAP * km[2] / 2 - up * (1 - THETA) * kp[1] / 2
    return j * (gain - loss)


def root_margin(j, sigma, count=40):
    """The sharper bound of step 5, root by root, used for small j. Omitted roots help."""
    _, up, down, _, _ = coefficients(j)
    total = up * (1 - THETA) * mode(j + 1)[1] / 2
    for m, a in ((j + 1, up), (j - 1, down)):
        for x in jn_zeros(m, count):
            z = zero(m, x)**2
            r = z - LAM
            weight = 2 * z / r**2
            early = GAP / 16 - a * GAP / (2 * r) - a * a * (1 - GAP / r) / r
            if m == 1 and x < 4:
                early = GAP / 16 - a / 2           # r = G, so this rate is exactly zero
                total += weight * early
                continue
            late = sigma / 16 * r / (r - GAP)
            assert early < late or early > late
            total += weight * (late if late < early else early)
        assert early > 0        # and early increases with the root, so omitted roots only help
    return total


def tail_margin(j, sigma):
    """Step 6. A bound that increases with j."""
    j = arb(j)
    q = j + 1
    u = LAM / (2 * q - LAM / (q + 1))
    fac = 1 / (1 - LAM / ((j - 1) * (j + 1)))
    gain = sigma / 32 * (1 + j / (j + 2))
    loss = fac**2 / 8 + j * (1 + u * (q + 1)) / (8 * q**2) + GAP * fac**3 / (16 * q) + u * (1 - THETA) * fac**2 / 8
    return gain - loss


def compare():
    """Float test of the derivative identity (I) against numerical inversion for several k and t."""
    import mpmath as mp
    import numpy as np
    from check_absorbing_ripples import GAP as G
    from check_absorbing_ripples import LAM as L
    from check_absorbing_ripples import invert, second, start
    lam, gap = float(L), float(G)
    x, w = np.polynomial.legendre.leggauss(300)
    angle, w = (x + 1) * np.pi / 4, w * np.pi / 4
    sine, jac = np.sin(angle)**2, 2 * np.sin(angle) * np.cos(angle) * w
    one = jn_zeros(1, 6000)**2
    d1 = one - lam
    big = 4 * one / d1
    h = 4 * lam / d1**2

    def total(c, rate, t):
        return np.exp(-np.outer(np.atleast_1d(t), rate)) @ c

    worst = 0
    for k in (3, 4, 5, 8, 20):
        j, c0 = k - 1, start(k)
        _, up, down, a1, n = (float(v.mid()) for v in coefficients(j))
        for t in (0.003, 0.02, 0.1, 0.4):
            u = t * sine

            def slope(y):
                return total(gap * big**2 / d1**2 - 2 * big * h * (d1 - gap) / d1, d1 - gap, y) \
                            - y * total(big**2 * (d1 - gap) / d1, d1 - gap, y)

            def b(y):
                return total(big / d1 * (d1 - gap), d1 - gap, y)
            rest = total(big / d1 * (1 - gap / d1), d1 - gap, t)[0]
            # tau' = G tau - sigma with tau = e^{Gt} times the tail integral of S
            dbl, sgl = big**2 / d1, big**2 / d1**2 + 2 * big * h / d1
            tail_slope = total(gap * (sgl / d1 + dbl / d1**2) - sgl, d1 - gap,
                               t)[0] + t * total((gap / d1 - 1) * dbl, d1 - gap, t)[0]
            # c'' = 4 lambda P(X > t), so the weights of c are 4 lambda big/Delta^3.
            value = n / 4 * total(big / d1**3 * (d1 - gap), d1 - gap, t)[0]
            value += a1 / 2 * rest + a1 / 4 * tail_slope
            for m, a in ((j + 1, up), (j - 1, down)):
                z = jn_zeros(m, 6000)**2
                r = z - lam
                weight = 2 * z / r
                e1, e2, e3 = (total(weight / r**i, r - gap, t)[0] for i in (1, 2, 3))
                mix = t * (jac * total(weight / r, r - gap, t - u) * b(u)).sum()
                drift = t * (jac * total(weight, r - gap, t - u) * slope(u)).sum()
                # Roots left out decay at once. Restore their mass.
                drift += (float(mode(m)[1].mid()) - (weight / r).sum()) * slope(t)[0]
                value += a / 2 * (mix - gap * e2) - a * a * (e2 - gap * e3) + (gap * e1 + drift) / 16
            true = mp.exp(G * t) * invert(lambda s, k=k, c0=c0: (s + G) * (second(s, k) / s**2 + c0 / s) - c0,
                                          mp.mpf(t))
            ratio = 8 * lam * value / float(true)
            print(f"  k={k:2d} t={t:<5}: identity / inversion = {ratio:.6f}")
            worst = max(worst, abs(ratio - 1))
    return worst


if __name__ == "__main__":
    signs()
    sigma = least_growth()
    print("sigma' >=", sigma)
    sigma = arb(sigma.lower())
    for j in range(2, 6):
        margin = root_margin(j, sigma)
        print(f"k={j + 1}: root by root margin", margin)
        assert margin > 0
    for j in range(6, 16):
        margin = uniform_margin(j, sigma)
        print(f"k={j + 1}: j * margin", margin)
        assert margin > 0
    margin = tail_margin(16, sigma)
    print("k>=17: margin", margin)
    assert margin > 0
    print("PASS certificate")
    assert compare() < 3e-4
    print("PASS")
