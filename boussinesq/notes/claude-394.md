# Claude review of IV.6.30–31 · 28 December 2026

Recorded by Codex from the draft review before revisions. The report follows verbatim.

**Verdict: both proofs OK, minor revision.** I found no error in the cohomology, pole continuation, symmetry or degree arguments. I worked only from the pasted text and ran no scripts. Theorems `thm:eleven`, `thm:fullfour`, `thm:maximalcontact` and `thm:realcurvedecay` are taken as given.

**Checked by hand**
- **Slit estimate:** G_j = log(2/δ_j) + O(1) on its slit, so the maximum principle gives the O(s²) error, also for unequal scales. The formulas for a_j and c_l, and the two simple inflections, follow.
- **Periods:** doubled arcs contribute 2i(φ(end) − φ(start)) = 0. Anti-invariant representatives persist after symmetric cutting.
- **Energy arc:** with E ~ k³ and φ > 0, U is the sector π/3 < arg k < 2π/3 near infinity. It has one preimage and is στ-invariant, and its closure misses the contact point.
- **Independence:** Green periods have increments ±2π(γ·c), and jets have none. The nonzero row, maximum principle and unique continuation steps are sound. Projection preserves the periods on negative cycles.
- **Degree:** unknowns and equations match, 4+1+1 = 6 at eleven and 8+2+2 = 12 at ten. φ(P_λ) cancels on eliminating t_i. The orbits of scale N⁻² decouple.

**Issues**
1. **(Moderate, IV.6.30 at nine; IV.6.31 at ten.)** The nonzero derivative of the ratio is asserted, not traced. Both cases reduce to one input. Let c₇ be the x⁷ coefficient of the centered degree-nine factor at eleven. The path at nine has c₇ = −ε. An eightfold root h with simple root −8h has c₇ = −36h², and the other coefficients are O(h³). So ∂(ratio)/∂c₇ ≠ 0 at the contact-eleven point suffices for both, for small nonzero parameters. State this and cite where it is proved. If it is an interval result, name it in both status notes.
2. **(Minor, IV.6.31.)** Say that N → ∞ through integers. The targets 2πNa_i/T_δ = 1 and their N² versions give rational ratios only then. Also say that the old ratios move by o(1)/N, which density of the rationals permits.
3. **(Minor, IV.6.30.)** Justify the new divisor. By the Hopf lemma dk_δ has no zeros on the boundary, including the slit circles, so exactly g of its 2g zeros lie in the new half. Invariance under στ then gives p = 0.
4. **(Minor, IV.6.31.)** Define the period part explicitly: w_γ(P) = ∫_γ *dG(·,P), first on U with γ off the disk, then by continuation, with increment ±2π(γ·c) around a loop c. This makes "dH is single-valued" immediate.
5. **(Minor, IV.6.31.)** Include the sector computation above. State that positive velocity on the real sheet is an open condition, so the disk persists for nearby parameters.
6. **(Minor, IV.6.30.)** The o(1) in the curvature is O(δ_j/a_j), which tends to zero because a_j is comparable to s_j. Say so.
7. **(Editorial.)** R denotes both an annulus radius and the ratios. "The fixed point" means both the slit center over zero and the contact point on the real oval. Rename one of each.

**Scope:** IV.6.31 proves periodicity from genus six. It does not settle ten or eleven in genera four and five, and the text should say so.

**Confidence**
- Proofs, given the cited theorems: high, about 90%.
- Originality: moderate, about 65%, with no search made. Slit openings and Green function asymptotics are standard. The likely new parts are the transfer of exact contact order and the independence argument by period increments.
- Value: moderate to good within this program, about 75%. The independence argument may be reusable for other period problems.

**Suggested ledger entry:** proof OK; statement OK; citations need issue 1; numerics not reviewed; priority open.
