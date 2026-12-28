# Literature and theorem review, trims and better bounds

Claude for Lotfi Hermi · 27 December 2026 · [Sources before this review](../archive/before-flow-review/)

The mathematical verdict and the literature assessment are separate below. No mathematician has reviewed the papers. MathSciNet was not searched, and a search with no match leaves priority open.

## Bounds that improved

| Paper | Before | Now | Depends on |
|---|---|---|---|
| [Pólya, Theorem 1.7](../papers/polya-low-eigenvalues.pdf) | k ≤ (3.8d)^(d/2) from d = 5,200,000 | also k ≤ (4.5d)^(d/2) for all large d, without an explicit threshold | Peteranderl, arXiv 2612.37724, Theorem 1(ii), and Goel, Hexagon 2612.09361, Sections 3 to 5 |
| [Berezin, Theorem 1.2](../papers/berezin-volume-shift.pdf) | shift 1/3 by hand | shift 1/2 by hand, with a shorter proof | Paper 1 and Goel's remainder estimate, which is proved in the paper |
| [Berezin, Corollary 7.1](../papers/berezin-volume-shift.pdf) | ball asymptotically optimal for orders σ ≥ 2 | for σ ≥ 1, and a smaller constant for σ < 1 | Peteranderl and Goel as above |

The sharp constant in Theorem 1.1 of the Berezin paper is still πe/6. The hand constant 1/2 only concerns the proof without a computer. Numerical search suggests that the same two bounds could give about 0.88 by hand.

For Pólya, a floating point linear program puts the limit of the commutator method near C = 4.3 with the second Riesz mean and near C = 4.8 with the first. Neither number is claimed in the paper. Codex's [hand argument](finite-cycle-and-goel.md) for the numerical step of Theorem 1.7 is correct. I recomputed all seven sets of Bernstein coefficients, the integrals and the final sum with separate code. The theorem no longer carries the label computer assisted. [FirstOrder.lean](../lean/FirstOrder.lean) proves the pair inequality and the majorant with no assumption.

The explicit thresholds in Theorems 1.5 and 1.6 of the Pólya paper, and the constants in the stability theorems of the graphs paper, are not optimal. I did not improve them. The main constants of papers 1, 2 and 3b are sharp as stated.

## Theorem review

Checks by hand, with independent numerics where a number is named. No mathematical error found in the statements that remain.

- Berezin: the new proof of Theorem 1.2, Proposition 2.1, Corollary 2.2, the constants κ_σ in Corollary 7.1. The step z > 4d uses λ₁ ≥ πe d/2 from the conventions.
- Pólya: Theorem 1.7. Two points of exposition were corrected after Codex's note. The limit is now taken for a fixed a < e/√C, and a grid of times is refined only after d → ∞. The sentence that called 1.423² a rounded value of C_* was wrong and is fixed. 1.423² = 2.0249 is slightly below C_* = 2.02886.
- The proofs of Peteranderl and Goel were used as stated. I did not check them in full.
- Programs rerun and passed: certify_first_order, certify_larger, certify_commutator, certify_dimension, certify_shift, check_dirichlet_shift and the shared heat check.

## Literature

| Source | Overlap | Action |
|---|---|---|
| [Goel, Hexagon 2612.09361](https://hexagonmath.org/pdf/2612.09361v1), Theorem 1.1 and Section 5 | Pólya for k ≤ (3.330625d)^(d/2) in large dimensions. The same limit function Θ as in papers 1, 3a and 4 | Credited in all three |
| [Peteranderl, arXiv 2612.37724](https://arxiv.org/abs/2612.37724), Theorem 1(ii) | Sharp operator-valued Lieb–Thirring inequality of order one in high dimension | New input |
| Klein, Landau and Shucker 1982, Theorem 3, through [Weber, arXiv 2504.11198](https://arxiv.org/abs/2504.11198), Theorem 2.1 | The scalar Gaussian inequality on a finite cycle | Credited in papers 1 and 7. The 1982 text has now been read, see [the sources read](sources-read-dec27.md) |
| [Gan, Jiang and Lin, arXiv 2507.20330](https://arxiv.org/abs/2507.20330) | Melas-type terms with the moment of inertia | Reference updated |
| [Li, arXiv 2610.27707](https://arxiv.org/abs/2610.27707) and [He and Wang, arXiv 2402.12093](https://arxiv.org/abs/2402.12093) | Pólya on spherical shells and on thin products | Added to related work |
| [Wang and Xie, arXiv 2611.01741](https://arxiv.org/abs/2611.01741) | Commutators with the coordinates | Already cited. Closest method |
| [Chen and Yang, arXiv 2607.25927](https://arxiv.org/abs/2607.25927) | None found with paper 6 | None |
| Palacios Vilela, DOI 10.5281/zenodo.25459670 | Determinants in the [width note](graph-width-referee.md) only | Cite if that note enters paper 7 |

For papers 3b, 5, 6 and 8 the searches found no earlier match.

## What was cut

Everything below is kept in [the earlier sources](../archive/before-flow-review/).

- **Heat trace bound, 21 to 16 pages.** The rate of convergence, two corrections for the tree transform, and the appendix on thermal localization.
- **Berezin, 16 to 14.** The older proof of the hand constant and the section on the coefficient at large order.
- **Moving domains, 33 to 31.** The outward and return legs, the slope remark and the effective wall displacement. Two arguments became remarks.
- **Gaussian graphs, 28 to 25.** Duplicate proofs, a weaker lower bound, the iteration and the case of large root weights.
- **Pólya, 19 to 22.** It grew because of Theorem 1.7. The case C = 3/2 left Theorem 1.5, since Theorem 1.6 has a better threshold.

Moving domains is still the longest paper, and the natural cut is to split it. That is a decision for Lotfi.
