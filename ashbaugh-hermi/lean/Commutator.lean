import Mathlib.Tactic
import Mathlib.Data.Real.Basic

/-!
Research notes for Lotfi Hermi. Section 7 of tex/polya-low-eigenvalues.tex.

`pair` is Lemma 7.1 with the functions F, D, S. It holds for all real x < y. `J_middle`, `J_left`
and `count` are the bounds on J that give r > 1.643. Nothing is assumed.
-/
set_option maxHeartbeats 1000000
namespace Commutator

noncomputable def F (x : ℝ) : ℝ := if x ≤ 0 then 1 else if x ≤ 14/5 then (1-x/(14/5))^5 else 0
noncomputable def Dp (t : ℝ) : ℝ := 125/63*t^9-4*t^10+203/125*t^5-98/25*t^4-2527/3750*t^3
noncomputable def Sp (t : ℝ) : ℝ := 4*t^10-29/20*t^4+14/5*t^3+361/1000*t^2
noncomputable def D (x : ℝ) : ℝ :=
  if x ≤ 0 then -264107/78750-96/25*x else if x ≤ 14/5 then Dp (1-x/(14/5)) else 0
noncomputable def S (x : ℝ) : ℝ :=
  if x ≤ 0 then 52/25 else if x ≤ 14/5 then Sp (1-x/(14/5)) else 0

theorem poly1 {t : ℝ} (h0 : 0 ≤ t) (h1 : t ≤ 1) :
    0 < (24566)*t^0+(-147780)*t^1+(46701)*t^2+(1069233)*t^3+(-1369350)*t^4+(-1267830)*t^5+(1876500)*t^6+(112500)*t^7+(112500)*t^8+(-200000)*t^9+(882000)*t^10+(-882000)*t^11 := by
  rcases le_total t (2/5) with h | h
  · obtain ⟨r, z, hr, hz, hrz, ht⟩ : ∃ r z : ℝ, 0 ≤ r ∧ 0 ≤ z ∧ z = 1-r ∧ t = (0)+(2/5)*r :=
      ⟨(t-(0))/(2/5), 1-(t-(0))/(2/5), by apply div_nonneg <;> linarith, by
        rw [sub_nonneg, div_le_one (by norm_num)]; linarith, rfl, by field_simp; ring⟩
    have e : (24566)*t^0+(-147780)*t^1+(46701)*t^2+(1069233)*t^3+(-1369350)*t^4+(-1267830)*t^5+(1876500)*t^6+(112500)*t^7+(112500)*t^8+(-200000)*t^9+(882000)*t^10+(-882000)*t^11 =
        (24566)*r^0*z^11+(211114)*r^1*z^10+(19187054/25)*r^2*z^9+(191128794/125)*r^3*z^8+(224341212/125)*r^4*z^7+(763330548/625)*r^5*z^6+(262824588/625)*r^6*z^5+(5231844/125)*r^7*z^4+(1353222/125)*r^8*z^3+(14617602/625)*r^9*z^2+(773168094/78125)*r^10*z^1+(494682282/390625)*r^11*z^0 := by
      rw [ht, hrz]; ring
    rw [e]
    rcases hr.lt_or_eq with h | h
    · positivity
    · have : z = 1 := by linarith
      rw [← h, this]; norm_num
  · rcases le_total t (3/5) with h' | h'
    · obtain ⟨r, z, hr, hz, hrz, ht⟩ : ∃ r z : ℝ, 0 ≤ r ∧ 0 ≤ z ∧ z = 1-r ∧ t = (2/5)+(1/5)*r :=
        ⟨(t-(2/5))/(1/5), 1-(t-(2/5))/(1/5), by apply div_nonneg <;> linarith, by
          rw [sub_nonneg, div_le_one (by norm_num)]; linarith, rfl, by field_simp; ring⟩
      have e : (24566)*t^0+(-147780)*t^1+(46701)*t^2+(1069233)*t^3+(-1369350)*t^4+(-1267830)*t^5+(1876500)*t^6+(112500)*t^7+(112500)*t^8+(-200000)*t^9+(882000)*t^10+(-882000)*t^11 =
          (494682282/390625)*r^0*z^11+(6229337418/390625)*r^1*z^10+(6901425837/78125)*r^2*z^9+(22014684774/78125)*r^3*z^8+(44655706782/78125)*r^4*z^7+(300372424416/390625)*r^5*z^6+(270903341244/390625)*r^6*z^5+(32303028828/78125)*r^7*z^4+(12226838676/78125)*r^8*z^3+(2739042178/78125)*r^9*z^2+(1691498527/390625)*r^10*z^1+(123830738/390625)*r^11*z^0 := by
        rw [ht, hrz]; ring
      rw [e]
      rcases hr.lt_or_eq with h | h
      · positivity
      · have : z = 1 := by linarith
        rw [← h, this]; norm_num
    · obtain ⟨r, z, hr, hz, hrz, ht⟩ : ∃ r z : ℝ, 0 ≤ r ∧ 0 ≤ z ∧ z = 1-r ∧ t = (3/5)+(2/5)*r :=
        ⟨(t-(3/5))/(2/5), 1-(t-(3/5))/(2/5), by apply div_nonneg <;> linarith, by
          rw [sub_nonneg, div_le_one (by norm_num)]; linarith, rfl, by field_simp; ring⟩
      have e : (24566)*t^0+(-147780)*t^1+(46701)*t^2+(1069233)*t^3+(-1369350)*t^4+(-1267830)*t^5+(1876500)*t^6+(112500)*t^7+(112500)*t^8+(-200000)*t^9+(882000)*t^10+(-882000)*t^11 =
          (123830738/390625)*r^0*z^11+(28136692/15625)*r^1*z^10+(116697178/3125)*r^2*z^9+(274498176/625)*r^3*z^8+(302257812/125)*r^4*z^7+(4726084152/625)*r^5*z^6+(9222608052/625)*r^6*z^5+(2330924688/125)*r^7*z^4+(1905061986/125)*r^8*z^3+(7732116)*r^9*z^2+(10934658/5)*r^10*z^1+(257040)*r^11*z^0 := by
        rw [ht, hrz]; ring
      rw [e]
      rcases hr.lt_or_eq with h | h
      · positivity
      · have : z = 1 := by linarith
        rw [← h, this]; norm_num

