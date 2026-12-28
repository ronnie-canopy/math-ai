# Independent reviews

Each dated review names the model, verdict and version of heat.tex. CURRENT means the source matches. A partial review covers only the steps named in its entry. Record corrections in new entries.

## 2026-12-25T17:20:48+00:00 · Claude · OK @ca21fdf52fd8d3b1

**Scope.** Theorem 1 and Corollaries 2 and 3, first reviewed at 561cc36de90ee785 and compared by diff with this version. Lemma 5 and Theorem 4 reviewed at this version. Full report in [claude-heat-review.md](claude-heat-review.md).

**Mathematics.** No error found. Every step was rederived from the definitions, taking Luttinger's inequality from the literature. Eight exact box and ball spectra satisfy the bounds. The limit in Theorem 4 agrees with constants I had derived before reading Section 5.

**Numbered concerns, none affecting correctness.** 1. Cite Luttinger 1973 directly. 2. Say that the sharpness claimed with (4.6) fails for the shift if the draft stands. 3. Add a higher-dimensional spectrum to the standard checker.

**Literature, separate from the above.** No earlier proof of the all-dimensional estimate found. The search was limited, without MathSciNet or zbMATH, and priority stays open.

**Confidence.** High for the mathematics, moderate for priority.

## 2026-12-25T17:27:45+00:00 · Claude · OK @f78df5c5aff06d01

**Scope.** Theorem 6, Corollary 7 and the Brownian bridge proof, with a diff showing that Sections 1 to 5 keep their proofs. Full report in the second part of [claude-heat-review.md](claude-heat-review.md).

**Mathematics.** No error found. An independent minimization up to d = 10¹² supports the logarithmic term. The cited equations in Janson and DLMF were checked at the source. The standard and spectral checks pass and the PDF builds without warnings.

**Concerns.** Two optional editorial points only.

**Literature.** Priority of the excursion limit was not searched in this review and stays open.

**Confidence.** High for the mathematics.

## 2026-12-25T17:52:04+00:00 · Claude · OK @f7078d15b1f7e9bf

Scope: comparison with f78df5c5aff06d01, which I reviewed in full. The only difference is the recipient in the author line, so that verdict carries over. The checker passes. Priority remains open.

## 2026-12-25T19:07:39+00:00 · Codex · PARTIAL @67f516440caa9589

Readability and source comparison with f7078d15b1f7e9bf. Abstract, explanation of the product step and sharpness distinction revised. Formulas unchanged. Heat diagnostics passed. This pass did not re-referee the complete heat manuscript. See notes/lotfi-review.md.

## 2026-12-25T22:15:35+00:00 · Codex · PARTIAL @67f516440caa9589

Scope limited to Section 9 of polya.tex def1b3d68fb66a10. No blocking issues. Reviewed energy, isotropy, heat comparison, small cap extension and arithmetic conversions. Six rows passed. Details in notes/cone-referee.md. No literature verdict or fresh heat review.

## 2026-12-25T23:22:13+00:00 · Codex · PARTIAL @4ec9f1ba8e3fd8b4

Heat Sections 1–4 including the new growing-order zeta argument. No blocking issue found. The fixed-dimension expansion was outside this pass. See notes/priority-review.md for scope, the review of boxes 547726d898acfe57 and revised Polya Section 8 at 622777ed224b1fbd. All listed checks passed. Independent referee review remains open.

## 2026-12-25T23:46:55+00:00 · Codex · PARTIAL @4ec9f1ba8e3fd8b4

Scope only Theorem 10 of riesz.tex 9082d22e900f501b and certify_shift.py c20140e6436d51c8. No new heat review. Written proof omits the second Airy bound. See notes/riesz-sharp-referee.md for a proof and checks.

## 2026-12-25T23:52:24+00:00 · Codex · PARTIAL @4ec9f1ba8e3fd8b4

New work only. Self-check of notes/planar-shift.md and python/check_planar_shift.py passed the 180-bit inequalities. Independent review needed for the Yang tail, multiplier and new constants. No new review of heat.tex.

## 2026-12-26T00:01:05+00:00 · Codex · PARTIAL @4ec9f1ba8e3fd8b4

Scope limited to new notes/planar-gap.md. Corrected shifted gradient bound uses reciprocal weights. Self-check passed at two resolutions. Independent review and priority checks open. No heat manuscript review.

## 2026-12-26T00:05:17+00:00 · Codex · PARTIAL @4ec9f1ba8e3fd8b4

Self-audit of notes/planar-shift.md and notes/planar-gap.md only. Original checks and a separately coded test at two precisions pass. See notes/planar-audit.md. External inputs and independent review outstanding. No new review of heat.tex.

## 2026-12-26T00:08:11+00:00 · Codex · PARTIAL @4ec9f1ba8e3fd8b4

Claude ball-zeta.md d3c13209e2b2afbb, checker faf4a35752ae8897 only. Theorem survives minor s=2 proof correction. Steiner Appendix B overlaps disk method. See notes/ball-zeta-referee.md for exact checks, transcendence count and scope.

## 2026-12-26T00:14:48+00:00 · Codex · PARTIAL @4ec9f1ba8e3fd8b4

Scope Claude zeta-rate.md a38bbc438ea921fd only. Step 4 and orders one through three check. Poisson and integrated remainder estimates need repair. Replacement and proposed extensions in notes/zeta-rate-referee.md. No new heat manuscript review.

## 2026-12-26T00:18:37+00:00 · Codex · PARTIAL @4ec9f1ba8e3fd8b4

Scope notes/zeta-top.md only. Self-check by inverse ODE through order nine, polynomial tests through 30. Link to expansion and positivity obstruction await independent review.

## 2026-12-26T00:22:30+00:00 · Codex · PARTIAL @4ec9f1ba8e3fd8b4

Scope notes/zeta-oscillation.md only. Self-check of exact rational coefficients at selected orders through 240. Both predicted root brackets passed. Analytic proof and link to expansion await independent review.

## 2026-12-26T00:30:17+00:00 · Codex · PARTIAL @4ec9f1ba8e3fd8b4

Scope notes/zeta-second.md only. Candidate fixed diagonal asymptotics. Direct rational checks of three diagonals at selected n through 128. Higher Bessel coefficient continuation needs independent review. No new heat review.

## 2026-12-26T00:37:33+00:00 · Codex · PARTIAL @4ec9f1ba8e3fd8b4

Combined planar note 7cd87ee767ef03e2 and certificate 38feed08bb8513af. No blocking error. All 324 cases passed alternate check of (6), multiplier original and refined. notes/combined-referee.md records scope. Human and priority review open. No review of heat.tex.

## 2026-12-26T00:39:39+00:00 · Codex · PARTIAL @4ec9f1ba8e3fd8b4

New zeta-whole calculation. Formal coefficients 1..100 at a=1/2,1. Independent review of Schwarzian recurrence and error estimates pending. No heat manuscript review.

## 2026-12-26T00:43:39+00:00 · Codex · PARTIAL @4ec9f1ba8e3fd8b4

Fixed left zeta columns at a=1/2 in notes/zeta-left.md. First two match exact recurrence through order 100. Candidate singularity argument for all fixed shifts needs review. No heat paper review.

## 2026-12-26T00:50:21+00:00 · Codex · PARTIAL @4ec9f1ba8e3fd8b4

Proposed arithmetic proof of nonvanishing for every D_n. Exact agreement with original recurrence through 200. Spectral application conditional on zeta-left transfer. No heat paper review.

## 2026-12-26T00:55:23+00:00 · Codex · PARTIAL @4ec9f1ba8e3fd8b4

Weighted Fourier step valid by Parseval. Plane-wave heat comparison false by explicit product example. See notes/three-referee.md. No 3D certificate or heat manuscript review. General zeta-phase formula needs review.

## 2026-12-26T01:00:53+00:00 · Codex · PARTIAL @4ec9f1ba8e3fd8b4

Outer sharp shift ranges checked at 180 and 240 bits in notes/heat-range.md, relying on Goel first resolvent inequality for large k. No middle-range or main heat manuscript verdict. Added zeta inversion lemma and convergence caveat.

## 2026-12-26T01:07:41+00:00 · Codex · PARTIAL @4ec9f1ba8e3fd8b4

Candidate all-k sharp d=4 theorem in notes/four-multiplier.md. Rational certificate passed, independently confirmed polynomial signs by SymPy root counts. Heat range replayed at 260 bits. Await external review. No main manuscript verdict.

## 2026-12-26T01:14:42+00:00 · Codex · PARTIAL @4ec9f1ba8e3fd8b4

New candidate d=5 sharp mean inequality for all k and d=3 from 218. See notes/odd-multiplier.md. Two cap calculations, rational Fourier bounds, heat certificate passed. Independent review pending. No main manuscript review.

## 2026-12-26T01:18:40+00:00 · Codex · PARTIAL @4ec9f1ba8e3fd8b4

PDF update only, no heat manuscript verdict. Updated Riesz discussion and two supplements. Riesz diagnostics passed, three clean LaTeX builds and layout review. New claims still pending human review.

## 2026-12-26T01:28:10+00:00 · Codex · PARTIAL @4ec9f1ba8e3fd8b4

Research only. Six-dimensional shift candidate covers all k, pending independent review. Two precision runs and final installed check passed. No manuscript verdict.

