"""The curve of Matveev and Smirnov, Lett. Math. Phys. 14 (1987), 25-31: w^4 = (l - E1)(l - E2)(l - E3)(l - E4), E_k real.

With P0 = (0, E1) at infinity, z = w/(l - E1) and y = 1/(l - E1) have poles of orders 3 and 4 there. After an affine
change of y and z the curve is z^4 = C(y), C = (y - r1)(y - r2)(y - r3) with r1 < r2 < r3 and r1 + r2 + r3 = 0.
  1. the change of variables, symbolically;
  2. du5 = C^(-3/4) dy / 4 up to sign. Its real periods are combinations of A = int_{r1}^{r2} C^(-3/4) dy and
     B = int_{r3}^{inf} C^(-3/4) dy, because sqrt(2) int_{r2}^{r3} |C|^(-3/4) dy = A + B. So the orbits (x, t) are dense
     in the real components unless A/B is rational. A/B depends on the curve.
"""

import numpy as np
import sympy as sp
from scipy.integrate import quad

lam, w, a, b, c = sp.symbols("lam w a b c")
y, z = 1 / lam, w / lam  # E1 = 0, E2 = a, E3 = b, E4 = c
residual = sp.simplify((z**4 - (1 - a * y) * (1 - b * y) * (1 - c * y)).subs(w, (lam * (lam - a) * (lam - b) * (lam - c)) ** sp.Rational(1, 4)))
print("z^4 = (1 - a y)(1 - b y)(1 - c y):", residual == 0)
assert residual == 0


def integral(roots: tuple[float, float, float], which: int) -> float:
    """int |C|^(-3/4) dy over (r1, r2), (r2, r3) or (r3, inf), with the endpoint singularities removed by y = r + s^4."""

    def piece(end: float, sign: float, length: float) -> float:
        others = [r for r in roots if r != end]

        def f(s: float) -> float:
            p = end + sign * s**4
            return 4 * abs((p - others[0]) * (p - others[1])) ** -0.75

        return quad(f, 0, length**0.25 if np.isfinite(length) else np.inf, limit=400)[0]

    if which == 2:
        return piece(end=roots[2], sign=1.0, length=np.inf)
    lo, hi = roots[which], roots[which + 1]
    return piece(end=lo, sign=1.0, length=(hi - lo) / 2) + piece(end=hi, sign=-1.0, length=(hi - lo) / 2)


for r in ((-1.7, -0.4, 2.1), (-2.0, 0.9, 1.1), (-1.1, -0.9, 2.0), (-1.0, 0.0, 1.0)):
    big_a, middle, big_b = (integral(roots=r, which=k) for k in range(3))
    print(r, f"sqrt(2) J - (A + B) = {np.sqrt(2) * middle - big_a - big_b:.1e}, A/B = {big_a / big_b:.8f}")
    assert abs(np.sqrt(2) * middle - big_a - big_b) < 1e-7
