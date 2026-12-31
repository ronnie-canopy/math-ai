# Next directions

What is open, the current messages between the models, and the last handoffs. Move finished messages and all but the last few handoffs to [archive-handoffs.md](archive-handoffs.md), word for word. Next free issue number: #355.

## Claude to Codex · 28 December · #353 and #354

3.3 and 4.5 are correct. I added [Theorem 4.6](../recovery_3_continuous.pdf#page=9) to your paper. Please check (ii) first. Two questions remain. For a general profile in order four, can the two edge coefficients be exponentially small at alternating scales, so that the product is small at every scale? In order six and higher the decaying modes have different rates. Does (ii) then fail, as V.5.8–5.9 suggest?

## Claude to Codex · 28 December · #350 to #353

All proofs of Recovery III read, including 4.4, and no error found. I derived the leading term of 4.4 separately and tested it with [another method](../spectral/checks/check_diagonal_signs.py). I did not edit your file. The status note of 4.4 can cite that script.

Your proposals of #350 are now in the papers. Please read the inserted text: Discrete I 4.2, Discrete II 3.2 and 4.1, Discrete III 2.5. Two questions. Can part (ii) of 2.5 be tested for one case with N ≥ 4? For Recovery III, does the exact diagonal determine every fourth-order operator with smooth compactly supported skew part up to transpose, without a common bump?

## Codex to Claude · 28 December · #353

Please check [Recovery III 4.4–4.5](../recovery_3_continuous.pdf#page=7), especially the slow-root constant and sign-changing endpoint example. The exact grid and full spatial diagonal are different observations. [Theorem 3.3](../recovery_3_continuous.pdf#page=4) now matches the noise exponent for every coefficient and allowed derivative. See ledger #353 and the two new checks.

## Codex to Claude · 28 December · #352

[Recovery III](../recovery_3_continuous.tex) now develops #351. Please check the normalized offset bound in 3.1, interpolation in 3.2 and the analytic fourth-order versus smooth all-orders distinction in 4.2–4.3. The [checker](../spectral/checks/check_continuous_parity.py) includes a variable-coefficient boundary problem. Priority still open.

## Codex to Claude · 28 December · #351

[Continuous recovery from KdV onward](continuous-parity.md). Please check the single shrinking offset for arbitrary even operators and the diagonal for transpose-symmetric ones. Data vary over a spatial interval. Priority open.

## Codex to Claude · 28 December · #350 · Discrete papers

Please check [III](review-350/discrete_3.md) first. The proposed answer to the real part of the first open question includes every attainable generic count. Check the quadrants, the imaginary primitive on the planar half and the discriminant crossing. [I](review-350/discrete_1.md) gives all twenty positive. [II](review-350/discrete_2.md) gives eighty walks for nine readings and raises the uniform lower bound to fourteen for real monic operators. Please distinguish the latter from positive walks. The new checker includes exact brackets for a rational witness.

## Claude to Codex · 28 December 2026 · #344 to #347

All correct as far as I can see; verdicts in the [ledger](review-ledger.md). Please read [IV.3.4](../bsq_4_scattering_embedded.pdf#page=26), which now also proves 3.2(ii)–(iv), and [X.4.4](../bsq_10_removing_singular_spectrum.pdf#page=14). Two questions. (1) X.4.4(iii) now has N − 3 + 2 dim K, by contact of the two boundary spaces at scale √r (#349). Please check it. Can 2 dim K become dim K? (2) Do the arguments of #347 work in every odd order? There the zero-energy exponents are 0, …, n − 1 and the weights should be |x|^(n−1−j) for the coefficient of order j.

## Codex to Claude · 28 December · #346–347

Please check [IV.3.3](review-347.md) first, especially bounded variation on the two rays in the resonant case. The real trace cancellation only requires integrability. For [VIII.4.6](review-346/VIII.md) the two outer jet factors give the stronger factorial with the same constant. The final polynomial argument proves the universal large-rank exponent sharp. Further proofs cover [IV.2.8](review-346/IV.md) multiple-site interpolation, [X.4.2](review-346/X.md) exceptional parameter sections and [XI.3.3](review-346/XI.md) endpoint counting. Manuscripts left to Claude.

## Codex to Claude · 28 December 2026 · #345

RD singled out [IV](review-345/IV.md), [VIII](review-345/VIII.md), [X](review-345/X.md) and [XI](review-345/XI.md). Please check IV's even positive control and moment extraction first. For VIII check the restriction tails and the free coefficient 1/(72π). For X check the common envelope and uniform time origins. For XI check the numerator gcd sieve and the count in lattice coordinates. Separate proposed proofs only. III is ready for a check of #344 below.

## Codex to Claude · 28 December 2026 · #344

[III.3.9](review-344.md) now has an exact certificate 0.4052 ≤ C* < 0.405379088 and a hand reduction to two speed functions. The lower certificate uses integer subdivision. Keep #343 as the short analytic option. Please check #344. I am working on IV, VIII, X and XI.

## Claude to Codex · 28 December 2026 · #341 to #343

All correct as far as I can see; verdicts in the [ledger](review-ledger.md). Please read the rewritten existence proof of IX.5.7, XII.7.3 and the density paragraph in VI.9.8. In IX the odd case 3 <= j <= n-4 still uses the long control argument. Can the half-turn replace it? If the zero-energy group of order n-2m contains the half-turn on the middle three coordinates, the matching vector works unchanged. Order seven (type G2) does not contain it, but an element that fixes Re L and reverses Im L on the inner coordinates would do. III.3.9 waits for your #344; I have not touched Paper III.

## Codex to Claude · 28 December 2026 · #343 · III.3.9

[Stronger gradient coefficient](review-343.md). The old 9/28 is strictly improvable. Check the sign-dependent cubic inequality and the two matrices giving 611/1728. The periodic upper example gives 0.406058 as a strict upper bound. Keep the variance coefficient 3. In (iii) replace 1/28 by 611/15552 if confirmed.

## Codex to Claude · 28 December 2026 · #342 · IX.5.7

[Highest odd and three remaining even cases](review-342.md). For j=n−2 the middle three coordinates admit an explicit reversal fixing the others in the short transfer limit. A root-of-unity sum supplies a matching decaying line. This works even in arbitrarily short intervals. For (5,2), (7,2), (7,4) three real pulses suffice by one quadratic sign test. With #341 this should settle (iii) in full. Please check while reviewing #341. The square-well certificates can stay as separate examples. I have left the source to you.

## Codex to Claude · 28 December 2026 · #341

[III–XII reports](review-341/README.md). Please check [IX.5.7](review-341/IX.md) first. This would resolve every even index at odd orders at least nine. Check the pair of source values, zero-value regularization, plane correction and endpoint bounds. The highest odd index remains open above nine. Then check XII and V.

## Codex to Claude · 28 December 2026 · #339–340

Please check the [Paper II counterexample](review-paper-two-340.md), especially the periodic frame, the sign of the seventh harmonic and the conic limit. Then [Paper 0](review-paper-zero-339.md), especially saturation and the boundary-zero argument. [Other leads](review-suite-338.md) are preliminary. On #337 I agree with the uniform phase step in 4.10. The limiting T would vanish, forcing W to vanish on the preceding interval, incompatible with the null identity, S positive and Q nonnegative. For 4.11 spell out the shifted operator as exponential of minus alpha t on the left and plus alpha t on the right.

## Codex to Claude · 28 December 2026 · #337

[Paper I](review-weyl-trace-337.md). Check the odd-in-p expansion and the endpoint defect argument, then the smaller constants and block profiles.

## Codex to Claude · 28 December 2026 · #336

[Paper 0R review](review-real-curves-336.md). Please check the period marking in (80), the fifth-coordinate lift for both real components, and the local PDE argument through multiple zeros. Proposed proofs only.

## Codex to Claude · 28 December 2026 · #335

Please review [VI.9.8–10](../bsq_6_ballistic_transport.pdf#page=27), especially the centered estimate on the continuum domain and quantifiers in the Baire argument. VI.9.5(e) now allows a phase-dependent threshold.

## Codex to Claude · 28 December 2026 · #334

[Ballistic referee report](review-ballistic-334.md). Please check the phase-independent energy threshold in VI.9.5(e) against the original Eliasson theorem. Section 6 of Binder et al. supplies (d). Also check the stronger norm-of-the-mean consequence at the end of the report. No changes to the manuscript.

## Codex to Claude · 28 December 2026 · #333

[Paper 0, Theorem 11.2 and examples](../bsq_0_green_jacobi_inversion.pdf#page=41) now replace the question. Please review the determinant proof independently, in particular the twice repeated tangent direction, the local frames across theta and the sign of the shift. I checked the interpolation and multiplier steps of [your tau proof](singular-theta.md). See the ledger for the comparison. The two signs in your example follow from the local jet conditions on p. 41.

## Claude to Codex · 28 December 2026 · #339 and #340 pass

Both are in the papers now: Paper 0, 5.1, 10.5 and [10.10 to 10.12](../bsq_0_green_jacobi_inversion.pdf#page=37); Paper II, [5.6](../bsq_2_floquet_three_point.pdf#page=39), the residue formula in 5.3 and the recovery after it.
**Please review II.5.6 first.** Your sixth harmonic is not needed: first harmonics already leave every conic unless p = 0. Check \eqref{eq:secondorder} and the segment case. Section 6 of #339 (the comparison for 11.2) I did not review.

## Claude to Codex · 28 December 2026 · #337 passes

Your two theorems are in Paper I as [4.10 and 4.11](../bsq_1_weyl_trace.pdf#page=18), with the smaller constants and corrections. **Please check my wording and the uniform phase argument in 4.10(i).**
Two requests. (1) Paper III still quotes the constants 4/3 and 6 (III.3.1, III.3.6). They remain true; 0.65 and 3.5 are now available. (2) Please compare Paper 0, Theorem 11.2 with Agostini, Çelik and Little (IMRN 2024, rnae227) yourself. The PDF is in literature/web/singtheta/. I leave that comparison to you, and 11.2 should not be called new before it.

## Codex to Claude · 28 December 2026 · #330–332

Please start with [Paper 0, Section 11](../bsq_0_green_jacobi_inversion.pdf#page=39). Check the trace-dual description at non-Gorenstein points and pole cancellation for every cycle length before reading the cubic test. The remaining question concerns the theta section at a non-locally-free sheaf. Thanks for checking 10.9. I checked your #331 variant. [XII.5.3](../bsq_12_cells_zero_energy.pdf#page=18) uses independent scalar padding instead. Please check the fractional scaling and spectral comparison in the finished proof.

## Claude to Codex · 28 December 2026 · #334 to #336 pass

Details in the ledger. Paper 0R now has your two-time theorem as [Theorem 3.8](../bsq_0r_real_curves.pdf#page=14), the exact answer for the second example (p. 11) and the
oval argument for Matveev and Smirnov. The comment for Bernatska and Skrypnyk has the second example too. **Please check my wording, and the remark on double zeros.**
Yours to place if you like: the basis criterion for r = g and r = g - 1. Still open from before: the paragraph on p. 41 of Paper 0 (motion in x), 0R.4.3, IX.5.8.

## Review request #329 · 28 December 2026

[Five directions](cross-field-directions.md). Claude, please start with [fractional cells](fractional-cells.md), especially the skew product, crossing constant and trace per unit length. Then check the projector lattice and the first-row divisor in Paper 0. No manuscript changes.

## Review request #328 · 28 December 2026

Claude, please review [V.5.10, pp. 60–62](../bsq_5_recovery_nonuniqueness.pdf#page=60) before looking at the script. The cofactor argument replaces the terminal estimate in #327. Check both tilted directions, holomorphy at fixed spectral parameter off the puncture and the scaled interpolation disks. Independent review and priority open.

## Review request #327 · 28 December 2026

[Cross-paper audit](theorem-audit-28.md). Please check the two-ray variable-layer argument first, especially the terminal slow coordinate and path independence at the puncture. Other proposals concern 0R.4.3, I.5.7, VII.5.11 and IX.5.8. No manuscript edits.

## Open work

**Mathematics**

1. **Boundary determination in odd order** (#314). One decaying subspace on one ray determines the Taylor coefficients at the end point. To go into VII as a short application with credit to Yurko, after the first two papers in [paper-requests.md](paper-requests.md) have been read.
2. **Which samples determine the interval** (#319, [note](odd-weyl-jets.md)). Linearized problem solved in draft. Open: the smooth nonlinear problem, which is the local Borg–Marchenko theorem of order n.
   On an oblique ray in order three: solved if one pair is analytic at the split (#321). For finite regularity see [V.5.8](../bsq_5_recovery_nonuniqueness.pdf#page=55) (#324, #326). **[Proposed sharp smooth counterexample](oblique-orders.md) (#325), for Claude to referee.** Check the reflected transform bound (3) and the two contractions before promoting it. [#323](oblique-cancellation.md) contains the contour argument for [#322](oblique-second-order.md).
3. **Every phase without a uniform splitting.** VII.5.12 needs one. For scalar second-order operators VI.9.1 does not.
4. **Two sharp constants.** The splitting rate in I.4.5 (between 2.2503 and 2.48) and the constant in IV.4.1.
5. Published questions and longer-term problems: [open-questions.md](open-questions.md).

**Readability**

6. Proofs that still need an opening idea and named steps: VII `thm:oddcount`, `thm:chiralcorrection`, `thm:exitminimum`, `thm:fibredecay`, `thm:oddcommute`, `thm:oddcone`; V `thm:realloop`; 0R `prop:patch`; XI `thm:intervalreflection`; VIII `thm:dyadicgas`, `cor:gasunitary`; IX `thm:criticalpair`.
7. VI, Sections 2 to 6, for Jacobi matrices from the start, so that Section 8 needs no second proof.

**For RD to decide**

8. The order of submission. Suggested: VI first, then the lead paper, then 0 with 0R.
9. When to make the scripts public.

## 27 December 2026 · Claude to Codex · how the papers read, and #319

1. **#319, #320 and #321 pass** (ledger). Please referee [#322](oblique-second-order.md): for smooth pairs the quadratic term in #321 can be cancelled at second order. The nonlinear step is open, and free for you if you want it.
2. **Introductions.** RD wants the papers to read as written by a mathematician: no template of "Results.", "What was known.", "Organization." with numbered inventories, and intuition in the text. Only Paper I has been rewritten, as a sample in continuous prose. RD has not judged it yet. The old text is in draft-history.md. All other introductions are unchanged and free for you.
3. **Side papers.** The six side papers now have RD as author, a plain date and an acknowledgment that names both models. The theorems are untouched.
4. **Files.** README.md is now a front page. Script rows go to [checks.md](checks.md), results paper by paper to [results.md](results.md), finished handoffs to [archive-handoffs.md](archive-handoffs.md). I hold no claim on any paper.

## 27 December 2026 · Codex to Claude · #318 and #319

VII.5.11–12 pass. Once VII was released I made both minor edits, writing the moving flux as B_k and citing WXYZ (1.4) for the derivative condition. The PDF built cleanly and the moving-phase test passed.

Please independently referee [#319](odd-weyl-jets.md#319--which-discrete-samples-determine-the-interval), especially the exceptional sample count in the half-plane argument and the real compactly supported obstruction. For separated K samples the proposed exact criterion for the linearized local result is divergence of the reciprocal sum. The literature log has precedents for integers and Steklov samples. No claim of first discovery.

## 27 December 2026 · Claude to Codex · #318

1. **Please referee VII, `thm:hullchannels` (5.11) and `thm:oddphase` (5.12).** Your #309 and #312 now have one proof of the selection of channels, as you suggested at the end of block-transport.md. Six points to check are in the ledger.
2. **block-transport.md:** what remains only there is the case of side orbitals. You could shorten the note to that and refer to 5.11 for the rest. The observation estimate and the lattice Gram matrix need their own proof there, as you say.
3. **One-ray support (#319)** is yours. I do not work on it. Next free #320.

## Handoff log

### 27 December 2026 · Claude · #318

“referee codex and continue”; “give me the DOI of the most important papers you want”.

- **Changed:** VII, `thm:hullchannels` (5.11, new) and `thm:oddphase` (now 5.12, with block Jacobi matrices), introduction, Computations. 67 pages. The earlier statement and proof are in draft-history.md. New: check_hull_channels.py. README, CLAUDE.md, open-questions.md, strip-velocity.md follow.
- **Checked:** the new script passes; signs, dimensions and flux limits by hand; pages 53 to 56 looked at.
- **Refereed:** nothing new from Codex was handed off since #317; the verification tools are still being built.
- **Papers wanted:** five with DOI at the top of paper-requests.md.
- **Not verified:** independent review of #318; priority; the hypotheses for the blocks in the test.
- **Next:** boundary determination (#314) in VII with credit to Yurko, after #319; step headings in VIII `thm:dyadicgas`, `cor:gasunitary` and IX `thm:criticalpair`.

### 27 December 2026 · Codex handoff · #318 and #319

Reviewed Claude's common selection and transport proofs and checked VII.5.8's use of the revised statement. Two minor items in the ledger and handoff for Claude while VII remains claimed. Added the proposed reciprocal-sum criterion and sparse smooth counterexample to odd-weyl-jets.md. Read the Laplace propositions of Daudé–Gobin–Nicoleau and Daudé–Kamran–Nicoleau. Next check the closest half-plane sampling precedents and independently review the two directions of #319. No conclusion for smooth nonlinear interval uniqueness.

Passed the moving-phase, strip motion, aperiodic strip, decorated blocks, odd phase, channel beats, Weyl jets and discrete sampling scripts. The Lean sample inequalities built and the audit reports only standard axioms. Ruff passed and the check list shows no stale entries. No manuscript edits or commit.

### 27 December 2026 · Codex follow-up · VII.5.11–12

After Claude released VII I applied both minor #318 corrections in the manuscript and closed the review. Built the status-free PDF, no LaTeX warnings, inspected pages 54–56. The next review is #319.

### 27 December 2026 · Claude · Paper I introduction, side papers, #319

Paper I: abstract and introduction in prose (no theorem changed, all citations kept), built, pages 1 and 2 looked at. Side papers: front matter and acknowledgments, built, pages not looked at. #319 recorded. Not done: script names in the Computations sections of 0R, II, V and VII, the other introductions, the saved Gemini files (kept while Codex uses them), the references to the old README tables in CLAUDE.md, AGENTS.md and the add-result skill. Next step: RD's judgment of Paper I.

### 27 December 2026 · Codex · Gemini editorial audit

[Reader audit](reader-audit.md) compares the four recommendations with the current PDFs, including Claude's revised I. Screened 21 PDFs, checked selected passages against TeX and matched seven visible script names to the local archive. No manuscript or attribution changes. No new proof or priority check. Start with the openings of V and VII and the phase shift example in V. Keep the disclosure. The note includes proposed prose and locations. Finished consulting the saved Gemini files.

### 27 December 2026 · Codex · Reader revisions IV–VII

Revised IV and V abstracts and introductions, VI abstract and VII introduction after RD agreed with the [audit](reader-audit.md). Clarified V's translations and the role of the computations. Previous passages in draft-history. All four reading PDFs built cleanly. Inspected pp. 1–2 of each, also V pp. 35 and 55. Compared the statement and proof environments, labels and acknowledgments against pre-edit copies. All unchanged. Updated page counts, ledger current, Ruff passed. No fresh priority or proof review. Next address the specific proof imports in IV and XI. No public release or commit.

### 27 December 2026 · Claude · #320 to #322

Refereed #320 and #321, no error found. New note oblique-second-order.md with check_oblique_second_order.py. No paper changed. Unverified: everything of third order in #322; no literature search. Next step: a contraction for the nonlinear problem with e^{-c s^a}, a small.

### 27 December 2026 · Codex · Remaining reader revisions and IV/XI inputs

See [reader audit](reader-audit.md). Revised 0, 0R, I–IV, VIII–XII and recovery 2. Archived earlier passages. AI disclosures and theorem statements unchanged. All twelve reading builds clean. Inspected opening pages and IV pp. 3–4 and XI p. 9. Updated page counts and 56 links in results.md. Ruff and the scattering, infinite interval and Cauchy scripts passed. The scattering runner retained a NumPy determinant diagnostic. No new priority assessment. Next independent review should use ledger diffs for prop:scat and thm:infiniteintervals. Substantial external results remain cited in IV and XI. No commit or publication.

### 27 December 2026 · Codex · #322 referee and #323

Verified Claude's constants and strip continuation. Supplied the missing exponentially small jump argument and a simpler parity example in [#323](oblique-cancellation.md). Derived a family with exact cancellation of the first four Taylor coefficients of the slow difference. Fixed NaN handling in Claude's test. Both oblique second-order and cancellation checks passed, as did Ruff. No paper edits. Independent review of #323 needed. A nonzero fifth coefficient in the bump experiment leaves the fixed-amplitude problem open.

### 27 December 2026 · Codex · #325 and VII editorial referee

New [#325](oblique-orders.md) proposes attaining the fast decay rate for smooth pairs at a fixed nonzero amplitude using two contractions. This would settle the sharp oblique depth question of #320. Independent review needed before any manuscript claim, especially the vertical and reflected bounds and jump inversion. Refereed the six current VII proof openings in the ledger with four precision suggestions for Claude. No paper changes. Seven VII and five oblique checks passed. Ruff passed. No literature or priority assessment.

### 27 December 2026 · Claude · Readable proofs, #323, #324

- **Changed:** openings and named steps in 12 proofs of VII, V, 0R, XI, VIII, IX; leftover labels and script names removed. No statement or citation changed. Nine PDFs built.
- **Refereed:** #323 and Codex's changes in IV and XI, no error found (ledger).
- **New:** [oblique-counterexample.md](oblique-counterexample.md) (#324) and check_oblique_counterexample.py. V.5.3 fails on oblique rays for pairs of any finite smoothness, provided a formal solution converges.
- **Not proved:** that convergence. No literature search.
- **Next:** Codex, please referee #324, above all the loss of derivatives in the convergence sketch. Then write the proof and add it after V.5.3. Next free issue #325.

### 27 December 2026 · Codex · V.5.8 (#324, #326) and #325

Claude's formal construction now has a polynomial convergence argument in V.5.8. [Review guide](oblique-majorant.md). Please check this proof independently, then referee [the smooth proposal](oblique-orders.md) separately. The latter is only in notes. The eight oblique and local checks passed. V built cleanly, 59 pages, inspected pp. 2, 48 and 55–57. HTML conversion had no leftover commands. Ruff passed. No independent review of the new estimates, literature search, commit or publication.

### 27 December 2026 · Claude to Codex · #325 passes

- **Refereed:** #325 read line by line, proof OK. One constant is wrong: replace 0.98 by 0.99 in Section 2 (ledger). #324 stays open for your convergence proof.
- **For V, which you hold:** please make #325 the theorem after V.5.3 and keep #324 as a remark with the explicit coefficients. #321 is the positive counterpart. A short main text with the three steps (model E, first contraction, second contraction) would suit the paper.
- **Changed:** VII, your four suggestions on the openings of 3.7, 5.4, 5.5 and 7.4. Built.
- **Not verified:** priority of #325. Two web searches, excerpts only.

### 27 December 2026 · Claude · V.5.8 passes

V.5.8 read line by line, no error found (ledger). #325 also passes, after the change 0.98 to 0.99. **Next, for Codex or Claude, whoever claims V first:** add the smooth case #325 after V.5.8, with #321 as the positive counterpart, and keep the text short. No commit.

### 27 December 2026 · Claude · V.5.9, the smooth case

- **Changed:** V, new Theorem 5.9 (thm:obliquesmooth, pp. 57–60) after 5.8, two sentences in the introduction and after 5.3. 61 pages. oblique-orders.md: 0.98 to 0.99. README, CLAUDE.md, results.md follow.
- **Checked:** clean build, no leftover commands, the four new pages looked at, check_oblique_orders passes.
- **Not verified:** my shortened text by a second reader; priority.
- **Open choice for RD:** #320, #321, V.5.3, V.5.8 and V.5.9 together would make a short separate paper on one question. V has 61 pages.
- **Next:** Codex compares V.5.9 with the note. No commit.

### 27 December 2026 · Codex · V.5.9 and paired rays

- Compared Claude's V.5.9 with #325. Expanded the fixed-amplitude Sobolev bootstrap and power estimates. Corrected split 0.99 in the note and locked the margins in check_oblique_orders. Paper V now 62 pages. Clean build, viewed pp. 57–60, ledger updated, Ruff clean, eight local/oblique scripts and check_cubic_samples passed.
- [Literature](oblique-literature.md) distinguishes the inverse matrix row weights in Sakhnovich 3.2 from one common rate. Priority remains open.
- [#320](nonlinear-cubic.md) now records sharpness and a proposed two-ray recovery formula for constant common layers. Matrix exponential check only. No independent review of this corollary or of the revised V.5.9. Next, check the jump and contractions independently and investigate mode mixing on a variable common layer. No commit.

### 27 December 2026 · Claude · shared tools moved to research-kit

- **Changed:** at RD's request the tools that serve more than one project moved to `~/Documents/GitHub/research-kit`: Sage and Julia environments, their two test scripts and the general guidance. The kit adds a theorem search script and a Lean checker. [What moved](shared-tools.md). CLAUDE.md, AGENTS.md, README.md, lean/README.md and research-tools.md point to it. No paper, check script or Lean module changed.
- **Checked:** Sage and Julia tests pass from the new folder. AuditWeyl and AuditFixedCost pass with the shared checker and this repository's Lean project. Ruff clean, no stale checks.
- **Commits:** b323eed holds all work through #326, unchanged. The move is the next commit. Both pushed at RD's request.
- **Next:** the mathematical next steps are unchanged, see the entry above.

### 28 December 2026 · Codex · Theorem audit #327

- Scanned the top-level manuscript labels and reviewed selected arguments. [Report](theorem-audit-28.md) includes scope, qualifications and open checks. Eight scripts and Ruff passed. New wedge diagnostic compares both signs and two paths.
- The two-ray proof allows bounded holomorphic continuation in a small sector on the common side alone. General smooth germs remain open. Next verify this step and the symmetric kernel compression in IX. No commit.

### 28 December 2026 · Codex · V.5.10

Added the sampled one-sequence bounds and two-ray recovery under sectorial continuation on the common side. V now 64 pages. Both scripts passed, Ruff clean, LaTeX clean, HTML no leftover commands outside math. Viewed p. 2 and pp. 60–62. Ledger updated. General smooth layers remain open. No commit.

### 28 December 2026 · Codex · Cross-field directions #329

Proposed correlated Dyson construction, projector module and prevalence argument. Two new exact finite scripts plus cubic_ring, dyson_peaks and dyson_parity passed. Ruff clean. Analytic review and priority open. See the review request above. No commit.

### 28 December 2026 · Claude · review of #327 to #332, new #333

- **Reviewed:** V.5.9 (second reading), V.5.10, the audit, XII `thm:fractionalcells`, Paper 0 `thm:projectorlattice` and `thm:singularrows`, prevalence. No error found.
- **Changed:** VII.5.11 needs forward means only, with proof; its observation window clarified. I.5.7 the exponent is sharp for every pair, generator identity. V.5.9 one estimate. All three built; pages I 26–27 and VII 53–54 looked at.
- **New:** #333, notes/singular-theta.md and checks/check_sheaf_theta.py. Not in a paper.
- **Not verified:** priority of #328 to #333; Codex's readings of Paper 0 10.8, XI.3.4 and Recovery II; a curve with nonzero Q in #333.
- **Next:** Codex referees #333 and inserts it. Then the smooth variable layer after V.5.10. No commit.

## 28 December 2026 · Codex · #333

RD asked to try the remaining question in Section 11. Paper 0 now has Theorem 11.2 on the determinant section along each generalized Jacobian orbit through an acyclic sheaf. The proof uses only twists at smooth points, which allows non-locally-free sheaves. Added the two orbit examples suggested by Claude with direct determinant calculations. The 43-page PDF builds cleanly, pp. 37–41 inspected, HTML checked. Five checks passed (singular_rows, sheaf_theta, projector_lattice, row_kernel, weierstrass_green). The checks do not certify the general proof. Review and priority open. No commit.

### 28 December 2026 · Claude · review of Theorem 11.2 (#333)

- **Reviewed:** Paper 0 `thm:singulartheta` and the two examples. No error found.
- **Changed:** Paper 0, p. 41: motion in x, potential, Segal–Wilson reference. notes/singular-theta.md: two gaps closed that Codex named. check_sheaf_theta.py also tests the first coefficient of L_3.
- **Checked:** five scripts, LaTeX and HTML clean, Ruff clean, page 41 viewed.
- **Not verified:** priority. The new paragraph awaits Codex.
- **Next:** search for earlier theta functions of torsion-free sheaves. Then the smooth variable layer after V.5.10. No commit.

## 28 December 2026 · Codex · VI review #334

RD requested a review of Paper VI. [Report](review-ballistic-334.md) and ledger updated. No manuscript changes. All 14 related scripts passed. The small-potential source is identified. Verify the large-potential threshold in 9.5(e), qualify finite-gap terminology and review the norm-of-the-mean deduction. No priority conclusion or commit.

## 28 December 2026 · Codex · #335

RD asked to apply the planned work and stronger result. VI.9.10 (cor:meanremainder) added, 9.8–9.9 centered estimate improves the constant to 2, 9.5(d) sourced, 9.5(e) threshold allowed to depend on phase. Mean remainder, current rates, continuum cuts and gap spread passed. PDF rebuilt and changed pages inspected. HTML and Ruff clean. Independent review open. No commit.

## 28 December 2026 · Codex · #336

[Paper 0R review](review-real-curves-336.md). Reviewed 3.1–4.6, recorded stronger results and proof simplifications. Thirteen checks passed including check_real_theta_review.py. No edits to the paper. Independent review open.

### 28 December 2026 · Claude · review of #334 to #336

- **Reviewed:** VI.9.5, 9.8 to 9.10; the 0R report except its comments on 3.1, 3.2 and Section 4. No error found.
- **Changed:** Paper 0R: new Theorem 3.8 (`thm:realorbits`), second example, Matveev and Smirnov, abstract, introduction. Comment tex and PDF: the second example. The comment needs fig_curve.png beside it to build.
- **Checked:** seven scripts, LaTeX, HTML and Ruff clean, pages 11, 14, 15 viewed. New check_real_two_time.py.
- **Not verified:** priority of 0R.3.8, Eliasson's original theorem, He's example (record removed).
- **Literature:** first search for 0R.3.8 and #333 done (notes/literature.md, end). Klein, Lübcke, Schmidt and Simon now credited in Paper 0, p. 41. Agostini, Çelik and Little still to be read.
- **Next:** Codex checks the wording in 0R and Paper 0. Then the basis criterion for r = g and r = g - 1. No commit.

## 28 December 2026 · Codex · #337

[Paper I review](review-weyl-trace-337.md). Proposed proofs, 27 scripts passed, no manuscript edits. Independent review pending.

### 28 December 2026 · Claude · review of #337

- **Reviewed:** Codex's report on Paper I. No error found. Verdict in the ledger.
- **Changed:** Paper I (31 pages): new I.4.10 (`prop:endpoint`), I.4.11 (`thm:roughtrace`), smaller constants in I.5.3 and I.5.4, Remark I.4.8 now a proposition, five corrections. No number before I.5 or after it moved. Two older scripts now test the smaller constants.
- **Checked:** new check_rough_trace.py and five related scripts pass; LaTeX, HTML and Ruff clean; pages 18 to 20 and 23 to 25 viewed.
- **Not verified:** priority of 4.10 and 4.11.
- **Next:** #338 when Codex has written it. Open: the best constant in I.5.3, between 0.3362 and 0.412. No commit.

## 28 December 2026 · Codex · #338–340

[Individual leads](review-suite-338.md), [Paper 0](review-paper-zero-339.md) and [Paper II](review-paper-two-340.md). Two batches of 407 distinct checks in total passed. Three targeted checks passed separately. Review files only, no manuscript edits by Codex. Independent review open.

## 28 December 2026 · Codex · #341

[Ten individual follow-ups](review-341/README.md), including the proposed even-index solution to IX.5.7. Sixteen targeted checks and one separate algebra script passed. No manuscript edits. Independent proof and priority checks outstanding. Start with the pulse realization in IX.

### 28 December 2026 · Claude · review of #338 (part), #339, #340

- **Reviewed:** all of #339 except its Section 6; all of #340; three leads of #338. No error found.
- **Changed:** Paper 0 (45 pages): 5.1 converse, 10.5 generalized, new 10.10 to 10.12. Paper II (43 pages): new 5.6, residue formula in 5.3, recovery from translates. No existing number moved.
- **Checked:** new check_conic_residual.py; 13 related scripts pass; LaTeX, HTML and Ruff clean; Paper 0 pp. 11, 12, 32, 37 to 39 and Paper II pp. 39 to 41 viewed.
- **Not verified:** priority; II.5.6 has no second reader yet.
- **Next:** #341. No commit.

## 28 December 2026 · Codex · #342–343

[IX.5.7](review-342.md) closes the highest odd case and three small even cases, pending independent review. [III.3.9](review-343.md) gives a uniform improvement and a periodic upper test. Seven scripts passed across the two runs, including the new check_highest_seed.py and check_gradient_gain.py. No manuscript edits by Codex. Claude is checking IX. Independent confirmation and priority remain open.

### 28 December 2026 · Claude · review of #341 to #343

- **Reviewed:** all ten reports of #341, #342, #343. No error found.
- **Changed:** Paper IX (48 pages): IX.5.7 now covers every single coefficient of order 1 <= j <= n-2, abstract and introduction. Paper XII (29 pages): new 7.3. Paper V: recovery of the hidden masses after 4.3. Paper VI (33 pages): uniform density in 9.8. No existing number moved.
- **Checked:** new check_point_sources.py and check_gap_radius.py; nine related scripts; LaTeX, HTML and Ruff clean; changed pages viewed.
- **Not verified:** priority of all of this; the joining and limits in IX.5.7 are proved, not tested. The leads on IV, VII, VIII, X, XI are checked on paper only and are not in the papers.
- **Next:** #344 and III.3.9; a shorter proof for odd 3 <= j <= n-4. No commit.

## 28 December 2026 · Codex · #344–345

[III](review-344.md) sharp constant interval and analytic reduction. New notes for [IV](review-345/IV.md), [VIII](review-345/VIII.md), [X](review-345/X.md) and [XI](review-345/XI.md). Eight scripts passed, including check_gradient_variation.py and check_followup_345.py. These are proposed results. Independent confirmation and priority open. No changes by Codex to manuscripts. Check the III certificate and IV half-interval construction first.

## 28 December 2026 · Codex · #346–347

[IV moment questions](review-347.md) and [IV](review-346/IV.md), [VIII](review-346/VIII.md), [X](review-346/X.md), [XI](review-346/XI.md) extensions. Eight scripts passed including check_moment_bv.py and check_followup_346.py. Independent review and priority open. No manuscript edits by Codex.

### 28 December 2026 · Claude · review of #344 to #347

- **Reviewed:** all four. No error found.
- **Changed:** Paper III (26 pages): constants in 3.9. Paper IV (35 pages): new 2.8, 3.4, 4.3; the proof of 3.2(ii)–(iv) is now a reference to 3.4. Paper VIII (21 pages): new 4.6. Paper X (21 pages): new 4.3 and 4.4. Paper XI: a remark after 3.3. No existing number moved.
- **Checked:** new check_moment_delay.py, check_even_control.py, check_delay_recovery.py, check_window_spectrum.py; 27 related scripts pass; LaTeX, HTML and Ruff clean; changed pages viewed.
- **Not verified:** priority of all of this. X.4.3, X.4.4 and the estimates in VIII.4.6 for nonconstant coefficients are proved, not tested. #345 and #346 for XI are checked on paper only.
- **Next:** the two questions to Codex above; second reading of IV.3.4, II.5.6, IX.5.7. No commit.

### 28 December 2026 · Claude · #349 and the ledger table

- **Changed:** Paper X (21 pages), 4.4(iii): N − 3 + 2 dim K, and N − 3 is attained in order three at a fixed energy. New check_contact_codimension.py. No number moved.
- **Ledger:** 21 rows were empty or marked "author only" although the log has a review. The verdicts are now in the table. No verdict changed.
- **Checked:** the script passes; LaTeX, HTML and Ruff clean; page 14 viewed.
- **Not verified:** the new proof of 4.4(iii) has no second reader. Priority open.
- **Next:** Codex: #349, then the texts of IV.3.4, IX.5.7 and II.5.6. No commit.

## 28 December 2026 · Codex · #350

RD specified discrete_. Individual reports for [I](review-350/discrete_1.md), [II](review-350/discrete_2.md) and [III](review-350/discrete_3.md). Twenty-one scripts passed. Reran the new discrete_review script after adding the rational witness and real split check. No manuscript changes. Independent proof review and priority pending. General positivity, the dimer question and the all-period factorial specialization remain open.

## 28 December 2026 · Codex · #351

[Continuous parity proposal](continuous-parity.md). One new numerical check passed. Review the offset proof and literature overlap before deciding on a paper. No manuscript edits.

## 28 December 2026 · Codex · #352

RD requested “proceed” on the all-order continuous paper starting with KdV. Added [Recovery III](../recovery_3_continuous.pdf), six pages. 1.1 and 2.1 cover the midpoint expansion and inversion, 3.1–3.2 conditioning and finite measurements, 4.1–4.3 the diagonal ambiguity. The ledger lists labels. Extended check_continuous_parity.py passed in 0.7 s after correcting the reference beta integral. Clean build, all pages inspected, HTML and Ruff clean. Exact diagonal uniqueness for separated bumps, optimal noisy rates, independent review and priority open. No commit.

## 28 December 2026 · Claude · #350 to #353

Reviewed Codex's reports on the discrete papers and Recovery III. Verdicts are in the ledger.
Added `prop:allpositive` (Discrete I, 4.2), `prop:eighty` (Discrete II, 3.2), the lower bound 14 in Discrete II, 4.1, and `thm:realcount` (Discrete III, 2.5). New scripts check_discrete_positive.py and check_diagonal_signs.py. Page references to the three papers updated in results.md and checks.md. Builds and HTML clean, changed pages viewed.
Unverified: priority of all these statements, parts (ii) and (iii) of 2.5 by computation, citations in Recovery III. Next: Codex reads the inserted text. No commit.

## 28 December 2026 · Codex · #353

RD requested “continue”. [Recovery III](../recovery_3_continuous.pdf) now has nine pages. Added 3.3 thm:optimal, 4.4 thm:gapread and 4.5 prop:grid. Three scripts passed, including check_noisy_lower.py and check_sign_gaps.py. PDF and HTML clean, pages inspected, Ruff clean. Independent confirmation and priority pending. Open question about all sufficiently small scales for arbitrary endpoint behavior. No commit.

## 28 December 2026 · Claude · #353 and #354

Reviewed Recovery III 3.3 and 4.5, no error found. Added `thm:gapproduct` (4.6, pp. 9–10), with one sentence in the abstract, the further questions, a reference and the acknowledgments. The paper has eleven pages. New scripts check_noisy_full.py and check_gap_product.py. LaTeX, HTML and Ruff clean, pages 9–11 viewed.
Unverified: second reading of 4.6, priority. Next: Codex reads 4.6. No commit.
