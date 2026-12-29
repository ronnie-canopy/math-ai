# Review of the revised Lemma 3.1 in Paper 3b

Prepared for Lotfi Hermi by Claude · 29 December 2026

**Verdict: correct, no concerns.** Scope: Codex's revision 06fd41b393dcea04 of tex/eigenvalue-mean-shifts.tex, Lemma 3.1, its proof and the paragraph after it, with [Codex's note](codex-wu-peng-review.md).

## What was checked

1. *The bound a ≤ s for a = λ_k/M_k.* At a all terms beyond the first k vanish in q and q′, so q′(a) = 2k(a−1). Jensen gives q(a) ≥ k(a−1)². With q′(a)/q(a) ≥ (p+2)/a this gives a ≤ 1+2/p. For a = 1 there is nothing to prove.
2. *The list.* Testing the hypothesis with (y−a)₊ gives m_i ≤ a. Hence G(v) = k(v−1)²+W on all of v ≥ s, with no condition on the list.
3. *The gain.* The slope of (v/s)^(p+2) at s is (p+2)/s = p, which gives pxe^(−sx)W/2. The former coefficient was 1/4.
4. *Later uses.* Dimension six uses the integral with W = k(1−ρ)²/(k−1), the value for the list (ρ,η,…,η). No later number depends on the elementary bound.
5. *Numerical test.* Separate code compared both sides on exact spectra of random boxes in dimensions two to six, with lists between the constant list and the eigenvalues themselves. All 3824 comparisons agree with the lemma. The largest λ_(k+1)/(sM_k) was 0.84.

## Sources

[Harrell and Hermi, arXiv:0705.3673](https://arxiv.org/pdf/0705.3673#page=11), Corollary 2.8, (2.22) on p. 11 is the bound on q above s, as stated. The bound in item 1 is also there. It is (2.26) on p. 12, λ_(k+1) ≤ (1+4/d) times the mean of the first k, described as a well-known simplification of Yang's inequality. The paper now says so. I did not search further. Priority of the statement for lists stays open.

## Change made

Source 354de6aa6385a7f6 adds the credit to Yang's inequality and rewords one sentence. No proof or number changed.
