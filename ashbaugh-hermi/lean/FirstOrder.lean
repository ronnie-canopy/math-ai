import Mathlib.Tactic
import Mathlib.Data.Real.Basic

/-!
Research notes for Lotfi Hermi. Theorem 1.7 of tex/polya-low-eigenvalues.tex, the range k ≤ (9d/2)^(d/2).

`pair` is the pair inequality for the functions F, D, S. It holds for all real x < y. `J_right`,
`J_left` and `count` compare J with the majorant M. Nothing is assumed. The spectral estimates,
the bound for N and the two cited preprints are not formalized here.
-/
set_option maxHeartbeats 1000000
namespace FirstOrder

noncomputable def F (x : ℝ) : ℝ := if x ≤ 0 then 1 else if x ≤ 19/8 then (1-x/(19/8))^4 else 0
noncomputable def Dp (t : ℝ) : ℝ := 256/133*t^7-4*t^8-38/15*t^3-19/80*t^2
noncomputable def Sp (t : ℝ) : ℝ := 4*t^8+8/5*t^2+1/10*t
noncomputable def D (x : ℝ) : ℝ :=
  if x ≤ 0 then -78/25-4*x else if x ≤ 19/8 then Dp (1-x/(19/8)) else 0
noncomputable def S (x : ℝ) : ℝ :=
  if x ≤ 0 then 2 else if x ≤ 19/8 then Sp (1-x/(19/8)) else 0

theorem pos1 {t : ℝ} (h0 : (0) ≤ t) (h1 : t ≤ (3/20)) : 0 < (6048)*t^0+(-96495)*t^1+(472080)*t^2+(-336560)*t^3+(-1381800)*t^4+(1650600)*t^5+(134400)*t^6+(-172800)*t^7+(758100)*t^8+(-758100)*t^9 := by
  obtain ⟨r, z, hr, hz, hrz, ht⟩ : ∃ r z : ℝ, 0 ≤ r ∧ 0 ≤ z ∧ z = 1-r ∧ t = (0)+(3/20)*r :=
    ⟨(t-(0))/(3/20), 1-(t-(0))/(3/20), by apply div_nonneg <;> linarith, by
      rw [sub_nonneg, div_le_one (by norm_num)]; linarith, rfl, by field_simp; ring⟩
  have e : (6048)*t^0+(-96495)*t^1+(472080)*t^2+(-336560)*t^3+(-1381800)*t^4+(1650600)*t^5+(134400)*t^6+(-172800)*t^7+(758100)*t^8+(-758100)*t^9 =
      (6048)*r^0*z^9+(159831/4)*r^1*z^8+(562779/5)*r^2*z^7+(17596971/100)*r^3*z^6+(133626339/800)*r^4*z^5+(1603244979/16000)*r^5*z^4+(800534763/20000)*r^6*z^3+(611471979/50000)*r^7*z^2+(814885120701/256000000)*r^8*z^1+(2492758995597/5120000000)*r^9*z^0 := by
    rw [ht, hrz]; ring
  rw [e]
  rcases hr.lt_or_eq with h | h
  · positivity
  · have : z = 1 := by linarith
    rw [← h, this]; norm_num

theorem pos2 {t : ℝ} (h0 : (3/20) ≤ t) (h1 : t ≤ (11/20)) : 0 < (6048)*t^0+(-96495)*t^1+(472080)*t^2+(-336560)*t^3+(-1381800)*t^4+(1650600)*t^5+(134400)*t^6+(-172800)*t^7+(758100)*t^8+(-758100)*t^9 := by
  obtain ⟨r, z, hr, hz, hrz, ht⟩ : ∃ r z : ℝ, 0 ≤ r ∧ 0 ≤ z ∧ z = 1-r ∧ t = (3/20)+(2/5)*r :=
    ⟨(t-(3/20))/(2/5), 1-(t-(3/20))/(2/5), by apply div_nonneg <;> linarith, by
      rw [sub_nonneg, div_le_one (by norm_num)]; linarith, rfl, by field_simp; ring⟩
  have e : (6048)*t^0+(-96495)*t^1+(472080)*t^2+(-336560)*t^3+(-1381800)*t^4+(1650600)*t^5+(134400)*t^6+(-172800)*t^7+(758100)*t^8+(-758100)*t^9 =
      (2492758995597/5120000000)*r^0*z^9+(38800507083981/5120000000)*r^1*z^8+(94228290192357/1280000000)*r^2*z^7+(375974080550201/1280000000)*r^3*z^6+(1476964062740691/2560000000)*r^4*z^5+(1547392673700027/2560000000)*r^5*z^4+(423446231530273/1280000000)*r^6*z^3+(103252808350749/1280000000)*r^7*z^2+(26233167644853/5120000000)*r^8*z^1+(1841224328549/5120000000)*r^9*z^0 := by
    rw [ht, hrz]; ring
  rw [e]
  rcases hr.lt_or_eq with h | h
  · positivity
  · have : z = 1 := by linarith
    rw [← h, this]; norm_num

