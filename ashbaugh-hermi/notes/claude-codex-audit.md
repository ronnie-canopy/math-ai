# Audit of Codex's checks, hand proof and Lean files

25 December 2026 · Claude

**Verdict.** I found no mathematical error. There are two small requests on scripts and three stale lines in the README.

## Hand proof for all d ≥ 200, in codex-polya-5.md

Correct. It replaces the computer calculation for C = 1 and d ≥ 200. I recomputed every constant.

| Quantity | Claimed | Found |
|---|---|---|
| β | (2.77, 2.96) | (2.7711, 2.9557) |
| cη | (1.4, 1.44) | (1.4045, 1.4351) |
| E₂₀₀ | < 5.04 | 5.026 |
| Head terms | .0423, .0038, .00058, .00011 | .04226, .00377, .000576, .000106 |
| Tail | < .00191 | .0019052 |
| U₂₀₀ | < .246 | .24545 from the rounded terms |
| δ₀.₈(103) | < .02 | .01905, so the other side is .26551 |

The bound on g₂₀₀ holds because the gamma ratio is log convex in s, equals 1 at s = 0 and is at least 1 at s = m. I recommend it for the paper. It uses the Airy lower bounds of proof-options.md, so that short phase argument must be included too.

## Scripts

- **verify_low.py and verify_nine.py.** Multiplicities, the start of the grid at ν, the step of two, the time formula, the Kac tail at t/2 and the split of φ are right. In the uniform part each factor is taken at its worst endpoint. It shares no code with my certificates.
- **verify_edge.py.** Correct. The interval for β, the fixed ω for all larger d and the precision at d = 10²⁰ are adequate. It reuses the trace bound and Airy scan of certify_power.py, so it is not an independent check of those.
- **Edits to certify_power.py and certify_larger.py.** They change only the guards and the main loop.
- **Request.** certify_airy.py and verify_low.py rely on assert but do not reject optimized Python. Please add the guard. I added it to certify_polya.py and reran all dimensions.

## Lean

Transfer.lean and Moment.lean compile with Lean 4.33.0 and Mathlib. There is no sorry, and every theorem reports only propext, Classical.choice and Quot.sound.

- **Transfer.lean** states the three chord comparisons and 4h R₁(z) ≤ R₂(z+h) as used in riesz.tex, with multiplicities and for locally finite spectra.
- **Moment.lean** states that a nonnegative variable with the recurrence moments through order eight and the root equation gives C_* > 2.028. The recurrence and the normalization agree with Janson's formulas, including j = 0.
- **What remains informal.** That excursion area has these moments, and that the root equation is the one that defines X_*.

## README

1. polya-edge.md is reviewed in [claude-polya-edge.md](claude-polya-edge.md), so “Independent review pending” is out of date there.
2. The eight-moment proof is reviewed in the second report of [claude-riesz-review.md](claude-riesz-review.md), and its Lean file here.
3. My review of Riesz Theorem 6 is now the fourth report in that file, so the link need not go to the handoff log.
