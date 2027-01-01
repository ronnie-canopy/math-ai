import Mathlib

/-!
Paper X, Proposition 5.2. Two inferences on dimensions, after the quotient by the radical of the flux form and for avoiding
polynomial jets. The bounds on the subspaces are hypotheses, see notes/smooth-parity.md.
-/

namespace Boussinesq.FluxQuotient

/-- Dimensions in the quotient by the radical. The two isotropic images
saturate the quotient, and the two intersections span the radical. -/
theorem split (l r a b d z q : ℕ)
    (ha : a ≤ l) (hb : b ≤ r) (hq : q + d + z = l + r)
    (hl : 2 * (l-a) ≤ q) (hr : 2 * (r-b) ≤ q) (hz : a+b ≤ z+d) :
    a+b = z+d ∧ 2*(l-a) = q ∧ 2*(r-b) = q := by
  omega

/-- With B = A ∩ Lᗮ, T = R ∩ A, use the dimensions of B+T and
L+(B ∩ T) to bound the image of Aᗮ modulo L+T. -/
theorem escape (k m l b t c h rank : ℕ) (hm : m < k)
    (ha : b + t ≤ m + h) (hi : l + h ≤ k + c)
    (hz : 2*k + 1 + c ≤ rank + l + b + t) :
    k+1-m ≤ rank ∧ 2 ≤ rank := by
  omega

end Boussinesq.FluxQuotient
