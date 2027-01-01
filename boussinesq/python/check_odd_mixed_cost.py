"""#230. Local scales for higher coefficient costs, against exact free jets.

Test observability by the Taylor rank criterion, including failure at zero,
and the powers for local flux absorption and counting by exact arithmetic.
These tests do not prove uniform observability after perturbation.
"""

import sympy as sp


def main():
    length, kappa, energy = sp.symbols("L kappa E", positive=True)
    for n in range(3, 18, 2):
        k = n // 2
        companion = sp.eye(n)[1:, :].col_join(sp.zeros(1, n))
        companion[-1, 0] = -sp.I*energy
        # The first n derivatives of u^(k) are rows of the kth power.
        obs = companion**k
        assert sp.expand(obs.det()-(-sp.I*energy)**k) == 0
        assert obs.subs(energy, 0).rank() == n-k
        for d in range(1, n-1):
            a = n-1-d
            for b in range(a, n-1):
                for exponent in (a, b):
                    weight = length**(n-1-exponent)
                    assert weight/length**(2*k) == length**(-exponent)
                    assert sp.simplify(kappa**exponent / (weight*kappa**(2*k))
                                       - (kappa*length)**(exponent-2*k)) == 0
                for order in range(n-1-b, d+1):
                    assert a <= n-1-order <= b
                    # Two factors and the differentiated multiplier.
                    for j in range(1, order+1):
                        flux = length**(1-j)*length**(-(order-j))
                        assert flux*length**(-(n-1-order)) == length**(1-2*k)
            # With a scalar term, compare the long-cell test at E h^(n-1)=1.
            h = energy**(-sp.Rational(1, n-1))
            assert sp.simplify(energy**sp.Rational(n-2, n-1)*h**(2*k)-h) == 0
        print(n, "free determinant", obs.det())
    print("ALL PASS")


if __name__ == "__main__":
    main()