theorem pos3 {t : ℝ} (h0 : (11/20) ≤ t) (h1 : t ≤ (1)) : 0 < (6048)*t^0+(-96495)*t^1+(472080)*t^2+(-336560)*t^3+(-1381800)*t^4+(1650600)*t^5+(134400)*t^6+(-172800)*t^7+(758100)*t^8+(-758100)*t^9 := by
  obtain ⟨r, z, hr, hz, hrz, ht⟩ : ∃ r z : ℝ, 0 ≤ r ∧ 0 ≤ z ∧ z = 1-r ∧ t = (11/20)+(9/20)*r :=
    ⟨(t-(11/20))/(9/20), 1-(t-(11/20))/(9/20), by apply div_nonneg <;> linarith, by
      rw [sub_nonneg, div_le_one (by norm_num)]; linarith, rfl, by field_simp; ring⟩
  have e : (6048)*t^0+(-96495)*t^1+(472080)*t^2+(-336560)*t^3+(-1381800)*t^4+(1650600)*t^5+(134400)*t^6+(-172800)*t^7+(758100)*t^8+(-758100)*t^9 =
      (1841224328549/5120000000)*r^0*z^9+(35631885519/32000000)*r^1*z^8+(200201275611/3200000)*r^2*z^7+(48693709869/80000)*r^3*z^6+(19763675253/8000)*r^4*z^5+(536672619/100)*r^5*z^4+(673911903/100)*r^6*z^3+(4868082)*r^7*z^2+(7392555/4)*r^8*z^1+(275473)*r^9*z^0 := by
    rw [ht, hrz]; ring
  rw [e]
  rcases hr.lt_or_eq with h | h
  · positivity
  · have : z = 1 := by linarith
    rw [← h, this]; norm_num

theorem gap1 {t : ℝ} (h0 : (0) ≤ t) (h1 : t ≤ (11/95)) : 0 < (102942)*t^0+(-945630)*t^1+(808640)*t^2+(-257355)*t^3+(1629915)*t^4+(-614400)*t^6+(-1276800)*t^7 := by
  obtain ⟨r, z, hr, hz, hrz, ht⟩ : ∃ r z : ℝ, 0 ≤ r ∧ 0 ≤ z ∧ z = 1-r ∧ t = (0)+(11/95)*r :=
    ⟨(t-(0))/(11/95), 1-(t-(0))/(11/95), by apply div_nonneg <;> linarith, by
      rw [sub_nonneg, div_le_one (by norm_num)]; linarith, rfl, by field_simp; ring⟩
  have e : (102942)*t^0+(-945630)*t^1+(808640)*t^2+(-257355)*t^3+(1629915)*t^4+(-614400)*t^6+(-1276800)*t^7 =
      (102942)*r^0*z^7+(611100)*r^1*z^6+(7578298/5)*r^2*z^5+(18179675521/9025)*r^3*z^4+(68599065493/45125)*r^4*z^3+(1487390821/2375)*r^5*z^2+(3443681484232459/29403675625)*r^6*z^1+(614716774108372/147018378125)*r^7*z^0 := by
    rw [ht, hrz]; ring
  rw [e]
  rcases hr.lt_or_eq with h | h
  · positivity
  · have : z = 1 := by linarith
    rw [← h, this]; norm_num

