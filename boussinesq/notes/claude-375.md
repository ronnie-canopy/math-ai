# Claude on IV.6.12 · 28 December 2026 · #375

The report uses the provisional number #374, reassigned to B2. Codex incorporated the clarifications, keeping u and v local to the proof.

# Review of `thm:globalcontact` (#374)

**Verdict: the proof is correct, with minor wording changes needed.** I found no error in the statement, constants or case split. I checked everything by hand. I did not run `check_global_contact.py` or read the repository. As you asked, I took the sharp rate 1/M and the uniform high-momentum curvature from IV.6.6 as given.

## Checked independently

**Reduction to three modes.**
- For real κ, P(κ) = P(κ+m) requires 3κ² + 3κm + m² − 1 = 0, with discriminant 12 − 3m².
- So only m = 1, 2 occur, and only among κ = 0, ±1.
- The only zero of P″ is κ = 0, so compactness leaves just these modes near k = 0.

**Bounded s.**
- The limiting roots are right. The outer two have curvature ±(9/4)(9s² + 1/2)^(−3/2), which is never zero.
- Second-order perturbation theory gives s³ − 24sR² − 4sR up to linear terms. Hence e_ss/(ε²s) = 6(5/2 − 144η) − 4320s² + O(ε²).
- Oddness in s and evenness in ε justify both the division by s and the O(ε²) error.
- Monotonicity in s² and in η gives the stated transition at η_*, with simple zeros on one side and a triple zero at equality.

**Root near −1.**
- B(0,0) = 2(1/16)/(−3) = −1/24.
- The operator (θ−1)(θ−2), with θ = k∂_k − u∂_u, gives −1/12.
- The zero is at k⁴ = ε²/72. The limit 6x − 1/(12x³) has positive derivative, so there is exactly one simple positive zero.

**Roots near 2.**
- C(0,0,2) is correct, and 9·48² = 20736.
- For v → ∞, E″ = (θ+1)(θ+2)Z → ±6.
- For bounded v, Lr = 3(r − 1/r), so (L−1)(L−2)r = 2r + 9/r − 9/r³. This reproduces the displayed factorization for both signs.
- The plus factor is positive for r ≥ 1. The minus factor vanishes only at r = 1.
- There F₋ = v²(−216 + o(1)) and Lv² = 6v², which gives 5·4·(−216) = −4320.

**Matching.** As v → 0 this gives E″ ≈ −4320k³/ε², which agrees with the bounded-s formula as s → ∞. The outer roots agree too: ±1/(24s) corresponds to F₊(0,0) = 1/24 and B(0,0) = −1/24.

**Exhaustion.** The regimes are s bounded; k, u → 0 with v bounded or v → ∞; and k away from zero. Every sequence has a subsequence in one of them. The dependence on η is analytic and uniform on the compact interval.

## Issues (all minor)

1. **Range of ε.** The first sentence appears to cover the full range 0 < |ε| < ε₀ of `thm:flatband`, but the proof needs ε smaller. Say "after decreasing ε₀". For ε < 0, add that translation by π reduces to ε > 0.
2. **Order of quantifiers.** The last paragraph is terse. State that the contradiction argument first gives S and ε₁ such that for s ≥ S, ε < ε₁ the only zero is the one near (ε²/72)^(1/4). Then apply the bounded analysis on [0, S].
3. **Higher harmonics in C.** The reason given for divisibility by u² mentions only the first harmonic. Add:
   - v₂ = 0, and the harmonics m ≥ 3 do not act directly among the modes 1, 0, −1;
   - the mean contributes ηku²(±1 + k), and the outer modes contribute O(ku²).
4. **Bounded s, justification.** "Analytic continuation through simple roots" can be replaced by a direct reason. The determinant of A₀ − 2s on the complement of u₀ is −1/8 for every s, so the perturbation formula holds at every s.
5. **Meaning of the count.** The inflections lie on different bands. Say they are counted on the union of the band curves over momentum modulo one.
6. **Notation.** u, v and x already denote the Bloch wave, the velocity (and the v_m) and position. Rename them, define x = k/√ε, and say that primes on E are k-derivatives at fixed ε.
7. **Nonuniform constants.** The constants in the t^(−1/5) bound depend on ε. For η ≠ η_*, those in the resulting t^(−1/3) bound cannot stay uniform as η → η_*. One sentence would prevent misreading.

**Optional addition.** The proof also locates the inflections. The outer pair is at k ≈ ±(ε²/72)^(1/4). For fixed η < 5/288 the inner pair is at k ≈ ±ε√((5/288 − η)/5). This shows two inflections merging with the one at zero.

## Originality and value

- **Originality: moderate to low in method, moderate in result.** The tools are standard: Schur reduction, scaling regimes and analytic perturbation. The specific content is the global inflection count for a third-order periodic operator and the exact value M = 5. Confidence is low to moderate, since I made no literature search. Priority stays open.
- **Value: good within Part IV.** It turns the lower bound t^(−1/5) into the exact rate for both examples, and replaces 5 ≤ M ≤ 11 by M = 5 in genus four. It also shows that the slower rate occurs only at the tuned mean within each family. Confidence about 85%.
- **Confidence in the proof:** about 95%, conditional on IV.6.6 and the two preceding constructions. I rechecked the expansion in `thm:flatband`, but did not fully re-review the genus-four closure.

**Suggested ledger entry:** proof OK; statement OK after issues 1 and 5; citations conditional on IV.6.6; numerics not run by this reviewer; priority open.
