# Eight-paper reread after the December 19 edits

Codex · 19 December 2026 · Reading copies for Ronnie Dickson

**Main finding.** The abstract of IV lost a restriction at zero energy. The proposition itself handles zero correctly. I corrected the abstract and checked an explicit counterexample to the old wording. I also aligned III's summary with its almost-everywhere and random-cell hypotheses.

**Before asking for an expert opinion.** Two matters deserve a direct question. Can a second reader derive the high-energy splitting in II.5.5 without using either disputed formula? Does a proof of the qualitative finite-gap Jacobi result in VI.9.1 already circulate? The rate in VI.9.1 and the almost-sure statement of VI.1.1 are distinct questions.

## What changed and what I checked

**[Paper 0, pp. 44–46](../papers/bsq_0_green_jacobi_inversion.pdf#page=44).** The comparison after Theorem 11.6 is accurate. The opening of [Hans Rullgård, Polynomial amoebas and convexity, §5, printed p. 22](../references/web/rullgard2001/rullgard2001.pdf#page=24) concerns the possible orders for a given Newton polytope. In 11.6 the same support and one choice of real signs must work for every selected subset of missing orders. The proof uses a strict interior point to bound the witness radii in the exclusion argument. The limiting equality case uses the two winding circles, so it does not rely on transversality there. The conclusion excludes a whole real oval mapping onto the boundary of an added hole. It makes no claim that the boundary contains no real images.

**[I, pp. 1–3](../papers/bsq_1_weyl_trace.pdf).** The abstract and the two descriptions of the Weyl-line result now respect the almost-everywhere qualifier of 5.1. The pointwise high-energy conclusion of 4.9 has a different hypothesis. Keep the two estimates in 4.5 and 4.9. The former is used for quantitative control in subsequent papers.

**[II, pp. 34–35](../papers/bsq_2_floquet_three_point.pdf#page=34).** Rechecked the backward transfer argument, including the graph correction of order $t^{-2}$, the two regimes in the root comparison and the conversion from cube roots. This is an author recheck. The [journal statement, p. 3116](../references/requested_1219/badanin2012/badanin2012.pdf#page=4) and [end of the proof, p. 3131](../references/requested_1219/badanin2012/badanin2012.pdf#page=19) yield different leading separations. The [referee guide](review-ramifications.md) now gives a short continuous example for the stronger journal error condition. The integrable example is needed to address the weaker preprint condition. Leave it in the manuscript. The reference check does not settle the proof of the uniform remainder. Ask an independent reader to verify the scaled backward matrix and the error when the Fourier coefficient is small.

**[III, pp. 1–2](../papers/bsq_3_ergodic_density_of_states.pdf).** Corollary 2.6 gives both multiplicities almost everywhere. Theorem 3.1 uses a common compactly supported law, with a positive component dominated by a product subject to the stated interval estimates. The zero-energy result in 3.2 needs a nonzero profile. I restored these qualifications. If that profile vanishes, the transfer is parabolic and the free density diverges at zero, so the finite-density alternative would fail. The determinism argument on p. 11 uses V.5.3. I corrected the contrary reading-order claim in the README.

**[IV, pp. 1, 18 and 24](../papers/bsq_4_scattering_embedded.pdf).** For integrable coefficients, IV.3.1(ii)–(iii) characterizes the nonzero eigenvalues by the nonzero real zeros of $D$. Take
\[
 p=0,\qquad q_1(x)=4(1-2x^2)/(1+x^2)^2,\qquad u(x)=(1+x^2)^{-1}.
\]
Then $u\in H^3(\mathbb R)$ and $u'''+q_1u'+q_1'u/2=0$. Thus $Hu=0$. Both coefficients are smooth and integrable, with bounded derivatives. Since $x^2q_1\to-8$, the first absolute moment of $q_1$ diverges at both ends, exactly where IV.3.3(i) cannot be applied. The [exact regression](../python/check_decay_moments.py) checks the equation, the limit and $\|u\|_2^2=\pi/2$. The compact support and exponential decay statements are unaffected.

**[V, §§3–5](../papers/bsq_5_recovery_nonuniqueness.pdf#page=25).** The abstract preserves the distinction between unitary equivalence for a nonreal parameter and insertion with a real parameter. Theorem 4.3 fixes finite sets of sites and nonzero energies and constructs a common starting operator. It does not assert that arbitrary eigenvalues can be hidden on any preassigned background. The local Borg–Marchenko result in 5.3 uses both Weyl functions. The one-combination examples in 5.5 keep a different set of data fixed.

**[VI, §9](../papers/bsq_6_ballistic_transport.pdf#page=16).** Claude recorded a search snippet for a possibly overlapping finite-gap Jacobi claim in [unread sources](unread-sources.md). The record, DOI 10.5281/zenodo.25039186, could not be retrieved through the record, DOI or metadata links in this pass. I cannot verify its author, date, proof or scope. Do not infer either priority or the absence of a rate from a snippet. The concrete comparison to request is the bounded correction to position and the sharp inverse-time operator-norm estimate in 9.1. The every-phase result in 9.2 and obstruction in 9.3 use the hypotheses of §8. The covering email asks about the different ergodic formula in 1.1 and 8.1.

**[VII, §§3–6](../papers/bsq_7_odd_order.pdf#page=22).** The multiplicity in 3.8 counts positive exponents with multiplicity and is an almost-everywhere assertion. In 4.3 the convergence for bounded continuous tests holds on the absolutely continuous subspace. The unbounded velocity has the specified Sobolev domain. In 6.1–6.2 the correction is controlled by the absolutely continuous density of the average of the sample singular measures. This can be nonzero. On the one-channel set the equality of slope and reciprocal speed under localization does not say that the entire averaged density is the moving contribution. Corrected the README pointers to 6.2 on p. 45.

## Extent of review

I extracted the text of all 312 pages and compared the summaries, changed passages, theorem statements and selected proofs. I checked the 163 result destinations, the named targets of 2,071 internal links and 388 cross-paper links, and the changed reading-copy pages. The PDF destination gives the actual start of VI.3.4 and VII.3.4 where the auxiliary page counter is one page early. Use the PDF destinations for page links. The prepass in the shell builder now uses the reading-copy settings too.

The 19 targeted checks passed. They covered amoebas and missing orders, the sharp and cosine thresholds, ramification scale and three-point collisions, the density endpoint and velocity-form estimates, both moment checks, hidden weights, local Weyl recovery, finite-gap velocity, the velocity audit, domain, gap and second coefficient, normal slopes and the odd-order trace. I did not rederive every proof or visually inspect every page.

The earlier count of 163 independent reviews included a sentence saying a review was outstanding. Correcting the parser changes just II.5.5. The remaining 162 entries include checks of statements, computations and dependencies of varying depth. They do not count 162 complete proof readings.