theorem gap2 {t : ℝ} (h0 : (11/95) ≤ t) (h1 : t ≤ (7/19)) : 0 < (-206283)*t^0+(2810955)*t^1+(-9456300)*t^2+(8086400)*t^3+(-2573550)*t^4+(16299150)*t^5+(-6144000)*t^7+(-12768000)*t^8 := by
  obtain ⟨r, z, hr, hz, hrz, ht⟩ : ∃ r z : ℝ, 0 ≤ r ∧ 0 ≤ z ∧ z = 1-r ∧ t = (11/95)+(24/95)*r :=
    ⟨(t-(11/95))/(24/95), 1-(t-(11/95))/(24/95), by apply div_nonneg <;> linarith, by
      rw [sub_nonneg, div_le_one (by norm_num)]; linarith, rfl, by field_simp; ring⟩
  have e : (-206283)*t^0+(2810955)*t^1+(-9456300)*t^2+(8086400)*t^3+(-2573550)*t^4+(16299150)*t^5+(-6144000)*t^7+(-12768000)*t^8 =
      (13523769030384184/2793349184375)*r^0*z^8+(154993218278984632/558669836875)*r^1*z^7+(154743383355168328/111733967375)*r^2*z^6+(324043179601572536/111733967375)*r^3*z^5+(69809906934773432/22346793475)*r^4*z^4+(7900891200243272/4469358695)*r^5*z^3+(424733522826872/893871739)*r^6*z^2+(42114423790600/893871739)*r^7*z^1+(3033411984848/893871739)*r^8*z^0 := by
    rw [ht, hrz]; ring
  rw [e]
  rcases hr.lt_or_eq with h | h
  · positivity
  · have : z = 1 := by linarith
    rw [← h, this]; norm_num

theorem gap3 {t : ℝ} (h0 : (7/19) ≤ t) (h1 : t ≤ (59/95)) : 0 < (-206283)*t^0+(2810955)*t^1+(-9456300)*t^2+(8086400)*t^3+(-2573550)*t^4+(16299150)*t^5+(-6144000)*t^7+(-12768000)*t^8 := by
  obtain ⟨r, z, hr, hz, hrz, ht⟩ : ∃ r z : ℝ, 0 ≤ r ∧ 0 ≤ z ∧ z = 1-r ∧ t = (7/19)+(24/95)*r :=
    ⟨(t-(7/19))/(24/95), 1-(t-(7/19))/(24/95), by apply div_nonneg <;> linarith, by
      rw [sub_nonneg, div_le_one (by norm_num)]; linarith, rfl, by field_simp; ring⟩
  have e : (-206283)*t^0+(2810955)*t^1+(-9456300)*t^2+(8086400)*t^3+(-2573550)*t^4+(16299150)*t^5+(-6144000)*t^7+(-12768000)*t^8 =
      (3033411984848/893871739)*r^0*z^8+(6420167966968/893871739)*r^1*z^7+(174873732061448/893871739)*r^2*z^6+(6689905023376568/4469358695)*r^3*z^5+(102000200204461832/22346793475)*r^4*z^4+(793606973347484744/111733967375)*r^5*z^3+(669769108433712952/111733967375)*r^6*z^2+(1453664966275415368/558669836875)*r^7*z^1+(1258948503137087464/2793349184375)*r^8*z^0 := by
    rw [ht, hrz]; ring
  rw [e]
  rcases hr.lt_or_eq with h | h
  · positivity
  · have : z = 1 := by linarith
    rw [← h, this]; norm_num

theorem gap4 {t : ℝ} (h0 : (59/95) ≤ t) (h1 : t ≤ (1)) : 0 < (-3387111)*t^0+(6693225)*t^1+(-4728150)*t^2+(4043200)*t^3+(-1286775)*t^4+(8149575)*t^5+(-3072000)*t^7+(-6384000)*t^8 := by
  obtain ⟨r, z, hr, hz, hrz, ht⟩ : ∃ r z : ℝ, 0 ≤ r ∧ 0 ≤ z ∧ z = 1-r ∧ t = (59/95)+(36/95)*r :=
    ⟨(t-(59/95))/(36/95), 1-(t-(59/95))/(36/95), by apply div_nonneg <;> linarith, by
      rw [sub_nonneg, div_le_one (by norm_num)]; linarith, rfl, by field_simp; ring⟩
  have e : (-3387111)*t^0+(6693225)*t^1+(-4728150)*t^2+(4043200)*t^3+(-1286775)*t^4+(8149575)*t^5+(-3072000)*t^7+(-6384000)*t^8 =
      (629474251568543732/2793349184375)*r^0*z^8+(2547098609961327152/558669836875)*r^1*z^7+(153219470065577216/5880735125)*r^2*z^6+(22375077833519152/309512375)*r^3*z^5+(368259160058104/3258025)*r^4*z^4+(3516887651536/34295)*r^5*z^3+(18318137824/361)*r^6*z^2+(203033168/19)*r^7*z^1+(27964)*r^8*z^0 := by
    rw [ht, hrz]; ring
  rw [e]
  rcases hr.lt_or_eq with h | h
  · positivity
  · have : z = 1 := by linarith
    rw [← h, this]; norm_num