theorem poly2 {t : ℝ} (h0 : 0 ≤ t) (h1 : t ≤ 1) :
    0 < (306180)*t^0+(-1551732)*t^1+(2148300)*t^2+(-1341480)*t^3+(2323776)*t^4+(-625000)*t^7+(-1260000)*t^8 := by
  rcases le_total t (7/20) with h | h
  · obtain ⟨r, z, hr, hz, hrz, ht⟩ : ∃ r z : ℝ, 0 ≤ r ∧ 0 ≤ z ∧ z = 1-r ∧ t = (0)+(7/20)*r :=
      ⟨(t-(0))/(7/20), 1-(t-(0))/(7/20), by apply div_nonneg <;> linarith, by
        rw [sub_nonneg, div_le_one (by norm_num)]; linarith, rfl, by field_simp; ring⟩
    have e : (306180)*t^0+(-1551732)*t^1+(2148300)*t^2+(-1341480)*t^3+(2323776)*t^4+(-625000)*t^7+(-1260000)*t^8 =
        (306180)*r^0*z^8+(9531669/5)*r^1*z^7+(100689267/20)*r^2*z^6+(1452466869/200)*r^3*z^5+(30593378193/5000)*r^4*z^4+(7412557761/2500)*r^5*z^3+(468361551/625)*r^6*z^2+(100095819257/1280000)*r^7*z^1+(372467417/128000)*r^8*z^0 := by
      rw [ht, hrz]; ring
    rw [e]
    rcases hr.lt_or_eq with h | h
    · positivity
    · have : z = 1 := by linarith
      rw [← h, this]; norm_num
  · rcases le_total t (2/5) with h' | h'
    · obtain ⟨r, z, hr, hz, hrz, ht⟩ : ∃ r z : ℝ, 0 ≤ r ∧ 0 ≤ z ∧ z = 1-r ∧ t = (7/20)+(1/20)*r :=
        ⟨(t-(7/20))/(1/20), 1-(t-(7/20))/(1/20), by apply div_nonneg <;> linarith, by
          rw [sub_nonneg, div_le_one (by norm_num)]; linarith, rfl, by field_simp; ring⟩
      have e : (306180)*t^0+(-1551732)*t^1+(2148300)*t^2+(-1341480)*t^3+(2323776)*t^4+(-625000)*t^7+(-1260000)*t^8 =
          (372467417/128000)*r^0*z^8+(19754761089/1280000)*r^1*z^7+(5174629313/160000)*r^2*z^6+(661063277/20000)*r^3*z^5+(83104203/5000)*r^4*z^4+(27820933/5000)*r^5*z^3+(12504667/2500)*r^6*z^2+(2389173/625)*r^7*z^1+(124924/125)*r^8*z^0 := by
        rw [ht, hrz]; ring
      rw [e]
      rcases hr.lt_or_eq with h | h
      · positivity
      · have : z = 1 := by linarith
        rw [← h, this]; norm_num
    · obtain ⟨r, z, hr, hz, hrz, ht⟩ : ∃ r z : ℝ, 0 ≤ r ∧ 0 ≤ z ∧ z = 1-r ∧ t = (2/5)+(3/5)*r :=
        ⟨(t-(2/5))/(3/5), 1-(t-(2/5))/(3/5), by apply div_nonneg <;> linarith, by
          rw [sub_nonneg, div_le_one (by norm_num)]; linarith, rfl, by field_simp; ring⟩
      have e : (306180)*t^0+(-1551732)*t^1+(2148300)*t^2+(-1341480)*t^3+(2323776)*t^4+(-625000)*t^7+(-1260000)*t^8 =
          (124924/125)*r^0*z^8+(36290404/625)*r^1*z^7+(796892936/625)*r^2*z^6+(4201931524/625)*r^3*z^5+(10174638656/625)*r^4*z^4+(2612076572/125)*r^5*z^3+(349128584/25)*r^6*z^2+(19320164/5)*r^7*z^1+(44)*r^8*z^0 := by
        rw [ht, hrz]; ring
      rw [e]
      rcases hr.lt_or_eq with h | h
      · positivity
      · have : z = 1 := by linarith
        rw [← h, this]; norm_num

