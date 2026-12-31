# Referee report: paired rays and half-line masses

**Basis.** I had no file or command access here, so this is a hand check of the pasted text. I did not run the checker or open V.3.3–4, V.5.3, IV.4.3 or `spectral-plan.md`. I make no claim about priority.

| Item | Verdict |
|---|---|
| Paired-rays theorem | Correct once the separation hypothesis is stated for **radii**. One required wording fix, otherwise minor. |
| Half-line masses | Correct as a consequence of the insertion identities. Minor clarifications only. |

## 1. Paired rays

### Issues

**1.1 (required) Separation must be radial.** "Samples with radii in [R,BR] mutually separated by at least η" can be read as separation in the plane. The proof needs ||z_i|−|z_j|| ≥ η in two places:
- the spacing |w_i−w_j| ≥ ηm|i−j|/R after ordering by modulus;
- the count N ≤ 1+(B−1)R/η.

Under the planar reading the interpolation lemma is false. Take W_k = 4^k, n_k = ⌈W_k/log W_k⌉ and

F(z) = ∏_k [(z³−W_k³)/(z³+W_k³)]^{n_k}, for |arg z| < π/6.

- Here |F| < 1.
- On |z−W_k| ≤ W_k^{1/2} the k-th factor alone gives |F| ≤ e^{−W_k/3} for large k. That disk holds about πW_k lattice points at mutual distance at least 1, with arguments tending to 0.
- At R = 2·4^k, log|F(R)| ≥ −CR/log R, so there is no exponential decay.

This refutes the lemma under that reading. I have not shown that it refutes the theorem.

*Fix:* "at least dR samples whose radii lie in [R,BR] and are pairwise at least η apart."

**1.2 (minor) Coefficient class.** The bounds t = O(R⁻²) and |E| ≤ C/R need local boundedness, uniform along the half line. If this is what "as above" means, cite it. For merely locally integrable coefficients both bounds change.

**1.3 (minor) Notation and order of choices.**
- η is both the separation and the Phragmén–Lindelöf parameter.
- d and d_θ are unrelated.
- Say that m is chosen after c, η, B, r and c₀, and before R → ∞.
- Say that interpolation is applied componentwise.

### Checked

- **Rates.** Re z(1−ω) and Re z(1−ω²) are R(3/2 cos θ ± √3/2 sin θ). Also g₋ > √3/2 on the open sector, so division by g₋ is safe.
- **Normalization.** The linear map from δ to (Δm₁/z, Δm₂/z²) has determinant −3(ω−ω²) ≠ 0, which gives D ≍ |δ(ℓ,·)|.
- **Interpolation.**
  - The inverse factorials sum to 2^{n−1}/(n−1)!, giving the stated 4rR/(ηm).
  - C₁ is independent of m.
  - The remainder (8/7)(2/7)^n is right.
  - Three circles at ρ, 2ρ, 4ρ gives exponent 1/2.
- **Quantifiers.** A negative limsup gives decay at all late samples, as the lemma needs. The blocks [4^k, 2·4^k] satisfy the hypothesis with B = 8.
- **First assertion.** Both inequalities have the right direction, and limsup |z_j|⁻¹ log|δ(0,z_j)| = 0 is used correctly in each.
- **Saturation.**
  - The slow endpoint term is at most e^{εR}·Ce^{−εR}.
  - Monotonicity of w handles the backward integral.
  - w(s)/w(u) ≤ e^{d_θR(s−u)} handles the forward one.
  - So M ≤ C + CℓM/R, with M finite beforehand.
- **Exponent at h.** |δ(h)| ≤ Ce^{−g₊hR}, and 3/2 cos θ − g₊ = −d_θ/2, as claimed.
- **Between the rays.** Re z² ≥ |z|²/2 holds for |arg z| ≤ π/6. Any c with c cos θ_i < d_{θ_i}h/2 for both i works.
- **Endpoints.** For ℓ = 0 both rates vanish. For ℓ = ∞ both are infinite.

**Assumed:** V.5.3 (also at the split), the cone bound and the Lipschitz chart.

## 2. Half-line masses

### Issues

**2.1 (clarify) Full-line normalization.** The derivative identity gives ∫_a^∞ hh* = C − M(a)⁻¹. That c_j = ‖h_j‖² also needs M(x)⁻¹ → 0 as x → −∞, equivalently λ_min(G(x)) → ∞. Cite this explicitly from V.3.3–4, since r_j = K_jj depends on it. On the zero background I checked it directly: G = D(x)QD(x)* with Q a positive definite Cauchy matrix and D(x) = diag(e^{ik_jx}) growing at −∞.

