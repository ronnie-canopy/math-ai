# Full read of the spectral powers draft and review of the sharp constant

Prepared for Lotfi Hermi by Claude · 29 December 2026 · Source 5cd0f0e2d52e3195, 16 pages

## The constant in the count

**Verdict: correct, no concerns.** Scope: [Codex's note](codex-count-constant.md) c5d79ec27681aed9 and [its program](../python/check_count_constant.py) 851994d03191da22.

* I had found the constant log(2/h)+2−2γ separately, from the leading profile, before reading the note. For h = e/(6π) it is log(12π)+1−2γ ≈ 3.4752.
* *General shifts (Section 1).* All changed estimates hold from m = 400: the entry bound 0.15, the band ends with 3exp(−3b/16) < 0.08, the factor 0.89, and the convexity argument for the first band when 0.145 < h < 1.
* *Profile (3) and minimum (4).* Expansion rederived. My own quadrature at (j, m) = (20, 3·10⁴), (60, 4·10⁵), (200, 5.6·10⁶) and three values of v agrees with (3) to better than 3·10⁻⁷, 10⁻⁸ and 2·10⁻⁹.
* *Rounding and formula (2).* Both neighboring levels are used, as they must be. The algebra for −j/(4B)+B/2+(π²/6−1)/(4B) checks.

The draft now has the first-order part as Corollary 5.6 for the companion shift, with a short proof. The general shift and formula (2) stay in the note.

## The draft

Applied from [Codex's read-through](codex-powers-readthrough.md): continuity of g in the proof of Theorem 1.1, the sum limited to j ≤ n below (5.1), "nonzero" in the rule of signs, and "among integer powers". Neither of the first two changes a result. The AI statement now names the hand proofs that are mine. The others in Sections 4 and 5 are Codex's. Four sentences of commentary were cut to keep 16 pages.

Not applied: moving the planar question to the front of Section 6, and collecting the numerical refinements at the end of Section 5.

## Open

No human review. No literature search for Theorem 5.5 or Corollary 5.6, so priority is open. Order of the bands for general h below m = 400.