theorem Sp_lower {t : ℝ} (h0 : 0 ≤ t) (h1 : t ≤ 1) : 4*(t^5)^2 ≤ Sp t := by
  have : Sp t-4*(t^5)^2 = t^2*(361/1000+14/5*t-29/20*t^2) := by unfold Sp; ring
  have : 0 ≤ t^2*(361/1000+14/5*t-29/20*t^2) := mul_nonneg (sq_nonneg t) (by nlinarith)
  linarith

/-- Both points in [0, w]. -/
theorem inner {s t : ℝ} (h0 : 0 ≤ t) (h : t ≤ s) (h1 : s ≤ 1) :
    2*(s^5-t^5-14/5*(s-t)*(s^5+t^5))^2 ≤
      14/5*(s-t)*(Dp s-Dp t+14/5*(s-t)*(Sp s+Sp t)) := by
  have e : 14/5*(s-t)*(Dp s-Dp t+14/5*(s-t)*(Sp s+Sp t))
      -2*(s^5-t^5-14/5*(s-t)*(s^5+t^5))^2 =
      2*((s-t)^4*(16*s^6+39*s^5*t+60*s^4*t^2+70*s^3*t^3+60*s^2*t^4+39*s*t^5+16*t^6)/9)
      +14/5*(s-t)*(7*(s-t)^3*(361+4200*s+4200*t-2610*s^2-3480*s*t-2610*t^2)/7500)
      +2*(14/5*(s-t))^2*(s^5-t^5)^2 := by unfold Dp Sp; ring
  have hs : 0 ≤ s := h0.trans h
  have d : 0 ≤ s-t := by linarith
  have a : 0 ≤ 361+4200*s+4200*t-2610*s^2-3480*s*t-2610*t^2 := by
    nlinarith [mul_nonneg h0 hs, mul_nonneg h0 (sub_nonneg.mpr h1), mul_nonneg hs (sub_nonneg.mpr h1),
      mul_nonneg h0 (sub_nonneg.mpr (h.trans h1)), mul_nonneg hs (sub_nonneg.mpr (h.trans h1))]
  have : 0 ≤ 2*((s-t)^4*(16*s^6+39*s^5*t+60*s^4*t^2+70*s^3*t^3+60*s^2*t^4+39*s*t^5+16*t^6)/9)
      +14/5*(s-t)*(7*(s-t)^3*(361+4200*s+4200*t-2610*s^2-3480*s*t-2610*t^2)/7500)
      +2*(14/5*(s-t))^2*(s^5-t^5)^2 := by positivity
  linarith

