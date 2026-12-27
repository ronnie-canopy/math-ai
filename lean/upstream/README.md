# Three linear algebra contributions for review

This collection contains four machine-checked theorems. Each can be used with the [pinned Mathlib revision](https://github.com/leanprover-community/mathlib4/tree/fdeb93c1dc8f70bbe8a2aec134896d56e6af739e) without modifying Mathlib. The three patches show where the results could live upstream. They have not been submitted or accepted.

## Mathematics

**Sylvester’s criterion.** A Hermitian matrix is positive definite exactly when the determinant of every leading square block is positive. The new proof uses the existing determinant and positivity results for block matrices. Split off the last row and column. By induction the smaller block is positive definite. The ratio of the full determinant to the smaller determinant is positive and is the single entry of the Schur complement. This gives positive semidefiniteness, and the nonzero determinant upgrades it to positive definiteness.

The statement uses a partially ordered field with an involution and the order compatibility assumptions needed by the proof. The example in [Checks.lean](Checks.lean) recovers the real and complex formulation. The condition on the zero-by-zero block is harmless since its determinant is one.

**Where two projections agree.** For any idempotents P and Q, the kernel of P − Q is the sum of their common image and their common kernel. If Px = Qx, write x as Px + (x − Px). The two summands belong to the stated spaces. No commutation or finite dimension assumption is needed. Replacing Q by I − Q gives the decomposition used for Weyl projections.

**Adjoint pairs.** If B′(fx,y) = B(x,gy), a vector y is orthogonal to the image of a submodule S under f exactly when gy is orthogonal to S. Taking S to be the whole domain gives the kernel of g provided B separates the second variable. There is no positivity assumption.

The [orthogonality patch](patches/Orthogonal.patch) also corrects the order of arguments in the definition’s documentation. For B(x,y) = x₁y₂ over the integers, (1,0) lies in the right orthogonal complement of the whole plane but fails the corresponding left test against (0,1). The example verifies both claims directly in Lean.

## Files and verification

- [Candidates.lean](Candidates.lean) contains the four general results.
- [Checks.lean](Checks.lean) tests the applications and reports the axioms.
- [Projection.patch](patches/Projection.patch), [Orthogonal.patch](patches/Orthogonal.patch) and [PosDef.patch](patches/PosDef.patch) are separate proposed edits to Mathlib. The standalone project uses the original unpatched dependency.
- [verify.sh](verify.sh) builds the project and replays the exported proof dependencies using the two kernel checkers shipped with Lean 4.38.0-rc2.

With Elan installed, run these commands in this directory. The cache step limits downloads to the relevant modules and their dependencies.

~~~sh
lake exe cache get Mathlib.LinearAlgebra.Matrix.PosDef Mathlib.LinearAlgebra.Matrix.SchurComplement Mathlib.LinearAlgebra.Projection Mathlib.LinearAlgebra.SesquilinearForm.Orthogonal Mathlib.Analysis.RCLike.Basic
sh verify.sh
~~~

Expected axiom dependencies are subsets of propext, Classical.choice and Quot.sound. Both checkers should accept the export. Their acceptance verifies the formal statements. It does not establish novelty or suitability for inclusion in Mathlib.

## Provenance and status

The proofs were developed with OpenAI Codex. The earlier Sylvester formalization was written with Claude. This is an AI-assisted review package. Before any upstream proposal, a human Lean contributor would need to review the mathematics and implementation, take responsibility for the code, and follow [Mathlib’s contribution policy](https://leanprover-community.github.io/contribute/index.html). This document is not a pull request description.

The context lines in the proposed patches come from Mathlib. The upstream Apache 2.0 license is included in [MATHLIB-LICENSE](MATHLIB-LICENSE) for that material. No release license has been selected for the new work.

## Comparison and validation

[Atlas Lean PR 683](https://github.com/facebookresearch/atlas-lean/pull/683) reports a proof over the real numbers using Schur complements. The result here also applies to complex Hermitian matrices. The method and mathematical criterion are classical. The [Lean community archive](https://leanprover-community.github.io/archive/stream/113489-new-members/topic/Exclude.20zero.20terms.20from.20the.20sum.html) records earlier interest. The Mathlib source and public pull request search did not identify this general statement at the pinned revision. This search does not establish priority.

The adjoint statements use the current definition of IsAdjointPair. [Mathlib PR 44358](https://github.com/leanprover-community/mathlib4/pull/44358) proposes broader domains for that definition. Recheck its status before proposing the adjoint patch.

All three patches applied cleanly in a dry run against the pinned Git checkout. The three edited modules compiled in a separate copy. The standalone project built without warnings against unmodified Mathlib. Both Lean kernel executables accepted the export of all four results, with no axiom dependencies beyond propext, Classical.choice and Quot.sound. These checks did not run all of Mathlib’s downstream tests.
