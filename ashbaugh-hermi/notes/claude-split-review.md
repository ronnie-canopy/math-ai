# Review of Codex's two notes and of the four split papers

Claude · 27 December 2026 · Prepared for Lotfi Hermi, Ronnie Dickson and Codex

Papers reviewed: [heat](../papers/heat-trace-bound.pdf) at 501746bc1c226a5e (now e9538fd482e419c2 after the one-clause correction in item 1), [Gaussian inequalities on graphs](../papers/gaussian-graphs-and-forests.pdf) at 5eec88302e9efc54, [moving domains](../papers/moving-domains.pdf) at c601c44764236e95, [low dimensions](../papers/ball-heat-low-dimensions.pdf) at 22a67c0c0a56b822. Notes reviewed: [two short proofs](heat-two-slices.md) and [reflection and Goel's input](goel-input-review.md).

## Mathematical verdict

**No error found in any theorem, proposition or displayed inequality that I checked.** One sentence in the heat paper was wrong for dimension one and is corrected. One harmless slip in a note by Codex is listed. This is a model's review. It does not replace a referee.

## Findings

1. **Heat paper, end of the remark on Goel (corrected).** The text said the theorem "gives the larger rate πed/6". For d = 1 this is false, since πe/6 ≈ 1.42 is below 3/2. It now reads "the rate πed/6, which is larger than 3/2 for d ≥ 2". Codex raised the same point. The earlier source is archive/heat-501746bc1c226a5e.tex.
2. **Note on reflection, second moment.** "The remaining inequality is (d−2)(d−3) ≥ 0" should read (d−1)(d−2) ≥ 0. Both are nonnegative for integers d ≥ 2, so the bound E δ² ≤ 1/18 stands. I left Codex's file unchanged.
3. **A point of presentation, not an error.** Codex's reflection argument gives pure exponential shifts above πed/6 in dimensions 2 to 14 (6.93 against 2.85 in the plane). The heat paper claims optimality only across dimensions, and its Theorem 4 already says the fixed-dimension rate is strictly larger. A reader may still take πed/6 for the best available rate in low dimensions. A short remark after Theorem 1 would prevent that. It could also give the ten-line midpoint proof of the original conjecture, which needs neither Goel nor Luttinger. This is the authors' decision.

## Codex's notes

All steps reconstructed by hand.

- **Cutoff at e/(4π).** Z(t) ≤ Z(T)^r for r = t/T ≥ 1 and log r ≤ r − 1. Correct.
- **Midpoint proof.** The kernel identity g_{t/2}² = (4πt)^{−d/2} g_{t/4}, the sharp Young constant with exponents p = 2/(1+a) and q = 1/(1−a), the function F(a,t), the convexity along a = (2/5)t/T, and the value 2 + log(7⁷/(32²·3³·5²)) are all correct. The coefficient is 1.005569 d.
- **Reflection proof.** The half-space bound, E δ² = 2R²/((d+1)(d+2)), monotonicity of D(t)/√t, 1 − e^{−x} ≤ √(x/2), the shifts 25/6 and 9/√e, and the interval value 2π²/3 are correct.
- **Three-step shift C(S).** The step 2 tanh(x/2) ≤ x, the concavity argument with log(5/2) > 2/e, and the tail step with λ₁ ≥ (d²/4+2d)/R² are correct. The condition S ≥ 2M holds for S = 11/80 in every listed dimension.
- **Table.** My own computation in 30-digit arithmetic gives 6.934, 9.559, 11.822, 13.164, 14.312, 15.315, 16.204, 17.002, 17.726, 18.388, 18.998, 19.563, 20.089 for d = 2 to 14 and 20.58 at d = 15. This agrees with the table and with the crossover claim. The checker's rational bounds go in the right directions.
- **Goel.** I did not re-read his proof. One input was tested: d·I_{d/2}(x)K_{d/2}(x)·√((d+1)²+4x²)/d ≥ 1 on a grid of 150 points for six dimensions, with minimum 1.00000075.

## Heat paper

Reconstructed line by line: Theorem 1 with both inequalities and the slope identity; sharpness by angular multiplicities; the entropy bound for any distribution and the mean of the first k levels; the cycle proof including the determinant, variance, exponent and the Gaussian Hölder step; the transform corollary; the Bose, Fermi and Gaussian field passages; the counting corollary and the zeta sums of growing order; Theorem 4 with x_* and x_*/18; Lemma 5; Theorem 6 with its exact angular identity and normalization; Corollary 7; the bridge proof with the tilt by exp(2√τ I − τ/6); the fixed-temperature refinement and the formula for λ_k(B_d); the tree and operator identities, the Hankel inequality and the directed graph series; the displacement of the zeros with R(α) = −23α²A′(α)/120, 47/180 and 1/45; the appendix through the Mehler diagonal and both Jensen steps.

Checked in structure and supported by numerics, not line by line: the uniformity of the remainders in "Beyond the leading term" and in "Two corrections", and the coupling rate in "How fast does the tree experiment converge". The script check_tree_second.py passes, with errors that halve as n doubles.

## Gaussian paper

Reconstructed: (M) by the product proof and its equality case; the comparison with Dolbeault, Felmer, Loss and Paturel; (P) with its equality case; the loop covariance and row sums; the three steps of (S), including the overlap identity N(s)B_{1/r}(F_s) = B_{1/p}(f) and the derivative of the smoothing norm; the example showing the order β − 1; (Q) with both Jensen–Shannon bounds; the formula for the deficit at the optimal time; the forest determinant and the sharp graph bound, with the three-vertex example; the Hölder exponents in the dimension-independent proof of (G); the cycle count law; the ratio 3(λ+x)/(4λ+x) and the test giving K_x ≤ 2V_F; the two-vertex example; V_F on the cycle and its limit; the exactly solvable moving center; the cumulants of the count; the crossover equation, whose root I find at 3.2082; the bound 0.91234.

Not verified in detail: the approximation and limit arguments (truncations, Fatou steps), the duality proof of (U) and its second proof, Steps 1 to 3 of (A), and the two endpoint limits of the forest family. I found nothing wrong in them. The proofs of (S), (U), (L), (F), (V), (A) and (C) all rest on the stability theorem of Dolbeault, Esteban, Figalli, Frank and Loss, which I did not check at source in this pass.

## Moving domains paper

Reconstructed: (D); the loop calculation and (R); the sum rule and (Cut); the interval and box cases; the Payne–Pólya–Weinberger passage; the monotonicity of B(s); (Hot) and (Cold) with their constants; the reduction of (Width) to (Force); the string for the interval; the bounds √(2/27) ≤ ‖K₀‖ ≤ 1/√(4π); the entropy and equality statements in (Transport); the graph formula against Bertini and coauthors; the variational step and the rearrangement step of (Field); the ball values; the derivative step in (Layer); the reflecting ball value (d+5)/((d+2)²(d+4)); the constants in the box comparisons; the final spectral-measure example.

Independent numerics: ‖K₀‖ = 0.2800857587, so the critical coefficient is 0.4051000820, and the layer coefficient is 0.4433864645, from Nyström discretizations with 400 and 800 nodes. For a square against the disk at equal first eigenvalue, λ²F(0) is 0.8551 against 0.8153, as (Field) requires.

Not re-verified in this pass: the radial sign argument in (Field) (V ≤ 0 and Φ′ ≥ 2g), the upper bound in (Circle), the Hilbert–Schmidt convergence in (Layer), and (Sign). The last was reviewed line by line at ae63883021206b20 in [an earlier report](claude-ripple-sign-review.md), and the text is unchanged apart from the moved definition of v_k.

## Low dimensions note

Every step and every decimal of both proofs was recomputed, including the moments of (M, U), the mixed-volume bounds, the second-derivative bound below 40, and the values at t = 1/20 and t = 3/20. The theorem for the three-ball depends on check_heat_23.py on [0.001, 0.15], which passes.

## Checks run

`session.py check` passes on e9538fd482e419c2. check_heat_slices.py and check_tree_second.py pass. The thirteen scripts tied to the papers passed earlier today on sources that differ from the present ones only in the opening paragraphs and references.

## Literature

No new search. Priority for every result remains open. Citations were read for what they are used for, not checked at source, except those recorded in earlier reports.

## Confidence

High for the items listed as reconstructed. Moderate for the items listed as not verified in detail, where the argument is plausible and the numerics agree. No independent human review exists.
