import Mathlib.Tactic
import Mathlib.Analysis.SpecificLimits.Basic

/-!
Prepared for Lotfi Hermi by Codex. The disk formula for ζ(3) in tex/ball-zeta-integer-values.tex, from the
recurrences for the Rayleigh sums. The first sum, the recurrences and convergence are hypotheses.
-/

open Filter Finset Topology
namespace DiskZeta
noncomputable section

def s₂ (l : ℕ) : ℝ := 1/(16*(l+1:ℝ)^2*(l+2))
def s₃ (l : ℕ) : ℝ := 1/(32*(l+1:ℝ)^3*(l+2)*(l+3))
def tail (l : ℕ) : ℝ := (1/(l+1:ℝ) - 1/(l+2:ℝ))/4

lemma mode (l : ℕ) :
    1/(l+1:ℝ)^3 = 24*s₂ l + 64*s₃ l - (tail l - tail (l+1)) := by
  unfold tail s₂ s₃
  push_cast
  rw [show (l:ℝ)+1+1 = l+2 by ring, show (l:ℝ)+1+2 = l+3 by ring]
  field_simp
  ring

/-- One radial copy and two copies at each positive angular order. -/
def trace (s : ℕ → ℝ) (n : ℕ) := 2*(∑ l ∈ range n, s l) - s 0

theorem disk {T₂ T₃ : ℝ}
    (h₂ : Tendsto (trace s₂) atTop (𝓝 T₂))
    (h₃ : Tendsto (trace s₃) atTop (𝓝 T₃)) :
    Tendsto (fun n => ∑ l ∈ range n, 1/(l+1:ℝ)^3) atTop
      (𝓝 (5/12 + 12*T₂ + 32*T₃)) := by
  have h : Tendsto (fun n : ℕ => 1/(n+1:ℝ)) atTop (𝓝 0) := tendsto_one_div_add_atTop_nhds_zero_nat
  have ht : Tendsto tail atTop (𝓝 0) := by
    have u := (h.sub (h.comp (tendsto_add_atTop_nat 1))).div_const 4
    unfold tail
    simpa [Function.comp_def, add_assoc, one_add_one_eq_two] using u
  have e : (fun n => ∑ l ∈ range n, 1/(l+1:ℝ)^3) =
      fun n => 5/12 + 12*trace s₂ n + 32*trace s₃ n + tail n := by
    funext n
    simp_rw [mode]
    rw [sum_sub_distrib, sum_range_sub', sum_add_distrib, ← mul_sum, ← mul_sum]
    unfold trace
    norm_num [s₂, s₃, tail]
    ring
  rw [e]
  simpa using (((tendsto_const_nhds (x := (5/12:ℝ))).add
    (h₂.const_mul 12)).add (h₃.const_mul 32) |>.add ht)

/-- Only the first two convolution recurrences are needed from Bessel theory. -/
theorem from_recurrence (a b c : ℕ → ℝ)
    (base : ∀ l : ℕ, a l = 1/(4*(l+1:ℝ)))
    (second : ∀ l : ℕ, (l+2:ℝ)*b l = a l*a l)
    (third : ∀ l : ℕ, (l+3:ℝ)*c l = a l*b l + b l*a l)
    {T₂ T₃ : ℝ} (h₂ : Tendsto (trace b) atTop (𝓝 T₂))
    (h₃ : Tendsto (trace c) atTop (𝓝 T₃)) :
    Tendsto (fun n => ∑ l ∈ range n, 1/(l+1:ℝ)^3) atTop
      (𝓝 (5/12 + 12*T₂ + 32*T₃)) := by
  have hb : b = s₂ := by
    funext l
    apply mul_left_cancel₀ (by positivity : (l+2:ℝ) ≠ 0)
    rw [second, base, s₂]
    field_simp
    ring
  have hc : c = s₃ := by
    funext l
    apply mul_left_cancel₀ (by positivity : (l+3:ℝ) ≠ 0)
    rw [third, base, hb, s₂, s₃]
    field_simp
    ring
  rw [hb] at h₂
  rw [hc] at h₃
  exact disk h₂ h₃

end
end DiskZeta
#print axioms DiskZeta.from_recurrence
#print axioms DiskZeta.disk
