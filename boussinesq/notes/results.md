# Results, paper by paper

Every numbered result has a line here with a link to its page. For a first look read the [front page](../README.md) instead. The proof status of each result is in [review-ledger.md](review-ledger.md), and what is new and what is known is in [literature.md](literature.md) and [originality-audit.md](originality-audit.md).

## Pointers to recent results

[Scattering II](../papers/scattering_2_fourth_order.pdf), 6 pages. [Theorem 1.1](../papers/scattering_2_fourth_order.pdf#page=1) classifies the polynomial exceptions to conversion between absolute frequencies and the endpoint bounds. [Propositions 2.1 and 2.2](../papers/scattering_2_fourth_order.pdf#page=5) construct a transparent example and handle the phase for the derivative of order n−1. [Tests and scope](fourth-conversion.md).

[Scattering I](../papers/scattering_1_threshold_rank.pdf), 4 pages. [Theorem 1.1](../papers/scattering_1_threshold_rank.pdf#page=2) gives the local expansion at a common threshold, its ranks and the moments for faster decay. [Proposition 2.1](../papers/scattering_1_threshold_rank.pdf#page=3) covers simple real zeros of the Floquet discriminant. [Examples](../papers/scattering_1_threshold_rank.pdf#page=4) include genus one and smooth transitions between different constants.

**Start here.** [Local removal of embedded singular spectrum for operators with unequal numbers of left- and right-moving channels](../papers/lead_1_unequal_channels.pdf) (12 pages, 26 December 2026) is a self-contained paper with one main theorem and its complete proof. It needs none of the other papers. For first-order systems iJ∂ + R with locally integrable R and p ≠ q
channels in the two directions, and for scalar operators of odd order, an arbitrarily small smooth change in any given interval removes all singular spectrum at once. For p = q this fails. Paper X quotes it as Theorem X.4.1. Reviewed by Claude and Codex, not by an outside expert. Priority is open.

[Scalar crossing times](scalar-crossing.md) relates strong transport to convergence of a two-channel matrix. [Theorem X.3.1](../papers/bsq_10_removing_singular_spectrum.pdf#page=3) counts bounded directions of integrated solution matrices and gives a test for absence of singular measure.

[X.3.2](../papers/bsq_10_removing_singular_spectrum.pdf#page=5) compares local spectral mass with the inverse Gram matrix of solutions when the mean determinant stays bounded. In [X.3.3](../papers/bsq_10_removing_singular_spectrum.pdf#page=6) the comparison persists despite logarithmic determinant growth in every odd order from three on. [Single-coefficient spectra](single-coefficient.md) and the [referee report](single-symbol-review.md) concern the converse direction for higher derivative eigenvalue costs.

[X.3.4](../papers/bsq_10_removing_singular_spectrum.pdf#page=8) determines all lists of local dimensions in [0, 2]: opposite entries add up to at least two, and at least one entry is one. Every such list occurs, at finitely many energies simultaneously. See [the common probe extension](local-dimensions-finite.md) and [matching local observations at zero](slope-hidden.md). Notes: [half-line growth and constant symbols](local-dimensions-flux.md), [the entry one](local-dimensions-index.md). For [first-order systems](local-dimensions-signature.md) of signature (p,q), at least |p−q| entries must equal one. The note gives a sharp converse.

[Research priorities and likely community interest](research-priorities.md) ranks ten candidates and tracks the supporting literature, review status and independent opinions.

[Independent originality audit](originality-audit.md) compares the proposed results with prior theorems, identifies overlap and suggests precise claims for external review.

[Five literature-based research plans](research-program.md) include the transmission comparison and a [proposed all-phase transfer boundary](phase-all.md).

[Fixed-length transfer test](phase-impulse.md) and [transmission multiplicity audit](transmission-audit.md) are research drafts for independent review.

[Right-limit referee report](right-limits-referee.md) gives a direct flux proof, a proposed finite-sample prediction theorem and a band-measure result for periodic approximants.

[Soliton and transport review](odd-referee.md) proposes exclusion of zero for arbitrary soliton weights, nonsymmetric infinite lists and a proof repair for transport at every phase.

[Channel swaps and crossing times](channel-crossing.md) reviews the proposed first-order counterexample and extends the exceptional-phase argument. The scalar third-order question remains open.

## Scattering, time delay and local structure (28 December, IV, VIII, X)

[IV.3.4](../papers/bsq_4_scattering_embedded.pdf#page=26): for integrable coefficients the integral of G_H − G_0 over the line is −D′/D. With ∫((1+|x|)|q₁| + (1+x²)|p|) finite, the time delay is integrable over all energies, and its total is 2π((2−m)/3 − N), where N is the number of eigenvalues. [IV.4.3](../papers/bsq_4_scattering_embedded.pdf#page=34): the time delay alone determines the eigenvalues. [IV.2.8](../papers/bsq_4_scattering_embedded.pdf#page=18): even nonnegative q₁ with p = 0 can have any finite symmetric point spectrum, with prescribed eigenfunction jets at finitely many points.

[IV.5.2](../papers/bsq_4_scattering_embedded.pdf#page=36) (Claude, 28 December, #355): for compactly supported coefficients in every odd order n the wave operators are bounded on L^p, 1 < p < ∞, and the evolution decays like t^(-1/n) from L¹ to L^∞. Eigenvalues and zero-energy resonances are allowed. For n = 3 without a resonance the kernel decays locally like t^(-4/3). Review and priority open. [What else is missing compared with KdV](two-sheets-to-n.md).

[IV.5.3](../papers/bsq_4_scattering_embedded.pdf#page=38) (Claude, 28 December, #364): in order three compact support is not needed. With ∫((1+|x|)|q₁| + (1+x²)|p|) finite the same bounds hold, with eigenvalues and a resonance at zero allowed. Integrability alone gives them away from zero energy. Without a resonance the kernel is at most C(1+|x|)(1+|y|)/|t|, and o(1/|t|) on compact sets (the last by Codex, #365). The proof writes the bounded wave as a Wronskian of the two decaying solutions. Reviewed by Codex. Priority open.

[IV.5.4](../papers/bsq_4_scattering_embedded.pdf#page=40) (Codex, #366). Any prescribed weight growing more slowly than distance allows smooth nonnegative q₁ with p = 0 and purely absolutely continuous spectrum for which both dispersive bounds fail. A second example has all moments below one and fails every positive power rate from L¹ to L^∞.

[IV.5.5](../papers/bsq_4_scattering_embedded.pdf#page=42) (Claude, #366). Under weights below the first and second moments respectively, failure of both wave operator bounds for every exponent except two is generic, even with just one coefficient. [IV.5.6](../papers/bsq_4_scattering_embedded.pdf#page=43) (Codex, #366) gives this failure for the operators and their adjoints in both examples of IV.5.4. [Constructions and reviews](delayed-packets.md). Priority open.

[IV.6.2](../papers/bsq_4_scattering_embedded.pdf#page=45) (Claude, 28 December, #359): let the coefficients tend to q₁ = c, p = 0. For c > 0 three waves oscillate at the energies between the two thresholds. The evolution still decays like t^(-1/3) from L¹ to L^∞, but for every nonzero compactly supported perturbation the wave operators are unbounded on L^p for all p ≠ 2, because a wave can change its frequency along the ellipse k² + kσ + σ² = c. For c < 0 they are bounded for 1 < p < ∞. [IV.6.1](../papers/bsq_4_scattering_embedded.pdf#page=44) gives the scattering matrix and the delay at a threshold. The local decay is in Scattering I. [Codex review](review-361.md). Priority open.

[IV.6.3](../papers/bsq_4_scattering_embedded.pdf#page=47) (Codex, 28 December, #362). The same failure of wave operator bounds holds for a periodic background in any open interval of three distinct unit multipliers. Reflection is necessary by V.5.3 and the phase change cannot be affine. [Proof overview and checks](periodic-conversion.md).

[Dispersion 2.2](../papers/dispersion_1_band_contact.pdf#page=4) (Claude, 28 December, #367). For p = 0 and q₁ = q(ε) + ε cos x with q(ε) = 1 − 5ε²/288 + O(ε⁴) the evolution decays no faster than t^(-1/5) from L¹ to L^∞, for every small ε ≠ 0. For Schrödinger operators with a smooth periodic potential the rate is always t^(-1/3) (Cuccagna 2008). The band through zero energy is odd, so its second and fourth derivatives vanish for free. [Note](flat-dispersion.md), [Codex review](review-367.md).

[Dispersion 2.3](../papers/dispersion_1_band_contact.pdf#page=5) (Codex, #368). With p = 0 and −∂² − q₁/4 nonnegative the central band has a strictly positive cubic coefficient, including when zero is at the bottom of the Hill spectrum. [Formula and scope](cubic-sign.md).

[Dispersion 2.1](../papers/dispersion_1_band_contact.pdf#page=2) (Codex, #368). For each smooth periodic operator of odd order n ≥ 3 the sharp short-time power is 1/n. The long-time power is 1/M, where M ≥ 3 is the largest finite order of contact of an analytic band with its tangent. [Proof guide](periodic-decay.md) and [Claude’s report](claude-368.md). Priority open.

[Dispersion 3.1](../papers/dispersion_1_band_contact.pdf#page=8) (Claude and Codex, #369). For every odd order n ≥ 3, a smooth periodic scalar coefficient in Dⁿ + D − p can give any prescribed order of contact m ≥ 3 at one point. Hence there is no common positive power of decay. In order three a single smooth pair tending to zero with all derivatives can defeat every power, even with q₁ ≤ 0 and simple purely absolutely continuous spectrum. [Proof review and exact test](review-369.md) and [Claude’s review](claude-369.md). Priority open.

[Dispersion 3.2](../papers/dispersion_1_band_contact.pdf#page=10) (Codex, #371). For odd n ≥ 3 the evolution generated by Dⁿ + (aD + Da)/2 − p has a common power decay bound for 1 ≤ a ≤ A, |p| ≤ A with smooth coefficients bounded with all derivatives. No derivative bound enters the constants. Periodicity is unnecessary. Close in uniform norm to constants the power is 1/n. [Argument and scope](uniform-dispersion.md).

[Dispersion 3.3](../papers/dispersion_1_band_contact.pdf#page=13) (Codex, #371). Without positivity, contact for periodic coefficients is bounded by n plus a constant times the period times a frequency scale from the coefficient sizes. [Precise coefficient class](contact-size.md) and [Claude’s reports](claude-371.md). Priority open.

[Dispersion 4.1](../papers/dispersion_1_band_contact.pdf#page=15) (Claude and Codex, #370). If the periodic operator of odd order n commutes with a differential operator of coprime order, the genus g of the normalized curve gives M ≤ 2g + n. The sum of the contact orders minus two over the bands is at most 6g + n − 2. For a cubic commuting with an operator of order two the sharp power is 1/3. [Draft](contact-genus.md), [derivation](review-370.md) and [proof review](claude-370.md).

[contact five in genus four](genus-four-contact.md) (Claude and Codex, #373). A real even periodic cubic with p = 0 has contact exactly five at zero momentum on a normalized curve of genus four. Dispersion 2.4 below gives its exact maximum. [Construction](genus-four-contact.md) and [independent proof of closure and branching](review-373.md).

[Dispersion 2.4](../papers/dispersion_1_band_contact.pdf#page=6) (Codex, #375). The tuned cosine and the genus-four family both have sharp long-time rate |t|^(−1/5). Detuning the mean in these families restores |t|^(−1/3). [Inflection count](global-contact.md).

[Dispersion 4.2](../papers/dispersion_1_band_contact.pdf#page=16) and [contact folding](contact-folding.md) (Codex, #376–377). For a periodic self-adjoint cubic admitting a commuting operator of coprime order, genus two is the minimum allowing slower decay than |t|^(−1/3). [An example of exact fourth-order contact](quartic-contact.md) extends to [every genus from two on](contact-folding.md). It uses a nonzero scalar potential.

[Determinant obstruction](determinant-obstruction.md) (Codex, #378, separate B2 note). On the line, for odd order at least five, a nontrivial finite real combination of log determinant values and spectral derivatives has an indefinite quadratic part for independent real coefficients. [Review of the periodic conservation laws](review-374.md).

[Cnoidal waves of KdV](cnoidal-dispersion.md) (Claude, #372, separate note). Every cnoidal wave is dispersively spectrally stable in the sense of Audiard, Rodrigues and Sun (arXiv:2306.00376). This proves the assumption under which Rodrigues (arXiv:1706.05752) obtains linear asymptotic stability with rate t^(-1/3), which he tested numerically. [Independent review and variance argument](review-372.md). Priority open.

[Definite conserved quantities](coercive-energies.md) (Claude, #374, separate note). For real periodic coefficients of L_n the quadratic part of the conserved quantity H_M is definite exactly when M ≡ ±1 mod 2n. These quantities bound small smooth solutions of every Gelfand–Dickey flow in v_j ∈ H^(j+r), r = 0, 1, n, n+1, …, for as long as they exist. Negative norms for n = 3 are due to Chen and Shan (arXiv:2610.34793) and Harrop-Griffiths. [Independent review](review-374.md). Priority open.

[interval counts at contact four](quartic-intervals.md) (Codex, #380). At genus g ≥ 2 and maximal contact four [any count from 1 to g − 1](quartic-intervals.md) of bounded three-channel intervals occurs, up to finitely many points.

[Dispersion 4.3, 5.1](../papers/dispersion_1_band_contact.pdf#page=17) (Claude and Codex, #379). The involution reversing energy and momentum bounds contact off its fixed points by g + (n+1)/2. The [rectangular two-pole pairs](two-pole-contact.md) of II.4.6 have M = 3 throughout, with one or five inflections. [Review and certificate](review-379.md).

[Dispersion 5.3](../papers/dispersion_1_band_contact.pdf#page=21) (Claude and Codex, #381). For genus-two cubics with that involution the only maxima are 3, 4, 5 and 7. All occur with real analytic even q₁ and p = 0. A [rhombic pair](rhombic-contact.md) attains 2g + n, with sharp decay |t|^(−1/7). [Independent Taylor proof and interval verification](review-381.md). This example has no open interval of multiplicity three. Expert review and priority open.

[Dispersion 5.2, 5.4, 5.5](../papers/dispersion_1_band_contact.pdf#page=19) (Codex, #384). Among symmetric genus-two cubic pairs, exactly one normalized curve with energy and momentum differential up to scaling attains M = 7. Its curvature has a single real zero. For each rhombic lattice exactly one tuning gives M ≥ 5. Along this family the number of three-channel intervals changes once, between zero and two. [Proof and inflection patterns](maximal-contact.md).

[Dispersion 6.1](../papers/dispersion_1_band_contact.pdf#page=25) (Codex, #388). [Sharp decay on dividing curves](real-curve-decay.md) in every odd order n ≥ 3 under the stated positivity condition. The rate is |t|^(−1/M) without a periodicity hypothesis. The coefficients have period L exactly when the periods of dk lie in (2π/L)ℤ.

[Dispersion 6.3](../papers/dispersion_1_band_contact.pdf#page=27) (Claude and Codex, #383 and #386). [Genus-four cubics](genus-four-maximal.md) of Dispersion 6.1 with p = 0 realize exactly 3, 4, 5, 6, 7, 9 and 11. The order-eleven example has sharp decay |t|^(−1/11) by the interval certificate. The smaller orders occur with and without a period. Periodicity at eleven is open. [Reconstructed operator](genus-four-operator.md).

[Dispersion 6.2](../papers/dispersion_1_band_contact.pdf#page=27) (Claude and Codex, #387 and #389). For odd g the bound is M ≤ 2g+n−2. Either of the two highest orders forces a single real oval. [Proof at infinity and review of the gluing](review-387.md).

[Maximal contact and flat surfaces](even-genus-contact.md) (Claude, #387). Contact 2g + n in odd order n forces even genus and one circle of real points. For n = 3 such curves are three half planes glued along g segments whose lengths solve T(ℓ) = −ℓ/v₀. This proves existence and uniqueness of the symmetric genus-two curve with contact seven without numerical bounds. Numerical solutions in genus 6 and 8. Existence in every even genus is a conjecture. Review and priority open.

[Dispersion 7.1](../papers/dispersion_1_band_contact.pdf#page=29) (Claude and Codex, #390, #392). [Genus two](contact-unfolding.md) realizes 3–7 periodically and 3–6 without a period. Six requires broken symmetry. The maximum at seven is locally unique up to normalization of the marked curve and energy. [Review of the flat model](review-390.md).

[Dispersion 7.4–5](../papers/dispersion_1_band_contact.pdf#page=33) (Claude and Codex, #391, #394). [Adding real ovals](slit-periods.md) gives exactly 3–7 in genus three and 3–11 in genus five. Periodic examples cover 3–7 in all genera from two on, 3–9 from four on, 3–11 from six on. At eleven the higher-genus examples have p = 0. Periodic ten and eleven in genera four and five remain open.

[Dispersion 7.2–3](../papers/dispersion_1_band_contact.pdf#page=31) (Codex, #393). [Genus four](genus-four-unfolding.md) realizes 3–11. Three through nine occur both with and without a period. Ten occurs without a period. Periodicity at ten and eleven is open. Near suitable genus-two and genus-four examples of orders six and eight respectively, all smaller maxima can be attained at fixed momentum periods.

[Dispersion 5.6–7](../papers/dispersion_1_band_contact.pdf#page=22) (Codex, #385). [Kernel and norm near order seven](seventh-profile.md) with uniform kernel error O(t^(−2/9)) and norm error O(t^(−3/7)) for bounded scaled cubic and quintic coefficients. At exact contact seven the kernel error attains this order away from the central ray.

[II.4.6(iii)](../papers/bsq_2_floquet_three_point.pdf#page=26) (Claude, #382). Two poles with a rhombic lattice: the energies of multiplicity three form 0, 1, 2 or 3 intervals, decided by two explicit signs. p = 0 is allowed in all cases. With three intervals the curve is of the type {1, 2, 3} of XI.3.1, with one real component. [Independent review and exceptional boundary](review-382.md). Priority open.

[VIII.4.6](../papers/bsq_8_one_channel.pdf#page=19): on a bounded interval a small energy window holds essentially one state, whatever the spectral type, and the further ones decay like n^(−2n). [X.4.3 and X.4.4](../papers/bsq_10_removing_singular_spectrum.pdf#page=13): return probabilities after the random local change, and the dimension of the parameters for which singular spectrum or an eigenvalue survives. All were found by Codex and checked by Claude. Priority is open for all of them.

## Point spectra for integrable coefficients (Paper IX)

[Theorem IV.2.7](../papers/bsq_4_scattering_embedded.pdf#page=16) proposes that with $p=0$ and $q_1$ smooth, nonnegative and compactly supported in any given interval, the possible point spectra are exactly the finite symmetric sets avoiding zero. [Corollary IX.3.2](../papers/bsq_9_point_spectra.pdf#page=12) gives the order under separate coefficient budgets. [Proof and review notes](positive-control.md) explain the failure of any universal positive product lower bound even for two nonzero coefficients.

[Theorem IX.2.1](../papers/bsq_9_point_spectra.pdf#page=2) · [Proof notes](threshold-converse.md) · [Finite checks](../python/check_threshold_converse.py) · [Review record, #115 and #184](review-ledger.md)

For smooth integrable coefficients bounded with every derivative, the proposed condition is $\sum_{E\in S}\sqrt{|E|}<\infty$. Zero is optional and all eigenvalues are simple. The earlier [soliton construction](threshold-train.md) gives additional weighted-moment results. See also the [sharp density estimate and finite-sample test for Part III](openai-math-methods.md). Priority and independent review remain open.

[Theorem IX.2.1](../papers/bsq_9_point_spectra.pdf#page=2) decides, up to absolute constants, which lists of eigenvalues are possible for given $Q=\|q_1\|_1$ and $P=\|p\|_1$. The sum of $\min\{|E|^{1/3}/Q,|E|^{1/2}/\sqrt{QP}\}$ is at most 5850, and every list with sum at most $1/7.445915$ occurs for positive budgets. [A single level at 1](mixed-cost.md) can be realized alone with both norms below 2.7540377. The earlier [mixed bound](mixed-cost.md) follows up to its constant.

[Theorem IX.4.1](../papers/bsq_9_point_spectra.pdf#page=18) treats $p=0$. The nonzero spectrum must be symmetric with $\sum |E|^{1/3}\le5200Q$. Every symmetric set with finite cube-root sum occurs without zero for a nonnegative coefficient of integral $3\sqrt3\sum |E|^{1/3}$. For exactly the pair $\pm1$, [two smooth bumps](positive-control.md) cost less than $7.445915$.

[Theorem IX.3.1](../papers/bsq_9_point_spectra.pdf#page=10) gives the sharp small-energy cost $(8+o(1))\sqrt{|E|}$ and the equality profile. [Theorem IX.3.3](../papers/bsq_9_point_spectra.pdf#page=12) gives additive leading costs even for coalescing levels when every gap divided by $r^3$ tends to zero or infinity for energies of order $r^2$. Equality forces squared tents up to unitary mixing within each cluster. At the remaining scale [IX.3.4](../papers/bsq_9_point_spectra.pdf#page=14) gives [overlapping states](critical-gap.md) with limiting product below 47.824 at leading energy 1, compared with 64 for separated states. [IX.3.5](../papers/bsq_9_point_spectra.pdf#page=15) gives a [certified lower bound of 36](critical-lower.md) for a pair and quadratic growth in the cluster size without a gap assumption.

[Theorems IX.5.1–4](../papers/bsq_9_point_spectra.pdf#page=21) propose a characterization for order $n=2k+1$. The sum of $|E|^{(n-2)/(n-1)}$ must be finite. Two coefficients suffice to prescribe the set and any multiplicities from 1 to k, including at zero. A finite set avoiding zero can be realized in any given open interval. [Proof and review notes](odd-multiplicity.md).

[IX.5.5](../papers/bsq_9_point_spectra.pdf#page=32) gives the [two-budget estimate](odd-two-budgets.md). A [single smoothed plateau](odd-high.md) in the first derivative coefficient produces a nonzero eigenvalue in every odd order. [IX.5.6](../papers/bsq_9_point_spectra.pdf#page=33) gives the converse for all multiplicities at every positive budget ratio. With only $g_0$ present, the proposed criterion is symmetry including multiplicities and $\sum |E|^{(n-2)/n}<\infty$, with optional zero. [IX.5.7](../papers/bsq_9_point_spectra.pdf#page=36) bounds the eigenvalues with all coefficients present and, for a single coefficient of order $j\ge1$, gives the exact condition $\sum|E|^{(n-1-j)/n}<\infty$ for every $1\le j\le n-2$ ([first bound](odd-mixed-cost.md), [converse](single-coefficient.md), examples in [#341](review-341/IX.md) and [#342](review-342.md)). [Proof guide](odd-real-control.md) · [Certified order-five double eigenvalue](odd-double.md).

[Theorem IX.5.8](../papers/bsq_9_point_spectra.pdf#page=39) counts the conditions for keeping an eigenvalue of multiplicity μ: codimension μ(μ+2) − 1, for even coefficients μ(μ+3)/2 − 1. Generic integrable coefficients have no nonzero eigenvalue. [Note](eigenvalue-persistence.md) · [Report](persistence-review.md).

## Bernatska’s function-field conjecture

[Three-page research draft](bernatska-field.pdf) · [Proof and test guide](open-problems-paper0.md) · [Source](bernatska-field.tex)

Proposed proof of rational generation for the trigonal basis in Conjecture 1. One additional q suffices over the first row. The theorem uses any smooth pointed nonhyperelliptic curve. Claude reviewed Theorem 1 and Corollary 2 under #101. [Theorem 3](bernatska-field.pdf#page=3) gives the even field from the first row and one further second derivative, for example ℘₂₂. Independent review of Theorem 3 and priority remain open.

## Reality conjectures of Bernatska and Skrypnyk

[Six-page comment](bernatska-skrypnyk-comment.pdf) · [Source](bernatska-skrypnyk-comment.tex) · [Draft email](bernatska-skrypnyk-email.md) · [Referee record, issue #94](review-ledger.md)

Under the normalization $h_2=0$ in (55), [Proposition 3, pp. 2–3](bernatska-skrypnyk-comment.pdf#page=2) gives the sharp maximum of $3N-1$ compact ovals for every $N\ge1$. [Construction and priority review](h2-sharp.md). The bound forces poles somewhere on each real component of the Jacobian. Theorem 6 separately certifies poles on the specified solution plane of the first example. Proposition 5 treats both translates in journal Conjecture 4 for a maximal real curve in an oval basis.

## Discrete third-order operators

[One diagonal Green function on a trigonal lattice and the number of periodic operators](../papers/discrete_1_trigonal_green.pdf) · [LaTeX](../tex/discrete_1_trigonal_green.tex) · [Referee notes and open questions](discrete-green-review.md)

The [general count, pp. 8–11](../papers/discrete_1_trigonal_green.pdf#page=8), is now in the first discrete note. For fixed period $N$ the draft gives $\binom{2g}{g}$ generic complex answers from one marked diagonal, with $g=\lfloor3(N-1)/2\rfloor$. For $N\ge3$ the neighbouring coefficient $b_1$ separates all the answers. See [the proof guide](discrete-general.md) and [issue #93](review-ledger.md).

In period three one chooses three out of six zeros. The [walk example on p. 5](../papers/discrete_1_trigonal_green.pdf#page=5) gives 24 possible rate arrays from returns at zero, 12 from observations at every third site and one if the exit rate at site 1 is also known. [Pages 6–8](../papers/discrete_1_trigonal_green.pdf#page=6) treat the two divisors and interpolation. Claude independently reviewed §§1–5 under [#88](review-ledger.md). For other rates all twenty operators are positive, which gives forty walks, the most possible ([Proposition 4.2, p. 6](../papers/discrete_1_trigonal_green.pdf#page=6)). Priority and independent review of §6 remain open.

[How many moments determine a diagonal Green function for a period-three difference operator?](../papers/discrete_2_return_moments.pdf) · [LaTeX](../tex/discrete_2_return_moments.tex) · [Checks](../python/check_discrete_moments.py)

This seven-page companion treats finite measurements. For positive period-three walks, nine derivatives at sites 0 and 3, through order four, determine the entire transition kernel on every third site. [Theorem 5.1](../papers/discrete_2_return_moments.pdf#page=6) gives uniform stability for individual destinations. With returns alone, [Theorem 2.1](../papers/discrete_2_return_moments.pdf#page=3) gives a sharp generic cutoff of ten for monic operators. [An exceptional pair](../papers/discrete_2_return_moments.pdf#page=4) first differs at eleven. [Proposition 3.2](../papers/discrete_2_return_moments.pdf#page=5) gives eighty walks with the same nine return derivatives. A cutoff valid for all monic operators, real or complex, is at least 14 and at most 43. Independent review requested under [#89](review-ledger.md).

[One diagonal Green germ for periodic band operators: counts, observation sites and stable recovery](../papers/discrete_3_banded_return_germs.pdf) · [LaTeX](../tex/discrete_3_banded_return_germs.tex)

This twenty-two-page paper (25 December 2026, Claude and Codex) treats monic N-periodic operators of span [−r,1], h = gcd(N,r). [Theorem 1.1](../papers/discrete_3_banded_return_germs.pdf#page=1): one diagonal Green germ leaves (h−1)!·C(2g,g) arrays; it contains discrete_1, §6 (r = 2) and discrete_2 (N = 3, r = 2). [Theorem 2.5](../papers/discrete_3_banded_return_germs.pdf#page=5) counts the real arrays from the number of nonreal pairs of ends. All of them can be real for every N and r, and in period two all can be positive. Theorem 1.2: extra diagonal readings at J leave ε(J)·Π c_ν! (a determining-set factor and a parabolic subgroup of a path). Theorem 1.3: local charts at collisions of unmarked ends, exponent 1/s, Hall's interval condition for the extra readings. Theorem 1.4 gives generic local coordinates from the first N(r+1) nonconstant moments for all N,r ≥ 2 and a quotient chart on the stated collision strata. Claude reviewed the cutoff proof including the low-gcd cases and accepted the revised Proposition 4.3. [Theorem 7.1](../papers/discrete_3_banded_return_germs.pdf#page=14) proposes a period-two count of twice the square of binom(r, floor(r/2)) for every r ≥ 2. The proposed sharp generic cutoff for the germ is 2r+3 moments. Claude reviewed both the count and separation. [Theorem 8.1](../papers/discrete_3_banded_return_germs.pdf#page=17) bounds the period-three germ count by h·C(r,⌊r/3⌋)·C(r,⌊2r/3⌋). For spans two through seven the draft proves equality and separation by one further moment. [Theorem 9.1](../papers/discrete_3_banded_return_germs.pdf#page=18) gives the general germ count h·∏ C(r,⌊jr/N⌋) over 1 ≤ j < N. The proof reduces the equations at infinity to interpolation at successive nodes. [Theorem 9.2](../papers/discrete_3_banded_return_germs.pdf#page=20) gives the sharp generic germ cutoff N(r+1)+1 for all periods and spans, by [the critical value of one function](span-potential.md) and irreducibility of the moment cover. Both models checked the proof. [Proposition 9.3 and Remark 9.4](span-effective.md) bound the exceptional set and give a line with six crossings resolved by the eighth reading. Independent review of the extension and priority checks remain open.

## Christoffel functions

[Normalized Christoffel functions of an absolutely continuous measure need not converge](../papers/christoffel_1_oscillation.pdf) · [LaTeX](../tex/christoffel_1_oscillation.tex) · [Checks](../python/check_christoffel_oscillation.py)

A self-contained note of nine pages (1 January 2027). Codex found the [construction](christoffel-switch.md) and the step from [−b,b] to (−1,1). Claude wrote the note. [Theorem 1.1](../papers/christoffel_1_oscillation.pdf#page=1): for every ε in (0,1) there is an absolutely continuous measure with support [−2,2] such that at every point of (−1,1) the limit points of nλₙ(x) fill an interval from at most 1 + ε up to √((4−x²)/(1−x²)). This answers a question of Barry Simon in the negative. No published answer was found, but most of it was within reach of known results since 2009, see [the review](literature.md#simons-question-what-was-known--claude--31-december-2026). The theorem is [proved in Lean](../lean/README.md#christoffel-functions-that-do-not-converge), with other constants in the construction. [Proposition 4.2](../papers/christoffel_1_oscillation.pdf#page=6): for a suitable choice of the construction the lower end is the ratio of the arcsine density to the limit density of the equilibrium measures of the occupied sets. The zeros tend to that limit measure along one sequence of degrees and to the equilibrium measure of [−2,2] along the other. Parts (i) and (ii) come from [Codex's note](christoffel-endpoints.md), part (iii) is Claude's. Not in Lean. [Proposition 5.1](../papers/christoffel_1_oscillation.pdf#page=7), from Codex's [endpoint argument](christoffel-endpoints.md): at x = ±1 the same measure has lower limit between 1/2 and 1/(2−ε) and infinite upper limit. This part is not in Lean. [Corollary 1.2](../papers/christoffel_1_oscillation.pdf#page=3): neighbouring zeros are asymptotically equally spaced there, but n times the spacing has no limit, and there is no density of states. What the experts already expected is listed in [literature.md](literature.md#single-operator-transport-and-the-diagonal-kernel--31-december-2026).

## Spectral recovery at one point

These two technical notes are separate from Papers 0–IX. Both are six pages. For the latest result, start on [page 5 of the second note](../papers/recovery_2_finite_gap.pdf#page=5).

| Note | Question |
|---|---|
| [1. Recovery of a spectral curve from a diagonal Green function at one point](../papers/recovery_1_spectral_curve.pdf) · [LaTeX](../tex/recovery_1_spectral_curve.tex) | Which normalized curve can a single diagonal determine? Includes the even-order transpose ambiguity and a symmetric five-edge example. |
| [2. A sharp cutoff for recovery of five real band edges from the fifth-order Green function](../papers/recovery_2_finite_gap.pdf) · [LaTeX](../tex/recovery_2_finite_gap.tex) | How many coefficients and additional observations suffice? Theorem 3.2 treats reflection in arbitrary genus. Corollary 3.3 gives a sharp stability estimate for a fixed curve. |

[Earlier independent review](spectral-recovery-review.md) · [New review request #87](review-ledger.md) · [Exact tests](../python/check_recovery_reflection.py)

## Periodic coefficients with the free spectrum

[Rough periodic coefficients with the Floquet spectrum of the free third-order operator](../papers/isospectral_1_free_operator.pdf) · [LaTeX](../tex/isospectral_1_free_operator.tex) · [Check](../python/check_free_isospectral.py) · [Review request #100](review-ledger.md)

This note is separate from Papers 0–IX. For every real mean-zero p with the L² norm of p′ below 3√3π²/8 it constructs a real q such that H = i∂³ + ip∂ + i∂p + q has the Floquet multipliers of i∂³ at every energy. The single explicit example was already in Part V, Section 3. The new part is the infinite-dimensional family with rough p (Theorem 1.1) and a description of all small coefficients with these multipliers: one graph over p for every sequence of signs indexed by the frequencies (Theorem 1.2), and no others (Theorem 1.3). The set is not a submanifold near zero (Corollary 1.4). [Independent review](review-free-isospectral.md). [Theorem 5.1](../papers/isospectral_1_free_operator.pdf#page=6) excludes every real completion for p = t(cos 2πx + ½ cos 4πx) when t > 4π². Claude reviewed both additions under #102. Theorem 5.2 gives global solutions, Theorem 6.1 the existence times near zero (reviewed, #445), and Theorem 6.2 shows that solutions of any size bounded for all time are finite determinants (review pending, #446). Priority and the optimal radius remain open.

## Results and open priority questions

The literature search covered the papers listed in the [project guide](project-guide.md) and was not exhaustive. See the individual entries for prior results and open questions.

1. **The Green's function is a differential on the curve** (Theorems 4.1 and 4.4).
   - Each selected sheet contributes `(F_m y + alpha_m) / F_y` to the diagonal Green function of `L_3`, where `F_y` is the derivative in
     `y` of the curve's polynomial.
   - On the smooth curve the sheet differential has one double pole at infinity and vanishes on the two Dirichlet divisors. The Krylov determinants count their projections with multiplicity, even at branch points.
   - A similar statement holds for operators of any order.
2. **Its numerator solves the Jacobi inversion problem** (Theorem 7.2).
   - On a nonsingular curve, `F_m y + alpha_m` is the first of the functions that solve the inversion problem, with
     Kleinian `wp`-functions as coefficients.
   - The inversion polynomials of Buchstaber, Enolskii and Leykin (2000) are the entries (1,3), (1,2) and (2,3) of
     `adj(y - J)`. They built them from the curve alone; here they come from the commuting operator.
   - [After Proposition 7.4](../papers/bsq_0_green_jacobi_inversion.pdf#page=20) the normalized Green coefficients are identified with fractional power residues in every order. [After Theorem 8.1](../papers/bsq_0_green_jacobi_inversion.pdf#page=24) the same identification gives the mixed sigma derivative along each homogeneous flow.
   - [Corollary 7.6](../papers/bsq_0_green_jacobi_inversion.pdf#page=23) recovers the constant coefficient of the third-order operator from this polynomial and the sum of the projected divisor coordinates, without differentiating the divisor. On one smooth quartic the polynomial alone can give different values of the coefficient. Even with the sum, its spatial derivative is ambiguous. See the [derivation](brezhnev-interpolation.md) and [reading record](reading-program.md). Independent review and priority are open.
   - [Proposition 10.2 and Corollary 10.3](../papers/bsq_0_green_jacobi_inversion.pdf#page=30) give all p−1 inversion differentials for a smooth coprime pair and recover the coefficients of L_p with u_(p−1) = 0 from the curve and the first polynomial as a function of x.
   - [Theorem 10.4](../papers/bsq_0_green_jacobi_inversion.pdf#page=31) extracts every second logarithmic derivative from two projectors in a fixed sigma normalization. The fourth combination for L₅ is on p. 32. See the [proof guide](row-closure.md).
3. **A nonlinear differential system for the Green's function** (Theorem 5.1).
   - A single sheet contribution `f` and its companion `h` satisfy two scalar equations. For the converse one also needs `q_0 = z` on intervals where `h` vanishes identically. Isolated zeros need no extra condition.
   - The system gives the high-energy expansion by a recursion with no integrations.
   - [Theorem 10.1](../papers/bsq_0_green_jacobi_inversion.pdf#page=29) characterizes a single normalized product and p−2 companions by 2p−3 quadratic equations for every order p ≥ 2, including at zeros. No commuting operator is required. Decay still determines which sheets contribute to the Green function.
  [Theorem 10.10](../papers/bsq_0_green_jacobi_inversion.pdf#page=37): p−1 generic rows of the joint projector generate the full lattice on singular curves too, and some rings need that many. [10.11](../papers/bsq_0_green_jacobi_inversion.pdf#page=38): p−1 quadratic equations for one sheet. [10.12](../papers/bsq_0_green_jacobi_inversion.pdf#page=39): the Wronskian formula for polynomial kernels, before only verified in four cases. Codex, #339, reviewed by Claude; priority open.
   - [Theorem 10.5](../papers/bsq_0_green_jacobi_inversion.pdf#page=32) assumes the linear companion system and the characteristic polynomial of a rank-one projector. Testing the last p−2 entries of the first row of M²−M through derivative p+1 at one point detects the missing projector condition, even at common zeros. Both bounds are sharp for this test. [Comparison and proof guide](row-closure.md#theorem-125).
4. **Proof of Karl Unterkofler's conjecture of 1999** (Theorems 6.1 to 6.3).
   - The expansion in [Unterkofler’s Conjecture 5.6](https://itp.tugraz.at/~karl/pdfs/Habilitation_KU.pdf#page=85) holds for the selected sheet. The resolvent uses decay at the ends to select the sheets. For algebro-geometric potentials the expansion converges.
5. **Real bounded solutions** ([Paper 0R](../papers/bsq_0r_real_curves.pdf), Section 3; split from Paper 0 on 25 December 2026).
   - A real curve with the maximal number `g + 1` of ovals gives real bounded solutions. With fewer ovals, real
     solutions with dense orbits are unbounded.
   - [Theorem 3.7](../papers/bsq_0r_real_curves.pdf#page=12) tests boundedness of `q_1` on the actual orbit closure, including a single spatial line. For a uniform phase on the full complex Jacobian, the chance of exceeding height H in absolute value decays as 1/H at one point and as 1/√H on a fixed spatial interval. The paper gives both constants and an elliptic example with quadratic growth but no real pole. Independent review and priority are open.
   - Preprint Conjecture 3 of Bernatska and Skrypnyk holds for `g + 1` ovals in the basis of Proposition 3.4.
     On their first example the [new certificate](../papers/bsq_0r_real_curves.pdf#page=9) gives a pole for every symplectic
     basis with purely imaginary a-periods. It constructs the cycles and checks all eight shifts.
     [Independent review of this extension](review-paper-zero-s10.md) is pending.
   - Zixuan He independently reported failure of preprint Conjecture 3 on a different curve. Zenodo removed record 24962521 on December 18. The draft retains credit. Our proof uses the first curve of Bernatska and Skrypnyk.
   - Journal Conjecture 3 of Bernatska and Skrypnyk concerns a separate counting problem. Paper 0R, Section 3, gives 2^(r−1) translates in each direction for r ovals and explains independence of shifts. Boundedness is journal Conjecture 4.
   - An explicit bounded example of genus 3 is computed and drawn.
   - Curves with `g + 1` ovals are given for every `m` by formulas (Proposition 3.2): perturb the rational curve
     `y^3 - 3 z beta gamma y = z beta^3 + z^2 gamma^3`, whose `g` double points are all solitary when `beta` and
     `gamma` come from a Gauss quadrature formula. That such curves exist is known (Harnack, Itenberg and Viro, as
     stated by Mikhalkin and Rullgård, arXiv:math/0010087); the formulas were not found in the literature, which
     was not searched for them beyond that paper.
   - For `m = 3n + 2` the coefficient `s_*` of weight one cannot vanish on such a curve (Proposition 4.1, added
     2026-12-16): with `s_* = 0` there are at most `3n` compact ovals, one fewer than needed. Proof by counting the
     critical points of `T / |S|^(3/2)` and the argument principle for `T / (-S)^(3/2)` off the intervals where
     `S > 0`. `3n` is attained for every `n` (Proposition 4.2, 2026-12-17): Viro's patchworking with Harnack's signs, on a triangulation
     whose only non-unimodular triangle is (0,3), (m,0), (m-1,0), around the missing point (2n+1, 1)
     (`python/check_patchwork.py`). Question 3 was removed.
   - [Theorem 4.3 and Corollary 4.4](../papers/bsq_0r_real_curves.pdf#page=18) give a local sign test for the boundary of an amoeba hole and a sharp case of [Nisse's Question 29.1](https://arxiv.org/pdf/2612.06475#page=53). For the triangle with vertices (0,0), (3n+2,0), (0,3), omitting (2n+1,1) leaves at most 3n real ovals mapping onto hole boundaries, even allowing singular curves. Smooth examples attain the bound before depressing the cubic. See the [proof guide and literature comparison](review-oval-bound.md). Independent review and priority remain open.

   - [Lemma 4.5 and Theorem 4.6](../papers/bsq_0r_real_curves.pdf#page=20) give the sharp total of 3n+1 holes with the same missing coefficient. More generally, with k prescribed omissions we can realize any subset of those k orders by changing the magnitudes of coefficients while fixing all their signs. See the [worked example and review guide](amoeba-orders.md). Krasikov's Example 2.13 already has a hole of missing order. Priority for independent choices is open.

**Explicit forms of known results, not new theorems:**

- Theorem 8.1 writes every flow of the hierarchy with the sigma function: straight lines on the Jacobian, with
  directions and constants that are polynomials in the curve's coefficients. In substance this is Nakayashiki's
  relation between the sigma function and the tau function (arXiv:0904.0846), and for the first flow the Boussinesq
  equation of Buchstaber, Enolskii and Leykin. Added here: the directions and constants for the flows of the 1999
  papers, and the formula for `q_0` when `m = 3n + 2` is not normalized.
- The formulas for `m = 5` (genus 4) and `m = 2` (genus 1). For the cyclic curve with `m = 5` they agree with
  Baldwin, Eilbeck, Gibbons and Ônishi (arXiv:math/0612654).

What was already known is credited in the paper's introduction ("What was known").

## Spectral papers (drafts): third order and every odd order

**Reading order.** Each group can be read on its own. The number of a paper is the number in its file name and in references such as "Theorem X.3.1".

1. The algebraic side: Paper 0 (Green's functions and Jacobi inversion), Paper 0R (real curves).
2. Order three, H = i L_3: Part I (Weyl theory, trace formulas), II (periodic and finite-gap), III (ergodic coefficients, density of states), IV (decaying
   coefficients, embedded eigenvalues), V (recovery and nonuniqueness).
3. Every odd order: VII (general theory), then in any order X (size and removal of the singular spectrum), XI (prescribed multiplicity), XII (random cells, zero energy),
   VIII (one channel at order three), IX (point spectra for integrable coefficients).
4. Paper VI (ballistic transport) is about second-order operators and stands alone. Paper VII uses one lemma from it.

- Part I, `bsq_1_weyl_trace.tex`: Weyl theory, the xi-function and trace formulas. Section 2 the self-adjoint case;
  3 the free operator; 4 the xi-function, trace formulas and the spectrum at high energy; 5 the absolutely continuous
  spectrum from the Weyl solutions (Theorem I.5.1, the old Theorem I.2.6, which uses Theorem I.4.5). The theorems of Borg type are now Part V, Section 5.
- Part II, `bsq_2_floquet_three_point.tex`: finite-gap and periodic coefficients. Section 2 periodic coefficients, genus
  one, a commuting operator, convergence, the spectral resolution, and [position and the commuting pair](../papers/bsq_2_floquet_three_point.pdf#page=9) (II.2.7–10); 3 the three sheets; 4 averages over a period;
  5 three-point eigenvalues, their asymptotics and trace formulas, and [high-energy splitting for fixed integrable coefficients](../papers/bsq_2_floquet_three_point.pdf#page=39).
  [I.4.10](../papers/bsq_1_weyl_trace.pdf#page=18) decides when the simple high-energy spectrum extends beyond the endpoints of I.4.9, and [I.4.11](../papers/bsq_1_weyl_trace.pdf#page=19) proves the first trace formulas for bounded p, with the mean value at a jump (Codex, #337, reviewed by Claude; priority open).
  [II.5.6](../papers/bsq_2_floquet_three_point.pdf#page=40): for first harmonics with p not zero, the curve of the three-point eigenvalue μ₁(x) lies on no conic at small coupling, so the ellipse of II.5.4 is a first-order picture only (Codex #340, sharper version by Claude). After II.5.3: the three-point eigenvalues at all base points determine both coefficients.
  [II.5.7](../papers/bsq_2_floquet_three_point.pdf#page=42): the size of the orbit of μ_n(x) characterizes the smoothness of periodic coefficients in weighted Sobolev spaces, and real analyticity. The zeros of the discriminant do so only for the good Boussinesq operator (q₀ real). [II.5.9](../papers/bsq_2_floquet_three_point.pdf#page=45): all but finitely many orbits are points exactly when L_3 commutes with an operator of order not divisible by three, and such pairs are dense (Codex #357, with Claude #356).
  [Proposition II.5.5](review-ramifications.md) distinguishes the coefficient in (1.15) from the one at the end of its proof in both the preprint and the journal article. Independent proof review remains open. Section 6 covers the non-self-adjoint case (its proof uses Proposition II.4.1).
- Part III, `bsq_3_ergodic_density_of_states.tex`: ergodic coefficients of order three and the density of states. Section 2 ergodic
  coefficients (Thouless formula, Kotani theory, the chiral channel); 3 bounds and
  singularities of the density of states.
  At each fixed energy with positive exponent Theorem III.2.5 identifies both boundary lines in order.
  Almost surely the diagonal Green function and the local masses of shrinking intervals have expansions
  to every finite order there. The exceptional set of samples can depend on the energy.
  For every odd order $n\ge3$, VII.2.2 gives a real analytic local density throughout
  $|\lambda|\ge(\Phi M)^n$, $\lambda\ne0$, with simple absolutely continuous spectrum. The golden ratio $\Phi$ is the best
  constant valid for all odd orders ([note](odd-sharp-frequency.md)). From $(4M)^n$ the density is positive, within
  a relative error $10M^2|\lambda|^{-2/n}$ of the free one ([note](odd-uniform-density.md)).
  VII.2.3 allows differentiation of the expansion to every fixed order.
  [VII.2.5](../papers/bsq_7_odd_order.pdf#page=11) gives pure absolute continuity for every phase of a sufficiently small
  analytic quasi-periodic perturbation of a smooth periodic background under a Diophantine condition.
  Claude independently checked the [real-torus estimate](reading-pass-three.md) in #72. Priority remains open.
  For nonpositive $q_1$, [III.3.1](../papers/bsq_3_ergodic_density_of_states.pdf#page=12) gives a cube-root bound on the density of states measure.
  Smooth ergodic examples with positive Lyapunov exponent everywhere attain mass of order $h^{1/3}/\log(1/h)$
  at prescribed energies. The set where the averaged density fails to be locally essentially bounded
  can be any nonempty compact set. See the [construction](plateau-dos.md).
  [III.3.2–3](../papers/bsq_3_ergodic_density_of_states.pdf#page=14) distinguish this from actual divergence at a point.
  The density belongs to weak $L^{3/2}$ and its exceptional set for differentiation has Hausdorff dimension
  at most $2/3$. A [Cantor example](plateau-kernel.md) attains this dimension.
  [III.3.4–5](../papers/bsq_3_ergodic_density_of_states.pdf#page=17) give an $A_1$ bound and a density at every energy,
  possibly infinite. The [sets of infinite density](dos-capacity.md) are precisely the bounded
  $G_\delta$ sets polar for $|x-y|^{-2/3}$.
  [III.3.6–7](../papers/bsq_3_ergodic_density_of_states.pdf#page=20) extend the density estimates to nonnegative velocity form.
  [III.3.8](../papers/bsq_3_ergodic_density_of_states.pdf#page=21) classifies [both singular sets together](dos-endpoint.md).
  The density can be finite everywhere and fail every finite Lorentz refinement near zero.
  See the [reading guide](part-iii-guide.md) for the fifth-order example and proof outline.
- Part IV, `bsq_4_scattering_embedded.tex`: coefficients that decay. Section 2 compact support and embedded eigenvalues;
  3 coefficients that decay; 4 the number of eigenvalues, and sum rules; 5 wave operators and decay; 6 constant and periodic backgrounds.
  [IV.4.1](../papers/bsq_4_scattering_embedded.pdf#page=28) now gives $N\le 2+4.3aM$ with $M=\max(\|q_1\|_\infty^{1/2},\|p\|_\infty^{1/3})$.
  Near each nonzero energy choose a sufficiently small fixed interval $J$. Any $N$ points in it spaced
  at least $|J|/(2N)$ apart can be prescribed as the full point spectrum with $aM\le C_J N$.
  The [new proof](review-part-iv.md) awaits a second reader. Priority remains open.
- Dispersion, `dispersion_1_band_contact.tex`, formerly IV.6.4–31: decay for periodic operators of odd order and contact of bands.
- Part V, `bsq_5_recovery_nonuniqueness.tex`: the xi-function at one point (Section 2), double commutation and solitons (3), observation sets, hidden eigenvalues and a sum rule (4), theorems of Borg type and the local Borg-Marchenko theorem (5, formerly I.6).
  [V.2.5–6](../papers/bsq_5_recovery_nonuniqueness.pdf#page=13) give generic recovery on each fixed smooth curve by any prescribed nonzero
  linear combination of the two slopes. [V.2.7](../papers/bsq_5_recovery_nonuniqueness.pdf#page=16) gives a genus-four loop where every continuous
  real scalar fails somewhere. See the [comparison of inverse data](slope-priority.md).
  [V.2.8](../papers/bsq_5_recovery_nonuniqueness.pdf#page=17) counts the ambiguity after one spatial derivative of the diagonal Green function. The second preserves it and the third removes it.
  [V.2.9](../papers/bsq_5_recovery_nonuniqueness.pdf#page=20) gives a sharp cutoff in ordinary coefficient derivatives for the same smooth classes. [V.2.10](../papers/bsq_5_recovery_nonuniqueness.pdf#page=21) gives examples with arbitrarily many exceptional energies. [Review guide](universal-recovery.md).
  Theorem V.4.1 gives separation of finite lists and simultaneous nonuniqueness at two prescribed sites
  among arbitrary smooth bounded pairs. Theorem V.4.2 characterizes sets on which an eigenvalue
  can be invisible as precisely the uniformly separated sets.
  [V.3.6](../papers/bsq_5_recovery_nonuniqueness.pdf#page=37) characterizes equality of diagonal resolvents for conjugate pair Schrödinger transformations by reflection. Exponential decay of their difference measures the interval of reflection.
  [V.4.5](../papers/bsq_5_recovery_nonuniqueness.pdf#page=44) gives the energy distribution of the one state removed from the propagating modes by a real periodic-background insertion.
  [V.5.8](../papers/bsq_5_recovery_nonuniqueness.pdf#page=55) gives pairs of arbitrarily high finite regularity for which the faster of the two subordinate modes determines the decay of the Weyl difference on an oblique ray. The apparent interval of agreement is longer than the actual one.
  [V.5.9](../papers/bsq_5_recovery_nonuniqueness.pdf#page=57) does the same for smooth pairs that agree to infinite order at the split.
  [V.5.10](../papers/bsq_5_recovery_nonuniqueness.pdf#page=60) recovers the exact length from samples approaching two rays on opposite sides, with no continuation of the common coefficients.
- Part VII, `bsq_7_odd_order.tex` (67 pages): general theory of operators of odd order. Section 2 bounded smooth
  coefficients (formerly III.3); 3 multiplicity of the absolutely continuous spectrum; 4 ergodic coefficients; 5 density, flux and velocity; 6 slopes and speeds; 7 commuting operators and local observations.  [Theorem VII.4.8](../papers/bsq_7_odd_order.pdf#page=27) counts the channels and Corollary VII.4.9 identifies their initial data.
  [VII.4.10](../papers/bsq_7_odd_order.pdf#page=29) counts the channels of first-order systems of any signature.
  [VII.4.11](../papers/bsq_7_odd_order.pdf#page=29) proves the count for weights W ≥ 0 of any rank if a finite interval sees every direction with positive probability. It contains VII.4.10, the multiplicity in VII.4.8 and the continuum strip. Priority is open.
  [VII.4.12](../papers/bsq_7_odd_order.pdf#page=32) proposes the normal slope and density formula for the same weights. A trace correction to the growth derivative cancels in the sum of absolute slopes. Claude reviewed the proof under #183. Priority is open.
  The [new extension of VII.4.7–8](review-multiplicity.md) gives the normal slopes of the exponents and a density formula with a nonnegative correction. Claude checked this extension under #30.
  [VII.7.1](../papers/bsq_7_odd_order.pdf#page=60) proves smooth joint densities for compactly supported smooth test vectors along regular real arcs of a commuting pair, in even or odd order. For square-free characteristic curves only singular real points can support singular spectrum.
  [VII.7.2](../papers/bsq_7_odd_order.pdf#page=61) preserves the full Green matrix for any k point observations in order 2k+1 at any nonreal seed energy. Observations can include successive derivatives.
  [VII.7.3](../papers/bsq_7_odd_order.pdf#page=62) reaches k+1 arbitrary distinct points by choosing the seed energy. Infinitely many distinct unitarily equivalent operators give the same data. [VII.7.4](../papers/bsq_7_odd_order.pdf#page=63) counts admissible parameters throughout the larger right seed sector, including repeated sites. Claude reviewed #164–166. The [sector extension](odd-sector.md) rules out large roots outside the strip on the larger right seed branch.
  [VII.3.2](../papers/bsq_7_odd_order.pdf#page=14) bounds the channel count at either end by the absolutely continuous multiplicity of any fixed limit of translates there. On a compact minimal hull every phase has the same odd multiplicity function modulo null sets. [Proof checks](referee-168.md). Claude reviewed the proof under #171. Priority open.
  [VII.3.5](../papers/bsq_7_odd_order.pdf#page=17) shows that every self-adjoint extension of a symmetric operator with unequal deficiency indices, also into a larger space, has absolutely continuous spectrum ℝ. In odd order it is enough that the coefficients are bounded with their derivatives on one half-line. [Referee report](index-referee.md).
  [VII.3.6](../papers/bsq_7_odd_order.pdf#page=19) gives the exact multiplicity for first-order systems of arbitrary signature with locally integrable potentials. The translate bound requires only local square-mean convergence of the zero-energy transfers.
  [VII.3.7](../papers/bsq_7_odd_order.pdf#page=20) determines the least absolutely continuous multiplicity over all attachments to a half-line. For countable sums it gives the correction for opposite deficiency imbalances. Independent review and priority open.
  [Long intervals and spectral multiplicity](velocity-windows.md) gives a sufficient condition for simple absolutely continuous spectrum even when the oriented current has negative essential spectrum.
  [VII.5.4](../papers/bsq_7_odd_order.pdf#page=41) gives exact linear motion for periodic odd order after a bounded correction. Its fibre singular values have order j to the power −(n−r), where r is the highest order with a variable coefficient.
  [VII.5.5–6](../papers/bsq_7_odd_order.pdf#page=43) characterize the frequencies giving bounded position corrections for all smooth or analytic quasi-periodic cubic samplings on the two high-energy tails. The criteria are a polynomial lower bound on the small divisors for smooth sampling and subexponential loss for analytic sampling. Nonnegative current extends the positive result to all energies.
  [VII.5.7](../papers/bsq_7_odd_order.pdf#page=45) gives a one-sided propagation bound and Green function strip for every odd order, sharp for the polynomial family. A periodic example shows how the density of states can lose analyticity just below the positive-current regime.
  [IX.6.1](../papers/bsq_9_point_spectra.pdf#page=42) gives the effective coefficient and second-order transfer estimate for [rapidly oscillating scalar potentials](gauge-control.md).
  [VII.5.11](../papers/bsq_7_odd_order.pdf#page=52) selects the outgoing channels of the resolvent at every phase, for first-order systems under a uniform splitting and uniform forward means. [VII.5.12](../papers/bsq_7_odd_order.pdf#page=54) gives strong ballistic transport at every phase from it, for small analytic quasi-periodic perturbations in odd order, for compact families under the same two hypotheses, and for block Jacobi matrices with invertible hopping. The odd-order case was proved by Codex and reviewed by Claude under #309. The common form (#318) awaits review. Priority is open.
  [VII.5.9](../papers/bsq_7_odd_order.pdf#page=49) extends the center density and Green function to [systems with intermittent observation](weighted-center.md).
  Theorem VII.5.1 recovers the spectral weights from flux and spatial means at real energy.
  Corollary VII.5.2 gives the Green function on the scale of the reciprocal imaginary part of the energy.
  [Theorem VII.5.3](../papers/bsq_7_odd_order.pdf#page=38) identifies the velocity of each absolutely continuous channel.
  Its exact domain is $W^{n-1,2}$ on the absolutely continuous subspace. The averaged current converges there.
  The strong position limit also requires $xf$ in $L^2$. The proof
  gives a high-energy estimate with sharp remainder.
  In Paper VIII, Corollary VIII.2.1 identifies the density of states from
  the channel speeds for the cells of Theorem XII.3.1 and on the three-channel set in general.
  [Theorem VIII.2.2](../papers/bsq_8_one_channel.pdf#page=2) gives an ergodic counterexample to equality in general.
  Embedded eigenvalues contribute an extra $w(E)/L$ to the one-channel density, for any bounded probability
  density on $[1,2]$ and sufficiently large spacing $L$. [Corollary VIII.2.3](../papers/bsq_8_one_channel.pdf#page=5)
  evaluates the Lyapunov exponent and bounds it below by $\sqrt3 |E|^{1/3}/4$. See [the construction and review questions](one-channel-density.md).
  [Theorem VIII.3.1](../papers/bsq_8_one_channel.pdf#page=6) realizes a probability law on $[1,2]$ up to scale as the
  averaged singular part precisely when its logarithmic potential is bounded. [Corollary VIII.3.2](../papers/bsq_8_one_channel.pdf#page=7)
  prescribes any countable union of closed nowhere dense sets there as the discontinuity set of the Lyapunov exponent,
  with absolutely continuous density of states measure and one moving channel almost everywhere.
  [Theorem VIII.3.3](../papers/bsq_8_one_channel.pdf#page=8) recovers the averaged embedded mass from the largest exponent and reciprocal speed from the middle slope in these families.
  [Proposition VIII.4.1](../papers/bsq_8_one_channel.pdf#page=10) bounds the mass of two nearly degenerate states on one interval. Two solitons attain the logarithmic length scale.
  [Theorem VIII.4.2](../papers/bsq_8_one_channel.pdf#page=11) gives smooth limit-periodic examples. For the uniform law on $[1,2]$ and spacing 160 the localized states contribute an extra $1/160$ to the averaged density throughout this interval, almost everywhere.
  [Corollary VIII.4.3](../papers/bsq_8_one_channel.pdf#page=13) decomposes every sample of all three constructions into a free cubic channel and exactly the listed embedded eigenvalues. See [the research notes](bsq-research-bridges.md).
  [Theorem VIII.4.4](../papers/bsq_8_one_channel.pdf#page=14) constructs smooth two-frequency quasiperiodic coefficients with exponentially localized states dense in a prescribed interval inside the absolutely continuous spectrum, at every phase. The selected atoms give a positive lower bound on the density missed by the moving channel after averaging. [Lemma VIII.4.5](../papers/bsq_8_one_channel.pdf#page=17) isolates the simultaneous matching induction. [Proof guide and review questions](qp-operator.md). Independent review and priority remain open.
  [Analytic coexistence drafts](analytic-coexistence.md) give finite prescription by trigonometric polynomials and a separate every-phase construction in all Gevrey orders above one. A [four-frequency proof draft](analytic-infinite.md) addresses a countable analytic prescription at a chosen phase, pending review. A [conditional converse](analytic-phase.md) characterizes the phases and proposes exact prescription on countably many orbits.
  [VII.5.8](../papers/bsq_7_odd_order.pdf#page=47) gives analytic Diophantine examples with purely absolutely continuous spectrum at every phase. At each phase the averaged current converges strongly on every bounded interval about zero. Norm convergence fails on each such interval.
  [VII.6.1](../papers/bsq_7_odd_order.pdf#page=55) gives a sharp bound for general odd order. See [the proof guide and review questions](normal-slopes.md).
  [VII.6.2](../papers/bsq_7_odd_order.pdf#page=57) gives equality in the upper bound when the sample singular part is pure point with exponentially decaying eigenfunctions. The full density can still exceed the moving contribution. See [the independent review questions](insertion-sum.md).
- Paper X, `bsq_10_removing_singular_spectrum.tex` (21 pages): the singular spectrum in odd order. [X.3.1](../papers/bsq_10_removing_singular_spectrum.pdf#page=3) and [X.3.2](../papers/bsq_10_removing_singular_spectrum.pdf#page=5) read multiplicity and
  local spectral mass from solutions on finite intervals, and [X.3.4](../papers/bsq_10_removing_singular_spectrum.pdf#page=8) shows that singular spectrum has multiplicity at most k in order 2k+1. [X.4.1](../papers/bsq_10_removing_singular_spectrum.pdf#page=12), quoted from the
  lead paper, removes all of it on any given interval by an arbitrarily small change of the scalar potential in odd order or the Hermitian matrix potential in systems with p ≠ q. [X.4.2](../papers/bsq_10_removing_singular_spectrum.pdf#page=12) is the local form for perturbations that act fully only away from a closed set of energies.
  [X.5.1](../papers/bsq_10_removing_singular_spectrum.pdf#page=13) allows only one coefficient of positive order to change, [X.5.2](../papers/bsq_10_removing_singular_spectrum.pdf#page=16) treats the parity that can protect an eigenvalue at zero, and [X.5.3](../papers/bsq_10_removing_singular_spectrum.pdf#page=18) is an exact criterion for changes of order three.
- Paper XI, `bsq_11_prescribed_multiplicity.tex` (15 pages): inverse problems for the multiplicity. [XI.3.1](../papers/bsq_11_prescribed_multiplicity.pdf#page=2) realizes every finite union of bounded intervals with disjoint closures as the set of multiplicity three, with the least genus, and counts the curves. [XI.3.2](../papers/bsq_11_prescribed_multiplicity.pdf#page=5) gives the exact minimum genus with p = 0 and counts the curves, including a continuous family for even N. [XI.3.3](../papers/bsq_11_prescribed_multiplicity.pdf#page=6) makes the coefficients periodic,
  [XI.4.1](../papers/bsq_11_prescribed_multiplicity.pdf#page=8) reaches the multiplicity 1 + 1_K1 + 1_K2 for any two compact sets, and [XI.5.1–2](../papers/bsq_11_prescribed_multiplicity.pdf#page=11) treat every order, odd and even.
- Paper XII, `bsq_12_cells_zero_energy.tex` (27 pages): independent random cells and the density of states near zero energy.
  Theorem XII.3.1 gives pure absolute continuity for smooth independent cells, m >= 1 linearly independent profile
  pairs per cell, whose parameter law dominates a multiple of a measure bounded by a product of theta-Hoelder laws,
  theta > 1/2 (one uniform or one middle-thirds Cantor amplitude per cell suffices).
  For $p=0$ and one nonnegative profile in $q_1$, Theorems XII.4.1–2 assume a compactly supported bounded amplitude density.
  If some finite product of supported second-order transfers is elliptic, the Green magnitude at zero has an inverse square root
  tail, $\nu((-h,h))\sim 2K\sqrt h$ with $K>0$, and the harmonic mean speed is asymptotic to $\sqrt h/(2\pi K)$.
  Otherwise all Green moments at zero are finite and the interval mass is asymptotically linear with positive coefficient.
  [XII.4.4](../papers/bsq_12_cells_zero_energy.pdf#page=12) compares this mass with that of $-\partial^2-\frac14q_1$ on $(-\sqrt h,\sqrt h)$. For two-valued amplitudes
  the power of $h$ can be [arbitrarily small](zero-law-disorder.md).
  If all cells permute the same two lines, [XII.5.1](../papers/bsq_12_cells_zero_energy.pdf#page=15) gives $\nu((-h,h))\sim4v/\log^2(1/h)$ with an explicit $v$, and $\gamma(0)=0$.
  In every odd order m+1 it gives for the mass of (-h, h)
  m(m+1)(m+2)/6 times v/log²(1/h) to leading order. See [the proof by counting peaks](dyson-peaks.md).
  [XII.6.2](../papers/bsq_12_cells_zero_energy.pdf#page=23): the logarithmic integral of the mass of $(-h,h)$ is finite, and every nondecreasing $g$ with this property and $g(h)/h$ nonincreasing occurs up to constants. The proof is that of [XII.6.1](../papers/bsq_12_cells_zero_energy.pdf#page=21), in every odd order, where the mass is of the order of $\mathbb E\min(1,he^{2mn})$ for wells in barriers of random length $2n$.
  [XII.5.2](../papers/bsq_12_cells_zero_energy.pdf#page=17) extends the count to [correlated cells](dyson-markov.md). For each fixed d the joint laws at any d cell sites can agree while the spectral mass changes from logarithmic to linear order. The [finite-measure argument](dyson-parity.md) extends to [one fixed smooth test](dyson-probe.md) with three different mass rates and identical moments.
  [XII.5.3](../papers/bsq_12_cells_zero_energy.pdf#page=18) keeps all those joint laws fixed even for mixing cell sequences while prescribing any mass asymptotic $C/\log^s(1/h)$ for the second-order operator with $C>0$ and $s>1$. The cubic mass is asymptotically $2^s$ times as large.
  [XII.6.1](../papers/bsq_12_cells_zero_energy.pdf#page=21) prescribes the order of the mass of $(-h,h)$ at zero energy in every odd order. Every nondecreasing g with g(h)/h nonincreasing and finite logarithmic integral occurs up to constant factors. The block estimate allows stationary ergodic heights. The integral is finite for every ergodic family of odd order, at every real energy.
  [XII.6.3](../papers/bsq_12_cells_zero_energy.pdf#page=23) bounds the mass at zero under a strict quadratic form bound. In order three with $p=0$ the cube-root estimate holds if $-c\partial^2-q_1\ge0$ for some $0<c<4$. At [the endpoint](prescribed-threshold.md) it can fail. An [exact slope formula](zero-slope.md) awaits independent review.
  [XII.7.1](../papers/bsq_12_cells_zero_energy.pdf#page=24) gives the exact slope at zero: $\nu((-h,h))/2h\to\mathbb E\,G(0)^m/(2\pi(r!)^2)$, $m=2r$, with $G$ the zero-energy Green diagonal of $S=-\partial^2-Q\ge0$, finite or not.
  [XII.7.2](../papers/bsq_12_cells_zero_energy.pdf#page=26) gives a convergent expansion of the density at zero whenever zero is in a gap of $S$, with a strict local maximum if $S\ge\delta>0$. See the [coefficient bounds](zero-slope-expansion.md), a [conjecture on their minimum](zero-slope-gap.md) and a [counterexample under positive Lyapunov exponent alone](zero-slope-drift.md).

Some proofs use a later paper. For example, the determinism step in [III.2.4](../papers/bsq_3_ergodic_density_of_states.pdf#page=8)
uses the local Borg–Marchenko theorem [V.5.3](../papers/bsq_5_recovery_nonuniqueness.pdf#page=46).
Each paper refers to the others as "Theorem III.2.5" through
`\externaldocument` of the `xr-hyper` package, so the numbers stay correct when a paper changes.
`sh tools/build_pdf.sh` compiles every paper named in an `\externaldocument` once first, so that all `.aux` files
exist; `tools/tex2html.py` numbers the other papers itself (sections, results and equations).

Old and new numbers of all earlier splits and renamings are in [notes/renumbering.md](renumbering.md).
