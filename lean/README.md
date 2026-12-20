# Lean formalizations

A Lean 4 project with Mathlib, set up on 2026-12-18. Lean v4.33.0 and Mathlib tag `v4.33.0` are the versions of
savarin/lean-spectral-theory (Palomar registry entry PALOMAR-2026-09-01-000004, Ezzeri Esa: the spectral theorem for
unbounded self-adjoint operators and Stone's theorem), so that library can be added as a dependency later.

## Build

Install elan (`brew install elan-init`), then from this folder:

```sh
lake exe cache get   # Mathlib's compiled files, about 7.5 GB in .lake/ (git-ignored)
lake build
```

To list the axioms a theorem uses, put `#print axioms Boussinesq.sharp2` (or `Boussinesq.sharp`) in a file that imports `Boussinesq` and run
`lake env lean <file>`. Every theorem below uses only `propext`, `Classical.choice` and `Quot.sound`, with no `sorry`.

## What is proved (`Boussinesq/Basic.lean`)

| Lean name | Statement in the papers |
|---|---|
| `sharp2_algebra`, `sharp2` | Part V, proof of Theorem 3.1, (eq:sharp2), first identity: with tau' = -abs(f)^2, X' = -conj(f) u, Y' = -conj(f) v, the derivative of X conj(Y)/tau is u# conj(v#) - u conj(v). It gives the unitarity of U (Theorem 3.1(i), Proposition 3.2) and is used in Theorem 3.7. Proved for arbitrary differentiable functions. |
| `left_factor` | The factor (r_j - r_i)/(r_j + conj r_i) of the left asymptotics after one insertion (direction 2 notes, check_hidden_many.py). |
| `null_jet` | A null vector of B_0 with first entry 0 has second entry 0 (Theorems V.4.2 and V.4.3: zeros of decaying solutions at real energy are double). |

## `Boussinesq/Sharp.lean` (2026-12-18)

| Lean name | Statement in the papers |
|---|---|
| `Lop`, `Bform`, `sharp` | Part V, proof of Theorem 3.1, (eq:sharp): H#(g - fY/tau) = Hg - (f/tau)(conj(lambda_0) Y - i B(g, f)), with q_1# = q_1 + 3(log tau)'' and p# = p - 3(Im(f' conj f)/tau)'. Stated divided by i, for L_3 with q_0 = ip, z_0 = -i lambda_0, so that i does not appear. Proved in any differential field of characteristic zero (Mathlib's `Derivation`), with conj f an independent element. Hypotheses: L_3 f = z_0 f, tau' = -f conj(f), Y' = -conj(f) g, B(f, conj f) = -(z_0 + conj z_0) tau. The conjugate equation for conj f is not needed. The proof expands every derivative by the Leibniz rule and uses the normalization of tau once, with multiplier -fY/tau^2 (found with sympy, scratch script). This is the identity that transforms solutions of H into solutions of H#, used in Theorem 3.1, Proposition 3.2 and the soliton constructions. |

## `Boussinesq/Convexity.lean` (2026-12-19, Codex)

| Lean name | Statement in the papers |
|---|---|
| `convexity_mixed`, `convexity_jet` | Part I, eq:convexjet, for two waves and on the diagonal. The second jet represents the conjugate. |
| `velocity_square`, `velocity_product`, `velocity_quotient` | I.5.4, both equalities of eq:velsquare and the square in the derivative of Y/t. |
| `velocity_cutoff` | After II.4.2, the cutoff identity with its total derivative displayed. |
| `velocity_riccati`, `velocity_gauge` | I.5.4, eq:velsquare. Starting with a nonzero real gauge solving −3w″ − qw = gw, derive the Riccati relation and the diagonal identity F′ = B + 3∣Du∣² + gY. No constancy assumption on g is needed for the algebra. |
| `velocity_polarized` | III.4.7, Step 2, the mixed derivative of the corrected product. The involution commutes with the derivative and fixes the ground-state slope. |
| `normalizedPair`, `velocity_pair_delta` | III.4.7, Step 3, the mixed pairing for normalized complex jets. With the base energy first this is the conjugate of the corrected second-jet increment. Only the first jet needs to be null. |
| `velocity_pair_real`, `velocity_pair_bound` | For two null jets twice the real part of that increment is the squared norm of the slope difference, bounded by twice the modulus of the mixed pairing. |

The differential identities use a differential field. The pairing identities use complex numbers.
Integration, the existence of the limiting jets and the spectral conclusions remain analytic arguments.

## `Boussinesq/ThreePoint.lean` (2026-12-19, Claude)

The algebra of Part II, Lemma 5.1 (three-point eigenvalues), over any commutative ring, with
`𝔇(M) = m₁₂[M²]₁₃ - m₁₃[M²]₁₂` (`frakD`) and `𝔇'(M) = m₁₃[M²]₂₃ - m₂₃[M²]₁₃` (`frakD'`). Each proof expands
the entries (`Matrix.det_fin_three`, `Matrix.adjugate_fin_three`) and closes with `ring`; the file builds in about 15 s.
The three identities were first checked in sympy (scratch), then here.

| Lean name | Statement in the papers |
|---|---|
| `det_shift` | Lemma II.5.1(i), first identity: `det(m₁₃M + (m₁₂m₂₃ - m₁₃m₂₂)I) = -𝔇(M)𝔇'(M)` for every 3 × 3 matrix. |
| `lagB`, `lagBinv`, `lagB_mul_inv`, `lagBinv_mul` | The matrix of the Lagrange form `B` on jets (Lemma I.2.2) for any value of `q₁`, and its inverse. |
| `dual_D` | Lemma II.5.1(i), second identity: with `K = B adj(M) B⁻¹`, `K₂₁[K²]₃₁ - K₃₁[K²]₂₁ = -det(M)𝔇'(M)`. The paper states it for `det M = 1` (then `adj M = M⁻¹`); it holds for every `M`. |
| `D_vandermonde` | Lemma II.5.1(ii): `𝔇(U diag(ρ) adj U) = det(U)²(ρ₂-ρ₁)(ρ₃-ρ₁)(ρ₃-ρ₂)U₁₁U₁₂U₁₃`, which is `𝔇𝒲 = (ρ₂-ρ₁)(ρ₃-ρ₁)(ρ₃-ρ₂)ψ₁ψ₂ψ₃` after dividing by `det(U)³` (𝔇 is homogeneous of degree three). |

Not formalized: the rest of Lemma II.5.1 (the reality relation `M_x(conj λ)^* = B M_x(λ)^{-1} B^{-1}` of the
monodromy, and part (iii), which is analysis).


## `Boussinesq/Cubic.lean` and `CubicExtra.lean` (2026-12-19, Claude)

The rational certificates of Part I, Proposition 4.8 (`prop:lyapunov`), checked completely. Cubic.lean takes
about 4 minutes to build. It is generated by a script (corner data from sympy), but every matrix entry is
recomputed by Lean from `A` and `N`, so the generator is not trusted.

| Lean name | Statement in the papers |
|---|---|
| `herm_pos`, `ldl` | Sylvester's criterion for `3 × 3` Hermitian matrices, in the direction used: positive leading minors give a positive definite form. Proved from an explicit `LDL*` identity. |
| `Gm_affine`, `rect_pos` | `F N + N* F` is affine in `(b, p)`, so positivity at the four corners of `abs(b) ≤ 1/2`, `abs(p) ≤ 1` gives positivity on the whole rectangle. |
| `r1_pos` … `r4_pos` | For each row `(C, a, A)` of the table: `Re(x* (F N + N* F) x) > 0` for every nonzero `x`, every `(b, p)` in the rectangle, both energy signs and both shift directions (`F = A`, `Ā`, `-J F̄ J`). These are the 64 corner matrices behind the proof. |
| `rK_tt_**_table` | The strict lower bounds `m₁, m₂, m₃` of the table on the leading minors (positive energy, forward shift, four corners). |
| `row3_zero_free`, `row4_zero_free`, `row3_restrict`, `row4_restrict` | `A + J Ā J` is nonnegative on vectors with first coordinate zero. Its restriction is twice the displayed `[[4,5i],[-5i,7]]` and `[[3,3i],[-3i,3]]`. This gives the absence of zeros of the central solution. |
| `jet_change`, `jet_change_inv` | The modified jet `(u, u', u'' + q₁u/2)` removes `q₁'` from the first-order system. |
| `rate_last`, `rate_second` | The two rate comparisons. |

Not formalized: the cone argument that turns these matrix inequalities into the dichotomy, and its holomorphic
continuation (differential equations).

## `Boussinesq/Sharp48.lean` (2026-12-19, Claude)

The certificate for the sharp constant `C_* = 1 + 2/(3√3)` of Part I, Proposition 4.8 (Codex's sharp version,
issue #59). The shift `a = (1+p)/4 + (1-q₁)/8` depends on the coefficients and
`A = [[0, 5/6, 1+2i/√3], [5/6, -1, 1], [1-2i/√3, 1, 0]]`. `√3` enters as a real `s` with `s² = 3` and
`1.732 < s < 1.7321`; the final theorem takes `s = Real.sqrt 3`. About 2.5 minutes to build.

| Lean name | Statement in the papers |
|---|---|
| `sc_pp_eq`, `sc_mp_eq`, `sc_mm_eq` and `_pos` | `F = A N + N* A` at the corners `(q₁, p) = (1, 1), (-1, 1), (-1, -1)`, recomputed symbolically in `s`; positive leading minors, as in the table of the paper. |
| `sc_pm_psd` | At `(1, -1)`: `Re(x* F x) = abs(x₀ - 2i√3 x₁ + 6x₂)² / 18`, i.e. `18F = w w*`, the rank-one corner. |
| `Fs_affine`, `sc_open` | `F` is affine in `(q₁, p)`, so it is positive definite on the open square `abs(q₁), abs(p) < 1`. |
| `Fgen_ft`, `Fgen_false`, `hform_conj`, `hform_Jconj` | Negative energy gives `conj(F)` with the shift at `-p`; the opposite shift direction gives `J conj(F) J`. |
| `sharp_pos` | For both energy signs and both shift directions, `F` is positive definite for all `abs(q₁), abs(p) < 1`. |

Not formalized: the dichotomy, cone and Green function argument that uses these inequalities, and the compactness
at the boundary of the square.

## `Boussinesq/Sylvester.lean` (2026-12-19, Claude): draft for Mathlib, not proposed

Sylvester's criterion over `ℝ` or `ℂ` (any `RCLike` field), written in Mathlib style:
`Matrix.posDef_iff_forall_det_submatrix_castLE_pos` (a matrix is positive definite iff it is Hermitian and all leading
principal minors are positive) and the hard direction `Matrix.posDef_of_forall_det_submatrix_castLE_pos`. The proof is
by induction with the Schur complement: `PosSemidef.fromBlocks₁₁`, `det_fromBlocks₁₁` and
`PosSemidef.posDef_iff_det_ne_zero`, all already in Mathlib. About 80 lines; builds in under a minute; standard axioms only.

Mathlib (the version pinned here, August 2026) has Sylvester's law of inertia but not this criterion. A web search on
2026-12-19 found no Mathlib pull request. It did find a port for real matrices in a separate project
(facebookresearch/atlas-lean, pull request 683). Before proposing it to Mathlib: search the Lean Zulip and current Mathlib
master; follow Mathlib's contribution and AI-use guidelines; open the pull request from RD's GitHub account only with
RD's approval. The 3 × 3 lemma `herm_pos` in Cubic.lean stays as it is (it gives explicit LDL* constants).

## What is out of reach for now

The analytic statements (self-adjointness of H, Weyl solutions, Green's functions, spectral measures, Kotani theory,
controllability of transfer matrices) need a library of ordinary differential operators that does not exist in Mathlib.
The spectral theorem for unbounded self-adjoint operators exists in lean-spectral-theory (above), not in Mathlib.

**Scope of the formal check.** Smooth functions can have zero divisors. To apply the differential field theorem, take formal Taylor series at each observation point in the Laurent series field over the complex numbers. The Taylor map commutes with differentiation and products by the Leibniz rule. The constant term of the series of tau is positive, so division by tau stays within power series. Taking constant terms proves the identity at that point. This needs neither convergence of the Taylor series nor injectivity of the Taylor map. The passage to smooth functions and the operator domain arguments remain outside the formalization.

## `Boussinesq/PartV.lean` (2026-12-19, Claude)

| Lean name | Statement in the papers |
|---|---|
| `jetsum` | V.2.8, (eq:jetsum): `J₁₃((J²)₂₃ - (J²)₁₂) - (J²)₁₃(J₂₃ - J₁₂) = d + d*` for every `3 × 3` matrix. |
| `adj13`, `comm13` | V.2.8: `adj(η - J)₁₃ = J₁₃η + (J²)₁₃` for trace-free `J`; `[U,K]₁₃ = K₂₃ - K₁₂` for the ordinary-jet companion matrix, giving `N_x = K₂₃ - K₁₂`. |
| `alpha_six`, `alpha_eq_zero_iff`, `beta_eq_zero_iff`, `rows_det`, `rows_indep`, `even_case_zero`, `even_case_four` | V.2.9: the recurrence `v_{n+2} = -v_{n+1} - vₙ/3` from `(-1/3, 0)`, `(1/6, -1/3)`: `v_{n+6} = -vₙ/27`; `αₙ = 0` iff `n ≡ 4`, `βₙ = 0` iff `n ≡ 1 (mod 6)`; consecutive rows have determinant `3^{-(n-1)}/9 ≠ 0`; `α_{g+1} ≠ 0` for `g ≡ 0` and `α_g + 2α_{g+1} ≠ 0` for `g ≡ 4 (mod 6)`. (Lean's `alpha n` is `α_{n+1}`.) |
| `line_quadric`, `line_disc_neg`, `tangent_bound`, `branch_factor` | V.2.10, local limit: the line `Z = -Rt` meets the quadric where `(9R²/4 + c²)t² - 2cdt + 1 = 0`, a nonreal pair when `cρ < R/2`; `√(ρ² - (ct-d)²)/t ≤ cρ` between the real branch values (equality at the tangent); `w³ - 3w - 2 = (w-2)(w+1)²`. |

Not formalized: the Riccati expansion that produces the recurrence (re-derived by hand: `3ρₙ = -ρ''_{n-2} - 3ρ'_{n-1}`), and all analysis.

## `Boussinesq/Velocity.lean` (2026-12-19, Claude)

| Lean name | Statement in the papers |
|---|---|
| `h_sq`, `h_sum` | Velocity note, proof of Theorem 9.5: `hₙ² = 1 + 4a(n)²gₙg_{n+1}` and `hₙ + h_{n-1} = 2(z - b(n))gₙ`, with `hₙ = 2a(n)G(n,n+1) - 1`. |
| `detB_one`, `trace_norm` | The two-site matrix `B` has determinant one under the Wronskian normalization, so `abs(z) = tr B`. |
| `speed_bound` | `4a²d₀d₁ ≥ 1` gives `d₀ + d₁ ≥ 1/a`, the source of `v ≤ 2‖a‖∞`. |

Candidates not yet done: the lattice variance bound `(α⁻² - 1)/12` of Theorem 9.6, Codex's sharp-constant certificate for I.4.8 (with `√3`, once Codex releases claim #3), and the counterexample of Paper 0, Proposition 7.5.

## `Boussinesq/InvFibre.lean` (2026-12-19, Claude)

| Lean name | Statement in the papers |
|---|---|
| `smooth_affine`, `on_curve` | Paper 0, example after Proposition 7.5: `y³ - y = z⁴ - z` has no affine singular point; the four points lie on it. |
| `nonspecial` | Each divisor `D` (the point `(1,0)` and two of the three points over `z = 0`) is nonspecial: only `0` in `span{1, z, y}` vanishes on `D`. |
| `W1_eq`, `extra_zero`, `det_1y` | `L(7P∞ - D) = span{z² - z, zy}` for all three choices; both vanish at all three points over `z = 0`; the determinant in `1, y` is `2z²(z-1)`. |

Not formalized: Riemann–Roch and the monomial basis of `L(nP∞)` (Weierstrass gaps of the `(3,4)` curve).
