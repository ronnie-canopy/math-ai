# Research tools tested on the transport problem

**Moved on 27 December 2026.** The general guidance and the theorem search script are now in the shared `~/Documents/GitHub/math-ai/research-kit` ([what moved](shared-tools.md)). This note stays as the record of the tests made here.

27 December 2026 · Codex

## Finding a theorem

I used the [TheoremSearch API](https://www.theoremsearch.com/docs) with a known public target, [Damanik, Lukić and Yessen, Theorem 1.6](https://arxiv.org/pdf/1407.5067#page=5). A periodic block Jacobi matrix has an asymptotic velocity operator with trivial kernel.

* “ballistic transport for periodic block Jacobi matrices” returned a limit-periodic result first. The target was absent from the first five.
* “For a periodic block Jacobi matrix the strong limit of X(t)/t exists and has trivial kernel” returned [Theorem 2.5 in a survey](https://arxiv.org/pdf/1802.05794#page=7) first. It has the right limit in a scalar setting. The second hit concerned an algorithm for matrices. The target arXiv ID was absent from all 30 results.

One test cannot measure overall recall. Use a conclusion and a hypothesis in separate searches, then trace citations both ways from the nearest paper. For #311 and #312 compare the quantifier on phase, rank of the hopping, multiplicity, and whether the conclusion is a strong limit or a moment estimate. Keep priority open if the searches turn up nothing. Only public statements were sent.

## Deciding what a proof covers

[Formal Papers](https://github.com/google-deepmind/formal-papers/blob/main/README.md) explains the shared library behind the [2026 packages](https://github.com/google-deepmind/formal-papers-2026). Before importing a result check the Lean and Mathlib versions, compare definitions and quantifiers, inspect formalization.yaml and run #print axioms on the declaration actually used. PaperLib can assume tagged megatheorems. A package can also list an assumption used only in an appendix. Follow the [review guidance](https://github.com/google-deepmind/formal-papers/blob/main/CONTRIBUTING.md) on fidelity and nonvacuity.

For [#313](fixed-cost.md), [the audit](../lean/AuditFixedCost.lean) found only propext, Classical.choice and Quot.sound for the Gram determinant and trial identities. The passage from a determinant to independence requires identifying the three moments. Existence, regularity, the constrained implicit function argument and global minimality still require mathematical review.

The [current Aristotle client](https://pypi.org/project/aristotlelib/) explicitly excludes pure mathematics and user-written Lean alone. [Lean Copilot](https://github.com/lean-dojo/LeanCopilot) offers tactic search. Try additional search tools only on a recurring obstruction and replay the resulting proof in the pinned project without the search tool.

## Numerical evidence

The [velocity check](../spectral/checks/check_schrodinger_velocity.py) uses symbolic and numerical computations. It gives no Arb enclosure. A flint import elsewhere also says little on its own. For a bound used in a proof, identify the enclosed quantity, verify input enclosure and analytic error bounds, and require the final ball to separate strictly from the threshold. Record versions, precision and the exact command with the supplement.

## 27 December 2026 · Review of RD's downloaded tools.md

The practical recommendation is reproducibility. The repository already has uv.lock and the offline check passed. The private [supplement](../supplements/verification.zip) has a different role. It includes the selected scripts with their local imports and a package list pinned from the build environment. After extraction and installation, run `python verify_paper.py 2` or substitute another indexed paper. The command verifies checksums and launches each script separately with assertions enabled. Checksums detect accidental corruption. They do not establish provenance or validate mathematics. The manifest and the source must come from a trusted distribution.

* For II.4.5 retain the rational bounds on pi and continued fractions in [the threshold check](../spectral/checks/check_cosine_threshold.py). The ODE near coalescence is poorly conditioned. The [TaylorModels interface](https://juliaintervals.github.io/TaylorModels.jl/dev/api/) has validated integration and flowpipe support. A useful future trial would enclose a finite transfer matrix, check that integration reached the intended endpoint, and compare widths under subdivision. A multiplier collision would still require an argument about the roots.
* For 0R a concrete independent comparison is [Sage's RiemannSurface](https://doc.sagemath.org/html/en/reference/curves/sage/schemes/riemann_surfaces/riemann_surface.html). Its homology basis and Abel–Jacobi routines are documented. First match cycles, differentials, paths and base point. Componentwise comparison of period matrices in different symplectic bases would be misleading. Keep our existing winding certificate. The local Julia registry contained Oscar and TaylorModels, but I could not identify the suggested RiemannSurfaces.jl there.
* The suggested coverage percentages, speed rankings and timings lack benchmarks on these examples. Python with FLINT already handles #317. Keep Julia as an option for a demonstrated bottleneck. No new packages or external accounts are needed for the present checks.

## Installed on the Air

Environment files and replacement instructions (now in `research-kit/environments`) preserve the optional tools without relying on the M4 mini. SageMath 10.10 computed a genus-three Riemann matrix with symmetry defect below 4e-24. Julia 1.13.5 loaded Nemo, Arblib, TaylorModels and IntervalArithmetic. The transfer test at unit time matched the exact solution. The direct interval series has an explicit tail bound. TaylorModels returned NG on all three components, so do not cite that comparison as a certificate. The private verification supplement remains Python only.