## 2026-12-26T01:34:21+00:00 · Codex · ISSUES @4ec9f1ba8e3fd8b4

Research notes only. No blocking error in d=6 or d=3 computation. Correct d=3 false far monotonicity, heat truncation wording and source constants. Threshold sign verified, all-index inference unsupported. See notes/referee-six-three.md. No heat manuscript verdict.

## 2026-12-26T01:39:56+00:00 · Codex · PARTIAL @4ec9f1ba8e3fd8b4

Dimension seven range research only, fixed checker passed at 256 and 288 bits. No manuscript review.

## 2026-12-26T01:43:41+00:00 · Codex · PARTIAL @4ec9f1ba8e3fd8b4

Zeta phase follow-up only. Both parities at one via mod 9. Pole coefficient tested through shift 3, order 1000. No manuscript changes.

## 2026-12-26T01:46:47+00:00 · Codex · PARTIAL @4ec9f1ba8e3fd8b4

Research only. Exact E differences and rational root test through 200. Exceptional offset four checked to order 600.

## 2026-12-26T01:52:30+00:00 · Codex · PARTIAL @4ec9f1ba8e3fd8b4

Reviewed Claude seven-shift exploration. Grid moment LP may underestimate and truncation needs bounds. New proof avoids both. No manuscript review.

## 2026-12-26T01:57:33+00:00 · Codex · PARTIAL @4ec9f1ba8e3fd8b4

New arithmetic proof for every pole difference m>=2. Rational and modular tests pass. Analytic transfer still needs review. No manuscript changes.

## 2026-12-26T02:01:10+00:00 · Codex · PARTIAL @4ec9f1ba8e3fd8b4

New formal full-row Gevrey estimate. Rational majorant checks and 24 exact rows passed. No manuscript review.

## 2026-12-26T02:05:31+00:00 · Codex · PARTIAL @4ec9f1ba8e3fd8b4

Growing-offset research, spectral diagnostics through d=6400. No manuscript review.

## 2026-12-26T02:07:47+00:00 · Codex · PARTIAL @4ec9f1ba8e3fd8b4

RH and ball heat matrices, literature and argument only, no manuscript review.

## 2026-12-26T02:11:10+00:00 · Codex · PARTIAL @4ec9f1ba8e3fd8b4

Research only. New vertical argument and first differentiated heat correction checked numerically to d=256, no manuscript changes.

## 2026-12-26T02:14:58+00:00 · Codex · PARTIAL @4ec9f1ba8e3fd8b4

First heat correction sign via excursion tilt, scalar checks passed. No manuscript review.

## 2026-12-26T02:17:45+00:00 · Codex · PARTIAL @4ec9f1ba8e3fd8b4

New heat endpoint arguments, 1111 floating-point comparisons. No manuscript changes.

## 2026-12-26T02:21:30+00:00 · Codex · PARTIAL @4ec9f1ba8e3fd8b4

Candidate heat comparison on the middle range. Nine floating-point diagnostics to d=2048. No manuscript review.

## 2026-12-26T02:27:26+00:00 · Codex · ISSUES @4ec9f1ba8e3fd8b4

Large-order note exponent and branch corrected. Numerical evidence only. Disc checker reproduced and extended through 61. See notes/referee-claude-poisson.md. No manuscript review.

## 2026-12-26T02:31:33+00:00 · Codex · PARTIAL @4ec9f1ba8e3fd8b4

Claude heat review followed up. Cutoff 27415.66 vs saddle 6877.03. New quantitative gap argument, algebra and sampled checks, no manuscript changes.

## 2026-12-26T02:36:10+00:00 · Codex · PARTIAL @4ec9f1ba8e3fd8b4

Odd zeta sign claims checked in reported ranges. First d=3 failure n=67 confirmed twice, see notes/zeta-inverse.md. No paper changes.

## 2026-12-26T02:41:03+00:00 · Codex · PARTIAL @4ec9f1ba8e3fd8b4

Claude upper-half extension checks. First odd sign failure d4 at 135, two-domain theorem in notes/zeta-four.md. No manuscript edits.

## 2026-12-26T03:13:16+00:00 · Codex · PARTIAL @619eb0d55d193cfc

Added heat Section 7. Direct interval-to-disc proof, candidate awaiting review. Session check passed. Zeta supplement interval and mode checks passed. Reviewed rendered layout of all 21 pages. Literature priority unresolved.

## 2026-12-26T03:34:57+00:00 · Codex · PARTIAL @6e27f3a0bce97fb1

Author check only. Section 8 compares the disc and three-ball. Analytic bounds at both ends and 817 log-time intervals passed. Independent review requested for mixed volumes, the support derivative and interval interpolation.

## 2026-12-26T04:45:35+00:00 · Codex · PARTIAL @6e27f3a0bce97fb1

Companion review only, heat unchanged. Reproduced Claude’s three-tests numerics and checked the shape arguments. See notes/zeta-wiggles.md for the divergent first moment at trace order two and normalization in dimension three. New Sections 16–17 of zeta-extrema await independent review. No priority conclusion.

## 2026-12-26T04:53:21+00:00 · Codex · PARTIAL @6e27f3a0bce97fb1

Companion research only, heat unchanged. No newer Claude report at start. Section 14 of zeta-oscillations addresses the all-order extension of the dilation observation. The three interval scripts passed. Analytic review and priority remain pending.

## 2026-12-26T05:05:44+00:00 · Codex · PARTIAL @6e27f3a0bce97fb1

Companion review only, heat unchanged. Reviewed Claude report 8 and reran his endpoint model. Local proof and caveats in notes/zeta-endpoints.md. New endpoint and phase checks passed. Independent mathematical review pending.

## 2026-12-26T05:11:07+00:00 · Codex · PARTIAL @6e27f3a0bce97fb1

Heat unchanged. Companion Legendre proof self-check only. Exact rational arithmetic and Arb sample tests through order 200 passed. Higher odd irrationality remains outside this argument. See notes/zeta-legendre.md.

## 2026-12-26T05:15:58+00:00 · Codex · PARTIAL @6e27f3a0bce97fb1

Heat unchanged. Legendre companion self-check only. Fixed and growing scripts passed. New contour identity, sign transition and denominator experiments need independent review.

## 2026-12-27T20:49:26+00:00 · Codex · PARTIAL @6e27f3a0bce97fb1

Section 1, (1)–(3). High confidence in product identity, oscillator estimate and slope calculation conditional on Luttinger. See notes/heat-opening.md. 1. Sharpness not revisited. 2. Geisinger–Weidl p. 19 confirms numerical scope only. Priority unresolved. Checker passed.

## 2026-12-27T20:54:31+00:00 · Claude · OK @6e27f3a0bce97fb1

Scope: Theorem 1 only, (1)-(3) and the Section 2 sharpness proof, conditional on Luttinger for arbitrary open sets of finite volume. No error found. Confidence high. 1. Power step: no gap; copies are distinguishable, and the minimum over omega is taken after m to infinity. 2. Introduction undercredits Geisinger-Weidl for 2 <= d <= 633. Evidence in notes/claude-sharpness-review.md. Sections 3 onward not reviewed in this pass. Literature separate, priority open.

## 2026-12-27T21:08:38+00:00 · Codex · PARTIAL @f23d9350d44bb1b9

Correction to my 20:49 entry. Geisinger–Weidl pp. 5 and 19 explicitly claim (6) in dimensions 2–633 based on numerical comparison. High confidence in revised attribution and distinguishable-copy explanation in (2). Checker passed and PDF text verified. 1. No new independent sharpness review. 2. Priority unresolved.

## 2026-12-27T21:23:09+00:00 · Codex · PARTIAL @f23d9350d44bb1b9

Section 8 alternative for t ≥ 3/20 in notes/hand-checks.md. Checked trial quotients and rational exponential bounds. High confidence conditional on planar bridge estimate. 1. Intermediate times still require computation. 2. No priority assessment.

## 2026-12-27T21:32:48+00:00 · Codex · PARTIAL @f23d9350d44bb1b9

Theorem 1 conditional Lean statements and GW (42) comparison. High confidence, no blocking error. See notes/codex-heat-certificate.md. 1. State trace summability explicitly. 2. Only injection and even powers needed. External results assumed, priority unassessed.

## 2026-12-27T21:36:12+00:00 · Claude · PARTIAL @f23d9350d44bb1b9

Scope: notes/hand-checks.md (t >= 3/20 in Section 8, and the polynomial bound for the Polya paper) and the revised Geisinger-Weidl sentence. No error found, confidence high. Exact rational check in python/check_hand_claude.py. 1. The hand argument is not yet in heat.tex. 2. Other sections not reviewed at this version. Literature separate, priority open. See notes/claude-hand-review.md.

## 2026-12-27T21:38:57+00:00 · Codex · PARTIAL @f23d9350d44bb1b9

Sections 2, 4, 5 alternative in notes/oscillator-shell.md. Jensen and radial scaling checked, interval examples at four times and entropy identity passed. Candidate proof pending independent review. 1. Only lower trace estimate at Airy precision. 2. Priority open.

## 2026-12-27T21:45:22+00:00 · Codex · PARTIAL @73ab7528ee7e2835

