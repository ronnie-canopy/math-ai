# Lean formalizations

A Lean 4 project with Mathlib, set up on 2026-12-18. Lean v4.33.0 and Mathlib tag `v4.33.0` are the versions of
savarin/lean-spectral-theory (Palomar registry entry PALOMAR-2026-09-01-000004, Ezzeri Esa: the spectral theorem for
unbounded self-adjoint operators and Stone's theorem), so that library can be added as a dependency later.

A second project with the same versions, for other work, is in [research-kit/lean](../../research-kit/lean). Both use the Mathlib stored there, through `packagesDir` in `lake-manifest.json` and `lakefile.toml`. Upgrade both together, and check afterward that `packagesDir` is unchanged.

## Build

Install elan (`brew install elan-init`), then from this folder:

```sh
(cd ../../research-kit/lean && lake exe cache get)   # Mathlib's compiled files, about 7.5 GB, once for all projects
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
| `velocity_polarized` | III.3.7, Step 2, the mixed derivative of the corrected product. The involution commutes with the derivative and fixes the ground-state slope. |
| `normalizedPair`, `velocity_pair_delta` | III.3.7, Step 3, the mixed pairing for normalized complex jets. With the base energy first this is the conjugate of the corrected second-jet increment. Only the first jet needs to be null. |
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
master; follow Mathlib's contribution and AI-use guidelines; open the pull request only with
the approval of the repository owner. The 3 × 3 lemma `herm_pos` in Cubic.lean stays as it is (it gives explicit LDL* constants).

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
| `h_sq`, `h_sum` | Velocity note, proof of Lemma 9.3: `hₙ² = 1 + 4a(n)²gₙg_{n+1}` and `hₙ + h_{n-1} = 2(z - b(n))gₙ`, with `hₙ = 2a(n)G(n,n+1) - 1`. |
| `detB_one`, `trace_norm` | The two-site matrix `B` has determinant one under the Wronskian normalization, so `abs(z) = tr B`. |
| `speed_bound` | `4a²d₀d₁ ≥ 1` gives `d₀ + d₁ ≥ 1/a`, the source of `v ≤ 2‖a‖∞`. |

Candidates not yet done: the lattice variance bound `(α⁻² - 1)/12` of Theorem 9.8, Codex's sharp-constant certificate for I.4.8 (with `√3`, once Codex releases claim #3), and the counterexample of Paper 0, Proposition 7.5.

## `Boussinesq/InvFibre.lean` (2026-12-19, Claude)

| Lean name | Statement in the papers |
|---|---|
| `smooth_affine`, `on_curve` | Paper 0, example after Proposition 7.5: `y³ - y = z⁴ - z` has no affine singular point; the four points lie on it. |
| `nonspecial` | Each divisor `D` (the point `(1,0)` and two of the three points over `z = 0`) is nonspecial: only `0` in `span{1, z, y}` vanishes on `D`. |
| `W1_eq`, `extra_zero`, `det_1y` | `L(7P∞ - D) = span{z² - z, zy}` for all three choices; both vanish at all three points over `z = 0`; the determinant in `1, y` is `2z²(z-1)`. |

Not formalized: Riemann–Roch and the monomial basis of `L(nP∞)` (Weierstrass gaps of the `(3,4)` curve).

## Weyl projections and flux (Part VII)

[Mathematical guide and verification instructions](WeylRank.md) · [Formal statements](Boussinesq/WeylRank.lean) · [Worked example](Boussinesq/WeylExample.lean) · [Axiom audit](AuditWeyl.lean)

- VII.2.4(iii) and VII.3.6 use the adjoint projections P and Q onto V and U. The Lean statements take the form linear in its first variable. Switching the order of the Hermitian pairing preserves the adjoint relation and radicals. The kernel of the negative of the map used in Lean is the same kernel. Use the inverse boundary matrix for the equivalence and one half for the scalar in density_rank.
- VII.3.2 uses flux_rank after replacing the opposite end. In the notation of the paper take A to be the Euclidean pairing, L the positive square root of the modified density and C the pulled-back flux. The equal dimensions of the two Weyl spaces, triviality of the opposite radical and the range equality for L are hypotheses. The proof deduces the radical of the image. The singular-value estimate and passage to limiting spectral measures remain outside Lean.
- The example treats a rational hyperbolic plane with noncommuting adjoint projections and distinct density and flux ranks.

The review archive contains only these two modules, a two-import root, the audit, a mathematical guide, and the pinned build files. No manuscript is included.

## Mathlib candidates

[Standalone project and validation](upstream/README.md) · [Review archive](LinearAlgebra-review.zip)

The nested project targets the pinned Mathlib development snapshot with Lean 4.38.0-rc2. It leaves this project's 4.33.0 dependencies unchanged. The four theorems generalize the projection and adjoint lemmas and the earlier Sylvester proof. The three patches are for human review. No upstream submission has been made.

## Part IV, Theorem 5.1

[PointSpectrum.lean](Boussinesq/PointSpectrum.lean) uses namespace `Boussinesq.PointSpectrum`.
Run `lake build` and then `lake env lean AuditPointSpectrum.lean` from this folder.

| Theorem | Scope |
|---|---|
| `square_jet` | Proves all three real modified jet equations at a point from the two derivative hypotheses for the square root. |
| `half_pulse`, `full_pulse` | Solves the normalized midpoint equations uniquely and proves that the full pulse maps the incoming jet to its conjugate reflection. Normalization assumes the first coordinate is nonzero. |
| `saving` | Given the two core cost bounds at length $2/x-2.35$, proves both dilated costs are below $4x^3-0.9x^4$ on $0<x\le1/2$. Here $x=|E|^{1/6}$. |
| `oscillation_gap` | Proves the strict contradiction in the local test from the rescaled inequalities on energy, length and the two masses. |
| `weighted_cost` | Derives the bound $5200W$ from the integrated flux inequality and the mass estimate. |
| `reserve` | For summable allowances with total at most one, one strict index suffices to leave a common positive reserve for two dominated nonnegative series. |

[The SymPy check](../python/check_spectral_algebra.py) starts from the scalar third-order equation and the pulse generator. It computes the matrix exponential and determinant independently and factors the two cost differences. Run `python tools/run_checks.py spectral_algebra one_level common_scale` from the repository root.

The estimates on the differential equation, the interval enclosures for the pulse parameters, smooth continuation, and joining of spectral blocks remain outside Lean. The proofs here verify individual implications in the paper.

### Part IV, Theorem 5.3

[GreenCost](Boussinesq/GreenCost.lean) bounds the Dirichlet Green kernel. Given the normalized integral inequality at a maximum on an interval of length $L$, `sharp` proves $L\nu\ge16$ and concentration at the midpoint in the equality case. `flat_constant` turns quadratic flatness of a complex-valued ratio into constancy on an open connected set. The flux inequality, compactness, phase and limiting profiles still require analytic proofs. Run `lake env lean AuditGreenCost.lean` after `lake build`.

### Part VII, Theorem 2.18

[OddControl](Boussinesq/OddControl.lean) derives both low polynomial coefficients for arbitrary order, gives explicit witnesses for the two signs of the odd quadratic form and proves that they fill a real grade when the cone contains the trace kernel. The functional in `odd_grade` is the trace divided by the signed normalization in the proof. The correlation identity relating the matrix brackets to polynomials, the kernel inclusion, periodic reversal and the analytic construction are outside these theorems. [The symbolic check](../python/check_odd_multiplicity.py) tests actual matrices in selected orders. Use `lake env lean AuditOddControl.lean` after `lake build`.

### Part IV, Theorem 5.6

[CriticalCost](Boussinesq/CriticalCost.lean) proves four scalar steps for critical clusters. Given the spectral bounds on the first mode and its complement, Bessel's inequality makes the two-state trace nonnegative. The other lemmas give the unweighted and transformed trace estimates from their energy inequalities. See [the certificate notes](../notes/critical-lower.md) for the analytic inputs outside Lean. Run `lake env lean AuditCriticalCost.lean` after `lake build`.

### Part VII, Theorem 2.20

[RegularPiece](Boussinesq/RegularPiece.lean) proves that an analytic length coefficient which is nonzero as a germ dominates a continuous remainder multiplied by $e^{-1/x}$ as $x$ tends to zero from the right. It then proves nonvanishing of the determinant for every sufficiently short length, given the expansion in amplitude through its first nonzero coefficient. Construction of that expansion, the flag theorem, and simultaneous spectral prescription remain outside Lean. Run the audit file AuditRegularPiece.lean with Lake.

### Part VII, Theorem 4.9

[ObservedWindow](Boussinesq/ObservedWindow.lean) proves the uniform bound on shrinking height intervals from compactness, continuity, monotonicity, observation and divergence at height zero. [The proof notes](../notes/weighted-center.md) give the correspondence with the weighted differential system. The axiom audit is AuditObservedWindow.lean.

### IX.6.2 · ScalarCone

Run `lake build Boussinesq.ScalarCone` and `lake env lean AuditScalarCone.lean`. The theorem `displacement` combines two Cauchy bounds at a balanced split. The theorem `strict` proves the last strict polynomial inequality for normalized null jets. The differential equation, integration, matrix identities and closure argument are outside Lean.

### IX.6.3 · ScalarPhase

Run `lake build Boussinesq.ScalarPhase` and `lake env lean AuditScalarPhase.lean`. The three lemmas verify the speed identity, the nullity and imaginary forcing for affine arcs, and the interpolation budget given a Cauchy estimate. Compactness, gluing and membership remain paper arguments.

### PhaseGround · #211

Run `lake build Boussinesq.PhaseGround` and `lake env lean AuditPhaseGround.lean`. The module verifies the polynomial solution identity, square expansion and reciprocal-weight algebra in the [Simon note](../notes/simon-phase.md). Analysis and endpoint realization are external.

### PhaseFrontier · #213

Run `lake build Boussinesq.PhaseFrontier` and `lake env lean AuditPhaseFrontier.lean`. The module checks the product inequality, quartic expansion algebra and scalar completion of the square in [#213](../notes/phase-quartic.md). It does not verify the integration, minimization or Arb certificate.

### PhaseContact · #215

Run `lake build Boussinesq.PhaseContact` and `lake env lean AuditPhaseContact.lean`. Given the contact equations in [the draft](../notes/phase-all.md), Lean checks the sign before contact in the t coordinate, the angular coefficient and uniqueness of the outgoing length. The analytic derivation remains external.

### PhaseImpulse · #217

Run `lake build Boussinesq.PhaseImpulse` and `lake env lean AuditPhaseImpulse.lean`. The [length criterion](../notes/phase-impulse.md) uses this equivalence to eliminate two positive lengths. The folding and classification arguments are external.

### RightLimit · #220

Run `lake build Boussinesq.RightLimit` and `lake env lean AuditRightLimit.lean`. The two lemmas check scalar growth and the diameter estimate in [the referee note](../notes/right-limits-referee.md), given the flux inequalities. The boundary convergence and inverse theorem are external.

### SolitonThreshold · #222

Run `lake build Boussinesq.SolitonThreshold` and `lake env lean AuditSolitonThreshold.lean`. The module checks the denominator lower bound, a finite sum estimate and the scalar conclusion in [the soliton note](../notes/odd-referee.md). Residues, kernel positivity, resolvent convergence and the spectral theorem remain external.

### ChannelSquare · #223

Run `lake build Boussinesq.ChannelSquare` and `lake env lean AuditChannelSquare.lean`. These identities check the squared norm of a traceless Hermitian two-by-two matrix and the mixed square in [the crossing note](../notes/channel-crossing.md). The dynamics and exceptional-set argument remain external.

### MeanMultiplicity · #227

Run `lake build Boussinesq.MeanMultiplicity` and `lake env lean AuditMeanMultiplicity.lean`. The scalar limit forces the mixed pairing to vanish given the flux estimate, convergence of the pairings and a bounded mean. The differential equation and spectral assertions in [the note](../notes/mean-multiplicity.md) remain external.

The same audit covers \`projection\`, the three-term scalar estimate in (2) of #227. The mixed flux inequality and the matrix decomposition enter as hypotheses.

### OddMixedCost · #230

Run `lake build Boussinesq.OddMixedCost` and `lake env lean AuditOddMixedCost.lean`. The lemmas check the high frequency comparison and absorption in [the cost proof](../notes/odd-mixed-cost.md), conditional on the analytic estimates.

### UpperExponent · #233–234

Run `lake build Boussinesq.UpperExponent` and `lake env lean AuditUpperExponent.lean`. The lemmas cover the tail comparison for the Poisson kernel, a scalar mass estimate and iteration for the direct means followed by two endpoint comparisons for the inverse bound in [#233](../notes/mean-determinant.md). The finite range estimate `windowTail` also checks absorption of the tail in (6). For (7), `weightedPowers` checks the recurrence for weighted resolvent norms and `filteredMass` checks the deduction from the pairing estimate. For (13)–(15), `criticalPenalty`, `criticalDifference` and `separatedChannels` cover absorption of the variational error, subtraction of two scales and the induction step for separated powers. For (16)–(17), the indicator error and reciprocal bound control passage from the Poisson integral to mass. These scalar lemmas assume the analytic inputs.

### Disorder

Run `lake build Boussinesq.Disorder` and `lake env lean AuditDisorder.lean`. The [matched-word argument](../notes/zero-law-review.md) uses three scalar estimates for the stationary entrance probability, contracted coordinates and the spectral tail. The formalization assumes the transfer and spectral inputs.

For [#237](../notes/dyson-comparison.md) the same audit checks the sign of the centered update and the scalar absorption yielding a quadratic error in the inverse logarithm. The stationarity and variance estimates are analytic inputs.

For [correlated cells](../notes/dyson-markov.md), correctedEdge and resetBounds check the signed increment and the two bounds on expected confirmations. The moment identities and overshoot estimates are hypotheses.

For [XII.5.2](../notes/dyson-parity.md), parityMarginal sums over one unseen bit and parityVariance computes the centered increment and its second moment per unit length. The stationary path model and the passage to spectral measures are outside these lemmas.

[One fixed probe](../notes/dyson-probe.md) uses probeDetects for injectivity of the weighted Vandermonde observations and probeLower for scalar error absorption. The operator estimates are analytic inputs.

For [XII.6.3](../notes/prescribed-threshold.md) intervalEvaluation checks the Dirichlet evaluation bound from the two one-sided Cauchy inequalities. For [the slope formula](../notes/zero-slope.md) slopeSqueeze checks the scalar count error after rescaling. These statements assume the analytic estimates.

For [XII.7.2](../notes/zero-slope-expansion.md), splitWeight checks positivity of the paired integrand, gapContraction checks uniqueness from two norm estimates and windowReciprocal deduces the reciprocal integral bound from Cauchy–Schwarz. The kernel estimates and spectral conclusions remain analytic proofs.

For [the curvature bound](../notes/slope-cycles.md), triangleCycle and triangleNumerator verify the oriented product and the rational Fourier identity. sineCoefficients proves nonnegativity given the Taylor recurrence. The Fourier inversion, generating identity and stationary limit remain analytic proofs.

For [linear mass without a slope](../notes/slope-borderline.md), isolatedDrops checks the loss from requiring fast isolated drops and middleScale compares the two terms in the upper estimate. They take the probability and scale estimates as hypotheses.

For [finite energy prescription](../notes/local-dimensions-finite.md), distinctGaps checks separation for two branches moving in opposite directions. For [matching observations](../notes/slope-hidden.md), signMoment and momentMixture verify the scalar exponential moment inequality and the interpolation at a prescribed root. The spectral and probability limit arguments are outside these lemmas.

For [local dimensions and flux](../notes/local-dimensions-flux.md), halfPowers checks the two maxima for asymmetric growth, splitCost verifies scalar completion of squares, gapWeight proves submultiplicativity of the exponential weights, and neutralCount checks the dimension arithmetic. The matrix and spectral arguments are separate.

For [the local dimension argument](../notes/local-dimensions-index.md), radicalEven proves that a finite-dimensional complex vector space carrying an operator with real trace and square −I/4 has even dimension. The proof takes the trace of the projection I/2 + iA. The analytic construction of the operator remains a separate argument.

For the [signature extension](../notes/local-dimensions-signature.md), signatureExcess checks the positive excess count and noRealRadicalEigenvector excludes real eigenvectors where the square is −I/4. The limiting spectral projections and realization argument remain on paper.

### Two-pole elliptic operator

Run 'lake build Boussinesq.TwoPole' and 'lake env lean AuditTwoPole.lean'. For [the two-pole example](../notes/two-pole-energy.md), energy and scalarIntegral check the residue and the constant scalar integral after the elliptic substitutions. The Laurent expansions, commutator and multiplier arguments are separate.

### Lamé cusp orders

Run `lake build Boussinesq.LameFourier` and `lake env lean AuditLameFourier.lean`. For [the Fourier proof](../notes/lame-fourier.md), modeBound checks the path estimate, zeroMode cancels the apparent pole at the trivial character, and obstruction proves the degree contradiction from the prescribed top coefficient. The analytic Fourier estimates and the identification of that coefficient are inputs.

### Halphen resonances

Run `lake build Boussinesq.Halphen` and `lake env lean AuditHalphen.lean`. For [the resonance rule](../notes/halphen-resonance.md), resonance checks the indicial difference, scalarBlock the discriminant square factor, and productJet and pairedSum the finite product comparison. The endpoint expansion and analytic continuation are inputs.

### Two-pole collisions

Run `lake build Boussinesq.CollisionCount` and `lake env lean AuditCollisionCount.lean`. For [the collision count](../notes/collision-asymptotic.md), the proofs cover the radial error identity, quantization in turns, one derivative step and the finite-set overcount. Analytic continuation, uniform bounds and asymptotics remain outside Lean.

### Reflection of the interval data

Run `lake build Boussinesq.IntervalReflection` and `lake env lean AuditIntervalReflection.lean`. For [XI.3.2](../notes/interval-reflection.md) the proofs cover reconstruction of a binary word from its changes, complemented reversal, the middle-index obstruction and the count of free choices. The surface and operator construction remains on paper.

### Primitive periods

Run `lake build Boussinesq.PrimitivePeriods` and `lake env lean AuditPrimitivePeriods.lean`. In [#261](../notes/primitive-periods.md), the formal proofs concern minimality from an integral linear combination of winding numbers, shortening by a common divisor, and the nonzero branch coefficient implication. The period criterion, rank argument and lattice estimates are outside Lean.

### Weyl flux bounds

Run `lake build Boussinesq.WeylGap` and `lake env lean AuditWeylGap.lean` for [#265](../notes/weyl-gap.md). Lean checks the scalar gain and iteration with variable factors. Observation, interlacing and the Lyapunov limit remain analytic arguments.

### Interval limits

Run `lake build Boussinesq.IntervalLimit` and `lake env lean AuditIntervalLimit.lean`. For [XI.4.1](../notes/interval-cauchy.md), Lean proves the two boundary inequalities and factorization from the vanishing minors and a nonzero linear normalization. The analytic passage to the limit remains on paper.

### Local removal of singular spectrum

Run `lake build Boussinesq.PureJoin` and `lake env lean AuditPureJoin.lean`. For [X.4.1](../notes/pure-join.md) the proof bounds the three real coordinates in the small-denominator event. The transfer derivative, probability estimate and spectral arguments are outside Lean.

### Choosing the two slopes

Run `lake build Boussinesq.ScalarRemoval` and `lake env lean AuditScalarRemoval.lean` for [X.4.1](../notes/scalar-removal.md). The proof uses finiteness of polynomial root sets to select both slopes. The determinant calculation and analytic argument are external.

For [X.5.1(ii)](../notes/first-coefficient-removal.md) run `lake build Boussinesq.FirstOrderEscape` and `lake env lean AuditFirstOrderEscape.lean`. The flux dimension identity and the bounds on the exterior dimensions imply scalar evaluation cannot be injective at a positive intersection. The variation and ODE arguments are external.

For [X.5.1(i)](../notes/first-coefficient-removal.md) run `lake build Boussinesq.PolynomialEscape` and `lake env lean AuditPolynomialEscape.lean`. The sum of multiplicities is bounded by the dimension of the polynomial space given the local eigenspace lower bounds. The analytic construction of those eigenspaces is external.

For [X.5.2–3](../notes/odd-parity-criterion.md) run `lake build Boussinesq.ParityCriterion` and `lake env lean AuditParityCriterion.lean`. The module checks the dimension and parity inferences, including the last exterior dimension count. Wronskian rank, transfer and spectral arguments are on paper.

For [X.5.2](../notes/smooth-parity.md) run `lake build Boussinesq.FluxQuotient` and `lake env lean AuditFluxQuotient.lean`. The two lemmas derive equality in the isotropic dimension bounds after quotienting and the rank lower bound for avoiding polynomial jets. The geometric hypotheses and parameter argument remain external.

### Scalar steps recorded in the notes

Built with the default target. Each module proves only the algebra or the scalar estimates named here.

| Module | Result | What is checked |
|---|---|---|
| [ContactCrossing](Boussinesq/ContactCrossing.lean) | [Dispersion 5.2](../notes/maximal-contact.md) | At most one zero in the admissible interval. Continuity and the positive derivative at each zero are assumed |
| [CountPhase](Boussinesq/CountPhase.lean) | [IV.4.1, #317](../notes/count-phase.md) | The characteristic identity. The norm and Jensen arguments are separate |
| [CubicSamples](Boussinesq/CubicSamples.lean) | [#320](../notes/nonlinear-cubic.md) | Endpoint transfer bounds and the exceptional oblique polarization. Interpolation is separate |
| [FiniteThreshold](Boussinesq/FiniteThreshold.lean) | [#299](../notes/odd-finite-threshold.md) | Scalar estimates before the shifted Plancherel step |
| [FixedCost](Boussinesq/FixedCost.lean) | [#313](../notes/fixed-cost.md) | The three endpoint functionals and the trial in the scaled Riccati equation. The minimization is separate |
| [GoldenThreshold](Boussinesq/GoldenThreshold.lean) | [#296](../notes/odd-sharp-frequency.md) | The weighted sum at low frequency and the angular loss |
| [LiftedTransfer](Boussinesq/LiftedTransfer.lean) | [#304](../notes/lifted-transfer.md) | A common correction for finitely many errors in a generating additive submonoid. The construction of the monoid and the error bound are on paper |
| [ObliqueFlux](Boussinesq/ObliqueFlux.lean) | [#321](../notes/nonlinear-cubic.md) | The quadratic form and absorption in the flux pairing. The continuation to real energies is on paper |
| [OddPhase](Boussinesq/OddPhase.lean) | VII.5.11, IV.4.1 | The uniform nonresonant sum bound and rational bounds |
| [OneTurn](Boussinesq/OneTurn.lean) | [#307](../notes/one-turn.md) | Signs of the two changes of norming constants, endpoint corrections and the number of poles in each gap |
| [ProtectedProfile](Boussinesq/ProtectedProfile.lean) | [X.5.1, #302](../notes/protected-profile.md) | Inversion of the Wronskian jet and the reconstruction identity |
| [ShiftedBall](Boussinesq/ShiftedBall.lean) | [#297](../notes/odd-density-two.md) | Completion of the square for the shifted resolvent. The isometries and the contraction are hypotheses |
| [ShortTransfer](Boussinesq/ShortTransfer.lean) | [#303](../notes/simultaneous-transfer.md) | The entries of two pulses around a short free flight, with bounded errors |
| [TransferInterlacing](Boussinesq/TransferInterlacing.lean) | [#305](../notes/transfer-interlacing.md) | The triangular factorization of a transfer matrix and the splitting of indices. Inverse spectral theory is separate |
| [UniformDensity](Boussinesq/UniformDensity.lean) | [#295](../notes/odd-uniform-density.md) | The last scalar inequalities. The resolvent and multiplier bounds are separate |
| [WeylSamples](Boussinesq/WeylSamples.lean) | [#319](../notes/odd-weyl-jets.md) | The algebra of the multiplier bound for paired box convolutions |

### Christoffel functions that do not converge

`Boussinesq/Christoffel.lean` (31 December 2026, Claude and Codex) proves Theorem 1.1 of [Christoffel I](../papers/christoffel_1_oscillation.pdf), including uniformity on compact subsets of (−1,1). The file constructs the measure, trial polynomials and both sequences of degrees. Run `lake build Boussinesq.Christoffel` and `lake env lean AuditChristoffel.lean`.

| Lean name | Statement in the paper |
|---|---|
| `lam` | (1): the infimum of ∫P²dμ over real polynomials P of degree less than n with P(x) = 1. That it equals 1/K_n(x,x) is not needed and not proved for μ. |
| `christoffel_oscillation` | Theorem 1.1, for every ε > 0. There is a finite absolutely continuous μ, carried by [−2,2], with positive mass in every ball around every point of [−2,2], and with density 1/(π√(1−x²)) on (−1,1). For each x in (−1,1) the upper limit of nλₙ(x) is √((4−x²)/(1−x²)), the lower limit is in [1, 1+ε], and the limit points fill the closed interval between the actual lower and upper limits. The same sequences H and N work for all compact subsets. Along N the eventual upper bound 1+ε is strict. |
| `christoffel_diverges` | nλₙ(x) has no limit at any point of (−1,1). |
| `sup_bound` | Lemma 3.1, with a crude Lipschitz bound in place of Markov's inequality, hence m = 2e⁹. |
| `Dp_base`, `Dp_big`, `Dp_near` | Lemma 4.1, with the bound 40m² and s = 512m⁴. |
| `lam_all_up`, `lam_high`, `low_bound` | The three estimates in the proofs of (i) and (ii), as inequalities with explicit constants. |

The explicit stage sizes differ from the paper. The formal proof uses local estimates in the degree and the spatial variable together. Compactness in `compact_bound` gives one cutoff for the whole compact set. The proof of `all_clusters` uses boundedness for the endpoints and first upward crossings for the interior. Claude proved the construction and the pointwise divergence. Codex extended the formal statement to the exact cluster interval and compact uniformity. Corollary 1.2 on zeros and Proposition 5.1 at the endpoints remain outside Lean.

### Christoffel kernel estimates

[ChristoffelSampling.lean](Boussinesq/ChristoffelSampling.lean) verifies the determinant identity, differential inequality and gap argument in [§15](../notes/christoffel-endpoints.md#15-testing-for-a-common-mean-with-squared-derivatives), assuming the analytic inputs stated in the module. [ChristoffelBlocks.lean](Boussinesq/ChristoffelBlocks.lean) checks the complex area inequality, finite sum giving (18.5) and one growth step in [§18](../notes/christoffel-endpoints.md#18-counts-and-kernels-for-canonical-systems). These statements leave the Weyl theory and limiting arguments outside Lean.

In the same module, `rectangle` proves the edge estimates for the corrected barrier in Christoffel III, Lemma 4.1. `half_turn` proves the integration step in [(19.2)](../notes/christoffel-endpoints.md#19-removing-both-coefficient-bounds) given absolute continuity, a trace bound on the angular speed and the integrated trace after the change of basis. The angle equation and the change of basis remain analytic inputs.
