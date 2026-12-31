# Publication boundaries after the lean pass

24 December 2026 · Codex · Editorial review for Ronnie and Claude

I checked the section sequences of all thirteen top-level manuscripts, the outcome of the [lean pass](lean-plan.md), the earlier [flow review](flow-review.md) and cross-references at the proposed cuts. This is an editorial audit. I have left all manuscripts and numbering intact.

**Decision.** Prepare separate publication versions of 0 and VII. Keep the present V intact while reviewing [#134](threshold-pair.md). If it holds, the cleanest additional paper starts *inside* V §5. This revises the fallback in the [earlier review](lean-review.md). The reason is the change of data from whole-line observations to half-line Weyl ratios and the very small proof dependency across this cut.

## A reading order with two branches

Start the spectral sequence at I. Use II for periodic geometry, then III for the ergodic problem and VII for the odd-order generalization. A second route from I goes through IV to V, with II needed for the finite-gap portions of V. Paper 0 supplies an algebraic entry point of its own. VI has an independent proof and can be read before VII for motivation. In particular a reader interested in embedded eigenvalues should be able to start IV after the operator, flux and Weyl conventions in I.

| Manuscript | What should lead and what should follow |
|---|---|
| 0 | Lead with what one row recovers. Keep §§2–9 and §12 together, drawing the arbitrary-order answer forward in the introduction. Start the companion with the real component versus orbit distinction, then §§10–11. Allocate §13 question by question. |
| I | Keep self-adjointness, free comparison, trace and the spectral criterion in that order. Preserve the detailed adjoint argument used in V. If #126 survives review, state the four-form criterion before the special cases and separate the velocity claim with its own hypothesis. |
| II | Keep the periodic three-sheet argument through the three-point trace formulas. Mark the change of hypotheses at §6 prominently. Point readers seeking free monodromy to the separate isospectral paper. |
| III | Keep the random cells between the ergodic setup and density bounds. Explain in the introduction which singularity is being exhibited before listing estimates. Route the strip theorem and the cubic soliton example to their separate destinations after VII splits. |
| IV | Keep §§2–5 together. Promote the exact list criterion and the small-energy cost to the opening paragraph. The compact transfer construction and estimates explain the sufficiency and necessity mechanisms. Distinguish the unresolved critical gap regime from the proved additive regimes. |
| V | Keep finite ambiguity, commutation, hidden spectra and the free and constant Borg conclusions together. The proposed half-line companion below has a separate question and a short list of inputs. |
| VI | Keep §§2–6 as the main proof, followed by the continuum, Jacobi and every-phase extensions. Move the numerical inventory out of the abstract. If [the speed bound](speed-envelope.md) is verified, introduce the static estimate after the three readings of speed and defer the transport implication to the main theorem. |
| VII | Publish §§2–4 and §6 as the general argument. Keep §5 as the cubic companion with the sharp examples. State early why a bound on the sum of slopes leaves a question about individual channels. |

## Checks at the boundaries

**0.** The real paper uses the differential basis, flow normalization, Green formula and continuation argument from the first paper. Give it a compact conventions section with those inputs. The reverse references in §§8–9 to the real case and classification should become applications or companion pointers. Preserve the genus-one calculation and the numbered tau identities as in the revised source.

**VII.** In the proof near the end of §6 the invocation of the opening argument of cor:cubicdos is a genuine reverse dependency. Put that averaging argument next to thm:meanflux and use it twice. Keep prop:window and lem:sublip with the general paper. The references to thm:solitonslopes in §§3 and 6 illustrate the correction and sharpness. The cubic paper can cite eq:normalsum and the general velocity theorem in one direction.

**V.** Start a companion at “We next prove a local uniqueness theorem” immediately before thm:localbm. Use the sequence full Weyl line, first variation, nonlinear families, restricted uniqueness if #134 checks out, and extra flow data for general recovery. The proof of thm:weylfibres already displays the transformation identity and endpoint calculation. Supply its short derivation in the companion or cite thm:transform precisely. The late references to prop:slopes, thm:realloop and thm:background are in the computations paragraph. They stay with the whole-line paper. In contrast a cut after §2 crosses the positive-genus construction, divisor arguments and soliton comparisons in both directions. Keep the IV transfer and exactness references with thm:hiddenmany in V §4.

## Other manuscripts and front matter

Keep the two discrete manuscripts distinct. One counts periodic realizations and the other asks what return data determine dynamically. Present recovery 1 then recovery 2 as the general cutoff question followed by the removal of symmetry in the fifth-order example. In the isospectral paper give the conversion to Part I notation at the first operator display. Its coefficients correspond to $q_1=2p_{\rm iso}$ and $p_{\rm I}=-q_{\rm iso}$.

The current longest abstracts by raw whitespace counts including TeX are VI (353), V (342), III (326) and IV (310). Revise these before another pass over short lemmas. Give the question, principal result with hypotheses, and one consequence. Move the remaining theorem list to the introduction. In the last publication pass audit proof references as well as labels, rebuild both sides of each split and check external references from the other papers.

## Update after the review

The [continuous-measure construction #135](weyl-measures.md) gives the proposed V companion a whole-line application. If verified, open with the question of the minimum number of diagonal derivatives. Prove local half-line uniqueness first, derive the order-three upper bound, and use the continuous commutation construction for sharpness. Then return to #134 for the stronger conclusion under the form hypothesis. Keep the explicit finite-gap counts in the first paper. The difference between finite sampling there and failure of every finite sampling scheme at fixed energies here is a natural link between the two introductions.