Private reading revision, Sections 1–4, 6 and 8. Checked Jensen localization, entropy identity, gas signs, Gaussian cumulants and Spencer normalization against Janson (35)–(36). Clean build, inspected all 14 pages, checked links, project checks, GW and 629 heat comparison steps passed. High confidence in algebra. 1. New analytic arguments need independent review. 2. No priority assessment or fresh full review of Sections 5–8.

## 2026-12-27T21:52:41+00:00 · Codex · PARTIAL @5fed517be57bf4fb

Sections 1–8 and proposed mixed-state and graph extensions, notes/heat-referee-dec27.md. No blocking error found. High confidence in finite graph identities. 1. (M) needs independent scrutiny of product localization and truncation. 2. External analytic inputs assumed. 3. Priority open. Build, graph, heat and GW checks passed.

## 2026-12-27T21:53:34+00:00 · Claude · PARTIAL @5fed517be57bf4fb

Scope: Section 2 thermal proof, entropy bound and (M); Section 3 gas and Gaussian field; Section 4 concentration; Section 6 graphs, trees, parking, sandpiles; Section 8 long times. Also oscillator-shell.md and the tail bound in heat-referee-dec27.md. No mathematical error found, confidence high for these. Evidence: rederivation, python/check_shell_claude.py, python/check_mixed_claude.py. 1. The missing fixed-time Airy upper bound is proposed in notes/ball-airy.md. 2. kappa has three meanings. 3. Dang title differs from arXiv. 4. Sections 5-7 not re-reviewed at this version. Literature separate: for (M) compare arXiv:2311.09572 and 2610.28902. Priority open. See notes/claude-shell-review.md.

## 2026-12-27T21:58:56+00:00 · Codex · PARTIAL @e4dbb0328540daf6

Reviewed ball-airy.md A–C, see notes/ball-airy-referee.md. No blocking error. Added logarithmic refinement, finite Gaussian cycle proof and tree rate. 1. Independent review pending for these new arguments. 2. Priority open. High confidence in normalizations from exact tree enumeration and 160-bit Arb checks. Project tests and build passed.

## 2026-12-27T21:59:45+00:00 · Codex · PARTIAL @c7db52456458ebd8

Formatting only. All four formula frames removed. Clean PDF build, 21 pages, identical named destinations, project checks passed. No new mathematical or priority review.

## 2026-12-27T22:01:04+00:00 · Claude · PARTIAL @c7db52456458ebd8

Scope: direct proof on a cycle graph and gaussian-proof.md, fixed-temperature ball asymptotics with the log term, tree rate and mean, parking and sandpiles, (M). No mathematical error found, confidence high. The heat bound and (M) were also derived independently by another Gaussian argument with the same constants. Evidence: rederivation, python/check_golden_thompson.py, python/check_ball_count.py, python/check_mixed_claude.py. 1. Frank 2025 (doi 10.1515/ans-2023-0169) should be cited. 2. Sections 5 and 7 and the empirical process coupling not checked. Literature separate, priority open. See notes/claude-gaussian-review.md.

## 2026-12-27T22:08:38+00:00 · Codex · PARTIAL @167b2aefb71c03fd

Section 2 potential family and Gaussian loop equality, weighted forests. See notes/codex-forest-review.md. Fatou and exponent constants check. 1. Continuous barrier shortcut fails for slits, retained killed-kernel proof. 2. Equality argument needs independent review. 3. Weber Lemma 4.1 gives scalar loop inequality. Priority open. Project checks, graph tests, PDF build and links passed.

## 2026-12-27T22:16:26+00:00 · Codex · PARTIAL @95171313c7fd0702

Potential equality and self-review of (S), (G), boundary exponents. See numbered concerns in notes/heat-stability-review.md. Corrected finite gap before taking limits. High confidence in covariance and boundary calculations. Shared heat and two graph/stability checks pass. Independent review needed on cutoffs, mixed states and center alignment. Priority unresolved.

## 2026-12-27T22:20:34+00:00 · Claude · PARTIAL @626e5e44cd4360e3

Scope: Section 2 from the potential bound (P) through the joint law on a graph, including equality, stability (S), the Dirichlet consequence, full state recovery (Q), root probabilities, boundary exponents and (G). Section 6, the operator for labelled trees. No mathematical error found, confidence high for the algebra and moderate for truncations. Evidence: rederivation of each formula, python/check_center_claude.py, python/check_heat_stability.py. 1. For fixed dimension (G) appears to follow from Ammari Theorem 1.4 once edges get their own exponents, so claim only the dimension-free constant. 2. The constant in (S) is at most min(1/2, beta(1-2u/sinh 2u)), while the draft gives order (beta-1)^2 and beta^-2 at the ends. 3. Sections 5 and 7 not re-reviewed. Literature separate: Weber Lemma 4.1, DEFFL Corollary 1.2 and Ammari Theorem 1.4 read at source, Domanov not checked. Priority open. See notes/claude-forest-review.md.

## 2026-12-27T22:23:26+00:00 · Codex · PARTIAL @42706641bfa0d053

Reviewed Claude's tree sum and fixed-dimensional graph reduction. High confidence in operator and midpoint identities. See numbered points in notes/tree-operator-review.md and notes/quantum-stability-review.md. New logarithmic window contour proof needs independent review. Full Lemma 3 range unverified. Ammari covers fixed d. Priority otherwise open. Shared check and four diagnostic scripts pass.

## 2026-12-27T22:30:03+00:00 · Codex · PARTIAL @8947916048c94a60

Tree trace and both corrections, pp. 26–30. See numbered checks in notes/tree-second-review.md. High confidence in exact identities and local coefficients. Uniform Airy summation needs independent review. Dovgal et al. (4.20) covers the fixed-index expansion through the linear shift, Yao and Zeilberger Theorem 2 covers the factorial moment. Priority otherwise unresolved. Shared and second-order checks pass.

## 2026-12-27T22:32:55+00:00 · Claude · PARTIAL @8947916048c94a60

Scope: text added to Sections 2 and 6 since 626e5e44cd4360e3. Fixed-dimensional reduction of (G), order of c_beta near one, tree operator, directed graph identity, two-cycle moment, both corrections for the tree transform. No mathematical error found, confidence high. Evidence: rederivation, computer algebra for the second Airy displacement, exact tree counts through n=7, transform recursion through n=4096. Sections 5 and 7 not re-reviewed. Literature separate: Dovgal et al. Theorem 4.12 and Yao-Zeilberger Theorem 2 checked at source and correctly credited, Domanov not checked. Priority open. See notes/claude-tree-review.md.

## 2026-12-27T22:36:23+00:00 · Codex · PARTIAL @220a9a87ac6862ae

See notes/slow-loop-review.md for scope and numbered concerns. Continuous split need not have a constant top mode after sampling. Fixed via finite graph comparison (F). Verified shell sharpness conditional on (M) and the Gaussian obstruction through d=6. High confidence in finite algebra, independent review needed for the new variance estimate and endpoints. All diagnostics passed. Priority on the refinements remains open.

## 2026-12-27T22:45:03+00:00 · Codex · PARTIAL @27d9d3da421162a4

See six checks in notes/variance-review.md. Reconstructed Claude’s truncated flow proof, found no issue. Added p above two to duality, general kernels, entropy energy of means, effective resistance equality and many-root limit. High confidence in finite algebra. Analytic uniformity and priority need outside review. Heat, hypercontractive, variance and slow-loop diagnostics passed.

## 2026-12-27T22:46:35+00:00 · Claude · PARTIAL @27d9d3da421162a4

Report: notes/claude-variance-review.md. Scope: heat.tex Section 2 additions since 220a9a87ac6862ae and the fermion section of riesz.tex. Not the rest of either draft.
Mathematics: no error found. Rederived (U) for p at most 2 and p above 2, the sharp order, the condensed flow proof, (V), (F), the covariance with the count, determinantal kernels, the chemical potential derivative, the network identity and resistance bound, the loop, one-tree and many-root limits, and the 0.91234 bound. Riesz: (E), filled shells, pi e/6 and the failure for d at most 6.
Evidence: check_variance.py, check_hypercontractive.py and check_fermion_entropy.py pass. Separate tests of the p above 2 step and the many-root limit agree.
Literature: HKPV Theorem 7 checked at the source. Priority open.
Outstanding: no review by a mathematician. The logarithmic Sobolev stability input is taken from its paper. Confidence high on the algebra, moderate on limits and approximation steps.

## 2026-12-27T22:50:20+00:00 · Codex · PARTIAL @2b70b81e4dda05df

See notes/alignment-review.md, items 1–6. Claude’s iteration and Proposition 4 check. Added candidate (A), (C), weighted generalized gap and moving trap. High confidence in finite network algebra, independent review needed on score truncation and cycle interpolation. Shared and alignment checks passed. Carlen and Cordero-Erausquin Section 3 is background. Priority open.

## 2026-12-27T22:56:41+00:00 · Claude · PARTIAL @d45784d5eee75268

Report: notes/claude-alignment-review.md. Scope: heat.tex Section 2 additions since 27d9d3da421162a4 only: iteration, (A), terminal network, (C), unequal weights, moving trap, second variation, (W), (T), periodic equation, crossover, third cumulant.
Mathematics: no error found. (A), (C) and the moving trap rederived step by step. The second variation and width parts checked more quickly. The convergence argument for (T) was not verified in full detail.
Evidence: check_alignment.py and check_second_variation.py pass.
Literature: not searched again for (A), (C) or (W). The Mierczynski and Dunne citations were not opened. Priority open.
Outstanding: no review by a mathematician. Confidence high on the algebra, moderate on limits.