/-- One point in (0, w], the other beyond w. -/
theorem outer {t g : ℝ} (h0 : 0 < t) (h1 : t ≤ 1) (hg : 14/5*t ≤ g) :
    2*(t^5-g*t^5)^2 ≤ g*(Dp t+g*Sp t) := by
  have b := inner le_rfl h0.le h1
  have z1 : Dp 0 = 0 := by unfold Dp; norm_num
  have z2 : Sp 0 = 0 := by unfold Sp; norm_num
  rw [z1, z2] at b
  norm_num at b
  have s := Sp_lower h0.le h1
  have g0 : 0 < 14/5*t := by positivity
  have gg : 0 < g := by linarith
  have id : (g*(Dp t+g*Sp t)-2*(t^5-g*t^5)^2)*(14/5*t) =
      g*(14/5*t*(Dp t+14/5*t*Sp t)-2*(t^5-14/5*t*t^5)^2)
      +(g-14/5*t)*(g*(14/5*t)*(Sp t-2*(t^5)^2)+2*(t^5)^2) := by ring
  have r1 : 0 ≤ g*(14/5*t*(Dp t+14/5*t*Sp t)-2*(t^5-14/5*t*t^5)^2) :=
    mul_nonneg gg.le (by linarith)
  have r2 : 0 ≤ (g-14/5*t)*(g*(14/5*t)*(Sp t-2*(t^5)^2)+2*(t^5)^2) := by
    apply mul_nonneg (by linarith)
    have : 0 ≤ Sp t-2*(t^5)^2 := by nlinarith [sq_nonneg (t^5)]
    positivity
  have := nonneg_of_mul_nonneg_left (by rw [id]; linarith) g0
  linarith

/-- One point at or left of 0, the other in (0, w]. -/
theorem cross {t z : ℝ} (h0 : 0 ≤ t) (h1 : t < 1) (hz : 0 ≤ z) :
    2*(1-t^5-(14/5*(1-t)+z)*(1+t^5))^2 ≤ (14/5*(1-t)+z)*(-264107/78750+96/25*z-Dp t
      +(14/5*(1-t)+z)*(52/25+Sp t)) := by
  have p := poly1 h0 h1.le
  set y := 14/5*(1-t) with hy
  have y0 : 0 < y := by rw [hy]; linarith
  have b : 0 ≤ y*(-264107/78750-Dp t+y*(52/25+Sp t))-2*(1-t^5-y*(1+t^5))^2 := by
    have : y*(-264107/78750-Dp t+y*(52/25+Sp t))-2*(1-t^5-y*(1+t^5))^2 =
        y/157500*((24566)*t^0+(-147780)*t^1+(46701)*t^2+(1069233)*t^3+(-1369350)*t^4+(-1267830)*t^5+(1876500)*t^6+(112500)*t^7+(112500)*t^8+(-200000)*t^9+(882000)*t^10+(-882000)*t^11) := by
      rw [hy]; unfold Dp Sp; ring
    rw [this]; positivity
  have s := Sp_lower h0 h1.le
  have t5 : t^5 ≤ 1 := pow_le_one₀ h0 h1.le
  have t50 : 0 ≤ t^5 := by positivity
  have id : ((y+z)*(-264107/78750+96/25*z-Dp t+(y+z)*(52/25+Sp t))-2*(1-t^5-(y+z)*(1+t^5))^2)*y =
      (y+z)*(y*(-264107/78750-Dp t+y*(52/25+Sp t))-2*(1-t^5-y*(1+t^5))^2)
      +z*(y*(y+z)*(96/25+52/25+Sp t-2*(1+t^5)^2)+2*(1-t^5)^2) := by ring
  have c : 0 ≤ 96/25+52/25+Sp t-2*(1+t^5)^2 := by nlinarith [sq_nonneg (1-t^5)]
  have := nonneg_of_mul_nonneg_left (by rw [id]; positivity) y0
  linarith

