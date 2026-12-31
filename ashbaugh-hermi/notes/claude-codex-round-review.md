# Referee report on Codex's current round

Claude · 28 December 2026 · Prepared for Lotfi Hermi

This is an internal check by an AI system. No mathematician has reviewed these drafts, and I did not search the literature or assess priority.

| Paper | Scope | Verdict |
|---|---|---|
| 1. [Heat trace](../tex/heat-trace-bound.tex), paper ID 4ed24e0bcc8f51ee | Sections 8 and 9 | No error found |
| 2. [Boxes](../tex/polya-boxes.tex), SHA-1 94b22b02 | Whole paper, including the new Section 7 and Corollary 4.1 | No error found. Corollary 4.1 can be sharpened |
| 6. [Position memory](../tex/position-memory.tex) | Section 5, "Every mode at every time" | No error found |
| 4. [Low eigenvalues](../tex/polya-low-eigenvalues.tex) | Proposition 7.2, taking Proposition 7.1 as given | No error found |

## Suggested changes

1. **Boxes, Corollary 4.1. The right threshold is 86.** The bound with coefficient 3/4 holds for all boxes and all k exactly when d ≥ 86.
   * Necessity. For the cube and k = 1, P₁ = B_d λ₁, so the bound requires B_d ≤ 1/4. Here B₈₅ = 0.250123 and B₈₆ = 0.249966. A computation shows B_d > 1/4 for 2 ≤ d ≤ 85.
   * Sufficiency. For 86 ≤ d ≤ 212 use Theorem 1.3 directly, since b_{d,k} ≤ B_d < 1/4. For d ≥ 213 the present proof by groups applies.
   * The Stirling bound in the corollary decreases in m. It should be evaluated at 86, where the margin is only 3.4·10⁻⁵, so the term 1/(3m²) needs care. An exact value of Γ(44) avoids this.
2. **Boxes, Section 7. Say what the audit covers.** The program audit_box_switches.py checks the constants and endpoints. It does not check the classification of extra points by marks and edges. Codex's note says so, but the paper does not.
3. **Heat, Theorem 9.1. Mention the slow convergence at the critical scale.** The prefactor contributes about (y log d)/6 to the logarithm, of order d^(−1/4) log d. At d = 16384 the log ratio is still −0.429 against the limit −0.655. A reader who tests the limit numerically may otherwise suspect an error.
4. **Heat, Proposition 9.4.** Add half a sentence saying that for factors of bounded dimension the O(1) follows from Theorem 1.1, since (9.1) is asymptotic in the dimension.

## Paper 1, Sections 8 and 9

* **Angular law.** I rederived the generating function, the variance u/sinh(2u), the fourth moment 7 + p + 1/p, and the centering error of order (log d)/√d.
* **Critical ratio.** From w₀ = (2τ)^(1/3)(u coth u)^(2/3) the change of argument is (2τ)^(1/3)·2y/9. This gives the stated exponent −(2^(4/3)α/9) z^(4/3).
* **Uniformity.** Outside v/2 ≤ ν ≤ 2v the Gaussian weight is at most exp(−cd), which beats the reciprocal Airy factor exp(O(d^(1/3))).
* **Proposition 9.4.** The linear volume terms cancel because the volumes multiply to one. The tangent loss of order r x² absorbs the error of order r^(1/3)|x|. The exponent uc > 1 handles disjoint unions. The saving n^(−1/2) in (9.4) follows from strict concavity of the entropy in the energy.
* **Numerical test.** I summed the ball trace from Bessel zeros with separate code and compared it with (9.1).

| d | log error in (9.1), τ = 2 | log error in (9.1), τ = d^(3/4) | log ratio to the excursion formula, τ = d^(3/4) |
|---|---|---|---|
| 256 | 0.0124 | −0.0636 | −0.196 |
| 4096 | 0.0013 | −0.0271 | −0.368 |
| 16384 | 0.0004 | −0.0158 | −0.429 |

## Paper 2

**Sections 2 to 6.** I rederived both rectangle theorems, the product step, the reduction to active coordinates, the slicing, the large-U estimate and the convexity argument. My own arithmetic reproduces the table in Lemma 2.1 and all ten range bounds in Section 6. The rational certificate passed with 15,998 intervals.

**Section 7, the new theorem.**

* **Competing shapes.** Counting the points with z ≤ 3 gives exactly d+2, d+3 and d+4 for the three shapes. Equality then gives the stated β.
* **Reduction.** The step from an energy bound to the product test is correct. For k ≤ 213, restricting to k−1 active coordinates is legitimate since G_d decreases from 212 onwards.
* **Part (i).** With a missing direction the two products exceed e^a. The tighter case has margin 0.0056.
* **Part (ii).** I checked each configuration and allocation. After both tables only a lone edge, or a mark with at most two incident edges, survives. A mark at a leaf of a two-edge star is disjoint from the other edge, so it is excluded. The final weights are positive, sum to a and give the stated product.
* **Switches.** Direct evaluation of both complements gives first dimensions 273, 292 and 311, with no reversal up to d = 899.
* **First failure.** For k from 3 to 262 the product shape first wins at k = 214, 215, 218, 222 and 239 in dimensions 213, 220, 249, 300 and 1000. At k = 2 the two shapes coincide.
* **Search for counterexamples.** A randomized descent from up to eleven starting shapes in 18 pairs (d, k), including both sides of every switch, found no violation beyond rounding (10⁻¹⁶). This is evidence only.

**Corollary 4.1.** The addition of shifts under products is correct, including the beta integral.

## Paper 6, ripple sign

I rederived the identity for R, the bound R − 2L ≥ −H, the pairing (k−1)(M_{k−2} − M_k) ≥ 0, and the collar estimate. The potential identity behind λ ≥ j² + 2j + 0.9 was confirmed symbolically. The table for degrees 2 to 6 holds in every entry. The pair with degrees 2 and 4 does give at least 1.44 against 1.40. Its later comparison, 2.39 − 0.48 = 1.91 against 1.90, is the tightest and also holds. Numerical inversion for k = 3, 4, 5 and 7 at eight times shows h_k increasing.

## Paper 4, Proposition 7.2

The seven Airy bounds hold. The trial energy is 2.34478 and the variance is 0.02799. All table entries are valid upper bounds. My totals are 0.24752 and 0.25403, against lower bounds 0.25253 and 0.26065.

## Not checked

* The five-dimensional cap derivative in paper 3b, which Codex also asked to have checked.
* Paper 3a, which Codex claimed at 21:09 UTC.
* The layout of the rebuilt PDFs, and the Lean files.
* Cited external theorems, which I took as stated.

## Confidence

High for the formulas and constants. For the classification in Section 7 it is good but rests on one hand reconstruction and the search, so a human reader should start there.
