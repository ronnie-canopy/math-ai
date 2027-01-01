import Mathlib.Analysis.SpecialFunctions.Trigonometric.Deriv
import Mathlib.Analysis.SpecialFunctions.Trigonometric.ArctanDeriv
import Mathlib.Analysis.Calculus.Deriv.MeanValue
import Mathlib.Tactic

/-!
Prepared for Lotfi Hermi. Claude proved the algebra for the three arms.
Codex formalized the lifted join, the phase recursion and the conditional spectral bounds.

Two triples of angles in (0, π), each with cotangents summing to zero, describe two stars
with three arms whose first eigenvalue is one. The theorems say that the star with the arms
added has at least two eigenvalues up to one. The recursion describes free edges.
The floor agrees with interval elimination. Identifying that index with the spectral
count remains a hypothesis. The final section includes scalar steps through rank four.
They also cover inequalities for circles, reflection and terminal reduction.
The operator arguments and sharp examples are outside this file.
-/

noncomputable section
namespace TreePhase
open Real

/-- Cotangent written out, to fix the convention. -/
def ct (x : ℝ) : ℝ := cos x / sin x

lemma ct_add {x y : ℝ} (hx : sin x ≠ 0) (hy : sin y ≠ 0) :
    ct (x + y) = (ct x * ct y - 1) / (ct x + ct y) := by
  have h : ct x + ct y = sin (x + y) / (sin x * sin y) := by
    unfold ct; rw [sin_add]; field_simp; ring
  have k : ct x * ct y - 1 = cos (x + y) / (sin x * sin y) := by
    unfold ct; rw [cos_add]; field_simp
  rw [h, k]; unfold ct
  rw [div_div_div_cancel_right₀ (mul_ne_zero hx hy)]

lemma sum_eq {x y : ℝ} (hx : sin x ≠ 0) (hy : sin y ≠ 0) :
    (ct x + ct y) * (sin x * sin y) = sin (x + y) := by
  unfold ct; rw [sin_add]; field_simp; ring

lemma ct_sum_pos {x y : ℝ} (hx : 0 < x) (hx' : x < π) (hy : 0 < y) (hy' : y < π)
    (h : x + y < π) : 0 < ct x + ct y := by
  have a := sin_pos_of_pos_of_lt_pi hx hx'
  have b := sin_pos_of_pos_of_lt_pi hy hy'
  have c := sin_pos_of_pos_of_lt_pi (add_pos hx hy) h
  rw [← sum_eq a.ne' b.ne'] at c
  exact (pos_iff_pos_of_mul_pos c).mpr (mul_pos a b)