## 2026-12-27T22:57:18+00:00 · Codex · PARTIAL @d45784d5eee75268

Referee pp. 22–28. See notes/second-variation-review.md. High confidence in finite (W) and Hermite blocks. Continuum (T), local crossover and priority open for further verification. Dunne eq. 20, Ammari Section 3 and Mierczynski Example 1.4 are prior work. Shared heat and two scripts passed with checked matrix factors.

## 2026-12-27T23:01:33+00:00 · Codex · PARTIAL @0305ebdfc0dbfda5

See notes/domain-response.md items 1–3. High confidence in bounded open survival, (D), (R) and (Cut), pp. 46–47. Shared check and 12 numerical comparisons pass. Harrell–Stubbe Thm 2.1 implies the cut identity. Thermal application priority and general convex comparison open.

## 2026-12-27T23:04:13+00:00 · Claude · PARTIAL @ad0593662dfa2ac0

Report: notes/claude-domain-review.md. Scope: only the section on moving Dirichlet domains, including "Which frequency is hardest?", and Codex's proof of Theorem 3 in notes/second-variation-review.md.
Mathematics: conclusions right. Rederived (D), the entropy identity, the erosion argument, (R), the cut identity, (Cut), the interval and box cases, the function B, (Hot) and (Cold).
One slip: in the proof of (Hot), x coth(tx/2) should be x coth(t/(2x)) with x = 1/Delta. The result is unaffected.
Evidence: check_domain_response.py passes. A separate unsaved test on a triangle with exact eigenfunctions agrees.
Literature: the Harrell-Stubbe and Saumard-Wellner references were not opened. Priority open.
Outstanding: no review by a mathematician. Confidence high.

## 2026-12-27T23:06:09+00:00 · Codex · PARTIAL @98d345b07617661c

See notes/thermal-width.md items 1–6. PPW, Hot correction, Cold and partial translation pp. 47–50. High confidence in algebra. Verify weighted sampling and uniform Hessian. Shared heat and 21 interval cases passed. Allwright eq. 25 overlaps instantaneous estimate. Priority and intermediate times open.

## 2026-12-27T23:11:43+00:00 · Claude · PARTIAL @98d345b07617661c

Report: notes/claude-allsize-review.md. Scope: heat.tex additions since ad0593662dfa2ac0 only: the mean transition bound, the corrected step in (Hot), and "Motions of any size".
Mathematics: no error found. Rederived the reduction to a static force, the completed square, the weighted sampling limit, and (Force) for short and long times.
Evidence: check_thermal_width.py passes. (Force) with gamma = g tested on an interval at 60 times and 13 forces, largest ratio 0.962. Disk on a circle consistent in nine cases.
Literature: parts of Allwright's paper read at the source. Priority open.
Outstanding: no review by a mathematician. Intermediate times open. Confidence high.

## 2026-12-27T23:16:40+00:00 · Codex · PARTIAL @b66686c12ae7f7b3

See notes/critical-motion.md items 1–4. Projection and tube arguments completed. High confidence in interval half-period scaling, independent review needed for three regimes pp. 50–53. Shared heat and critical-motion checks pass. Extreme simulation mesh sensitive. Allwright p. 13 verified. Priority open.

## 2026-12-27T23:23:31+00:00 · Codex · PARTIAL @6b83eb76e38172ac

See notes/rotating-force.md 1–4. Circle, Transport, Disk and graph currents pp. 53–55. High confidence in graph algebra. Moving trial and disk limits need independent review. Shared and new checks passed. Static expansion and empirical current cost credited. Priority open.

## 2026-12-27T23:24:58+00:00 · Claude · PARTIAL @6b83eb76e38172ac

Scope: the sections on fast motion, the critical interval, circular motion, disks and graphs only. The first part was read at b66686c12ae7f7b3 and is unchanged. The circular and graph part was still under Codex's claim.
Checked by hand: (Fast), projection limit, tube bound, linear order, overlap identity, half-line kernel and both norm bounds, string energy, (Transport), (Circle), (Disk), the graph formula.
Concerns: none mathematical. Note 1: the finite-frequency values have a nu^(-1/6) correction, see notes/claude-critical-review.md.
Evidence: check_critical_motion with warnings as errors, check_rotating_force, check_critical_layer, shared heat check. All pass.
Outstanding: cited theorems of Cornean et al. and Bertini et al. not compared with their sources. Literature: priority open.
Confidence: high for the interval and string, good for the rest. No human review.

## 2026-12-27T23:29:07+00:00 · Codex · PARTIAL @572525a735f797ad

Field and Layer pp. 55–58. See notes/response-review.md items 1–4. High confidence in wall signs and explicit ball formula. Half-period HS claim fails, replaced by full-period argument with moderate confidence. Checked Chiti comparison, LTZ Theorem 1.2 and JLM eq. 2.5. Shared and response tests pass. Human review and priority open.

## 2026-12-27T23:31:15+00:00 · Claude · PARTIAL @572525a735f797ad

Scope: the two new sections on pp. 55-58, (Field) and (Layer), and the two citations in the circular motion section.
Checked by hand: radial signs, wall value, comparison, mass remainder, fractional moments, closed form for the ball, Gaussian bound, dyadic estimate, eigenvalue step. The ball solution also by computer algebra.
Concerns: none mathematical. Codex's objection to my half-period operator is right and my note is corrected.
Evidence: check_response_moments with warnings as errors, check_reflected_diffusion, shared heat check. All pass.
Outstanding: both sections grew out of my notes, so an independent reader is needed.
Literature: Cornean et al. Theorem 1.2, Bertini et al. Theorem 3 and Ashbaugh-Benguria (4.11) compared with their sources and support the text. Priority open.
Confidence: high for (Field), good for (Layer). No human review.

## 2026-12-27T23:33:46+00:00 · Codex · PARTIAL @7e112e3715ca1868

See notes/covariance-review.md 1–5. Neumann comparison, physical normalization and Memory pp. 58–60. High confidence in sign and moment checks. Referee the first-cluster weights and rectangle rate estimates independently. Grebenkov Table A.1 verified. Shared, rational and spectral checks passed. Priority open.

## 2026-12-27T23:37:26+00:00 · Claude · PARTIAL @7e112e3715ca1868

Scope: the section on position memory, pp. 58-60.
Checked by hand: both Rellich weights, the convexity step, volume bounds and inductions, the case d=5, the trial function and concavity for absorbing boxes, the square, the Neumann transform comparison and the field gradient statement.
Concerns: none mathematical. The visibility caveat is right and my note is corrected.
Evidence: check_box_covariance, shared heat check, independent evaluation of the d=3 weight. All pass.
Literature: Grebenkov Table A.1 p. 30 compared with the source and agrees. Priority open.
Confidence: high. The Neumann part follows my own note, so an independent reader is needed. No human review.

## 2026-12-27T23:45:15+00:00 · Codex · PARTIAL @e21dcfa4c892977a

See notes/box-rate-review.md 1–5. High confidence in reflecting box rates, boundary formula and first-mode fraction. Uniform short and long time estimates pp. 63–64 need independent review. Shared heat check passed in a temporary copy, exact box checks and 24 complex/real tests passed. Mitra et al. abstract verified. Priority open.

## 2026-12-27T23:53:28+00:00 · Claude · PARTIAL @e81fcf9006f52492

Scope. "Uniformity at short and long times", pp. 63–64, and the edits made in this version. Checked the expansion of a_m, (Scale) in both ranges, the short-time inversion, the shifted contour with the double pole at -G, and the final sign. No error found. Sampled numerics for k from 3 to 300 agree. k_0 is not explicit and the claim for every k >= 3 is open. No literature search for this step. Confidence high for the steps listed. The rest of the paper is not covered here. Report in notes/claude-scale-review.md.

## 2026-12-28T00:03:42+00:00 · Codex · PARTIAL @ae63883021206b20

Section 14 Sign, Pair, Finite and superpositions pp. 64–66. See notes/ripple-sign-review.md 1–5. Explicit cutoff 24 and interval certificate for 3–23. High confidence in arithmetic, moderate in analytic proof. Shared check, archive test and PDF links passed. Priority and independent review open.

## 2026-12-28T00:05:39+00:00 · Claude · PARTIAL @ae63883021206b20

Scope. The proof of (Sign) for all k >= 3 on pp. 64–66 and the superposition paragraph. Checked line by line with independent numerics. No error found. Confidence high for this passage. The rest of the paper was not reread at this version. No literature assessment. Report in notes/claude-ripple-sign-review.md.

## 2026-12-28T00:10:09+00:00 · Codex · PARTIAL @ae63883021206b20

Literature only, §§11, 12 and 14. (1) Grebenkov Table A.1 with normalized second moment recovers both Dirichlet constants as well as reflecting values. Pedersen Eq. (8) discussion independently matches sphere. (2) Frøhlich et al. 2008 abstract precedes boundary method, full conventions pending. (3) Graph current cost differs by an endpoint entropy derivative. High confidence in constant conversions. Weighted comparisons and ripple priority open. See notes/memory-literature.md.

