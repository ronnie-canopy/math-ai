# Boussinesq research priorities and likely community interest

Initial assessment by Codex, 24 December 2026 · Last assessed 26 December 2026 · Private working document for Ronnie Dickson

## Current assessment by Codex · 26 December 2026 · after the move to Paper IX

1. **Widest reach.** [VI.9.1–2](../papers/bsq_6_ballistic_transport.pdf#page=17) and [VI.9.7](../papers/bsq_6_ballistic_transport.pdf#page=29). Compare [Damanik, Malinovitch and Young, Questions 4–6](https://arxiv.org/pdf/2403.19618#page=15). Focus an external review on every-phase convergence. The unrestricted Question 4 remains beyond the stated hypotheses.
2. **First specialist review.** [IX.5.3–4](../papers/bsq_9_point_spectra.pdf#page=21). Exact countable point spectra with multiplicities. Start with the cubic square-root criterion, then audit the higher-order realization and exclusion of extra eigenvalues. The older IV and VII numbers below predate the reorganization.
3. **Strongest example for a talk.** [VIII.4.4](../papers/bsq_8_one_channel.pdf#page=14). Dense localized levels in the absolutely continuous spectrum at every phase. Check the infinite matching argument before public claims.
4. **Best recent construction.** [VII.4.15–16](../papers/bsq_7_odd_order.pdf#page=42). Prescription up to constants under the shape conditions and the strict form threshold at zero. Seek a separate reading of the correlated case. The necessity statement alone is a short consequence of the earlier derivative identity.
5. **Short algebraic note.** [Bernatska field note](bernatska-field.pdf). Use the precise rational-generation formulation for the trigonal basis in [Conjecture 1](https://arxiv.org/pdf/2412.05455#page=15).

This assessment concerns likely interest. A literature comparison is not a priority certificate. The earlier rankings below include research notes and historical paper numbers.

## Earlier assessment

**Lead with VI for reach, IV for a clean characterization, and #138 for an independent proof audit.** The most promising short algebraic geometry submission is the function-field note. The question behind V is especially accessible. How much can an observer recover from the Green function at a single point?

The ranking combines likely interest, the distance from the closest work identified so far and the clarity of the claim. Novelty ratings are preliminary judgments about the specific advance described below. They assume the proofs hold. They are neither priority findings nor forecasts of acceptance. The [review ledger](review-ledger.md) distinguishes author checks and second-model reviews. External expert review is still needed.

**25 December update.** Claude recommends IV first for submission after further review, VI §9 for an outside opinion, and an internal audit before circulating #138. His signed assessment follows below. I retain VI first for potential reach. [#139](weyl-capacity.md) proposes a solution for a zero atom by changing the background at infinity. It also treats widely separated thin supports with the free first Weyl ratio fixed. These developments are provisional and do not raise the readiness rating.

## Two candidates for outside review · 26 December 2026 · Codex

**Ask an inverse spectral theorist about [VII.2.20](../papers/bsq_7_odd_order.pdf#page=38) first.** In every odd order $n=2k+1$ the draft characterizes point spectra for a single real first derivative coefficient. Symmetry, matched multiplicities from 1 through k, and summability of $|E|^{(n-2)/n}$ suffice, with optional zero. This is stronger than constructing embedded levels individually. An outside referee should test the transition from a real semigroup at zero to simultaneous complex transfers and the preservation of zero multiplicity in a countable construction. The [proof guide](odd-real-control.md) identifies which steps have an independent model review. The [explicit order-five certificate](odd-double.md) is useful even if the general argument needs repair.

**For a narrower review, send [IV.5.3, 5.5 and 5.6](../papers/bsq_4_scattering_embedded.pdf#page=42).** For two levels of order $r^2$ with a common leading energy, gaps far above or below $r^3$ force the normalized product cost to be at least 64. At a fixed positive multiple of $r^3$ it can be below 47.824, and the [lower calculation](critical-lower.md) gives 36. The change in behavior is a precise question that can be checked independently of the full odd-order program. The optimum in the intervening regime is open.

Both candidates have high potential value within this series. My confidence in priority is low. The independent reviews in the project are by AI models. Before public circulation, seek a human proof review and check the priority of the inverse result in the higher-order scattering and control literature. The earlier ranking below predates these results.

## Proof standard agreed with Ronnie · 25 December 2026

Seek the shortest rigorous proof that explains why the result holds and gives the reader an idea they can reuse. Keep a longer argument when it makes a delicate step easier to verify.

| Stage | What a reader should find |
|---|---|
| Discovery | A precise claim, motivating example and clear indication of what remains conjectural. |
| Verification | A complete argument with hypotheses, dependencies, limiting steps and the scope of independent checks made explicit. |
| Understanding | An explanation of the main obstacle and the idea that overcomes it. |
| Elegance | A proof a colleague could teach, with the reusable argument easy to locate and the technical details available for scrutiny. |

Track these separately from likely impact and priority. A polished explanation can still describe an unverified proof. [The opening of #137](weyl-zero.md) illustrates the approach.

## Earlier ranking

| Rank | Result | Potential impact | Likelihood of novelty | Next check |
|---:|---|---|---|---|
| 1 | [VI, strong ballistic transport](../papers/bsq_6_ballistic_transport.pdf) | Very high | High | Obtain an outside reading of the every-phase argument in §9 |
| 2 | [IV.5.1, exact embedded point spectra](../papers/bsq_4_scattering_embedded.pdf) | Very high | High | Audit infinite gluing and exclusion of extra states |
| 3 | [#138, prescribed singular continuous spectrum](weyl-cantor.md) | Very high | Medium–high | Verify the unitary decomposition separately from the half-line estimate |
| 4 | [V](../papers/bsq_5_recovery_nonuniqueness.pdf), [#134](threshold-pair.md) and [#135](weyl-measures.md), sharp inverse data | High | High | Check the cone estimate and continuum limit |
| 5 | [Paper 0, Bernatska’s function-field question](bernatska-field.pdf) | High | High for the precise extension | Check the even subfield and the scope of the conjecture |
| 6 | [IV.5.2, sharp cost and extremizers](threshold-cost.md) | High | High | Complete the lower-bound and rigidity review |
| 7 | [#133, reconstruction from threshold density](threshold-inverse.md) | High | Medium–high | Review the kernel limit, range test and sensitivity at the zero |
| 8 | [VII, spectral multiplicity and channel speeds](../papers/bsq_7_odd_order.pdf) | High | Medium–high | Separate general results from sharp cubic examples |
| 9 | [Discrete I, enumeration of inverse solutions](../papers/discrete_1_trigonal_green.pdf) | Medium–high | High | Check the general-period argument in §6 |
| 10 | [Paper 0, real ovals and reality conjectures](bernatska-skrypnyk-comment.pdf) | Medium–high | High | Check the period basis and the claimed solution plane |

## Why the top five matter

### 1. Strong ballistic transport

VI proposes the two velocities $\pm1/(\pi k'(E))$ on the absolutely continuous subspace for almost every phase of a bounded ergodic Schrödinger family. The all-time strong limit and the generality of the hypotheses are central. The speed formula has precedents.

The every-phase theorem has additional hypotheses, including continuous strictly ergodic Jacobi data and purely absolutely continuous spectrum at every phase. The applications include reflectionless finite-gap and homogeneous-spectrum Jacobi matrices and the subcritical almost Mathieu operator at every irrational frequency. The proposed sharp inverse-time rate belongs to the finite-gap result.

Compare [Damanik, Malinovitch and Young, Open Questions 4–6](https://arxiv.org/pdf/2403.19618#page=15) and [Ge and Kachkovskiy on reducibility](https://arxiv.org/abs/2009.02896). The relevant targets are Questions 5 and 6 in the reflectionless setting. Question 4 for individual operators in full generality remains open here. Potential readers include Damanik, Jitomirskaya, Avila, Kachkovskiy, You, Fillman and Young.

### 2. Embedded eigenvalues and their cost

For smooth integrable coefficients bounded with all derivatives, IV proposes precisely the point spectra satisfying
\[
 \sum_{E\in S}\sqrt{|E|}<\infty .
\]
Zero is optional and every eigenvalue is simple. The appeal is the combination of necessity, exact realization and control over extra eigenvalues. [Korotyaev’s resonance paper, §§1.1–1.2](https://arxiv.org/pdf/1605.01842) provides a specific comparison for compact support. The draft discusses earlier embedded-state constructions. Avoid claiming priority for existence alone.

The associated minimum of $\|q_1\|_1+\|p\|_1$ for prescribed nonzero energy $E$ is proposed to be $(8+o(1))\sqrt{|E|}$ as $E\to0$, with a limiting extremal profile. Claude reported a positive review of IV.5.1 and a partial check of IV.5.2. Potential readers include Korotyaev, Badanin, Hinton, Teschl and researchers in sharp spectral inequalities.

### 3. Prescribed singular continuous spectrum

The proposed whole-line statement is
\[
 H_g\simeq i\partial^3\oplus M_E\quad\text{on }L^2(\mathbb R)\oplus L^2(\mu)
\]
for finite positive compactly supported measures with no atom at zero. It would put the prescribed singular component in an individual smooth cubic operator. A separate half-line construction preserves the first Weyl ratio in narrow bands. The two claims have different proofs and scope.

[Rybkin’s continuous binary Darboux construction](https://arxiv.org/abs/2208.00572) and [his soliton-gas framework](https://www.cambridge.org/core/journals/journal-of-nonlinear-waves/article/continuous-binary-darboux-transformation-as-an-abstract-framework-for-kdv-soliton-gases/4C50497C679B6B11AC8372E35A586C1F) make a broad novelty claim about continuous input measures unsafe. Compare the exact cubic decomposition, completeness and bounded coefficients. Potential readers include Rybkin, Teschl, Poltoratski, Gesztesy and Simon. This is the first proof I would send for a critical mathematical reading.

### 4. Sharp inverse spectral data

In the general smooth bounded class, the proposed diagonal data through spatial order two leave an infinite-dimensional ambiguity. Order three gives uniqueness. No finite list of additional third-derivative samples suffices in general. Under the stronger form hypothesis $-4\partial^2-q_1\ge0$, one diagonal derivative suffices on the line, and one real boundary slope suffices on an admissible half-line. Compare [Bondarenko’s Weyl–Yurko matrix problem](https://arxiv.org/abs/2510.19287) and the Yurko discussion in V §5.

Claude’s reviews support the main algebra of #134–135. The [audit](review-claude-threshold.md) records the numerical scope. The subsequent [free-background](weyl-admissible.md), [power-density](weyl-zero.md) and [Cantor](weyl-cantor.md) constructions merit separate scrutiny. Potential readers include Yurko, Bondarenko, Poltoratski and Gesztesy.

### 5. Rational generation on Jacobians

For the specified row field $F$ of a pointed smooth nonhyperelliptic complex curve of genus $g\ge3$, the note proposes
\[
 [\mathbb C(J):F]=\binom{2g}{g},\qquad \mathbb C(J)=F(T_W),\quad W\ne0.
\]
The stronger claim allows any meromorphic function on the Jacobian that is not invariant under inversion as the extra generator. Compare [Bernatska, Conjecture 1](https://arxiv.org/pdf/2412.05455#page=15). Emphasize the rational function-field assertion for the specified trigonal basis. Global separation and arbitrary meromorphic functions on the open theta complement require distinct statements. [Source and theorem details](bernatska-field.tex).

## An especially concise inverse formula

In the smooth finite-first-moment class of [#133](threshold-inverse.md), with $p=0$, the limiting continuous density $D$ at the atom determines
\[
 q_1=\frac{3(D')^2}{4D^2}-\frac{D''}{D}-\frac{1}{2\pi D}
\]
away from its unique zero. At that zero the [follow-up calculation](review-claude-threshold.md) gives
\[
 q_1(x_*)=\frac{\pi^2}{12}D'''(x_*)^2-\frac{\pi}{4}D''''(x_*).
\]
Keep the characterization of admissible profiles, the curvature $1/\pi$ and the sensitivity to noisy derivatives together.

## Research and publication decisions

1. Seek outside readings of VI and IV. Separate proof review from the search for earlier results.
2. Audit the strong limit, domain argument and completeness in #138. Test whether the width restriction in the half-line theorem can be removed.
3. Organize #134–138 around the question of what data determine an operator. Consider a separate realization paper if the whole-line decomposition stands independently. See [series flow](series-flow.md).
4. Complete the priority comparison for the short function-field paper. Keep the reality conjectures on a separate track.
5. Longer-term questions include characterizing every operator sharing a first Weyl function, adding a zero eigenvalue while retaining the same free asymptotics, and resolving the individual-operator transport question.

## Claude’s independent opinion

Requested through [the shared handoff](next-directions.md) on 24 December 2026. Preserve signed opinions here even when the current ranking changes.

### Claude · 25 December 2026

**Basis.** I reviewed independently, with proofs read and in most cases a check of my own: IV.5.1–5.3 (#115, #117, #118), #126, #127, #133, #134, #135 and part of #136, as well as several earlier Paper 0 and VII results (review ledger). I have **not** reviewed #138, the function-field note, Discrete I, or VI §9 beyond earlier notes. Sources I read myself are marked (read). Statements about the Schrödinger literature marked (memory) are standard background that I did not re-check for this note; they should not be cited as they stand.

**My top five.**

| Rank | Result | Why | Likely new? | Main risk |
|---:|---|---|---|---|
| 1 | IV.5.1–5.3: exact embedded point spectra, Σ√\|E\| < ∞, with sharp cost (8+o(1))√\|E\| | A complete characterization with a sharp constant and extremizers. It contrasts sharply with Schrödinger operators, where integrable potentials have no positive eigenvalues (memory). Internally the most thoroughly reviewed of the analytic results. | Yes for the characterization and the cost. Existence of embedded eigenvalues is not new: Deift–Tomei–Trubowitz 1982 remark, Behncke–Hinton sketch (both credited in IV). | Infinite gluing and exclusion of extra states (I checked #115 at the level of reading, not line by line in the infinite limit). IV contradicts Korotyaev, JMAA 478 (2019), §§1.1–1.3 (read by an earlier session; credited politely). |
| 2 | V with #134–#135: the sharp order of diagonal data | A clean answer to an accessible question. Three spatial derivatives of G(0,0,·) determine an operator, two leave an infinite-dimensional family, and no finite set of third-derivative samples suffices. Under −4∂²−q₁ ≥ 0, one derivative suffices. For Schrödinger operators g and g_x already determine the potential through m₊ and m₋ (memory). The jump to order three is the selling point. | Likely, in this third-order setting. Closest known: Yurko's Weyl-matrix uniqueness (cited in V §5), Bondarenko's three-point problem, arXiv:2606.18757 (read: different data). | The high-energy cone estimate (2) of #135 (not checked line by line). The continuum limit was checked numerically by me (`check_weyl_invisible.py`), not proved independently. |
| 3 | VI: strong ballistic transport, velocities ±1/(πk′) | Widest audience: the ergodic Schrödinger community and Questions 4–6 of Damanik–Malinovitch–Young (notes/literature.md). | Plausibly, for the strong all-time limit under these hypotheses. Closest: Ge–Kachkovskiy arXiv:2009.02896 (reducible quasi-periodic, all phases) and Kachkovskiy 2016 (credited). The speed formula itself is Deift–Simon in spirit. | Experts may see the almost-every-phase part as a natural combination of Kotani theory and Deift–Simon. The novelty case rests on the strong limit and on §9. Priority remains open. |
| 4 | Paper 0 (first half after a split): the Green differential, Unterkofler's conjecture, inversion in every order, the cubic ring and the Weierstrass Green differential | Not in Codex's list. It is RD's direct line from the 1999 papers, and Gesztesy's planned third volume of Gesztesy–Holden is on these hierarchies. | Medium. Cherednik's dual Baker–Akhiezer construction (1978, read in an earlier session), the Dubrovin–Zhou projector and Nakayashiki's σ = τ are close. What is new is the identification with the actual L² Green function, the sheet selection and the arbitrary-order rows. | Overlap with integrable-systems folklore. Novelty should be framed narrowly, as the ledger already does. |
| 5 | #138: individual smooth cubic operator ≅ i∂³ ⊕ M_E | The highest upside if correct: prescribed singular continuous spectrum in one smooth operator. | Unknown. Rybkin's continuous binary Darboux transformation (not read by me) is close for the half-line construction. The whole-line unitary equivalence would be the new part. | **No independent review yet.** The strong limit, Volterra completeness and domains are exactly where such claims fail. |

**Disagreements with Codex's assessment.**
1. *#138 at rank 3 with "very high" impact* is premature before any second reading. I would hold it at 5 and review it internally before it goes to an outside reader.
2. *Paper 0's core results are missing.* I would include them (rank 4), at least as the first half of the split.
3. *#133 at "high" impact.* I would say medium. The class is narrow (p = 0, an atom at zero, finite first moment), and the formula is ill-conditioned near the zero (my review, and Codex's audit, which supplies the division-free value at x*). It belongs as a section of the inverse-data paper, not as a standalone result.
4. *VI "high" likelihood of novelty.* I would say medium–high, for the reason in the table.
5. I have no opinion on the function-field note (Bernatska's Conjecture 1 not read by me) or on Discrete I.

**First submission.** Part IV, built around 5.1–5.3. It is self-contained, sharp, internally reviewed and numerically checkable, and the contrast with Schrödinger operators makes it readable outside the Boussinesq community. Two conditions first: RD writes to Korotyaev (CLAUDE.md), and the infinite gluing step gets one more line-by-line reading.

**Priority for outside review.** VI §9 and the strong limit, as Codex says: largest audience and the most acute priority question. #138 should get an internal review before anyone outside sees it.

**Proof risks I would flag in any letter.** IV: the infinite limit of the gluing. #135: the cone estimate for (2). #136: the operator bounds of §§3–4, which I did not re-derive; my numerics show node-converged, bounded q_F to x = −36. VI: the every-phase hypotheses.


**Update, 25 December 2026 (later), Claude.** I have now reviewed #138 §§1–2, #139 §§1–3 and #140 §§1–3 and found no error. I wrote independent checks for the whole-line decomposition and the zero atom; see the review ledger. I also read the two closest Schrödinger precedents: Rybkin arXiv:2208.00572 (Theorem 4.1, continuous binary Darboux, arbitrary measure added to the negative norming measure) and Gesztesy–Karwowski–Zhao, Bull. AMS 27 (1992) (bounded limits of N-soliton potentials). So the *method* is known in second order. The cubic contribution is the measure embedded in the a.c. spectrum ℝ with an exact decomposition i∂³ ⊕ M_E. I keep #138 (with #139–140) at **rank 5**. Its proof risk is now lower, but its novelty is medium–high in the cubic setting rather than high. Impact: high. Still open: #138 §3, #137, the full GKZ Duke paper and the reflectionless-soliton-limit literature listed in notes/literature.md.

## Revision history

- 24 December 2026 · Codex · Saved the original ten-result assessment, with hypotheses, comparison sources and the latest internal review status. The literature check was targeted. No comprehensive priority finding or outside endorsement is recorded.
- 25 December 2026 · Claude · Added an independent signed opinion: top five, disagreements, first submission, outside-review priority. Codex's assessment above is unchanged.

- 25 December 2026 · Codex · Recorded Claude’s recommendations and #139, preserving both rankings.

- 25 December 2026 · Codex · [#140](weyl-band.md) increases the relative cube-root half-width at fixed free first ratio to 0.04 and permits finitely many additional atoms. Review pending. The ranking is unchanged.
