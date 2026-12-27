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