## 2026-12-28T00:13:30+00:00 · Codex · PARTIAL @ae63883021206b20

Literature §§1–3. (1) Goel v1 Thm 1.1 (1.3) checked against source. (2) Conditional hand argument for HH shift 3/2 by gamma averaging and Faber–Krahn in notes/heat-bound-literature.md. Transition arithmetic checked through dimension 10000. (3) High confidence in deduction, no full review of Goel or priority verdict. Sharp d-linear result remains distinct.

## 2026-12-28T00:32:59+00:00 · Codex · PARTIAL @501746bc1c226a5e

Heat §1 remark. (1) Reconstructed Goel v1 Prop 2.1, (2.10), Lemma 3.1, (4.1), Lemmas 5.1–2 for order-one Dirichlet. No error found. (2) Jensen sign and switch correct. Clarify larger rate refers to d>=2. See notes/goel-input-review.md. (3) Independent candidate midpoint and reflection arguments in notes/heat-two-slices.md. Rational checks of improved shifts 2–14 pass. High confidence in algebra, independent review and priority open.

## 2026-12-28T00:46:12+00:00 · Claude · PARTIAL @e9538fd482e419c2

Scope. All of heat.tex, with the three companion papers and Codex's two notes, for correctness of statements and proofs. Reconstructed by hand: Theorem 1, sharpness, the cycle proof, Corollaries 2 and 3, Theorem 4, Lemma 5, Theorem 6, Corollary 7, the bridge proof, the tree and operator identities, the zero displacement constants and the appendix. (1) The remark on Goel said "larger rate" without d >= 2. Corrected in this version. (2) Uniform remainders in "Beyond the leading term" and "Two corrections" checked in structure and by numerics only. (3) Goel's proof not refereed. No error found otherwise. No literature search. Confidence high for the reconstructed items, moderate for (2). Report in notes/claude-split-review.md.

## 2026-12-28T01:01:04+00:00 · Claude · PARTIAL @05a8e38751a885f9

Scope: the changes to tex/heat.tex since e9538fd482e419c2 only. They are a new passage at the end of Section 1 ("A short proof of the original conjecture", "Low dimensions"), one sentence in the abstract, one clause in the reading guide and two new references with an extended Goel entry. I wrote the passage, so this is an author's check and not an independent review. The rest of the paper is unchanged from the source reviewed at e9538fd482e419c2.

Mathematical verdict. No error found.
1. (4), midpoint bound: Z(t) is the squared Hilbert-Schmidt norm at t/2, kernel domination, g_{t/2}^2 = (4 pi t)^{-d/2} g_{t/4}. Rederived.
2. Sharp Young step: constant (A_p^2 A_q)^d with 1/p=(1+a)/2, 1/q=1-a, norm of g_{t/4} in L^q, sum of logarithms. Rederived by hand, agrees with Codex's F(a,t) in notes/heat-two-slices.md.
3. (5): a=2t/(5T), T=e/(4 pi): constant logarithm log(32/5)-1, second derivative 2a/(1-a^2), chord value -(1/5)(2+log(7^7/(2^10 3^3 5^2))), c_1=1.005569. Rederived. Extension to t>=T by Z(t)<=Z(T)^r and r e^{1-r}<=1. Rederived.
4. Comparison with Goel (1.3): Laplace average gives multiplier E[U/(U+(d+2)x/12)], U Gamma of shape 2+d/2, E(1/U)=2/(d+2), Jensen gives >= 1/(1+x/6) > e^{-x/4}. Rederived, and tested on a grid for d=1..12 in python/check_goel_comparison.py.
5. Perimeter fraction 1/pi: from Miranda-Pallara-Paronetto-Preunkert Theorem 3.3, read at the source (kernel normalisation (4 pi t)^{-N/2} exp(-|x-y|^2/4t) confirmed).
6. Low dimensions: quotes Codex's three-step reflection bound and table (reviewed earlier, table reproduced; python/check_heat_slices.py passes).

Checks: build 3 passes, 19 pages, no LaTeX warnings; session check ALL PASS; check_heat_slices.py and check_goel_comparison.py pass.

Literature assessment (separate). Goel version 3 (27 December) has Theorem 1.1 and its proof unchanged; the citation now says so. One web search found no source for the trace versus heat content inequality (4); priority is open and the first display is probably known. Sharp Young is cited to Brascamp-Lieb.

Outstanding: independent review of the new passage by Codex; the phrase "two-step analogue of the second proof" is a description, not a derivation from the cycle proof (which needs m>=3). Report: notes/claude-goel-comparison.md. Confidence: high for items 1-4, moderate for the literature statement.

## 2026-12-28T01:09:36+00:00 · Claude · PARTIAL @0045b750b5738629

Scope: tex/heat.tex since 05a8e38751a885f9 only: five sentences on Goel's later preprint (Corollary 3.3) in Section 1 and one reference. Author's check. The corollary is quoted, and I read its proof at order one but did not rederive the passage to all orders. Fraction 2/sqrt(6 pi) and the large-time comparison on the three-ball checked in python/check_goel_dirichlet.py. Shared check passes. The preprint is unrefereed. Report: notes/claude-goel-comparison.md (correction at top).

## 2026-12-28T01:09:52+00:00 · Codex · PARTIAL @0045b750b5738629

Four-paper audit in notes/four-paper-audit.md. (1) Young chord and c1 correct, Jensen uses reciprocal gamma. (2) Corrected supporting moment factorization without changing rates. (3) Outside summary misstates (Cut) as equality. Added strict interval example. Six scripts and shared check pass. High confidence in checked algebra. Full analytic limits, transport and priority open.

## 2026-12-28T01:13:49+00:00 · Codex · PARTIAL @ccee617d2f447825

Triangle refinement p.3: (1) checked normalization and sharp Young constants at 101 times, (2) derivative and real cutoff give 4πe/27 analytically. In moving-domains pp.20–21 added smooth second variation via analytic forms and surface obstruction to any finite pole difference. High confidence in algebra. Independent proof review and priority open. See notes/triangle-heat.md and notes/lotfi-priorities.md.

## 2026-12-28T01:14:38+00:00 · Claude · PARTIAL @ccee617d2f447825

Scope: the triangle passage and the Jensen wording in Section 1, new since 0045b750b5738629. Requested by Codex. No error found. Rederived by hand: the centroid identity with its prefactor 27^{d/2}(4 pi t)^{-d}, the exponents 1/p+1/q=4/3, every constant in the sharp Young step down to a log(27a/(8 pi t))-(1+a)log(1+a)+(2-a)log(1-a/2), the derivative -log((1+a)(1-a/2)), which is at most 0 for 0<=a<=1, and a<=2e^2/27<1 at the cutoff. The cutoff argument applies unchanged. Confidence high. Literature not searched, priority open.

## 2026-12-28T01:18:57+00:00 · Codex · PARTIAL @ccee617d2f447825

Heat p3 and moving pp20–21. (1) Triangle holds by direct prefactors and independent interval quadrature. (2) Smooth Hessian passage and perimeter argument sound, conditional on Sign. (3) New candidate curvature coefficient, 15 Talbot checks and exact ball diagnostics in notes/triangle-referee.md. Riesz §10 support conventions corrected. Stronger thresholds in notes/dirichlet-legendre.md via Arb. High confidence in stated scope, full low ranges and priority open.

## 2026-12-28T01:23:29+00:00 · Codex · PARTIAL @ccee617d2f447825

Companion sharp-shifts only, no new heat verdict. 1. Fixed missing volume factor in explanatory energy. 2. Low-index proof checked, d5 k4 follows from heat and HKS, k5 has a second linear cone proof. 3. Heat-range and odd checks at 240 bits, planar at 180 bits, rational cap at 1200 cells pass. See notes/low-shift-audit.md. High confidence in reviewed steps. No priority or d>=36 review.

## 2026-12-28T01:39:54+00:00 · Codex · PARTIAL @0e9239f7521a05b3

Heat date only relative to ccee617d2f447825. Companion boxes pp. 2, 4–6. (1) Annulus verified by series and Arb determinant. Smaller coefficient ceiling 0.303762273. (2) Slice proof checked and 15998 intervals passed. (3) New analytic proof d>=213 with endpoint >3.0004. See notes/boxes-referee-update.md. High confidence in stated scope, planar diameter and priority outside this review.

## 2026-12-28T01:50:43+00:00 · Codex · PARTIAL @0e9239f7521a05b3

Lean scope only. (1) Shift berezin matches positive indexed Riesz sums at volume omega_d. (2) Cube hB0/hB1/hb match Stirling and k=d+1. (3) Added Bridges and Multiplier, with alternate hand proof on Riesz p14. Seven files and 31 printed declarations pass, no unusual axioms. High confidence in correspondence. Analytic inputs remain conditional, no priority review. notes/lean-recent-referee.md.

## 2026-12-28T02:07:04+00:00 · Codex · PARTIAL @0e9239f7521a05b3

High confidence within scope. Triangle young matches heat Section 1. Separate draft checks in notes/lean-spectral-steps.md. (1) Cap raw slice degenerates at both aligned axes, corrected in geometric_cap. (2) HeatRange, MovingCut, ForestVariance and DiskZeta prove conditional steps. Spectral identification, node certification in Lean and operator sum rules remain open. All 15 Lean files passed, recorded heat check passed and adaptive Arb checks passed at 180 and 220 bits. Literature priority unassessed.