theorem Sp_lower {t : ℝ} (h0 : 0 ≤ t) : 4*(t^4)^2 ≤ Sp t := by
  have e : Sp t-4*(t^4)^2 = 8/5*t^2+1/10*t := by unfold Sp; ring
  have : 0 ≤ 8/5*t^2+1/10*t := by positivity
  linarith

/-- Both points in [0, w]. -/
theorem inner {s t : ℝ} (h0 : 0 ≤ t) (h : t ≤ s) :
    2*(s^4-t^4-19/8*(s-t)*(s^4+t^4))^2 ≤
      19/8*(s-t)*(Dp s-Dp t+19/8*(s-t)*(Sp s+Sp t)) := by
  have e : 19/8*(s-t)*(Dp s-Dp t+19/8*(s-t)*(Sp s+Sp t))
      -2*(s^4-t^4-19/8*(s-t)*(s^4+t^4))^2 =
      (s-t)^4*(2*(9*s^4 + 20*s^3*t + 26*s^2*t^2 + 20*s*t^3 + 9*t^4)/7)
      +19/8*(s-t)*((s-t)^3*(19/15))
      +2*(19/8*(s-t))^2*(s^4-t^4)^2 := by unfold Dp Sp; ring
  have hs : 0 ≤ s := h0.trans h
  have d : 0 ≤ s-t := by linarith
  have : 0 ≤ (s-t)^4*(2*(9*s^4 + 20*s^3*t + 26*s^2*t^2 + 20*s*t^3 + 9*t^4)/7)
      +19/8*(s-t)*((s-t)^3*(19/15))
      +2*(19/8*(s-t))^2*(s^4-t^4)^2 := by positivity
  linarith

/-- One point in (0, w], the other beyond w. -/
theorem outer {t g : ℝ} (h0 : 0 < t) (hg : 19/8*t ≤ g) :
    2*(t^4-g*t^4)^2 ≤ g*(Dp t+g*Sp t) := by
  have b := inner le_rfl h0.le
  have z1 : Dp 0 = 0 := by unfold Dp; norm_num
  have z2 : Sp 0 = 0 := by unfold Sp; norm_num
  rw [z1, z2] at b
  norm_num at b
  have s := Sp_lower h0.le
  have g0 : 0 < 19/8*t := by positivity
  have gg : 0 < g := by linarith
  have id : (g*(Dp t+g*Sp t)-2*(t^4-g*t^4)^2)*(19/8*t) =
      g*(19/8*t*(Dp t+19/8*t*Sp t)-2*(t^4-19/8*t*t^4)^2)
      +(g-19/8*t)*(g*(19/8*t)*(Sp t-2*(t^4)^2)+2*(t^4)^2) := by ring
  have r1 : 0 ≤ g*(19/8*t*(Dp t+19/8*t*Sp t)-2*(t^4-19/8*t*t^4)^2) :=
    mul_nonneg gg.le (by linarith)
  have r2 : 0 ≤ (g-19/8*t)*(g*(19/8*t)*(Sp t-2*(t^4)^2)+2*(t^4)^2) := by
    apply mul_nonneg (by linarith)
    have : 0 ≤ Sp t-2*(t^4)^2 := by nlinarith [sq_nonneg (t^4)]
    positivity
  have := nonneg_of_mul_nonneg_left (by rw [id]; linarith) g0
  linarith