/-- Lemma 7.1, for all real x < y. -/
theorem pair {x y : ℝ} (h : x < y) :
    2/(y-x)*(F x-F y-(y-x)*(F x+F y))^2 ≤ D x-D y+(y-x)*(S x+S y) := by
  have g0 : 0 < y-x := by linarith
  rw [div_mul_eq_mul_div, div_le_iff₀ g0, mul_comm _ (y-x)]
  by_cases hx : x ≤ 0
  · by_cases hy : y ≤ 0
    · simp only [F, D, S, hx, hy, if_true]
      nlinarith
    · by_cases hy2 : y ≤ 14/5
      · simp only [F, D, S, hx, hy, hy2, if_true, if_false]
        have := cross (t := 1-y/(14/5)) (z := -x) (by rw [sub_nonneg, div_le_one] <;> linarith)
          (by have : 0 < y/(14/5) := by push Not at hy; positivity
              linarith) (by linarith)
        have e : 14/5*(1-(1-y/(14/5)))+-x = y-x := by ring
        have e2 : -264107/78750+96/25*-x = -264107/78750-96/25*x := by ring
        rw [e, e2] at this
        exact this
      · push Not at hy2
        simp only [F, D, S, hx, hy, not_le.mpr hy2, if_true, if_false]
        nlinarith
  · push Not at hx
    have hy : ¬ y ≤ 0 := by linarith
    have hx' : ¬ x ≤ 0 := by linarith
    by_cases hx2 : x ≤ 14/5
    · by_cases hy2 : y ≤ 14/5
      · simp only [F, D, S, hx', hy, hx2, hy2, if_true, if_false]
        have := inner (s := 1-x/(14/5)) (t := 1-y/(14/5)) (by rw [sub_nonneg, div_le_one] <;> linarith)
          (by gcongr) (by have : 0 < x/(14/5) := by positivity
                          linarith)
        have e : 14/5*(1-x/(14/5)-(1-y/(14/5))) = y-x := by ring
        rwa [e] at this
      · push Not at hy2
        simp only [F, D, S, hx', hy, hx2, not_le.mpr hy2, if_true, if_false]
        rcases hx2.lt_or_eq with hx3 | hx3
        · have := outer (t := 1-x/(14/5)) (g := y-x)
            (by rw [sub_pos, div_lt_one] <;> linarith)
            (by have : 0 < x/(14/5) := by positivity
                linarith) (by
              have e : 14/5*(1-x/(14/5)) = 14/5-x := by ring
              rw [e]; linarith)
          simpa using this
        · rw [hx3]; unfold Dp Sp; norm_num
    · push Not at hx2
      have hy2 : ¬ y ≤ 14/5 := by linarith
      simp only [F, D, S, hx', hy, not_le.mpr hx2, hy2, if_false]
      norm_num

/-- J with κ = 494/125, q = 6/5 and s = 5/9. -/
noncomputable def J (x : ℝ) : ℝ := 2*D x+4*S x-2*(494/125)*(6/5)*(1-5/9*x)*F x

theorem J_middle {x : ℝ} (h0 : 0 < x) (h1 : x ≤ 14/5) : J x ≤ 847/250*(1-x/(14/5))^2 := by
  obtain ⟨t, ht⟩ : ∃ t, t = 1-x/(14/5) := ⟨_, rfl⟩
  have hx : x = 14/5*(1-t) := by rw [ht]; ring
  have t0 : 0 ≤ t := by rw [ht, sub_nonneg, div_le_one] <;> linarith
  have t1 : t ≤ 1 := by have : 0 < x/(14/5) := by positivity
                        linarith
  have p := poly2 t0 t1
  simp only [J, D, S, F, not_le.mpr h0, h1, if_true, if_false]
  rw [← ht, hx]
  have : 847/250*t^2-(2*Dp t+4*Sp t-2*(494/125)*(6/5)*(1-5/9*(14/5*(1-t)))*t^5) =
      t^2/157500*((306180)*t^0+(-1551732)*t^1+(2148300)*t^2+(-1341480)*t^3+(2323776)*t^4+(-625000)*t^7+(-1260000)*t^8) := by
    unfold Dp Sp; ring
  have : 0 ≤ t^2/157500*((306180)*t^0+(-1551732)*t^1+(2148300)*t^2+(-1341480)*t^3+(2323776)*t^4+(-625000)*t^7+(-1260000)*t^8) := by positivity
  linarith

theorem J_right {x : ℝ} (h : 14/5 < x) : J x = 0 := by
  have h0 : ¬ x ≤ 0 := by linarith
  simp [J, D, S, F, h0, not_le.mpr h]

theorem J_left {x : ℝ} (h : x ≤ 0) :
    J x ≤ -309971/39375+847/250*((1-x/(14/5))^2-1) := by
  simp only [J, D, S, F, h, if_true]
  nlinarith [sq_nonneg x]

/-- The numerical value of the lower bound for r. -/
theorem count : (1.643:ℝ) < 1-(-309971/39375+494/125*(6/5)^2)/(847/250) := by norm_num

end Commutator
#print axioms Commutator.pair
#print axioms Commutator.J_middle
#print axioms Commutator.J_left