**2.2 (clarify) What is known.** The inverse uses G(a), so the seeds, their scaling, the background and the labelling of masses by energy are all inputs. State this in the proposition.

**2.3 (optional) Cut dependence.** γ depends on a in general. On the zero background it does not, because changing a conjugates the correlation matrix by a diagonal unitary.

### Checked

- (M⁻¹)′ = hh*, r_j = 1−L_jj = K_jj, and 0 < r_j < 1.
- The Vandermonde argument for G(a) > 0.
- ∂_lK = (LE_lK + KE_lL)/2. Since L_jl = −K_jl off the diagonal, the stated Jacobian and its sign are right.
- K−K² = LAL, (LAL)_jj ≥ γA_jjL_jj², and A_jjL_jj ≥ 1−L_jj = K_jj.
- The row sum is exactly 1 − (K−K²)_jj/(K_jjL_jj) ≤ 1−γ. Since γ does not depend on C, the contraction is global.
- The Lipschitz constants γ and 2−γ, surjectivity and analyticity of the inverse. For N = 1, γ = 1 and b is a translation.
- On the zero background the coefficients decay exponentially at both ends.

**Assumed:** the insertion identities and the energy recovery in IV.4.3.

## 3. A2 proposal: first threshold lemma

I have not seen the A2 text, so match the conventions before inserting this.

**Setting.** Let D = −i∂, P(k) = k³−ck−d, c > 0, κ = √(c/3), and

L = P(D) + qD + Dq + p,

with q ∈ W^{1,1} and p ∈ L¹ real, supported in [0,b]. The lower threshold is λ_* = P(κ) = −2κ³−d. Put λ = λ_*+3κε². For small ε the roots of P = λ are analytic in ε:

k_±(ε) = κ ± ε + O(ε²), k₋(ε) = k₊(−ε), k₀ = −k₊−k₋ = −2κ+O(ε²).

With v_j = P′(k_j): v_± = ±6κε+O(ε²) and v₀ = 9κ²+O(ε²). For ε > 0, k₀ and k₊ move right and k₋ moves left. For ε = iη with η > 0, e^{ik₊x} decays at +∞ and e^{ik₋x} at −∞.

Call λ_* **resonant** if a nonzero solution equals Ce^{iκx} for x ≤ 0 and Ae^{iκx} for x ≥ b. Then A, C ≠ 0, and we put ρ = A/C.

For k₀ incident from the left, write

ψ = e^{ik₀x}+Re^{ik₋x} (x ≤ 0), ψ = T₀e^{ik₀x}+T₁e^{ik₊x} (x ≥ b).

**Lemma.**

1. All scattering amplitudes are analytic in ε near 0, resonant or not. No eigenvalues accumulate at λ_*.
2. T₀(0) = τ with |τ| = 1. With r = R(0) and t = T₁(0),
 T₀(ε) = τ[1 − sε + O(ε²)], s = (|r|²+|t|²)/(3κ).
3. For λ < λ_*, |T₀| = 1 and, with η = √((λ_*−λ)/(3κ)),
 d(arg T₀)/dλ = s/(6κη) + O(1).
 So the delay tends to +∞ as λ ↑ λ_* unless r = t = 0. It stays bounded as λ ↓ λ_*.
4. In flux normalization the couplings between k₀ and the opening pair are O(ε^{1/2}). In the opening pair, the reflection R_ℓ and transmission T_ℓ for k₊ incident from the left, and R_r, T_r for k₋ incident from the right, satisfy:
 - nonresonant: R_ℓ, R_r → −1 and T_ℓ, T_r → 0;
 - resonant: R_ℓ → (1−|ρ|²)/(1+|ρ|²), R_r → −(1−|ρ|²)/(1+|ρ|²), T_ℓ → 2ρ/(1+|ρ|²), T_r → 2ρ̄/(1+|ρ|²).

 The errors are O(ε).

**Proof.**

*Flux.* For real λ the form

J[φ,ψ] = conj(D²φ)ψ + conj(Dφ)Dψ + φ̄D²ψ + (2q−c)φ̄ψ

is constant on solutions, since DJ = φ̄Lψ − conj(Lφ)ψ. Off the support,

J[e^{ikx},e^{ilx}] = e^{i(l−k̄)x}(P(k̄)−P(l))/(k̄−l),

read as P′(k) if l = k̄. So distinct real roots are orthogonal, and e^{ikx} has flux P′(k).