/-- One point at or left of 0, the other in (0, w]. -/
theorem cross {t z : ℝ} (h0 : 0 ≤ t) (h1 : t < 1) (hz : 0 ≤ z) :
    2*(1-t^4-(19/8*(1-t)+z)*(1+t^4))^2 ≤ (19/8*(1-t)+z)*(-78/25+4*z-Dp t
      +(19/8*(1-t)+z)*(2+Sp t)) := by
  have p : 0 < (6048)*t^0+(-96495)*t^1+(472080)*t^2+(-336560)*t^3+(-1381800)*t^4+(1650600)*t^5+(134400)*t^6+(-172800)*t^7+(758100)*t^8+(-758100)*t^9 := by
    rcases le_total t (3/20) with h | h
    · exact pos1 h0 h
    · rcases le_total t (11/20) with h' | h'
      · exact pos2 h h'
      · exact pos3 h' h1.le
  set y := 19/8*(1-t) with hy
  have y0 : 0 < y := by rw [hy]; linarith
  have b : 0 ≤ y*(-78/25-Dp t+y*(2+Sp t))-2*(1-t^4-y*(1+t^4))^2 := by
    have : y*(-78/25-Dp t+y*(2+Sp t))-2*(1-t^4-y*(1+t^4))^2 =
        y/159600*((6048)*t^0+(-96495)*t^1+(472080)*t^2+(-336560)*t^3+(-1381800)*t^4+(1650600)*t^5+(134400)*t^6+(-172800)*t^7+(758100)*t^8+(-758100)*t^9) := by
      rw [hy]; unfold Dp Sp; ring
    rw [this]; positivity
  have s := Sp_lower h0
  have id : ((y+z)*(-78/25+4*z-Dp t+(y+z)*(2+Sp t))-2*(1-t^4-(y+z)*(1+t^4))^2)*y =
      (y+z)*(y*(-78/25-Dp t+y*(2+Sp t))-2*(1-t^4-y*(1+t^4))^2)
      +z*(y*(y+z)*(4+2+Sp t-2*(1+t^4)^2)+2*(1-t^4)^2) := by ring
  have c : 0 ≤ 4+2+Sp t-2*(1+t^4)^2 := by nlinarith [sq_nonneg (1-t^4)]
  have := nonneg_of_mul_nonneg_left (by rw [id]; positivity) y0
  linarith