/-- The algebra: Cauchy's inequality for the differences and for the constant. -/
lemma core {a b c a' b' c' : ℝ} (h : a + b + c = 0) (h' : a' + b' + c' = 0)
    (hb : 0 < b + b') (hc : 0 < c + c') :
    (a * a' - 1) / (a + a') + (b * b' - 1) / (b + b') + (c * c' - 1) / (c + c') < 0 := by
  obtain rfl : a = -(b + c) := by linarith
  obtain rfl : a' = -(b' + c') := by linarith
  have hs : 0 < (b + b') + (c + c') := by linarith
  have e : (-(b + c) * -(b' + c') - 1) / (-(b + c) + -(b' + c'))
      = -(((b + c) * (b' + c') - 1) / ((b + b') + (c + c'))) := by
    rw [← div_neg]; congr 1 <;> ring
  have key : (-(b + c) * -(b' + c') - 1) / (-(b + c) + -(b' + c')) + (b * b' - 1) / (b + b')
      + (c * c' - 1) / (c + c')
      = -((b * c' - c * b') ^ 2 + (b + b') ^ 2 + (c + c') ^ 2 + (b + b') * (c + c'))
        / ((b + b') * (c + c') * ((b + b') + (c + c'))) := by
    rw [e]; field_simp; ring
  rw [key]
  apply div_neg_of_neg_of_pos
  · nlinarith [sq_nonneg (b * c' - c * b'), mul_pos hb hc, sq_nonneg (b + b'), sq_nonneg (c + c')]
  · positivity

variable {a b c a' b' c' : ℝ}

/-- At least one of the three added arms is longer than π, or exactly π. -/
theorem not_all_lt (ha : 0 < a ∧ a < π) (hb : 0 < b ∧ b < π) (hc : 0 < c ∧ c < π)
    (ha' : 0 < a' ∧ a' < π) (hb' : 0 < b' ∧ b' < π) (hc' : 0 < c' ∧ c' < π)
    (h : ct a + ct b + ct c = 0) (h' : ct a' + ct b' + ct c' = 0) :
    ¬ (a + a' < π ∧ b + b' < π ∧ c + c' < π) := by
  rintro ⟨x, y, z⟩
  have := ct_sum_pos ha.1 ha.2 ha'.1 ha'.2 x
  have := ct_sum_pos hb.1 hb.2 hb'.1 hb'.2 y
  have := ct_sum_pos hc.1 hc.2 hc'.1 hc'.2 z
  linarith

/-- If the other two stay below π, the cotangents of the added arms have negative sum. -/
theorem one_gt (ha : 0 < a ∧ a < π) (hb : 0 < b ∧ b < π) (hc : 0 < c ∧ c < π)
    (ha' : 0 < a' ∧ a' < π) (hb' : 0 < b' ∧ b' < π) (hc' : 0 < c' ∧ c' < π)
    (h : ct a + ct b + ct c = 0) (h' : ct a' + ct b' + ct c' = 0)
    (y : b + b' < π) (z : c + c' < π) :
    ct (a + a') + ct (b + b') + ct (c + c') < 0 := by
  have s : ∀ {t : ℝ}, 0 < t ∧ t < π → sin t ≠ 0 :=
    fun h => (sin_pos_of_pos_of_lt_pi h.1 h.2).ne'
  rw [ct_add (s ha) (s ha'), ct_add (s hb) (s hb'), ct_add (s hc) (s hc')]
  exact core h h' (ct_sum_pos hb.1 hb.2 hb'.1 hb'.2 y) (ct_sum_pos hc.1 hc.2 hc'.1 hc'.2 z)


/- Full lifted phase, including simultaneous poles (Codex). -/

def ac (t : ℝ) : ℝ := π / 2 - arctan t

lemma ac_range (t : ℝ) : 0 < ac t ∧ ac t < π := by
  unfold ac
  constructor <;> linarith [arctan_lt_pi_div_two t, neg_pi_div_two_lt_arctan t]

lemma ct_ac (t : ℝ) : ct (ac t) = t := by
  unfold ac ct
  rw [cos_pi_div_two_sub, sin_pi_div_two_sub, ← tan_eq_sin_div_cos, tan_arctan]

lemma ct_flip (x : ℝ) : ct (π - x) = -ct x := by
  unfold ct
  rw [sin_pi_sub, cos_pi_sub, neg_div]

lemma ct_shift (x : ℝ) : ct (x - π) = ct x := by
  unfold ct
  rw [sin_sub_pi, cos_sub_pi, neg_div_neg_eq]

lemma ct_desc {x y : ℝ} (hx : 0 < x) (hy : y < π) (h : x < y) : ct y < ct x := by
  have hs := sin_pos_of_pos_of_lt_pi (sub_pos.mpr h) (show y - x < π by linarith)
  rw [sin_sub] at hs
  apply (div_lt_div_iff₀ (sin_pos_of_pos_of_lt_pi (hx.trans h) hy)
    (sin_pos_of_pos_of_lt_pi hx (h.trans hy))).mpr
  nlinarith

lemma ct_order {x y : ℝ} (hx : x < π) (hy : 0 < y) (h : ct y ≤ ct x) : x ≤ y := by
  by_contra! hxy
  exact (ct_desc hy hx hxy).not_ge h

def turn (x : ℝ) : ℝ := (⌊x / π⌋ : ℤ) * π
def part (x : ℝ) := x - turn x
def inner (x y : ℝ) : ℝ := if x = 0 ∨ y = 0 then 0 else ac (ct x + ct y)

/-- Equation (2.1), with the fractional output zero at either pole. -/
def join (x y : ℝ) := turn x + turn y + inner (part x) (part y)

lemma part_range (x : ℝ) : 0 ≤ part x ∧ part x < π := by
  have lo := (le_div_iff₀ pi_pos).mp (Int.floor_le (x / π))
  have hi := (div_lt_iff₀ pi_pos).mp (Int.lt_floor_add_one (x / π))
  unfold part turn
  constructor <;> linarith

lemma turn_zero {x : ℝ} (h : 0 ≤ x ∧ x < π) : turn x = 0 := by
  have hz : ⌊x / π⌋ = 0 := by
    rw [Int.floor_eq_iff, Int.cast_zero, zero_add]
    exact ⟨div_nonneg h.1 pi_pos.le, (div_lt_one pi_pos).mpr h.2⟩
  simp [turn, hz]

lemma turn_shift (x : ℝ) (i : ℤ) : turn (x + i * π) = turn x + i * π := by
  unfold turn
  rw [add_div, mul_div_cancel_right₀ _ pi_pos.ne', Int.floor_add_intCast, Int.cast_add, add_mul]

lemma join_shift (x y : ℝ) (i j : ℤ) :
    join (x + i * π) (y + j * π) = join x y + i * π + j * π := by
  unfold join part
  rw [turn_shift, turn_shift, add_sub_add_right_eq_sub, add_sub_add_right_eq_sub]
  ring

lemma join_comm (x y : ℝ) : join x y = join y x := by
  simp only [join, inner, or_comm, add_comm]

lemma inner_bounds (x y : ℝ) : 0 ≤ inner x y ∧ inner x y < π := by
  unfold inner
  split
  · exact ⟨le_rfl, pi_pos⟩
  · exact ⟨(ac_range _).1.le, (ac_range _).2⟩

lemma inner_eq {x y : ℝ} (hx : 0 < x) (hy : 0 < y) :
    inner x y = ac (ct x + ct y) := by
  simp [inner, hx.ne', hy.ne']

lemma join_small {x y : ℝ} (hx : 0 ≤ x ∧ x < π) (hy : 0 ≤ y ∧ y < π) :
    join x y = inner x y := by
  simp [join, part, turn_zero hx, turn_zero hy]

lemma join_mono_left {x z : ℝ} (y : ℝ) (h : x ≤ z) : join x y ≤ join z y := by
  have hf : ⌊x/π⌋ ≤ ⌊z/π⌋ := Int.floor_mono (div_le_div_of_nonneg_right h pi_pos.le)
  rcases hf.eq_or_lt with he|hl
  · have ht : turn x = turn z := by simp [turn, he]
    have hp : part x ≤ part z := by unfold part; rw [ht]; linarith
    unfold join
    rw [ht]
    apply add_le_add_right
    by_cases hv : part x = 0 ∨ part y = 0
    · rw [inner, if_pos hv]
      exact (inner_bounds _ _).1
    push Not at hv
    have hx := lt_of_le_of_ne (part_range x).1 (Ne.symm hv.1)
    have hy := lt_of_le_of_ne (part_range y).1 (Ne.symm hv.2)
    rw [inner_eq hx hy, inner_eq (hx.trans_le hp) hy]
    apply ct_order (ac_range _).2 (ac_range _).1
    rw [ct_ac, ct_ac]
    rcases hp.eq_or_lt with e|l
    · rw [e]
    · exact add_le_add_left (ct_desc hx (part_range z).2 l).le _
  · have hi : (⌊x/π⌋ : ℝ) + 1 ≤ (⌊z/π⌋ : ℝ) := by exact_mod_cast hl
    have ht : turn x + π ≤ turn z := by
      unfold turn
      linarith [mul_le_mul_of_nonneg_right hi pi_pos.le]
    unfold join
    linarith [(inner_bounds (part x) (part y)).2, (inner_bounds (part z) (part y)).1]

lemma join_mono {x y z w : ℝ} (hx : x ≤ z) (hy : y ≤ w) : join x y ≤ join z w := by
  apply le_trans (join_mono_left y hx)
  rw [join_comm z, join_comm z w]
  exact join_mono_left z hy


lemma join_pos_small {x y : ℝ} (hx : 0 < x ∧ x < π) (hy : 0 < y ∧ y < π) :
    join x y = ac (ct x + ct y) := by
  rw [join_small ⟨hx.1.le, hx.2⟩ ⟨hy.1.le, hy.2⟩, inner_eq hx.1 hy.1]

lemma sum_over {x y : ℝ} (hx : 0 < x ∧ x < π) (hy : 0 < y ∧ y < π)
    (h : ct x + ct y < 0) : π < x + y := by
  by_contra! hxy
  rcases hxy.eq_or_lt with e|l
  · have ey : y = π - x := by linarith
    rw [ey, ct_flip] at h
    linarith
  · exact (ct_sum_pos hx.1 hx.2 hy.1 hy.2 l).not_ge h.le

lemma join_pi (x y : ℝ) : join (x + π) y = join x y + π := by
  simpa using join_shift x y 1 0

lemma join_bound (x y : ℝ) (hx : 0 ≤ x) (hy : 0 ≤ y) : 0 ≤ join x y := by
  have he := join_small (x := 0) (y := 0) ⟨le_rfl, pi_pos⟩ ⟨le_rfl, pi_pos⟩
  rw [inner, if_pos (Or.inl rfl)] at he
  exact he ▸ join_mono hx hy

/-- One specified sum reaches π. The other two sums may themselves be poles. -/
lemma one_large (ha : 0 < a ∧ a < π) (hb : 0 < b ∧ b < π) (hc : 0 < c ∧ c < π)
    (ha' : 0 < a' ∧ a' < π) (hb' : 0 < b' ∧ b' < π) (hc' : 0 < c' ∧ c' < π)
    (h : ct a + ct b + ct c = 0) (h' : ct a' + ct b' + ct c' = 0)
    (x : π ≤ a + a') : 2*π - (c+c') ≤ join (a+a') (b+b') := by
  have hb0 := add_pos hb.1 hb'.1
  have hc0 := add_pos hc.1 hc'.1
  have sh : join (a+a') (b+b') = join (a+a'-π) (b+b') + π := by
    simpa using join_pi (a+a'-π) (b+b')
  rw [sh]
  by_cases z : π ≤ c+c'
  · linarith [join_bound _ _ (sub_nonneg.mpr x) hb0.le]
  by_cases y : π ≤ b+b'
  · have hh := join_pi (b+b'-π) (a+a'-π)
    rw [sub_add_cancel] at hh
    rw [join_comm, hh]
    linarith [join_bound _ _ (sub_nonneg.mpr y) (sub_nonneg.mpr x)]
  push Not at y z
  have xlt := sum_over ha ha' (by
    linarith [ct_sum_pos hb.1 hb.2 hb'.1 hb'.2 y, ct_sum_pos hc.1 hc.2 hc'.1 hc'.2 z])
  have key := one_gt ha hb hc ha' hb' hc' h h' y z
  have hp : 0 < a+a'-π ∧ a+a'-π < π := ⟨by linarith, by linarith [ha.2, ha'.2]⟩
  rw [join_pos_small hp ⟨hb0,y⟩, ct_shift]
  have hh : π-(c+c') ≤ ac (ct (a+a') + ct (b+b')) := by
    apply ct_order (by linarith) (ac_range _).1
    rw [ct_flip, ct_ac]
    linarith
  linarith

lemma star_join (ha : 0 < a ∧ a < π) (hb : 0 < b ∧ b < π) (hc : 0 < c ∧ c < π)
    (ha' : 0 < a' ∧ a' < π) (hb' : 0 < b' ∧ b' < π) (hc' : 0 < c' ∧ c' < π)
    (h : ct a + ct b + ct c = 0) (h' : ct a' + ct b' + ct c' = 0) :
    2*π - (c+c') ≤ join (a+a') (b+b') := by
  by_cases x : π ≤ a+a'
  · exact one_large ha hb hc ha' hb' hc' h h' x
  by_cases y : π ≤ b+b'
  · rw [join_comm]
    exact one_large hb ha hc hb' ha' hc' (by linarith) (by linarith) y
  push Not at x y
  have z := sum_over hc hc' (by
    linarith [ct_sum_pos ha.1 ha.2 ha'.1 ha'.2 x, ct_sum_pos hb.1 hb.2 hb'.1 hb'.2 y])
  have key := one_gt hc ha hb hc' ha' hb' (by linarith) (by linarith) x y
  rw [join_pos_small ⟨add_pos ha.1 ha'.1,x⟩ ⟨add_pos hb.1 hb'.1,y⟩]
  apply ct_order (by linarith) (ac_range _).1
  rw [show 2*π-(c+c') = π-(c+c'-π) by ring, ct_flip, ct_shift, ct_ac]
  linarith

lemma join_base (ha : 0 ≤ a ∧ a < π) (hb : 0 ≤ b ∧ b < π)
    (ha' : 0 ≤ a' ∧ a' < π) (hb' : 0 ≤ b' ∧ b' < π) :
    join a b + join a' b' ≤ join (a+a') (b+b') := by
  by_cases e : a = 0 ∨ b = 0
  · rw [join_small ha hb, inner, if_pos e, zero_add]
    exact join_mono (le_add_of_nonneg_left ha.1) (le_add_of_nonneg_left hb.1)
  by_cases f : a' = 0 ∨ b' = 0
  · rw [join_small ha' hb', inner, if_pos f, add_zero]
    exact join_mono (le_add_of_nonneg_right ha'.1) (le_add_of_nonneg_right hb'.1)
  push Not at e f
  have A := And.intro (lt_of_le_of_ne ha.1 (Ne.symm e.1)) ha.2
  have B := And.intro (lt_of_le_of_ne hb.1 (Ne.symm e.2)) hb.2
  have C := And.intro (lt_of_le_of_ne ha'.1 (Ne.symm f.1)) ha'.2
  have D := And.intro (lt_of_le_of_ne hb'.1 (Ne.symm f.2)) hb'.2
  have h := ac_range (ct a + ct b)
  have k := ac_range (ct a' + ct b')
  have u : 0 < π - ac (ct a + ct b) ∧ π - ac (ct a + ct b) < π :=
    ⟨sub_pos.mpr h.2, sub_lt_self _ h.1⟩
  have v : 0 < π - ac (ct a' + ct b') ∧ π - ac (ct a' + ct b') < π :=
    ⟨sub_pos.mpr k.2, sub_lt_self _ k.1⟩
  have key := star_join A B u C D v (by rw [ct_flip, ct_ac]; ring)
    (by rw [ct_flip, ct_ac]; ring)
  rw [join_pos_small A B, join_pos_small C D]
  linarith

/-- Lemma 3.1, including input poles and poles of both sums. -/
theorem vertex (x y z w : ℝ) : join x y + join z w ≤ join (x+z) (y+w) := by
  have step := join_base (part_range x) (part_range y) (part_range z) (part_range w)
  have split (u v : ℝ) : join u v = join (part u) (part v) + turn u + turn v := by
    rw [join_small (part_range u) (part_range v)]
    unfold join
    ring
  have sh := join_shift (part x + part z) (part y + part w)
    (⌊x/π⌋ + ⌊z/π⌋) (⌊y/π⌋ + ⌊w/π⌋)
  rw [Int.cast_add, Int.cast_add, add_mul, add_mul] at sh
  change join (part x + part z + (turn x + turn z)) (part y + part w + (turn y + turn w)) =
    join (part x + part z) (part y + part w) + (turn x + turn z) + (turn y + turn w) at sh
  have r (u v : ℝ) : part u + part v + (turn u + turn v) = u+v := by unfold part; ring
  rw [r, r] at sh
  rw [split x y, split z w, sh]
  linarith



lemma join_nat_shift (x y : ℝ) (i j : ℕ) :
    join (x + i * π) (y + j * π) = join x y + i * π + j * π := by
  simpa using join_shift x y (i : ℤ) (j : ℤ)

lemma join_mul (x y : ℝ) (m : ℕ) :
    m * join x y ≤ join (m*x) (m*y) := by
  induction m with
  | zero =>
    simp only [Nat.cast_zero, zero_mul]
    exact join_bound _ _ le_rfl le_rfl
  | succ m ih =>
    simp only [Nat.cast_succ, add_mul, one_mul]
    exact le_trans (add_le_add_left ih _) (vertex _ _ _ _)

/-- A phase computation on a rooted free tree. A vertex of higher degree is a
sequence of binary joins. A Neumann start or release of the root adds π/2. -/
inductive Phase where
  | fixed
  | edge (length : ℝ) (child : Phase)
  | branch (left right : Phase)
  | neumann (child : Phase)

def Phase.eval : Phase → ℝ → ℝ
  | .fixed, _ => 0
  | .edge l a, t => a.eval t + l*t
  | .branch a b, t => join (a.eval t) (b.eval t)
  | .neumann a, t => a.eval t + π/2

def Phase.tips : Phase → ℕ
  | .fixed => 0
  | .edge _ a => a.tips
  | .branch a b => a.tips + b.tips
  | .neumann a => a.tips + 1

/-- Equation (3.2) for arbitrary compositions of free edges and Dirichlet joins. -/
theorem Phase.superadd (P : Phase) (h : P.tips = 0) (t u : ℝ) :
    P.eval t + P.eval u ≤ P.eval (t+u) := by
  induction P with
  | fixed => simp [eval]
  | edge l a ih =>
    simp only [eval, mul_add]
    linarith [ih h]
  | branch a b ia ib =>
    simp only [tips, Nat.add_eq_zero_iff] at h
    exact le_trans (vertex _ _ _ _) (join_mono (ia h.1) (ib h.2))
  | neumann a ih => simp [tips] at h

/-- Each Neumann start or release costs at most floor(m/2) full turns.
Keep these losses on the upper side so no intermediate phase is negative. -/
theorem Phase.dilate (P : Phase) (m : ℕ) (t : ℝ) :
    m * P.eval t ≤ P.eval (m*t) + (↑(m/2 * P.tips) : ℝ)*π := by
  induction P with
  | fixed => simp [eval, tips]
  | edge l a ih =>
    simp only [eval, tips]
    linarith
  | branch a b ia ib =>
    have hs := join_mono ia ib
    rw [join_nat_shift] at hs
    simp only [eval, tips, Nat.mul_add, Nat.cast_add]
    linarith [le_trans (join_mul (a.eval t) (b.eval t) m) hs]
  | neumann a ih =>
    have h : (m : ℝ) ≤ 2*(↑(m/2 : ℕ) : ℝ) + 1 := by
      exact_mod_cast (show m ≤ 2*(m/2) + 1 by omega)
    simp only [eval, tips, Nat.mul_add, Nat.mul_one, Nat.cast_add]
    linarith [mul_le_mul_of_nonneg_right h pi_pos.le]

/-- The spectral input from Section 2. Indices start at one. This statement is
an explicit hypothesis, not a formal construction of a graph Laplacian. -/
def Counts (P : Phase) (freq : ℕ → ℝ) : Prop :=
  ∀ (k : ℕ), 0 < k → ∀ t : ℝ, 0 < t → (freq k ≤ t ↔ (k : ℝ)*π ≤ P.eval t)

/-- The free Dirichlet part of Theorem 1.1, assuming only the counting rule
and positivity at the two input frequencies. -/
theorem frequency_subadd (P : Phase) (hD : P.tips = 0) (freq : ℕ → ℝ)
    (hc : Counts P freq) (j k : ℕ) (hj : 0 < j) (hk : 0 < k)
    (pj : 0 < freq j) (pk : 0 < freq k) :
    freq (j+k) ≤ freq j + freq k := by
  apply (hc _ (Nat.add_pos_left hj _) _ (add_pos pj pk)).mpr
  rw [Nat.cast_add, add_mul]
  exact le_trans (add_le_add ((hc j hj _ pj).mp le_rfl) ((hc k hk _ pk).mp le_rfl))
    (P.superadd hD _ _)

/-- The mixed tree bound of Theorem 1.4, conditional on the same count.
The denominator must be positive, allowing a zero mode at a smaller index. -/
theorem mixed_ratio (P : Phase) (freq : ℕ → ℝ) (hc : Counts P freq)
    (j k m : ℕ) (hj : 0 < j) (hk : 0 < k) (hm : 0 < m)
    (pj : 0 < freq j) (pk : 0 ≤ freq k)
    (budget : k + m/2 * P.tips ≤ m*j) :
    freq k ^ 2 / freq j ^ 2 ≤ (m : ℝ)^2 := by
  have pm : (0 : ℝ) < m := by exact_mod_cast hm
  have b : (k : ℝ) + (↑(m/2 * P.tips) : ℝ) ≤ (m : ℝ)*j := by exact_mod_cast budget
  have hf : freq k ≤ (m : ℝ) * freq j := by
    apply (hc k hk _ (mul_pos pm pj)).mpr
    have h₁ := mul_le_mul_of_nonneg_left ((hc j hj _ pj).mp le_rfl) pm.le
    linarith [P.dilate m (freq j), mul_le_mul_of_nonneg_right b pi_pos.le]
  apply (div_le_iff₀ (pow_pos pj 2)).mpr
  rw [← mul_pow]
  exact pow_le_pow_left₀ pk hf 2

/-- The counting hypothesis is realized by the Dirichlet frequencies of a unit interval. -/
theorem unit_interval_count :
    Counts (.edge 1 .fixed) (fun k => (k : ℝ)*π) := by
  intro k _ t _
  simp [Phase.eval]


/- The weak index and the normalized outward derivative are computed without
forming any joined angle. none denotes a pole, including the Dirichlet start. -/
abbrev Record := ℤ × Option ℝ

def impedance (a : ℝ) : Option ℝ := if a = 0 then none else some (ct a)
def pack (x : ℝ) : Record := (⌊x / π⌋, impedance (part x))

def parallel (p q : Record) : Record :=
  (p.1 + q.1, (do return (← p.2) + (← q.2)))

def series (p q : Record) : Record :=
  match p.2, q.2 with
  | none, z | z, none => (p.1 + q.1, z)
  | some a, some b =>
      (p.1 + q.1 + if a + b ≤ 0 then 1 else 0,
       if a + b = 0 then none else some ((a*b-1)/(a+b)))

lemma pack_shift (i : ℤ) {z : ℝ} (h : 0 ≤ z ∧ z < π) :
    pack (i * π + z) = (i, impedance z) := by
  have f : ⌊z / π⌋ = 0 := by
    rw [Int.floor_eq_iff, Int.cast_zero, zero_add]
    exact ⟨div_nonneg h.1 pi_pos.le, (div_lt_one pi_pos).mpr h.2⟩
  unfold pack part
  rw [add_comm, turn_shift, turn_zero h, zero_add, add_sub_cancel_right, add_div,
    mul_div_cancel_right₀ _ pi_pos.ne', Int.floor_add_intCast, f, zero_add]

theorem pack_join (x y : ℝ) : pack (join x y) = parallel (pack x) (pack y) := by
  have h : turn x + turn y = (↑(⌊x / π⌋ + ⌊y / π⌋ : ℤ) : ℝ)*π := by
    rw [Int.cast_add, add_mul]; rfl
  unfold join
  rw [h, pack_shift _ (inner_bounds _ _)]
  by_cases hx : part x = 0
  · simp [inner, hx, parallel, pack, impedance]
  by_cases hy : part y = 0
  · simp [inner, hy, parallel, pack, impedance]
  simp [inner, hx, hy, parallel, pack, impedance, (ac_range _).1.ne', ct_ac]

lemma series_small (i j : ℤ) {a b : ℝ}
    (ha : 0 ≤ a ∧ a < π) (hb : 0 ≤ b ∧ b < π) :
    pack ((↑(i+j) : ℝ)*π + (a+b)) =
      series (i, impedance a) (j, impedance b) := by
  by_cases az : a = 0
  · subst a
    rw [zero_add, pack_shift _ hb]
    simp [series, impedance]
  by_cases bz : b = 0
  · subst b
    rw [add_zero, pack_shift _ ha]
    simp [series, impedance, az]
  have pa := lt_of_le_of_ne ha.1 (Ne.symm az)
  have pb := lt_of_le_of_ne hb.1 (Ne.symm bz)
  have add := ct_add (sin_pos_of_pos_of_lt_pi pa ha.2).ne'
    (sin_pos_of_pos_of_lt_pi pb hb.2).ne'
  have pos := add_pos pa pb
  rcases lt_trichotomy (a+b) π with h|h|h
  · have hp := ct_sum_pos pa ha.2 pb hb.2 h
    rw [pack_shift _ ⟨pos.le, h⟩]
    simp [series, impedance, az, bz, pos.ne', add, hp.not_ge, hp.ne']
  · have hz : ct a + ct b = 0 := by
      rw [show b = π - a by linarith, ct_flip, add_neg_cancel]
    rw [h, show (↑(i+j) : ℝ)*π + π = (↑(i+j+1 : ℤ) : ℝ)*π + 0 by
      push_cast; ring, pack_shift _ ⟨le_rfl, pi_pos⟩]
    simp [series, impedance, az, bz, hz]
  · have hn : ct a + ct b < 0 := by
      have h₀ := ct_desc (show 0 < π - a by linarith [ha.2]) hb.2
        (show π - a < b by linarith)
      rw [ct_flip] at h₀
      linarith
    have r : 0 < a+b-π := by linarith
    rw [show (↑(i+j) : ℝ)*π + (a+b) = (↑(i+j+1 : ℤ) : ℝ)*π + (a+b-π) by
      push_cast; ring, pack_shift _ ⟨r.le, by linarith [ha.2, hb.2]⟩]
    simp [series, impedance, az, bz, hn.le, hn.ne, r.ne', ct_shift, add]

theorem pack_add (x y : ℝ) : pack (x+y) = series (pack x) (pack y) := by
  have h := series_small ⌊x / π⌋ ⌊y / π⌋ (part_range x) (part_range y)
  rw [show (↑(⌊x / π⌋ + ⌊y / π⌋ : ℤ) : ℝ)*π + (part x + part y) = x+y by
    unfold part turn; push_cast; ring] at h
  exact h

def Phase.eliminate : Phase → ℝ → Record
  | .fixed, _ => (0, none)
  | .edge l a, t => series (a.eliminate t) (pack (l*t))
  | .branch a b, t => parallel (a.eliminate t) (b.eliminate t)
  | .neumann a, t => series (a.eliminate t) (0, some 0)

theorem Phase.eliminate_eq (P : Phase) (t : ℝ) :
    P.eliminate t = pack (P.eval t) := by
  induction P with
  | fixed => simp [eliminate, eval, pack, impedance, part, turn]
  | edge l a ih => rw [eliminate, eval, pack_add, ih]
  | branch a b ia ib => rw [eliminate, eval, pack_join, ia, ib]
  | neumann a ih =>
    have h := pack_shift 0 (z := π/2) ⟨by linarith [pi_pos], by linarith [pi_pos]⟩
    simp [impedance, ct, pi_pos.ne'] at h
    rw [eliminate, eval, pack_add, ih, h]

/-- It suffices to identify the integer obtained by interval elimination with
the weak count. The spectral interpretation still needs a form-domain proof. -/
theorem counts_of_elimination (P : Phase) (freq : ℕ → ℝ)
    (h : ∀ k : ℕ, 0 < k → ∀ t : ℝ, 0 < t →
      (freq k ≤ t ↔ (k : ℤ) ≤ (P.eliminate t).1)) : Counts P freq := by
  intro k hk t ht
  rw [h k hk t ht, Phase.eliminate_eq]
  change ((k : ℤ) ≤ ⌊P.eval t / π⌋ ↔ _)
  rw [Int.le_floor, Int.cast_natCast, le_div_iff₀ pi_pos]


/-- If a component with n free tips supplies e additional modes below the
test bound, combining the local cost inequalities forces the target index. -/
theorem supply {ι : Type*} [Fintype ι] (n e : ι → ℕ) (c d r : ℕ)
    (hr : 0 < r) (localCost : ∀ i, c ≤ n i + d * e i)
    (budget : (∑ i, n i) + d * (r-1) < Fintype.card ι * c) :
    r ≤ ∑ i, e i := by
  by_contra! lt
  have h := Finset.sum_le_sum (s := Finset.univ) (fun i _ => localCost i)
  rw [Finset.sum_const, Finset.card_univ, smul_eq_mul, Finset.sum_add_distrib,
    ← Finset.mul_sum] at h
  exact (not_le_of_gt budget) (h.trans (Nat.add_le_add_left
    (Nat.mul_le_mul_left d (show (∑ i, e i) ≤ r-1 by omega)) _))

theorem band_cost (n e d : ℕ) (hd : 1 ≤ d) (hz : n = 0 → 2 ≤ e)
    (hs : n ≤ d → 1 ≤ e) : d+1 ≤ n + d*e := by
  by_cases h : n ≤ d
  · by_cases h₀ : n = 0
    · have := Nat.mul_le_mul_left d (hz h₀)
      omega
    have := Nat.mul_le_mul_left d (hs h)
    omega
  omega

theorem five_cost (n e : ℕ) (hl : n ≤ 1 → 2 ≤ e) (hs : n ≤ 4 → 1 ≤ e) :
    5 ≤ n + 3*e := by omega

/-- Symmetric lower bound for the rotation in a product of two real transfers. -/
theorem circle_cos (x y z : ℝ) (hx : 0 < x) (hy : 0 < y) (hz : 0 < z) :
    x+y+z ≤ x*y/z + y*z/x + z*x/y := by
  have sumsq : 0 ≤ x^2*(y-z)^2 + y^2*(x-z)^2 + z^2*(x-y)^2 := by positivity
  field_simp
  nlinarith only [sumsq]

/-- The loss correction is strictly below half the cosine for finite strengths. -/
theorem circle_correction (x s : ℝ) (hx : 0 < x) (hs : s^2+x^2 = 1) :
    x*s/(2-x^2) < x/2 := by
  have hd : 0 < 2-x^2 := by nlinarith [sq_nonneg s]
  have hn : s ≠ 1 := by intro e; nlinarith [sq_pos_of_pos hx]
  have h : 2*s < 2-x^2 := by nlinarith [sq_pos_of_ne_zero (sub_ne_zero.mpr hn)]
  rw [div_lt_div_iff₀ hd (by norm_num : (0:ℝ) < 2)]
  nlinarith only [mul_lt_mul_of_pos_left h hx]

/-- Odd parity in the two parallel edges. F, J and L are the quantities
in the parallel transfer estimate of tex/graph-cycle-cost.tex. -/
theorem parallel_odd (a d : ℝ) (ha : 0 ≤ a) (hd : 0 ≤ d) (hp : a+d ≤ 1) :
    let F := 4*a+d
    let J := F-2*a*d
    let L := 4*a*(1-a-d)
    L*F^2 ≤ J^2*(L+F^2) := by
  intro F J L
  have hF : 0 ≤ F := by unfold F; positivity
  have hL : 0 ≤ L := by unfold L; exact mul_nonneg (by positivity) (by linarith)
  have hj : 16*a^2*(1-a-d) ≤ J^2 := by
    have hj' : 4*a*(1-d/2) ≤ J := by unfold J F; linarith
    have h0 : 0 ≤ 4*a*(1-d/2) := mul_nonneg (by positivity) (by linarith)
    nlinarith only [pow_le_pow_left₀ h0 hj' 2, sq_nonneg (a*d),
      (show 0 ≤ a^3 by positivity)]
  have h1 : 4*a*d*L ≤ J^2*F := by
    calc
      _ = 16*a^2*(1-a-d)*d := by unfold L; ring
      _ ≤ J^2*d := mul_le_mul_of_nonneg_right hj hd
      _ ≤ _ := mul_le_mul_of_nonneg_left (by unfold F; linarith) (sq_nonneg _)
  have h2 : F^2-J^2 ≤ 4*a*d*F := by
    unfold J
    nlinarith only [sq_nonneg (a*d)]
  nlinarith only [mul_le_mul_of_nonneg_right h1 hF, mul_le_mul_of_nonneg_right h2 hL]


/-- Complementary indices for the two one-sided counts in the reflection. -/
theorem reflect_indices (n m k J b D : ℤ) (count : m+n = 2*J+1-b-D)
    (hk : k ≤ n) : m < 2*J+2-b-D-k := by omega

/-- Tangency of the two-port transfer forces the matrix difference to be singular.
Here x,y are the endpoint values and a,b,c are entries of the difference. -/
theorem terminal_singular (a b c x y : ℝ) (hn : x ≠ 0 ∨ y ≠ 0)
    (hx : a*x+b*y = 0) (hy : b*x+c*y = 0) : a*c = b^2 := by
  rcases hn with h | h
  · apply mul_right_cancel₀ h
    linear_combination c*hx - b*hy
  · apply mul_right_cancel₀ h
    linear_combination a*hy - b*hx

/-- The positive-phase case, on arbitrary boundary values u,v. -/
theorem terminal_nonneg (a b c u v : ℝ) (ha : 0 ≤ a) (hc : 0 ≤ c)
    (hd : a*c = b^2) : 0 ≤ a*u^2 + 2*b*u*v + c*v^2 := by
  rcases ha.eq_or_lt with e | h
  · have hb : b = 0 := by nlinarith [show a*c = 0 by rw [← e]; ring]
    rw [← e, hb]
    simpa only [zero_mul, mul_zero, zero_add] using mul_nonneg hc (sq_nonneg v)
  · apply nonneg_of_mul_nonneg_right _ h
    calc
      0 ≤ (a*u + b*v)^2 := sq_nonneg _
      _ = a*(a*u^2 + 2*b*u*v + c*v^2) := by
        linear_combination -v^2 * hd

/-- Add the removed piece's length estimate to the capped complement's. -/
theorem terminal_add (L R A B d f m x y : ℝ)
    (hl : L ≤ Real.pi*(f+A)+d-x) (hr : R+Real.pi*m+d ≤ Real.pi*(B-f+m)-y) :
    L+R ≤ Real.pi*(A+B)-(x+y) := by linarith


/-- Scalar bound at infinity in the two by two trace inequality. -/
theorem arccot_pair (a b x : ℝ) (hx : 0 < x) (hs : -x ≤ a+b) :
    π/2 - arctan a + (π/2 - arctan b) ≤ π + 2 * arctan (x/2) := by
  let F := fun t : ℝ => arctan (x/2+t) + arctan (x/2-t)
  have hF (t : ℝ) : HasDerivAt F
      ((1+(x/2+t)^2)⁻¹ - (1+(x/2-t)^2)⁻¹) t := by
    have hp := (hasDerivAt_id' t).const_add (x/2)
    have hm := (hasDerivAt_id' t).const_sub (x/2)
    simpa [F, sub_eq_add_neg, one_div] using! hp.arctan.add hm.arctan
  have hanti : AntitoneOn F (Set.Ici 0) := by
    apply antitoneOn_of_deriv_nonpos (convex_Ici _)
      (fun t _ => (hF t).continuousAt.continuousWithinAt)
      (fun t _ => (hF t).differentiableAt.differentiableWithinAt)
    intro t ht
    have ht' : 0 ≤ t := interior_subset ht
    rw [(hF t).deriv, sub_nonpos]
    exact inv_anti₀ (by positivity) (by nlinarith)
  have hbound (t : ℝ) : F t ≤ F 0 := by
    rcases le_total 0 t with h | h
    · exact hanti Set.self_mem_Ici h h
    · have hn : 0 ≤ -t := neg_nonneg.mpr h
      have he : F t = F (-t) := by simp [F, sub_eq_add_neg, add_comm]
      exact he.le.trans (hanti Set.self_mem_Ici hn hn)
  have h := hbound (-a-x/2)
  simp only [F, add_zero, sub_zero, show x/2+(-a-x/2) = -a by ring,
    show x/2-(-a-x/2) = x+a by ring, arctan_neg] at h
  have h' := arctan_mono (show -b ≤ x+a by linarith)
  rw [arctan_neg] at h'
  linarith

/-- The same rank-one bound on the trace suffices for two marked paths. -/
theorem two_mark_trace {x a b c d : ℝ} (hx : 0 ≤ x) (pair : a + b ≤ 2 * π + d)
    (drop : d ≤ 2 * arctan (x / 2)) (bare : c = 3 * (π / 2) - 2 * arctan x) :
    a + b + c ≤ 7 * (π / 2) := by
  linarith [arctan_mono (show x / 2 ≤ x by linarith)]

/-- Combining the three path estimates, conditional on the trace comparison. -/
theorem three_paths (a b c u v w K f n : ℝ)
    (ha : a ≤ u+K) (hb : b ≤ v+K) (hc : c = w-π/2)
    (ht : u+v+w ≤ 7*(π/2)+π*(n-f)) :
    π*(n+4) - (π*f+a+b+c) ≥ π-2*K := by linarith


/-- Open Kirchhoff amplitude and the trivalent constant. -/
theorem junction_reflection (m ρ : ℝ) (hm : 1 ≤ m)
    (hj : -1 + ρ + m*(1+ρ) = 0) :
    ρ = (1-m)/(1+m) ∧ (m = 2 → 1 - 2*ρ^2 = 7/9) := by
  have he : ρ = (1-m)/(1+m) := by
    rw [eq_div_iff (by linarith : 1+m ≠ 0)]
    linarith
  refine ⟨he, fun h => ?_⟩
  rw [he, h]
  norm_num

/-- Change of a folded sinusoid on a rank-one line. -/
theorem folded_sine (a b : ℝ) :
    abs (|sin a| - |sin b|) ≤ |sin (a-b)| := by
  rw [← sq_le_sq₀ (abs_nonneg _) (abs_nonneg _), sq_abs, sq_abs]
  rcases le_total 0 (sin a * sin b) with h | h
  · have aux : |sin a| * |sin b| = sin a * sin b := by
      rw [← abs_mul, abs_of_nonneg h]
    have id : sin (a-b)^2 - (|sin a|-|sin b|)^2 =
        2*(sin a*sin b)*(1-cos (a-b)) := by
      rw [sin_sub, cos_sub]
      ring_nf
      simp only [sq_abs]
      nlinarith only [aux, congrArg (fun x : ℝ => x * sin b^2) (sin_sq_add_cos_sq a),
        congrArg (fun x : ℝ => x * sin a^2) (sin_sq_add_cos_sq b)]
    rw [← sub_nonneg, id]
    exact mul_nonneg (mul_nonneg (by norm_num) h) (sub_nonneg.mpr (cos_le_one _))
  · have aux : |sin a| * |sin b| = -(sin a * sin b) := by
      rw [← abs_mul, abs_of_nonpos h]
    have id : sin (a-b)^2 - (|sin a|-|sin b|)^2 =
        2*(-(sin a*sin b))*(1+cos (a-b)) := by
      rw [sin_sub, cos_sub]
      ring_nf
      simp only [sq_abs]
      nlinarith only [aux, congrArg (fun x : ℝ => x * sin b^2) (sin_sq_add_cos_sq a),
        congrArg (fun x : ℝ => x * sin a^2) (sin_sq_add_cos_sq b)]
    rw [← sub_nonneg, id]
    exact mul_nonneg (mul_nonneg (by norm_num) (neg_nonneg.mpr h))
      (by linarith [neg_one_le_cos (a-b)])

/-- Rational step in the bound for the drop in the modified trace. -/
theorem rank_one_rational (t : ℝ) (ht : 0 ≤ t) :
    let z := t/(t^2+2)
    t/(t^2+4) ≤ z/(1+z^2) := by
  dsimp
  field_simp
  nlinarith [show 0 ≤ t^3 by positivity]

/-- Convert both matrix bounds to the same saving, given the analytic inputs. -/
theorem fourth_saving (a b c f n : ℝ)
    (h : a+b+c ≤ 4*π + π*(n-f)) :
    π*(n+5) - (π*f+a+b+c) ≥ π := by linarith

end TreePhase

#print axioms TreePhase.not_all_lt
#print axioms TreePhase.one_gt
#print axioms TreePhase.join_mono
#print axioms TreePhase.vertex
#print axioms TreePhase.Phase.superadd
#print axioms TreePhase.Phase.dilate
#print axioms TreePhase.frequency_subadd
#print axioms TreePhase.mixed_ratio
#print axioms TreePhase.unit_interval_count
#print axioms TreePhase.pack_join
#print axioms TreePhase.pack_add
#print axioms TreePhase.Phase.eliminate_eq
#print axioms TreePhase.counts_of_elimination
#print axioms TreePhase.supply
#print axioms TreePhase.band_cost
#print axioms TreePhase.five_cost
#print axioms TreePhase.circle_cos
#print axioms TreePhase.circle_correction
#print axioms TreePhase.parallel_odd
#print axioms TreePhase.reflect_indices
#print axioms TreePhase.terminal_singular
#print axioms TreePhase.terminal_nonneg
#print axioms TreePhase.terminal_add
#print axioms TreePhase.arccot_pair
#print axioms TreePhase.two_mark_trace
#print axioms TreePhase.three_paths
#print axioms TreePhase.junction_reflection
#print axioms TreePhase.folded_sine
#print axioms TreePhase.rank_one_rational
#print axioms TreePhase.fourth_saving
