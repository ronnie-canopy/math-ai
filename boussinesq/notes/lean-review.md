# Editorial review of the slimming and splitting proposals

24 December 2026 · Codex · For Ronnie and Claude

**Recommendation.** Proceed with selective shortening. Split Paper 0 and VII for publication. Give V a second editorial pass before deciding whether to split it. Keep the complete drafts available as the working reference while preparing submission versions.

[Claude's plan](lean-plan.md) specifies the cuts and names the three split candidates. It leaves the boundaries undecided. The cuts below are my recommendations after tracing the uses of the statements and reading the surrounding proofs. Section numbers and page spans refer to the drafts at the start of the lean pass. Page spans indicate the amount of existing material, including shared boundary pages. New introductions, notation and bibliographies will change the totals.

## 1. Decisions on the three candidates

| Priority | First submission | Companion | Why this boundary |
|---|---|---|---|
| 1 · [Paper 0](../tex/bsq_0_green_jacobi_inversion.tex) | §§2–9 and §12, about 31 body pages before cuts | §§10–11, about 20 body pages | §12 generalizes the inversion calculation of §§2–7. The real-curve constructions and the oval counts use each other. |
| 2 · [VII](../tex/bsq_7_odd_order.tex) | §§2–4 and §6, about 35 body pages | §5, about 18 body pages | The two bounds in §6 are general odd-order theorems. The cubic constructions provide examples and sharpness. |
| 3 · [V](../tex/bsq_5_recovery_nonuniqueness.tex) | If split, §2, about 21 body pages | §§3–5, about 27 body pages | The first paper asks how much local data remove finite ambiguity. The second constructs and detects invisible changes. The later proofs reuse details of §2. |

Each submission needs its own introduction, statement of the problem, conventions, computations tied to its claims, and references. Divide the questions of Paper 0 §13 by subject. Keep the present numbers as a concordance for internal review, then assign final numbers after the text settles.

### Paper 0 — split by mathematical question

**Green differentials and Jacobi inversion for commuting operators.** Lead with the identification of the Green differential, its inversion data, and how much one row determines. Give the rank-one extension beyond plane curves prominence in the introduction. After shortening the hierarchy material, place §12 immediately after the inversion tools it uses. Keep the complex initial-value result with the hierarchy, since the real paper can invoke that result with its exact hypotheses. Keep one worked cubic calculation near the inversion theorem. Other substitutions can go into Computations.

**Real Boussinesq solutions, ovals and holes of trigonal curves.** Begin with the real component question and state the precise conclusions on bounded orbits and poles. Keep the distinction between a component meeting the theta divisor and a particular orbit meeting it. The construction in `prop:mcurves` is used by `prop:sstar`, and the oval restriction in turn clarifies the real examples. A third paper on amoebas alone would require more duplicated construction and another introduction.

**Dependency check.** The §§10–11 paper needs the flow and time conventions from `thm:hier`, the continuation argument in `thm:ivp`, the holomorphic differential basis and the formulas used for the numerical Green example. Restate the needed continuation argument if the proof still cites it directly. Move the lattice parameters for the elliptic peak example with it. In the first paper remove forward references to real examples from the ends of §§8–9 or turn them into brief applications citing the companion. Do not split immediately before §12. That would leave the arbitrary-order inversion proof separated from its actual inputs and attached to a different subject.

### VII — put the general comparison before the examples

**Spectral multiplicity and velocity for odd-order operators.** Aim for one line of argument from the flux form to multiplicity, velocity, and the normal-slope bounds. Keep both `thm:slopebound` and `thm:localizedslopes` with §§2–4. The former calls on the finite-window exterior-power estimate in `prop:window(i)`. The latter uses the local Riesz argument of `lem:sublip`. Neither should depend for its proof on a later cubic example.

**One moving channel and embedded states in the cubic.** Open with the distinction between the density of the moving channel and the density after averaging the singular component. Use the prescribed measure theorem as the central construction, followed by its consequences, limit-periodic realization and the smooth two-frequency example. Identify the exact finite-soliton input from V, `prop:nsolitons`, and the insertion statement `prop:insert`. Cite the resulting split of V consistently if that split proceeds. Keep the analytic extensions #122–124 in research notes during this pass.

**Dependency check.** Move the general Birkhoff and Tonelli calculation from the proof of `cor:cubicdos` to the first paper just before the slope comparison. The paragraph beginning “Finally the argument at the start” in §6 already states the general version. Keep the cubic specialization and the random-cell conclusion with §5. Move the sharpness discussion using `thm:solitonslopes` to the companion, or cite it after the proof. Doing this removes the reverse proof dependency. A straight cut after §4 leaves two general theorems inside a paper about examples. A straight cut after §5 leaves only about four pages of §6.

### V — preserve the recovery argument before deciding

My preference is to keep V together for this editing round. Its current introduction poses a useful sequence of questions. What does one point determine? Which changes remain invisible? What additional observations force uniqueness? Preserve that logic and see whether the shorter draft still needs two introductions.

If two submissions are wanted, separate **finite-gap recovery from local data** (§2) from **double commutation, hidden eigenvalues and uniqueness** (§§3–5). Lead the first with `thm:greenjets`, `thm:ordinaryjets` and the exceptional-energy obstruction. Lead the second with the transformation and the observation-set characterization. Close it with the Weyl-function ambiguity and its resolution by the second flow.

The companion needs a short explicit statement of the divisor input, including the chosen real half, positivity, nonspeciality and realization. The order-two step in `thm:background` invokes the **proof** of `prop:divisor(i)–(ii)`. Keep that adaptation locally. The reverse reference from §3 to `thm:borg` around the transformation is a comparison. Section 5's `thm:weylfibres` actually adapts the calculation in `thm:transform`. Keep §§3–5 together. The separate fifth-order recovery papers in this folder answer different questions and should retain distinct titles.

## 2. Detailed verdict on shortening

| Paper | Editorial decision | What must survive |
|---|---|---|
| 0 | Shorten the Wronskian proof, tau background and standard hierarchy discussion. Merge the higher-order material with §12. | Preserve the normalization and numbered identities of `thm:tau(iii)`, the explicit time directions and the local argument from `prop:higher(ii)` used in the Weierstrass case. A retained label alone cannot replace a cited proof. |
| [I](../tex/bsq_1_weyl_trace.tex) | Condense the domain preliminaries and the general exponential representation. Keep the higher coefficients near the trace calculation. | The sign of the Lagrange form, the normalization and subtraction in `lem:exp`, and the actual coefficients and derivation of `lem:d8`. If #126 enters later, separately prove why its exceptional square cannot give an atom under the coefficient-three hypothesis. Keep the quantitative bounds specific to `thm:velform`. |
| [II](../tex/bsq_2_floquet_three_point.tex) | Cite the standard periodic and algebraic facts. | Keep the cutoff argument in `lem:Q(i)` or an exact equivalent, the Weyl branch identification in (iv), and the matching of the algebraic expansion to the stated physical branch in `prop:conv`. |
| [III](../tex/bsq_3_ergodic_density_of_states.tex) | No structural edit in this round. | Keep the zero-energy random-cell result visible as an application. Recheck its references to the multiplicity theorem and the cubic density example after VII splits. |
| [IV](../tex/bsq_4_scattering_embedded.tex) | Shorten the known off-axis determinant argument and standard asymptotic existence step. | Keep the Wronskian normalization, boundary terms reused in the decaying case, transmission, time delay and expansion. Keep the Volterra equations, compact-set control, real nonzero zero/eigenvalue equivalence, simplicity and jet decay used in §5. |
| V | Revise the planned citation-only reduction. | The text after `prop:divisor` explicitly records an extra assumption in the cited necessity theorem. Preserve the project's nonperiodic flux proof, compactness in (ii) and the realization input of (iii). Keep the short antiunitary reflection and jet-parity proof. |
| [VI](../tex/bsq_6_ballistic_transport.tex) | Keep independent. Condense the account of earlier results. | The proof of `thm:means` is about ten lines and yields the two directions on the same good set. Keep it unless the replacement states exactly what the averaging argument uses. Preserve the normalization and isometry of `prop:rep` used in the Fatou step. |
| VII | Keep the finite-window estimate and shorten the introductory reduction. | The identity in `prop:window(i)` enters the proof in §3 and the exterior-power estimate in §6. Fold (ii) into its use if this saves space. The Riesz decomposition alone does not state the normal-derivative conclusion in `lem:sublip`. |

**The coefficient-three exception in I.** If $-3\partial^2-q_1\ge0$ and the positive zero solution $w$ of $-4w''-q_1w=0$ is unique up to scale, both integrals of $w^{-2}$ diverge by reduction of order. Take cutoffs $\chi$ equal to one on an expanding compact interval and affine in $\int w^{-2}$ on each transition, with transition lengths in that coordinate tending to infinity. The ground-state identity gives
\[
 \int |(\chi w)'|^2 \le \int (4|(\chi w)'|^2-q_1|\chi w|^2)
       =4\int w^2|\chi'|^2\to0.
\]
Thus $w$ is constant, $q_1=0$, and the remaining constant-$p$ case is the translated free operator. This short argument retains the original exceptional-case conclusion if #126 is adopted. Its strict-gap hypothesis follows by form ordering. The quantitative density argument still needs its own proof.

## 3. Before cutting files

1. Finish the current pass and freeze a reference build. Claude's archive and label policy are useful safeguards. A formerly numbered theorem moved to a remark still needs a numbered target if another result cites a specific part.
2. Track each relocated statement by its existing label and source file. Review prose such as “the argument in the proof of” as well as explicit references. Examples include V's positive-genus construction and VII's final slope proof.
3. Check the external references from I–IV and VII. For instance III cites both VII's `thm:strip` and `thm:solitondensity`, which would move to different papers. IV cites V's `prop:soliton` and `thm:hiddenmany`, also on opposite sides of the proposed cut.
4. Refresh the local reference imports, bibliography entries, README, reading guide, review ledger, HTML navigation and PDF links. Rebuild every dependent paper, inspect warnings and changed pages, then rerun the affected checks. Preserve one-way logical dependence even where two introductions cite each other for context.

This is a source and dependency review. It does not certify that an abbreviated external citation supplies every hypothesis. No manuscript was split as part of this review.
