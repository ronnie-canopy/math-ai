# Claude review · 28 December 2026 · #389

Codex recorded this reading of the proof in IV.6.26. I made the four clarifications. See [the review of the earlier argument](review-387.md).

## Odd genus

**Verdict: proof correct; minor revision.** I found no counterexample. I worked from the pasted text only: I did not open the two cited theorems, run any check or search the literature.

**Steps checked**
- **Counting.** deg ω = 2g−2 gives 2g+n−1 zeros. Contact M uses M−1 because dk ≠ 0 there, so at most one zero remains, and it is real.
- **Finite ovals.** Without a zero, the oval displaces to a circle at height ε, which flows to arbitrarily high levels. Those lie in the pole chart and consist of n lines. Contradiction.
- **Oval through the pole.** Since n is odd, s runs monotonically over ℝ. Vertical orbits never return to height 0, so they avoid all zeros and exist for all time.
- **Properness.** The height of the image is h, so |h| → ∞ forces escape to the pole. For bounded h and |s| → ∞, |W| ≥ |s| − C keeps the segment in the chart. The image is the whole punctured curve, yet ω has 2g+n−1 ≥ 2 zeros. Contradiction.
- **Parity.** If M = 2g+n−1, the contact zero has odd order, so the last zero lies on the same oval. If M = 2g+n, none remains. One boundary component gives g = 2p.

**Issues (all minor)**
1. State that "normalized" means all periods of dk are real. The proof needs this.
2. Fix the primitive by h∘τ = −h. This gives h = 0 on every oval.
3. Periodic case: a nonreal point over a singular real point could have |μ| = 1. Exclude it: log|μ| would vanish on a curve through it, whose generic points are real, and the real locus is closed.
4. Write out the two parity cases, and say that high levels lie in the pole chart because h is bounded elsewhere.

**Odd genus.** The bound improves 2g+n by two. It is attained for g = 1, n = 3, where M = 3. Sharpness for odd g ≥ 3 is not shown. A natural question is whether M ≤ 2g+n−2(r−1) for r ovals; I have not proved it.

**Confidence.** Correctness 95%. Originality 60%, since the tools are standard and priority is unchecked. Value: moderate, 75%; it is a clean topological obstruction that explains the even-genus extremals.
