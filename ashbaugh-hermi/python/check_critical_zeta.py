"""Enclosures at the pole and the two first admissible odd powers. Requires python-flint."""

from fractions import Fraction
from math import factorial

from flint import acb, arb, ctx

ctx.prec = 120
pi = arb.pi()
zeros = [-arb.airy_ai_zero(i) for i in range(1, 182)]


def small(h, degree):
    # z = u^2/12, 0 <= u <= 1. Taylor bounds for exp(-z) and Psi(6z).
    k = [Fraction(-1, 2)]
    moments = [arb(1)]
    for j in range(1, degree + 1):
        k.append(
            Fraction(3 * j - 4, 4) * k[-1] + sum(k[i] * k[j - i] for i in range(1, j))
        )
        m = (
            4
            * pi.sqrt()
            * k[j].numerator
            / k[j].denominator
            / (arb(2) ** (arb(j) / 2))
            / (arb(3 * j - 1) / 2).gamma()
        )
        moments.append(m * (-arb(2).sqrt()) ** j)
    assert sum(moments) > 0
    return sum(
        c * (-arb(1) / 12) ** i / factorial(i) / (h + j + 2 * i)
        for i in range(degree + 1)
        for j, c in enumerate(moments)
        if h + j + 2 * i
    )


def check(h):
    a = arb(h) / 2
    scale = 1 / (arb(12) ** a * a.gamma()) if h else arb(1)
    head = 2 * scale * small(h, 23).union(small(h, 24))

    # z = w^6/12 for 1 <= w <= 3
    def integrand(w, _analytic):
        return (
            w ** (3 * h + 2)
            * (-(w**6) / 12).exp()
            * sum((-w * w * t).exp() for t in zeros[:-1])
        )

    mid = (
        12
        * pi.sqrt()
        * scale
        * acb.integral(
            integrand, 1, 3, abs_tol=arb(2) ** -66, rel_tol=arb(2) ** -66
        ).real
    )
    # Psi <= 1, including at half the Airy argument.
    tail = (12 if h == 0 else 1) * arb(8).sqrt() * (-zeros[-1] / 2).exp() + (
        -(arb(3) ** 6) / 12
    ).exp()
    total = head + mid + arb(0).union(tail)
    if not h:
        slope = total + arb.const_euler() - arb(12).log()
        assert slope.rad() < arb("1e-12") and slope < 0
        print("F prime at zero:", slope.str(17))
        return
    assert total > 0 and total < 1 and total.rad() < arb("1e-12")
    print("a =", h, "/ 2:", total.str(17))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    for h in (0, 1, 2):
        check(h)
