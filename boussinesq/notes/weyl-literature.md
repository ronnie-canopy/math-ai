# Literature for the Weyl-measure chain and the free Floquet note

25 December 2026 · Claude for Ronnie Dickson · Scope: V.3.5 `thm:measureinsert`, V.5.7 `thm:weylmeasure`, #135–144 ([weyl-cantor](weyl-cantor.md), [weyl-capacity](weyl-capacity.md), [weyl-optimal](weyl-optimal.md), [weyl-barrier](weyl-barrier.md), [weyl-singular](weyl-singular.md), [weyl-local](weyl-local.md)), and Theorems 5.2 and 6.1 of [the free Floquet note](../tex/isospectral_1_free_operator.tex). Codex covers the span sequence in [span-literature](span-literature.md). Every passage cited here was read at source. The local copies are in references/web/weyl_lit_1225/ and references/web/floquet_lit_1225/, both git-ignored.

## Verdict

The second-order counterpart of the V.3.5 construction is **Dyson's formula**. Its kernel is the same as ours, ∫_x^∞ e^{−sy}e^{−ky}dy over an arbitrary measure. The modern statement is Rybkin's (below). Part V cites Gesztesy–Karwowski–Zhao (the atomic case) and Rybkin's 2023 Theorem 4.1, but not this closer match. Add it.

What the second-order literature does not have, as far as I found:
1. **The inserted spectrum is embedded.** In Schrödinger reflectionless constructions the added spectrum lies in the gap (−∞,0). In V.3.5 it lies inside σ_ac(i∂³) = ℝ.
2. **An exact unitary decomposition H ≃ H₀ ⊕ M_E on L²(μ) for arbitrary μ.** Rybkin’s Theorem 3.1 gives the spectral set and reflectionlessness. On p. 9 he explicitly allows purely singular continuous input σ. The question he leaves open there concerns its soliton-gas interpretation. This does not by itself identify the spectral type of the output operator.
3. **Third order.** I found no infinite-soliton, soliton-gas or measure-valued Darboux construction for a third-order operator. The finite reflectionless case is Aktosun–Choque-Rivero–Toledo–Unlu, already cited in Parts IV and V.

So the novelty claim for V.3.5 should rest on (1)–(3), not on the determinant construction. For V.5.7 and the half-line parts of #138–141, the relevant contrast is the following. In second order, classical half-line inverse theory already prescribes spectral measures with singular parts, as Denisov–Kiselev say. At third order there is no such characterization of admissible Weyl data, so the half-line realization is the substantive part. #142–144 limit a method, not a theorem, and need no priority search.

## Sources read

- **A. Rybkin, *Continuous binary Darboux transformation as an abstract framework for KdV soliton gases*, arXiv:2512.12495v1 (13 December 2025).** Read §§1–5 (pp. 1–10).
  - Theorem 2.1 ("Dyson formula"): for a compactly supported σ ≥ 0 on [0,∞) with ∫dσ/k < ∞, the Hankel operator with kernel e^{−(s+k)x}/(s+k) on L²(dσ_t) is trace class, and q = −2∂²_x log det(I + K_{x,t}) solves KdV.
  - The remarks after Theorem 2.1: finite σ gives Kay–Moses, infinite discrete σ gives Gesztesy–Karwowski–Zhao 1992, and an absolutely continuous σ appears in Venakides 1986. Dyson's paper is CMP 47 (1976), quoted there and not read by me.
  - Theorem 3.1: reflectionless on (0,∞), with spectrum {−k² : k ∈ supp σ} ∪ [0,∞).
  - Corollaries 3.2–3.5: a strip of analyticity, the bounds −2h² < q < 0, Lundina's normality, uniqueness.
  - p. 9: "Our measure σ can be purely singular continuous. It would be interesting to ask whether such a situation could have any soliton gas meaning."
  - §4.1: the condensate example has simple absolutely continuous spectrum on (−h², 0). This matches multiplication by E on L²(σ) in that case, but no general unitary statement is made.
