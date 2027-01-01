"""Part IX.2.1. Rational bounds for both spectral ranges on one scale."""
from fractions import Fraction as F


def main():
    pi, invsqrt2 = F(355, 113), F(708, 1000)
    g = F(41, 10)
    assert invsqrt2**2 > F(1, 2)
    # Write x=8m, n <= (1-x)e/g². First bound sigma/mu.
    c0, c1 = F(292, 10), F(107, 100)
    assert F(16, 15)*(2+8*pi+F(3, 16)) < c0
    assert F(16, 15) < c1
    # The n contribution in the sigma term also costs at most 3 c1/32.
    assert pi**2*invsqrt2+F(3, 32)*(pi+c0) < F(101, 10)
    assert 3*c1/32 < F(101, 1000)
    assert (F(3, 2)+3*c1/32)/g**2 < F(101, 1000)
    gap = (F(1, 4)-F(101, 1000))*g**3-F(101, 10)
    assert gap > 0
    # Removing centers at distance <= l_i + l(x) costs 4+2 per inverse radius.
    a = F(15, 2)
    b = 6*F(81, 7)/(1-a/294)
    assert b < 72
    assert 9*g == F(369, 10) and 8*g/7 < F(47, 10)
    cost = (F(369, 10)+F(47, 10)*a)*72
    assert cost < 5200 and 5200*F(9, 8) == 5850
    print(f"ALL PASS: gap {float(gap):.6f}, mass {float(b):.4f}, cost {float(cost):.2f}")


if __name__ == "__main__":
    main()