*Analyticity.* Let φ₋ be the solution equal to e^{ik₋x} on x ≤ 0, and φ₊, φ₀ those equal to e^{ik₊x}, e^{ik₀x} on x ≥ b. Their Cauchy data are analytic in ε. Let Δ(ε) be their determinant. If Δ(ε) = 0 for small ε > 0, some nonzero solution is αe^{ik₋x} on the left and βe^{ik₊x}+γe^{ik₀x} on the right. Flux gives v₋|α|² = v₊|β|²+v₀|γ|², so all three vanish, a contradiction. Hence Δ ≢ 0 and by Cramer's rule all amplitudes are meromorphic at 0.

For ε > 0, flux conservation reads
- k₀ incident: |v₋||R|²+v₊|T₁|²+v₀|T₀|² = v₀;
- k₊ incident, with k₀ output U: |v₋||R_ℓ|²+v₊|T_ℓ|²+v₀|U|² = v₊;
- k₋ incident: the same with |v₋| on the right.

So R, T₁ = O(ε^{−1/2}), T₀, R_ℓ, T_ℓ, R_r, T_r = O(1) and U = O(ε^{1/2}). None can have a pole, so all are analytic, and U = O(ε). After multiplying by square roots of velocity ratios, every coupling is O(ε^{1/2}).

An eigenfunction below λ_* has no k₀ component, so it forces Δ(iη) = 0. Zeros of Δ do not accumulate at 0. For λ just above λ_* all roots are real, and at λ_* no nonzero exterior solution is square integrable. This proves (1).

*Expansion of T₀.* Put τ = T₀(0) and τ₁ = T₀′(0). The first flux identity at ε = 0 gives |τ| = 1, and at first order 2Re(τ̄τ₁) = −(6κ/9κ²)(|r|²+|t|²). At ε = iη the roots k_± are conjugate, so e^{ik₋x} on the left and e^{ik₊x} on the right carry no flux and are orthogonal to e^{ik₀x}. Hence |T₀(iη)| = 1, which gives Im(τ̄τ₁) = 0. So τ₁ = −sτ, proving (2). Then arg T₀(iη) = arg τ − sη + O(η²), and dλ/dη = −6κη gives (3). For ε > 0, arg T₀ = arg τ + O(ε²) with bounded λ-derivative.

*Opening pair, nonresonant.* At ε = 0 the k₊ solution is (1+R_ℓ)e^{iκx} on the left and T_ℓe^{iκx} on the right, since U(0) = 0. Nonresonance makes it zero, so R_ℓ = −1 and T_ℓ = 0. The k₋ case is identical.

*Opening pair, resonant.* The same limit gives T_ℓ = ρ(1+R_ℓ). For a second relation, let u be the solution equal to (e^{ik₊x}+e^{ik₋x})/2 on x ≤ 0. It is even in ε. On the right expand it in (e^{ik₊x}+e^{ik₋x})/2, (e^{ik₊x}−e^{ik₋x})/(2ε) and e^{ik₀x}, which are even and independent at 0. The coefficients are ρ+O(ε²), O(ε²), O(ε²). So the coefficients of e^{ik_±x} are ρ/2+O(ε) and that of e^{ik₀x} is O(ε²). Equating J[u,ψ] on the two sides,

½(v₊+v₋R_ℓ) = (ρ̄/2+O(ε))v₊T_ℓ + O(ε²)U.

Divide by v₊ and let ε → 0: 1−R_ℓ = ρ̄T_ℓ. Solving the two relations gives R_ℓ and T_ℓ. For k₋ incidence the relations are 1+R_r = ρT_r and T_r = ρ̄(1−R_r). Analyticity gives the O(ε) errors. ∎

**Check on an explicit case.** The proof also allows p = gδ, since J does not contain p. For q = 0 and g ≠ 0, direct solution gives r = t = −1 and T₀ = 1−2ε/(3κ)+O(ε²), which matches s = 2/(3κ). For zero perturbation ρ = 1, so R_ℓ = 0 and T_ℓ = 1.

**Upper threshold.** Conjugation sends (λ,d,q,p) to (−λ,−d,q,−p). The same lemma holds at P(−κ) = 2κ³−d with λ = P(−κ)−3κε², and the delay diverges as λ ↓ P(−κ).

**Please review first:** the removal of poles from flux bounds, and the use of u in the resonant case.

**Not covered:** noncompact decay, where analyticity in ε must be replaced by moment-based expansions, and c = 0, where the thresholds merge.

