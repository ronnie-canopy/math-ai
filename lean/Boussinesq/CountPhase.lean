import Mathlib

/-! IV.4.1, proposed #317. Here z denotes the reciprocal spectral
parameter. The analytic norm and Jensen arguments are separate. -/
namespace Boussinesq.CountPhase

open scoped ComplexConjugate

theorem characteristic (q p : ℝ) (z t : ℂ) :
    let u : ℂ := -q * z / 2
    let v : ℂ := -Complex.I * p * z^2
    let s := z * conj z
    Matrix.det (!![t, -conj u / 2, -conj v / 2;
                     -u / 2, t, -conj u / 2;
                     -v / 2, -u / 2, t] : Matrix (Fin 3) (Fin 3) ℂ) =
        t * (t^2 - ((q : ℂ)^2 * s / 2 + (p : ℂ)^2 * s^2) / 4) := by
  dsimp
  rw [Matrix.det_fin_three]
  have ht : conj (2 : ℂ) = 2 := by
    rw [show (2 : ℂ) = 1 + 1 by norm_num, map_add, map_one]
  simp [Complex.conj_I, ht]
  ring_nf
  simp [Complex.I_sq]
  ring

end Boussinesq.CountPhase