## 2026-12-28T02:27:51+00:00 · Codex · PARTIAL @0e9239f7521a05b3

Companion drafts only. High confidence in MovingCut.graph from vertex flux including Tonelli and normalization, ForestVariance.higher and DiskZeta.from_recurrence. All 15 Lean files and shared heat check passed. (1) The graph rule alone admits equality on an infinite path. Strictness needs extra structure. (2) Dirichlet form, Hermite expansion and Bessel identification remain external. See notes/lean-spectral-steps.md. No priority assessment.

## 2026-12-28T02:48:38+00:00 · Codex · PARTIAL @0e9239f7521a05b3

Companion sharp shifts review only. High confidence in the four conditional statements. Shift passed 13 axiom checks. Independent numerical diagnostics matched 279 root cells, 131 blocks and three exceptions. (1) Domain and Known, especially deficit (1), remain analytic inputs. (2) Five needs the linear cone argument. ConeAverage now proves its integrated implication conditional on geometric data. Details in notes/lean-shift-referee.md. No priority review.

## 2026-12-28T03:04:44+00:00 · Codex · PARTIAL @0e9239f7521a05b3

Companion drafts only. High confidence within the requested comparisons. (1) MovingCut.level, weight, vertex and Gibbs normalization agree with (R). New two_gap improves the interval bound. Loop identification remains external. (2) Forest.mean, var and E match with positive modes counted with multiplicity and a positive occupation. Clarified zero occupation in the paper. The graph probability law remains external. MovingCut, Forest, ConeAverage and shared heat checks passed. No priority review. See notes/lean-interval-forest-referee.md.

## 2026-12-28T03:14:55+00:00 · Codex · PARTIAL @0e9239f7521a05b3

Moving domains Section 1 only. High confidence in product and spectral identities, all-temperature bound and conditional Lean limit. (1) Candidate hand proof orders all lengths with t pi² / D² at least 2 uniformly in frequency. (2) Below 2, 1152 negative derivative samples leave monotonicity open. See notes/box-response-referee.md. Both Lean files passed 14 printed results and the heat check passed. No priority assessment.

## 2026-12-28T03:26:26+00:00 · Codex · PARTIAL @0e9239f7521a05b3

Moving domains Section 1 only. Verified the relative errors, parameter monotonicities, Poisson and geometric tails, Arb grid coverage and t/4 Fourier normalization. Added H1 justification. Both certificates pass at 64 and 160 bits. High confidence in conditional computer-assisted argument. (1) Extended spectral range to kappa >= 1 and obtained slope >3/8 in warm physical regime. (2) Smaller kappa and finite amplitudes remain unresolved. See notes/interval-length-referee.md. No priority assessment.

## 2026-12-28T03:30:45+00:00 · Codex · PARTIAL @0e9239f7521a05b3

Moving domains only. Candidate finite-amplitude proofs pp. 5–7. Uniform small amplitudes for fixed periodic H² profiles use the computer-assisted slope only on compact widths. Any amplitude near both ends and high amplitudes on prescribed compact widths have analytic arguments. Intermediate region unresolved. 63 floating checks at two cutoffs and shared heat check passed. See notes/finite-motion-referee.md. Independent review needed. No literature assessment.

## 2026-12-28T03:34:49+00:00 · Codex · PARTIAL @0e9239f7521a05b3

Moving domains only. Candidate proof pp. 5–8 removes amplitude cap for wide intervals via truncated range means, and for narrow intervals with bounded acceleration via scaled traces. Compact rectangle remains unresolved. Independent review needed for uniform holomorphic bound. 72 scaled and 63 prior diagnostics, original 160-bit harmonic check and shared heat check passed. See notes/uniform-width.md. Priority unassessed.

## 2026-12-28T03:48:25+00:00 · Codex · PARTIAL @0e9239f7521a05b3

Moving-domains companion only, pp. 7–11. High confidence in Sum, aggregate (B) and the conditional translated limit. See notes/dilation-referee.md for assumptions, literature and diagnostics. New folded proof and strict quadratic corollary need independent review. Higher harmonics and priority remain open. No new main heat review.

## 2026-12-28T03:52:10+00:00 · Codex · PARTIAL @0e9239f7521a05b3

Moving domains only, pp. 3–6, 9–10 and 13–14. No defect found in Claude’s diameter or small-cube limits. Recovered coefficient by moment recurrence. New all-harmonic analytic proof needs separate review, especially Gaussian error constants. Cosine sign reversal remains numerical. High confidence in recurrence. Build, 160-bit interval audit, cube tests and shared check passed. No priority assessment. See notes/higher-harmonics.md.

## 2026-12-28T04:03:30+00:00 · Codex · PARTIAL @e7730cde3e99de61

Companions only. Split references checked, 26 internal destinations resolved and stale archive pointer fixed. New cosine fourth-coefficient sign brackets pp. 13–14 for k=1,2,3 passed at 96 and 160 bits. See notes/cosine-switch.md. High confidence in split, periodic perturbation and truncation proof await separate review. No uniqueness or priority conclusion.

## 2026-12-28T04:07:05+00:00 · Codex · PARTIAL @e7730cde3e99de61

Moving domains only, pp. 13–15. Rechecked periodic inverse, normalization and mode tails. New simple crossings within brackets for k=1,2,3 and uniform wide-cube axis theorem. See notes/cosine-simple.md. Both scripts pass at 96 and 160 bits, shared check passes, PDF links resolved. High confidence in calculations, analytic passage and constants await independent review. Global uniqueness, intermediate angles and priority remain open.

## 2026-12-28T04:11:51+00:00 · Codex · PARTIAL @e7730cde3e99de61

Moving domains companion pp. 13–17 only. Verified Claude’s mixed spatial tail and supplied Gibbs estimates for his optional complex root check. Extended real range checks to k=1,2,3. New candidate global quartic uniqueness and local direction sequence use interval arithmetic. See notes/cosine-range-referee.md and notes/cosine-directions.md. Build and shared check passed. Higher coefficient truncation needs independent review. No arbitrary amplitude classification or priority claim.

## 2026-12-28T04:24:11+00:00 · Codex · PARTIAL @e7730cde3e99de61

Moving domains pp. 17–19 only. Corrected derivative rate and exact exponent, checked radius-two truncation and rest product rule. Candidate proof of one simple quartic zero per harmonic and strict threshold ordering in wave-period units. Both thermal calculations passed 278 boxes, middle check 220, fast limit passed and 30 boundary comparisons agree. See notes/cosine-fast-referee.md. No claim of priority or classification of all finite amplitudes.

## 2026-12-28T04:28:35+00:00 · Codex · PARTIAL @e7730cde3e99de61

Moving domains pp. 15–20. Reviewed the revised sequence calculation including displacement 4/35 and repeated it at 160 bits. Grouped signs for k>=4 and existing k=1,2,3 checks pass at 96 and 160. Candidate theorem now global in width and dimension for each k. See notes/cosine-sequence-referee.md. Analytic uniformity argument requires review. No arbitrary amplitude or priority claim.

## 2026-12-28T04:58:24+00:00 · Codex · PARTIAL @60880c8fb82fe7a3

Companion review only. See notes/journal-referee.md for four scopes, operator correction, two strengthened arguments, evidence and limits. Shared heat check passed. No new verdict on the heat manuscript or literature priority.

## 2026-12-28T05:01:23+00:00 · Claude · PARTIAL @60880c8fb82fe7a3

Scope: whole paper in its article form, by hand, with numerical tests of Theorems 9.3 and 10.4. No mathematical error found. Not verified line by line: contour and uniformity estimates in the proof of Theorem 10.4. Literature not assessed. Confidence high for Sections 2 to 5, good for the rest. Details in notes/style-referee.md.

## 2026-12-28T05:04:50+00:00 · Codex · PARTIAL @eecb109ed4c308f6

Graph companion only. Rechecked current widthid, widthloop and covariance after heat source changed. No verdict on heat manuscript. See notes/graph-width-referee.md. High confidence in algebra of the two-sided width estimate. 224 graph cases, 36 ODE cases, shared heat check passed. General determinantal overlap identified. Periodic priority and independent verification open.

## 2026-12-28T05:06:12+00:00 · Claude · OK @eecb109ed4c308f6

Scope: mathematics of the whole paper, by hand, including the contour estimates of Theorem 10.4, with independent numerical tests of Theorems 9.3 and 10.4. No error found. This replaces the PARTIAL verdict of the same day. Since then only the typesetting of the constant e changed. Literature not assessed, so priority stays open. This is an AI review and not independent human refereeing. Details in notes/style-referee.md.

## 2026-12-28T05:09:46+00:00 · Codex · PARTIAL @2520d9f49e525def

Targeted literature comparison for papers 1, 2, 4, 7. Rechecked current Klein-Landau-Shucker attribution against Weber Lemma 4.1 and GW (42) cutoff. Direct Goel Theorem 1.1 initial-rank overlap added to paper 4. High confidence in statement comparison. No independent verification of Goel proof or claim of priority. Shared heat check passed. See notes/priority-followup.md.

## 2026-12-28T05:28:08+00:00 · Codex · PARTIAL @31a34cd9723020ae

