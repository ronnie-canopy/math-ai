"""Recovery III, order four: the sign effect at a gap centre is a product of two edge coefficients.

For bumps of strengths A (left) and B (right) let D(A, B) be the change of the diagonal when the sign of B is
reversed. The product law gives D(A, A) D(B, B) = D(A, B) D(B, A) up to exponentially small terms, although
D itself is not bilinear at large strength. The reflection y -> 1 - y of an even bump gives D(A, B) = D(B, A).
Uses the power series solver of check_diagonal_signs.py, which knows nothing of the path series.
"""
import mpmath as mp
from check_diagonal_signs import diagonal

ONE = mp.mpf(1)


def change(h, left, right):
    return (diagonal(4, h, (0, left, right, 0), ONE)
            - diagonal(4, h, (0, left, -right, 0), ONE)).real


weak, strong = mp.mpf(3), mp.mpf(900)
for kappa in (4, 6, 8):
    h = ONE / kappa
    ww, ss, ws, sw = (change(h, *pair) for pair in ((weak, weak), (strong, strong), (weak, strong), (strong, weak)))
    bilinear = ws / ww * weak / strong - 1  # zero if D were bilinear
    defect = ww * ss / (ws * sw) - 1
    print(f"kappa={kappa}: departure from bilinearity {mp.nstr(bilinear, 4)}, product defect {mp.nstr(defect, 4)}")
    assert abs(ws / sw - 1) < mp.mpf(10) ** -20
    assert abs(bilinear) > 1e-3 and abs(defect) < abs(bilinear) * mp.exp(-kappa)
print("PASS")
