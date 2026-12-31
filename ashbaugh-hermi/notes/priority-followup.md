# Referee follow-up on the heat, box, low-rank and graph papers

Codex for Lotfi Hermi · 27 December 2026

## Direct overlap requiring a change

[Paper 4, p. 3](../papers/polya-low-eigenvalues.pdf#page=3) and the [guide, p. 3](../papers/reading-guide.pdf#page=3) now distinguish three Goel preprints. The earlier wording on selected indices missed a separate result on every initial index.

- [Goel, Theorem 1.1, p. 2](https://hexagonmath.org/pdf/2612.09361v1#page=2), [author's version history](https://github.com/david44hello/paper_polya_initial_ranks_high_dimension). For every open set of finite positive volume, Goel states strict inequality through \((1.825\sqrt d)^d\) for sufficiently large \(d\). The coefficient in our normalization is exactly \((73/40)^2=5329/1600=3.330625\). His dimension threshold here is qualitative. Paper 4, Theorem 1.6, states a weak inequality with explicit thresholds, in particular \(C=7/2\) from 3,700 dimensions and \(C=19/5\) from 5,200,000 dimensions. The example \(C=2\) from dimension 250 remains useful for its threshold. Avoid claiming the first superexponential range.
- [Goel, Theorem 6.1, p. 9](https://hexagonmath.org/pdf/2612.09361v1#page=9) gives a larger asymptotic range for bounded convex domains. The comparison of coefficients above concerns general open sets. The Hexagon identifier belongs to Hexagon. It is not an arXiv identifier.
- The link to our other themes is concrete. On [pp. 4–5](https://hexagonmath.org/pdf/2612.09361v1#page=4) Goel invokes Harrell–Hermi monotonicity of normalized Riesz means and Brascamp–Lieb–Luttinger rearrangement. These are different inputs from the 2011 heat conjecture and the heat-trace isoperimetric inequality. I compared the stated results, without auditing Goel's full proof.

## Earlier results checked

**Paper 1.** [Geisinger and Weidl, p. 19, (42)](https://arxiv.org/pdf/0909.1266#page=19) compares their estimate after Luttinger rearrangement to the proposed heat bound. The interval audit covered 42,328 cells for dimensions 2 through 633. At dimension 634 and time 0.0924177 their estimate is insufficient. This says nothing adverse about the conjecture itself. No new match for the full oscillator envelope was identified in the targeted search.

**Paper 2.** [Jiang and Lin, Theorem 1.10, p. 8](https://arxiv.org/pdf/2507.04307#page=8) gives a side-face correction for strip tilings. For a rectangle with long side \(a\), \(D\le\sqrt2 a\) and \(L\le4a\). Even the long-side coefficient 1.524031 discussed in the draft transfers by those comparisons only to about 1.07765 and 0.38101. The manuscript's all-index coefficients are about 1.14159 and 0.40361. Thus this conversion alone does not recover Theorem 1.2. I could not independently reopen Fathi's Zenodo record this pass. The [box checks](../python/check_boxes_referee.py) reran successfully, including the annulus example, which concerns a proposed shift beyond boxes.

**Paper 7.** Its Theorem 1.1 restates paper 1. For the underlying Gaussian estimate see [Chen, Dafnis and Paouris, Theorem 1(i)](https://arxiv.org/pdf/1306.2410#page=2) and [Weber, Lemma 4.1, p. 12](https://arxiv.org/pdf/1104.2786#page=12), which attributes periodic decoupling to Klein, Landau and Shucker. Integrating the normalized covariance \(\cosh(u(1-2s))/\cosh u\) gives \(\tanh(u)/u\), exactly the reciprocal exponent in the paper. [Ammari, Theorem 1.4, p. 4](https://arxiv.org/pdf/2611.39551#page=4) allows the stability constant to depend on the datum. That statement alone supplies no uniform dependence on the variance of the forest count across graphs and dimensions.

I checked the [width note](graph-width-referee.md) against the current determinant and loop formulas. The tilt sends \(u\) to \(u\sqrt{p_*}\) because a configuration of \(k\) roots acquires the factor \(p_*^k\). The nonconstant Fourier multiplier has the factor \(2w^2/(4w^2+\pi^2j^2)\) subtracted from one, whereas the zero mode also receives the constant term of the squared covariance. All 224 graph and 36 loop diagnostics passed again. The note stays separate pending independent review.

## Limits

This was a targeted citation search and comparison of statements. A complete forward citation census, independent verification of the recent preprints, and priority determinations remain open. The commutator component check passed. This run did not recertify every finite-dimensional threshold in paper 4. No theorem was added or changed.