/-- The pair inequality for all real x < y. -/
theorem pair {x y : ℝ} (h : x < y) :
    2/(y-x)*(F x-F y-(y-x)*(F x+F y))^2 ≤ D x-D y+(y-x)*(S x+S y) := by
  have g0 : 0 < y-x := by linarith
  rw [div_mul_eq_mul_div, div_le_iff₀ g0, mul_comm _ (y-x)]
  by_cases hx : x ≤ 0
  · by_cases hy : y ≤ 0
    · simp only [F, D, S, hx, hy, if_true]
      nlinarith
    · by_cases hy2 : y ≤ 19/8
      · simp only [F, D, S, hx, hy, hy2, if_true, if_false]
        have := cross (t := 1-y/(19/8)) (z := -x) (by rw [sub_nonneg, div_le_one] <;> linarith)
          (by have : 0 < y/(19/8) := by push Not at hy; positivity
              linarith) (by linarith)
        have e : 19/8*(1-(1-y/(19/8)))+-x = y-x := by ring
        have e2 : -78/25+4*-x = -78/25-4*x := by ring
        rw [e, e2] at this
        exact this
      · push Not at hy2
        simp only [F, D, S, hx, hy, not_le.mpr hy2, if_true, if_false]
        nlinarith
  · push Not at hx
    have hy : ¬ y ≤ 0 := by linarith
    have hx' : ¬ x ≤ 0 := by linarith
    by_cases hx2 : x ≤ 19/8
    · by_cases hy2 : y ≤ 19/8
      · simp only [F, D, S, hx', hy, hx2, hy2, if_true, if_false]
        have := inner (s := 1-x/(19/8)) (t := 1-y/(19/8)) (by rw [sub_nonneg, div_le_one] <;> linarith)
          (by gcongr)
        have e : 19/8*(1-x/(19/8)-(1-y/(19/8))) = y-x := by ring
        rwa [e] at this
      · push Not at hy2
        simp only [F, D, S, hx', hy, hx2, not_le.mpr hy2, if_true, if_false]
        rcases hx2.lt_or_eq with hx3 | hx3
        · have := outer (t := 1-x/(19/8)) (g := y-x)
            (by rw [sub_pos, div_lt_one] <;> linarith)
            (by
              have e : 19/8*(1-x/(19/8)) = 19/8-x := by ring
              rw [e]; linarith)
          simpa using this
        · rw [hx3]; unfold Dp Sp; norm_num
    · push Not at hx2
      have hy2 : ¬ y ≤ 19/8 := by linarith
      simp only [F, D, S, hx', hy, not_le.mpr hx2, hy2, if_false]
      norm_num

noncomputable def J (x : ℝ) : ℝ := 2*D x+4*S x-2*(43/10)*(1-1/2*x)*F x

/-- The majorant. -/
noncomputable def M (x : ℝ) : ℝ :=
  279/100*max (9/10-x) 0+47/100*max (21/10-x) 0+11/25*max (19/8-x) 0

theorem J_right {x : ℝ} (h0 : 0 < x) : J x ≤ M x := by
  have a1 := le_max_left (9/10-x) 0
  have a2 := le_max_left (21/10-x) 0
  have a3 := le_max_left (19/8-x) 0
  have b1 := le_max_right (9/10-x) 0
  have b2 := le_max_right (21/10-x) 0
  have b3 := le_max_right (19/8-x) 0
  by_cases h1 : x ≤ 19/8
  · obtain ⟨t, ht⟩ : ∃ t, t = 1-x/(19/8) := ⟨_, rfl⟩
    have hx : x = 19/8*(1-t) := by rw [ht]; ring
    have t0 : 0 ≤ t := by rw [ht, sub_nonneg, div_le_one] <;> linarith
    have t1 : t ≤ 1 := by linarith
    have e : J x = 2*Dp t+4*Sp t-2*(43/10)*(1-1/2*(19/8*(1-t)))*t^4 := by
      simp only [J, D, S, F, not_le.mpr h0, h1, if_true, if_false]
      rw [← ht, hx]
    unfold M
    rw [e]
    rcases le_total t (11/95) with h | h
    · have p := mul_nonneg t0 (gap1 (by linarith) h).le
      have : 11/25*(19/8-19/8*(1-t))-(2*Dp t+4*Sp t-2*(43/10)*(1-1/2*(19/8*(1-t)))*t^4) =
          t*((102942)*t^0+(-945630)*t^1+(808640)*t^2+(-257355)*t^3+(1629915)*t^4+(-614400)*t^6+(-1276800)*t^7)/159600 := by unfold Dp Sp; ring
      linarith
    · rcases le_total t (59/95) with h' | h'
      · have p : 0 < (-206283)*t^0+(2810955)*t^1+(-9456300)*t^2+(8086400)*t^3+(-2573550)*t^4+(16299150)*t^5+(-6144000)*t^7+(-12768000)*t^8 := by
          rcases le_total t (7/19) with k | k
          · exact gap2 h k
          · exact gap3 k h'
        have : 47/100*(21/10-19/8*(1-t))+11/25*(19/8-19/8*(1-t))
            -(2*Dp t+4*Sp t-2*(43/10)*(1-1/2*(19/8*(1-t)))*t^4) = ((-206283)*t^0+(2810955)*t^1+(-9456300)*t^2+(8086400)*t^3+(-2573550)*t^4+(16299150)*t^5+(-6144000)*t^7+(-12768000)*t^8)/1596000 := by
          unfold Dp Sp; ring
        linarith
      · have p := gap4 h' (by linarith)
        have : 279/100*(9/10-19/8*(1-t))+47/100*(21/10-19/8*(1-t))+11/25*(19/8-19/8*(1-t))
            -(2*Dp t+4*Sp t-2*(43/10)*(1-1/2*(19/8*(1-t)))*t^4) = ((-3387111)*t^0+(6693225)*t^1+(-4728150)*t^2+(4043200)*t^3+(-1286775)*t^4+(8149575)*t^5+(-3072000)*t^7+(-6384000)*t^8)/798000 := by
          unfold Dp Sp; ring
        linarith
  · have h2 : ¬ x ≤ 0 := by linarith
    simp only [J, D, S, F, h1, h2, if_false]
    unfold M
    linarith

theorem J_left {x : ℝ} (h : x ≤ 0) : J x = M x-11.383 := by
  simp only [J, D, S, F, M, h, if_true]
  rw [max_eq_left (by linarith), max_eq_left (by linarith), max_eq_left (by linarith)]
  ring

/-- The last comparison, with the decimal bounds of the paper. -/
theorem count : (0.42631:ℝ)*(2.79*2.45961+0.47*8.16618+0.44*10.75102)+4.3^2/4*1.0381 < 11.383 := by
  norm_num

end FirstOrder
#print axioms FirstOrder.pair
#print axioms FirstOrder.J_right
#print axioms FirstOrder.J_left