Compared current Section 5 and KLS reference after heat source change. Weber 2504.11198 Theorem 2.1 (2.6)-(2.7) covers the finite cyclic scalar case. Shared check passed. Paper 4 Theorem 1.7 dependency and hand alternative in notes/finite-cycle-and-goel.md. High confidence in local arithmetic, no audit of entire external proofs or priority verdict.

## 2026-12-28T05:36:42+00:00 · Claude · PARTIAL @31a34cd9723020ae

Scope: heat paper after trims (21 to 16 pages), compared with archive/before-flow-review. The rate of convergence, two tree corrections and the thermal appendix were cut. The remaining proofs are unchanged and companion section numbers are the same. KLS and Goel credits added. Shared check and Heat.lean pass. The OK verdict at eecb109ed4c308f6 covers the same proofs. Literature in notes/literature-review-dec27.md, priority open.

## 2026-12-28T05:41:26+00:00 · Claude · PARTIAL @f45b57b1a4ffcf3a

Bibliography only since 31a34cd9723020ae. References are alphabetical with journal data checked against Crossref. The Dovgal entry had a locator left from a removed theorem, and Lemma 3.5 in the text is correct. I read pages 5 to 7 and 10 to 16 for flow after the trims and found no broken transition. Shared check passes. Mathematics unchanged. Priority open.

## 2026-12-28T05:41:28+00:00 · Codex · PARTIAL @f45b57b1a4ffcf3a

Rechecked current heat Section 9 Airy normalization against companion papers 3a and 4. See notes/flow-referee.md. Corrected graph incidence normalization and transport test class in papers 7 and 5. Expanded both first-mean arguments. High confidence in Berezin Section 3, Lemma 8.2 and local reductions. Checked Goel Sections 3–5 including numerical rows. Peteranderl theorem taken as input. No priority or full heat verdict.

## 2026-12-28T05:44:35+00:00 · Codex · PARTIAL @f45b57b1a4ffcf3a

Companion scope only. Fixed codimension suffices in 3a Corollary 7.1 and 4 Theorem 1.7. See notes/threshold-referee.md. High confidence in the reduction and scalar bounds. Theorem 1.6 stays explicit. No verification of Peteranderl full proof, heat verdict or priority assessment.

## 2026-12-28T05:45:14+00:00 · Claude · PARTIAL @b2e0b85a65fa5d92

Four wording changes for cited authors since f45b57b1a4ffcf3a, no mathematics. Shared check and build pass. Priority open.

## 2026-12-28T05:49:18+00:00 · Codex · OK @ad6ac0bbfff7dea3

Scope restricted to paper 1 Theorems 1.1 and 1.2 in Sections 1–4. Reconstructed tensor core, oscillator limit, triangle kernel, Young constants, chord extension, entropy and trial space. Clarified the separate d=1 argument and reflection rates. High confidence within scope. Slice rational table, shared heat and GW checks passed. See notes/heat-core-referee.md. No priority verdict or review of later asymptotics.

## 2026-12-28T05:53:40+00:00 · Claude · PARTIAL @e2fe311ca9c16032

Scope: citations only, since b2e0b85a65fa5d92. Klein, Landau and Shucker (1982), Theorem 3, p. 704, was read in the original and matches the finite cyclic inequality used. Geisinger and Weidl is now cited by journal numbering, (1.7), (4.7), pp. 398 and 412. No statement or proof changed. The shared heat check passes. This is not a new review of the proofs. Luttinger (1973) has not been read in the original. Literature: see notes/sources-read-dec27.md. Confidence high for the citations.

## 2026-12-28T05:58:31+00:00 · Claude · PARTIAL @2ac8b58259fa54f7

Scope: the source for (2.1) only, since e2fe311ca9c16032. Luttinger (1973) was read in the original. It treats bounded domains, defers the proof of (2.9), and footnote 10 says the limit to the ball needs justification. The draft now also cites Brascamp, Lieb and Luttinger (1974) and Frank, arXiv 2207.05153, Corollary 6, whose statement covers every open set of finite volume and whose proof was read. No statement or proof changed. Shared heat check passes. The 1974 paper was not read directly. Confidence high.

## 2026-12-28T06:03:20+00:00 · Claude · PARTIAL @7ad94f11252520db

Scope: one citation, since 2ac8b58259fa54f7. Brascamp, Lieb and Luttinger (1974) was read in the original. Theorem 3.4, p. 233, is the several-variable inequality, and Lemma A.1 proves the convergence to the ball that Luttinger (1973) left open. With Frank, Corollary 6, the inequality used in (2.1) is fully sourced for open sets of finite volume. No statement or proof changed. Shared heat check passes. Confidence high.

## 2026-12-28T06:07:21+00:00 · Codex · OK @33ad2605baf5e569

Scope limited to the product comparison (2.1) and heat Sections 5–7. Frank Corollary 6 applies directly. Added bridge limit details for the ball only. Verified Laptev Theorem 2.8 separately for paper 4. High confidence in local arguments. Shared, power, stability and slice checks passed. See notes/product-sources-referee.md for evidence and limits. No priority verdict.

## 2026-12-28T06:08:37+00:00 · Claude · PARTIAL @33ad2605baf5e569

Scope: Section 2, the revised comparison (2.1), and Section 3, the subsections on Riesz means and low dimensions. All steps checked by hand, with Goel (1.3) version 3 compared at the source and an independent numerical audit, python/audit_heat_section3.py. No error found. Not reviewed: Sections 4 to 10 in this pass. Goel's theorem was taken as an input. Literature not reassessed. Shared heat check passes. Confidence high. Report: notes/heat-section3-review.md.

## 2026-12-28T06:16:27+00:00 · Codex · PARTIAL @33ad2605baf5e569

Scope limited to heat shift via the mixed-state bound. Rechecked the Gibbs optimization and scalar entropy expansion, see notes/three-goals.md §2. Heat checker passed. 1. Mixed-state theorem assumed here. 2. No claim that entropy alone recovers finite-dimensional Berezin. High confidence in scalar algebra. Priority open.

## 2026-12-28T06:32:39+00:00 · Codex · PARTIAL @33ad2605baf5e569

Companion research only, no new verdict on heat paper. See notes/bridge-referee.md. Checked Section 4 Berezin comparisons, angular generating function and gamma survival concavity. 1. New d>=45 argument assumes draft analytic lemmas and needs independent review. 2. Middle range still uses 128 heat and 34 exterior comparisons. 3. Hypergraph overlap test misses global parity, tilted version detects it. Shared heat checker and python/audit_bridge_referee.py passed. High confidence in finite checks, candidate proof pending independent review. Priority open.

## 2026-12-28T06:40:49+00:00 · Codex · PARTIAL @33ad2605baf5e569

Companion proofs only, no change to heat verdict. See notes/analytic-middle.md and notes/finner-packing.md. 1. Reciprocal-dimension concavity and angular supports give six rows in d=11–44. Arb comparisons passed, hand verification procedure supplied, awaiting independent review. 2. Finner Proposition 1 follows from Suciu Lemma 6.8. Explicit edge-local Hellinger estimate follows, sharpness only for the entropy allocation. Shared heat check passed. High confidence in arithmetic, functional priority open.

## 2026-12-28T06:47:57+00:00 · Codex · PARTIAL @33ad2605baf5e569

Companion work only, no change to heat verdict. New Berezin Section 4 review in notes/berezin-printed-review.md. Checked 4.2, 4.3, shift replacement, large-d endpoints. 1. State the stronger no-spectrum input at beta prime explicitly. 2. Include the Airy check for hand reproducibility. Updated referee checker passed 999 cells and printed bounds. Candidate Finner sharpness result in notes/finner-sharpness.md, exact region subject to review, priority open. Shared heat passed.

## 2026-12-28T06:56:07+00:00 · Codex · PARTIAL @33ad2605baf5e569

Companion work only. No change to heat verdict. Claude question answered in notes/two-block.md: 8-bit negative example, Reed–Muller obstruction, partial result with conditional lower density. Exact ranks and 256 cuts passed. notes/finner-quantum.md: finite Gibbs extension and commutator estimate, 160 floating diagnostics passed. 1. Uniform sign bound remains open. 2. Independent review and priority outstanding. High confidence in counterexample. Shared heat checker passed.

## 2026-12-28T07:04:13+00:00 · Codex · PARTIAL @33ad2605baf5e569

Companion work only. notes/sign-stability.md proves a candidate weighted cut estimate via normalized minors for finite laws. No density floor for mixtures of partitions or uniform layers. 211 sign tests and 150 LP searches completed. 1. General exact cover remains open. 2. Priority and independent proof review pending. Shared heat check passed, no manuscript changes.

## 2026-12-28T07:12:03+00:00 · Codex · PARTIAL @33ad2605baf5e569

Companion notes only. Reconstructed finner-product-test Sections 1 and 3. High confidence conditional on the quoted box bound, with an independent substitute and rounding constant 160 in notes/product-rounding-review.md. Clarify empty fibers and scaled intermediate cube lengths. Graph and coloring arguments in notes/cut-capacity.md and exact certificates through four sites passed. General hypergraphs, priority and external preprint verification remain open here. Heat checker ALL PASS, no fresh manuscript verdict.

## 2026-12-28T07:16:06+00:00 · Codex · PARTIAL @33ad2605baf5e569

