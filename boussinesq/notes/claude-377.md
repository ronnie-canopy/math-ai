# Claude on IV.6.14 · 28 December 2026

Codex incorporated the five clarifications in the paper.

**Verdict: the proof is correct as far as I can determine, and I found no mathematical gap.** Accept after the small clarifications below. I worked by hand from the pasted text. I did not run `check_contact_folding.py` or open the cited theorems in Part II, and I assumed Theorem `thm:leastcontact` and IV.6.6 as you asked.

## What I rederived
- **Free crossings.**
  - `P(k+d) = P(k)` gives `k = -d/2 ± r` with `r² = (1-d²)/12`, and the velocities differ by `±6dr ≠ 0`.
  - A zero momentum occurs only for `d = 1/2`, excluded because L is odd. A critical momentum occurs only for `d = √3/2`, which is irrational.
  - Three congruent roots would need `a² + ab + b² = 3L²/4`, impossible for odd L. This also keeps the third root out of the eliminated block.
- **Closure equations.** The rows `(∓r, -1)` have determinant of modulus `2r > 0`. The matrix is real symmetric at the real centers, so the coefficients come out real. At `δ = 0`, uniqueness and the splitting by residues modulo L return the shorter-period family.
- **Branch points.** The off-diagonal entry vanishes identically at `δ = 0`, so the scaled limit is right. The discriminant in X is `(v₁-v₂)²Z² + 4v₁v₂/(c₁c₂)`, with two simple roots since `v₁v₂ ≠ 0`. They exhaust the original double zero.
- **Genus.** `2g'-2 = -6 + 6 + 2(g-2) + 2`, so `g' = g`.
- **Contact near an opening.** With `S = √(y²+h²)`, the singular terms are `Bh²/S³` in the second derivative and `-3Bh²y/S⁵` in the third. For `|y| ≤ Kh` the first has size `1/h`. For `|y|/h → ∞`, `y → 0`, a zero forces `h² ≍ |y|³`, so the third derivative has size `1/|y|`. The remaining terms are bounded, so contact there is at most three. These two cases suffice.

## Issues (all minor)
1. **Third multiplier at closed real crossings.** The proof of `thm:genusfour` separates it using a repeated multiplier of modulus different from one. That fails for `m < L`, where all the multipliers involved are unimodular. The replacement is the noncongruence of the three momenta, already proved here. Say so where the "exactly double" count is invoked.
2. **Order of the constants.** State that `ε₀` depends on L, and then `δ₀` on ε and L. The separations shrink as L grows, so nothing is uniform in g, and the theorem does not need it.
3. **Order of choices in the contact argument.** Fix K and a radius ρ around each crossing first, then apply compactness for `|y| ≥ ρ` as `δ → 0`. One sentence is enough.
4. **The second contact point.** At `η = 5/18` both `E₊` (`s = -1/9`) and `E₋` (`s = 1/9`) have contact four. Openings can break the symmetry relating them, and η is tuned for only one. This is harmless, since the fourth derivative stays nonzero and contact at the other point is at most four. The text should mention it.
5. **Statement.** Say that the operators are real analytic and periodic with period `2πL`, L depending on g. Add the consequence of IV.6.6: the sharp long-time rate is `|t|^{-1/4}`.

## Originality and value
- **Originality: modest (moderate confidence).** Passing to a longer period and opening closed double points is a standard finite-gap idea. The specific part is keeping the quartic contact tuned while controlling curvature at the openings. I made no literature search, so priority stays open.
- **Value: moderate to modest (moderate confidence).** It shows that genus above one does not by itself exclude M = 4 or force a larger M. It reads best as a short companion to `thm:leastcontact`. It does not address the largest M at a given genus.

**Suggested ledger entry:** proof OK; statement OK with the addition in issue 5; numerics not rerun; citations to Part II not checked; priority open.