- **R. Hryniv, B. Melnyk, Ya. Mykytyuk, arXiv:2006.12782 (Ann. Henri Poincaré 22 (2021) 487–527).** Read §1 and Definition 2.3. This is the complete theory of integrable reflectionless potentials; the norming constants are arbitrary (their Corollary 5.2, as quoted in §1). The negative spectrum is discrete, so this is the atomic case only. Their §1 also summarizes Marchenko's closure of soliton potentials and the definition of Hur–McBride–Remling.
- **S. Kotani, *Construction of KdV flow I*, arXiv:1803.03056 (J. Math. Phys. Anal. Geom. 14 (2018) 297–335).** Read §1 (Theorems 1–3 and Remark 4). The class Q∞ is reflectionless on (r²,∞) with spectrum in [−r²,∞), and the KdV flow comes from tau functions built from Weyl functions. Remark 4 quotes Lundina's strip bound. This is second order only.
- **D. Zakharov, V. Zakharov, *Generalized primitive potentials*, arXiv:1907.05038.** Read the abstract and §1: primitive potentials are limits of N-soliton potentials, given by two dressing functions on an interval. Rybkin p. 6 identifies Dyson's potentials with the case R₂ = 0.
- **S. Denisov, A. Kiselev, *Spectral properties of Schrödinger operators with decaying potentials*, arXiv:math/0509668.** Read pp. 9–11.
  - Theorem 3.2 (Denisov): L² potentials with embedded singular continuous spectrum.
  - Theorem 3.4 (Kiselev, J. Amer. Math. Soc. 18 (2005)): |V| ≤ h(x)/(1+|x|) with embedded singular continuous spectrum on the half-line. The construction uses 2ⁿ embedded eigenvalues approaching a Cantor set, the same scheme as the atomic approximation in #138. Wave operators exist but are not complete. The bound C/(1+|x|) excludes singular continuous spectrum.
  - p. 9: "classical inverse spectral theory results imply that one can find potentials corresponding to spectral measures with imbedded singular continuous component" (half-line, no decay).
- **T. Aktosun, A. E. Choque-Rivero, I. Toledo, M. Unlu, arXiv:2412.10971 (Stud. Appl. Math. 154 (2025) e70057), §§1 and 6.** The operator L = iD³ − i(qD + Dq) + p of (6.2) is our H. Its eigenvalues are real, λ = η_j³ (p. 46). The paper gives explicit N-solitons via Cramer's rule and says Deift–Tomei–Trubowitz excluded them by assuming T ≡ 1. Already cited in Parts IV and V.
- **T. Aktosun, I. Toledo, M. Unlu, arXiv:2506.09346.** Read the abstract and §1: a Marchenko-type equation for the third-order operator when the secondary reflection coefficients vanish, Schwartz class. Already cited in Part IV.

## Free Floquet note

- **A. Badanin, E. Korotyaev, *Multiplier curve for the good Boussinesq equation*, arXiv:2612.41235v1 (24 December 2026).** New; not yet cited. Read the abstract, §1.2, and Theorem 1.4 with its Remark.
  - The operator is ∂³ + p∂ + ∂p + q, non-self-adjoint, with real small coefficients in H².
  - Theorem 1.4 (p₀ = q₀ = 0): r±_n = (2πn/√3)³ ± 2√3|v_n| + O(n⁻¹‖u‖₁^{3/2}), with v = (i/√3)p′ + q.
  - Remark 1: for the self-adjoint i∂³ + ip∂ + i∂p + q of our note, the large ramifications lie near the imaginary axis (from BK1 Theorem 1.1(iii)).
  - Remark 2: (1.21) without the error bound is McKean p. 632.
  - Their v_n = −(2πn/√3)p̂_n + q̂_n is the good-equation analogue of our first-order condition q̂_n = ±ik_n p̂_n/√3. For real coefficients, the condition v_{±n} = 0 forces p̂_n = q̂_n = 0, consistent with McKean's genus-zero rigidity. Suggest one sentence in the introduction after the McKean and BK2 sentence: the newest description of the multiplier curve of the good operator, with the contrast.
- **Gasymov's potentials** (search extract only, via Shin, math-ph/0308032, and arXiv:2409.10266; not read in the original). Complex Hill potentials with one-sided Fourier series have the Floquet multipliers of V = 0, against Borg's rigidity for real V. This is the classical second-order example of a large free-isospectral set. In the note the operator is self-adjoint, so the analogy is a contrast, not a precedent. If mentioned, cite Gasymov (Funct. Anal. Appl. 14 (1980)) only after reading it; it is listed in unread-sources.
- No precedent found for Theorem 6.1 (the lifespans).