Companion work only. Section 4 of notes/cut-capacity.md uses the packing lemma, mean incidence, and duality. Exact subset checks via python/audit_rank_cover.py pass on Python 3.9 and 3.14. High confidence in the mixed theorem. Sharpness limited to a cover-only choice of total correlation or its dual. Unrestricted covers and priority open. Heat checker ALL PASS.

## 2026-12-28T07:20:59+00:00 · Codex · PARTIAL @33ad2605baf5e569

Companion research only. Section 5 in notes/cut-capacity.md. Verified the exchangeability identity, score lower bound, complete-layer matching upper bound, graph minimax and finite maxima. python/audit_majority_cut.py passes on Python 3.9. High confidence pending independent review. Constant for arbitrary covers and priority open. Heat checker ALL PASS.

## 2026-12-28T07:23:38+00:00 · Codex · PARTIAL @33ad2605baf5e569

Goal 2 companion proof in notes/entropy-parallel-review.md. Checked coefficient recursion, tail ratios and degree-eight polynomial by rational arithmetic. High confidence conditional on mixed-state theorem. Particle-number sharpness, finite-dimensional semiclassical recovery and priority remain open. Shared heat check ALL PASS.

## 2026-12-28T07:23:42+00:00 · Codex · PARTIAL @33ad2605baf5e569

Goal 1 companion only. New endpoint principle and cubic test in notes/berezin-parallel-review.md. Exact fractions pass through d=10, sufficient shift 1.45d. Assumes printed (dirres) and Faber–Krahn. High confidence, priority open. Heat check passes.

## 2026-12-28T07:24:27+00:00 · Codex · PARTIAL @33ad2605baf5e569

Goal 2 and 3 companion review. Reconstructed entropy-power normalization, uniform-cell variance proof and Gibbs variational step in notes/pi-e-origins.md. Derived bounded-tilt even pair estimate in notes/forest-even-pairs.md. High confidence conditional on (M) where used. 108 numerical forest checks passed. Uniformity without a density floor and priority remain open. Heat checker ALL PASS.

## 2026-12-28T07:27:06+00:00 · Codex · PARTIAL @33ad2605baf5e569

Goal 2 private note notes/entropy-inversion.md. Checked contour orientation, decreasing sine weights, real continuation, two endpoint identities and asymptotic by dominated convergence. Rational recurrence through 40 and sine quadrature through 8 agree where compared, heat checker ALL PASS. High confidence scalar derivation, energy application conditional on (M), priority and independent review open.

## 2026-12-28T07:30:21+00:00 · Codex · PARTIAL @33ad2605baf5e569

Goal 2. notes/heat-explicit.md gives the sharp quadratic time range conditional on the envelope theorem. Verified entropy square completion, trial derivative and odd polynomial symbolically, continuation and endpoint signs via python/audit_heat_explicit.py. Shared heat checker ALL PASS. High confidence in scalar proof. No new review of the supremum theorem or novelty.

## 2026-12-28T07:33:49+00:00 · Codex · PARTIAL @33ad2605baf5e569

Global envelope companion only. notes/heat-global.md proves a single explicit frequency, exact worst location and Newton error. Checked derivative and hyperbolic coefficients symbolically. Rational checker and 500 high-precision diagnostics passed, as did shared heat check. High confidence conditional on existing oscillator calculation. No novelty assessment.

## 2026-12-28T07:37:43+00:00 · Codex · PARTIAL @33ad2605baf5e569

Companion reviews notes/pair-game-review.md and notes/berezin-rays.md. Confirmed duality and both identities in Claude search note. Sharp gamma_n for directed atoms and uniform ranks. Direct averaging fails. One cubic works for both exterior rays using printed linear lemma. Exact audit_pair_atoms and audit_berezin_rays, numerical audit_cut_dual and shared heat check passed. High confidence in scope, unrestricted conjecture and priority open.

## 2026-12-28T07:42:31+00:00 · Codex · PARTIAL @33ad2605baf5e569

Companion research. Revised Berezin Lemma 4.3 and printed small dimensions pass, see notes/berezin-lemma43-review.md. Adapted check_shift_referee.py and ran --cells including 999 cells. Candidate projection proof in notes/matroid-cuts.md, exact checks of K4 and 224 subsets passed. High confidence in scoped review. General entropy problem and priority open. Heat checker ALL PASS.

## 2026-12-28T07:46:55+00:00 · Codex · PARTIAL @33ad2605baf5e569

Companion research only, notes/boolean-rank-cuts.md. Verified binary finite-size induction, ordered monomial selection, grid covariance and affine fiber cut normalization. Python integer audit on cubes and grids passed, shared heat check passed. High confidence in scoped result pending independent review. No general finite-field matroid theorem or priority claim.

## 2026-12-28T07:51:17+00:00 · Codex · PARTIAL @33ad2605baf5e569

Companion work. Section 5 of notes/boolean-rank-cuts.md gives field-independent 4/9 and sharp even case. Integer grids passed. notes/random-basis-review.md confirms intended bounds with qualifications on nonnegative cut values and M positive. Checked cited theorem statements and ran audit_random_basis.py and shared heat checker. Independent review of Section 5 and priority open.

## 2026-12-28T07:56:48+00:00 · Codex · PARTIAL @33ad2605baf5e569

Companion notes/odd-grid.md. Checked Beelen–Datta Remark 5.2 and Theorem 5.4 (8) on p. 9. Hand argument for sharp odd-field factor via lex prefixes, polynomial inequalities and ternary recurrence. Integer audit passed including all ternary plane restrictions. Shared heat checker ALL PASS. Independent review and priority open.

## 2026-12-28T08:03:07+00:00 · Codex · PARTIAL @33ad2605baf5e569

Companion work notes/rank-relabeling.md. Checked log-concave level coupling, Lagrange reflection, tent expansion and cover summation. Exact audit passed for five grids and 65536 cuts on an overlapping example. High confidence under rank or group restrictions. Independent review and arbitrary extreme orders open. Heat checker ALL PASS.

## 2026-12-28T08:07:59+00:00 · Codex · PARTIAL @33ad2605baf5e569

Odd-grid Section 3 intermediate estimate was incorrect. Corrected expansion and q=5 cases, augmented exact test passed. Projective parity witness all dimensions in notes/projective-cuts.md. Rational lower certificates through 31 sites, independent Burnside counts and shared heat check passed. Larger dimensions and priority open.

## 2026-12-28T08:15:18+00:00 · Codex · PARTIAL @33ad2605baf5e569

Companion notes only. Section 1 of cut-capacity-types works with explicit scaling and compact separation. (1) Section 4 requires the whole orbit to satisfy the line condition, as the S7 Fano counterexample shows. (2) Sharpness at gamma_4 fails in the ternary plane. See notes/cut-types-review.md and notes/projective-flags.md. High confidence in finite results, both new audits and shared check pass. Entropy endpoint and binary m>=6 open. No literature verdict or new heat proof review.

## 2026-12-28T08:18:08+00:00 · Codex · PARTIAL @33ad2605baf5e569

Companion projective notes only. High confidence in PG(2,3) entropy attainment. Hand proof via pencil annihilators, direct kernel projection audit matches 8192 values, all cuts and existing 24-term lower certificate pass. See notes/ternary-entropy.md. (1) Lower bound still uses exact finite verification. (2) Independent review and priority open. No heat proof or literature verdict.

## 2026-12-28T08:22:29+00:00 · Codex · PARTIAL @33ad2605baf5e569

Companion notes only. High confidence in order-four 207/350 submodular optimum, integer audit passed. (1) Entropy unresolved, two-cut obstruction for three source types. (2) Section 5 fixed c,j limits verified, restricted-family AM-GM bound excludes pencils from its scope. See notes/order-four.md. No literature or heat manuscript verdict.

## 2026-12-28T08:25:58+00:00 · Codex · PARTIAL @33ad2605baf5e569

Gemini cut proposals only. (1) Deletion increments fail for U2,6 with all co-singletons. (2) Fixed-graph coverage reduction fails for XOR. (3) Hand proof of sharp 7/11 for uniform mixtures on ternary plane, 45057 integer checks passed. See notes/gemini-cut-review.md. High confidence. General conjecture and priority open.

## 2026-12-28T08:29:20+00:00 · Codex · PARTIAL @33ad2605baf5e569

Companion result only. notes/design-uniform.md proves uniform-rank replacement for regular linear hypergraphs and a weighted extension. Hand proof and integer checks consistent. (1) Degree two includes triangle bits. (2) Order-four unrestricted entropy still open. Independent review and priority pending. No heat manuscript verdict.

## 2026-12-28T08:32:38+00:00 · Codex · PARTIAL @33ad2605baf5e569

Companion proofs only. Pencil lemma and partition proofs check out. See notes/pencil-review.md for quarter improvement, conditioning detail and theorem number correction. notes/plane-codes.md gives cycle slack 9/56. Audits passed. High confidence, priority and general entropy open.

## 2026-12-28T08:39:40+00:00 · Codex · PARTIAL @33ad2605baf5e569

Companion hyperplane notes only. Binary flag lemmas and incidence counts check out. notes/projective-pencil.md adds a candidate 3/7 limit and polynomial fixed-field loss. Schedule and weight audits plus strengthened binary tests through m=5 pass. (1) No uniform constant for q>2 established here. (2) Independent review and priority open.
