"""Full leading coefficients at both horizontal signs for notes/lame-fourier.md.

Use the theta heat series independently of the cylinder argument. Keep the
character variable symbolic to catch any exceptional torsion cancellations.
Also check the triangular trigonometric spectrum and the exceptional zero mode.
"""
import sympy as sp
from check_elliptic_weight import X, cusp_order, g2, g3, generator, lame


def main():
    y = sp.Symbol("y")
    w = y**2
    for n in range(1, 7):
        poly = generator(lame(n))
        # Heat polynomial at q=0 in units pi=1, including every root multiplicity.
        nodes = sp.prod((X-sp.I*k)**((n+1-abs(k))//2) for k in range(1-n, n))
        deg = n*(n+1)//2
        trig = poly.subs({g2: sp.Rational(4, 3), g3: sp.Rational(8, 27)})
        heat = sum(sp.diff(trig, X, 2*l)/(6**l*sp.factorial(l)) for l in range(deg//2+1))
        assert sp.expand(heat-nodes) == 0
        for half in (False, True):
            m = (n + int(half)) // 2
            power = m**2 if half else m*(m+1)
            shape = (w - 1/w)**m
            if not half and n % 2:
                shape *= (w+1)/(w-1)
            order, actual = cusp_order(poly, half, power, leading=True)
            ratio = sp.cancel(actual / shape)
            assert order == power and ratio.is_number and ratio != 0 and not ratio.has(sp.Float)
            expected = (-1)**m * nodes.subs(X, -sp.I*(2*m+int(not half)))
            assert sp.expand(ratio-expected) == 0
            print(n, int(half), order, ratio)
    for n in range(1, 51):
        for half in (False, True):
            delta = (n - int(half)) % 2
            degrees = list(range(1 if n % 2 else 2, n+1, 2))
            modes = [d-delta for d in degrees]
            assert modes == list(range(int(half) or (0 if n % 2 else 2), n+1, 2))
            # Normalize the trig eigenfunction at infinity, propagate up to pole n.
            for idx, j in enumerate(modes):
                coefficient = sp.Integer(1)
                for d in degrees[idx:-1]:
                    coefficient *= sp.Rational(d*(d+1)-n*(n+1), (d+2-delta)**2-j**2)
                assert coefficient != 0
    print("ALL PASS exact leading character factors through n=6, trig branches through n=50")


if __name__ == "__main__":
    main()
