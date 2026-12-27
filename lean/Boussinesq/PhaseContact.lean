import Mathlib

/-! #215. Local sign and impulse uniqueness given the analytic contact equations. -/
namespace Boussinesq.PhaseContact

theorem left_sign {t u c : ℝ} (ht : 0 < t) (hu : t < u) (hc : c ≤ 1) :
    c - u^2/t^2 < 0 := by
  apply sub_neg.mpr
  refine hc.trans_lt ((lt_div_iff₀ (by positivity : 0 < t^2)).mpr ?_)
  nlinarith

theorem angular {w b : ℝ} (hw : 0 < w) (h : w*b/2 = 3*w*b/2) : b = 0 :=
  (mul_eq_zero.mp (show w*b = 0 by linarith)).resolve_left hw.ne'

theorem unique_length {D L R Y x y : ℝ} (hL : 0 < L) (hD : L ≤ D)
    (hR : 0 < R) (hY : Y ≠ 0) (hx : 0 < x) (hy : 0 < y)
    (h : D*R + (D*R*(D-L)+2*Y^2)/x = D*R + (D*R*(D-L)+2*Y^2)/y) :
    x = y := by
  have hd := hL.trans_le hD
  have hdl := sub_nonneg.mpr hD
  have hp : 0 < D*R*(D-L)+2*Y^2 := by positivity
  exact (mul_left_cancel₀ hp.ne' ((div_eq_div_iff hx.ne' hy.ne').mp
    (add_left_cancel h))).symm

end Boussinesq.PhaseContact
