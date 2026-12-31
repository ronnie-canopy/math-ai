# Eight sources read from the originals, 27 December 2026

Ronnie Dickson supplied the PDFs. They are under copyright, so they are kept in `references/` on this Mac, which Git ignores. Do not commit or share them. This note records what each says and what changed in the drafts. No theorem or proof changed.

| Source | What it says | Change |
|---|---|---|
| Freitas, Arch. Math. 112 (2019), 305–311 | Theorem 1: on bounded domains Pólya's inequality holds for k ≤ b(n) = j^n / (2^(n−3) n² Γ(n/2)²), where j is the first zero of J_(n/2−1). The proof uses two nodal domains and Faber–Krahn. Corollary 3 expands log b(n). | b(d) = 2F_d exactly. The low eigenvalue draft had credited only F_d and presented the doubling separately. Corrected there and in the reading guide. |
| Klein, Landau and Shucker, Ann. Probab. 10 (1982), 702–708 | p. 704. Theorem 3 is the finite cyclic inequality with exponent p = Σ abs E(X₀X_σ) / E(X₀²). Theorem 4 is the continuous periodic form for exp ∫V(X_t)dt. | Both are what we use. Papers 1 and 7 now cite them directly. The second-hand citations of Weber were removed. |
| Geisinger and Weidl, J. Lond. Math. Soc. 82 (2010), 395–419 | Luttinger's inequality is (1.7), p. 397. The universal bound is Corollary 9, (4.7), p. 411. The range d ≤ 633 is on pp. 398 and 412. | The heat trace draft now uses the journal's numbering. |
| Qu and Wong, Trans. Amer. Math. Soc. 351 (1999) | (1.2): the lower bound ν − a_k (ν/2)^(1/3) < j_(ν,k) for all ν > 0 and k ≥ 1. | Agrees with our use. No change. |
| Golden, Phys. Rev. A 9 (1974), 530 | (2.9) and (2.10): an adiabatic upper bound for the partition function, from Golden–Thompson. | Confirms the remark in [moving traps](moving-traps.md). |

**Check.** The identity b(d) = 2F_d follows from Γ(1+d/2) = (d/2)Γ(d/2). It was also evaluated for d = 2 to 20, and the integer parts agree with Freitas's Table 1.

## Luttinger (1973), read later the same day

Luttinger, J. Math. Phys. 14 (1973), 586–593, [10.1063/1.1666363](https://doi.org/10.1063/1.1666363).

- **What it proves.** The heat trace does not decrease under Steiner symmetrization, (3.11). Repeating in all directions gives comparison with the ball, (3.22). The text says that the argument holds in every dimension with trivial changes. The factor ½ in front of the Laplacian only rescales time.
- **What it leaves open.** Domains are bounded. The multiple rearrangement inequality (2.9) is stated with its proof deferred to a later paper. Footnote 10 says that the limit over all directions needs justification and that the paper aims at results rather than rigour.
- **Why this matters here.** We apply the inequality to every open set of finite volume and to products in high dimension, so the 1973 paper alone is not enough.
- **What closes the gap.** Brascamp, Lieb and Luttinger, J. Funct. Anal. 17 (1974), 227–237, prove the general rearrangement inequality. Frank, [arXiv 2207.05153](https://arxiv.org/abs/2207.05153), Corollary 6, states the heat trace comparison for every open set and all t > 0, under a condition on the potential that reduces to finite volume when V = 0. The proof on p. 9 was read. It bounds the Dirichlet kernel by the free kernel, applies the 1974 theorem to the product formula, and uses the smooth boundary of the ball in the limit.
- **Change.** Five drafts now cite all three. The 1974 paper was read later the same day, see below.

No theorem or proof of ours changed.

## You (2003), read the same day

You, Potential Anal. 18 (2003), 219–250, [10.1023/A:1020992608191](https://doi.org/10.1023/A:1020992608191). The introduction and the main statements were read. The proofs were not checked.

- **What it proves.** Theorem 2, p. 221. Let D be a bounded planar domain, symmetric in the y-axis and convex in x, with largest half width b. Let D₊ be its right half. The ratio of the heat traces of D₊ and D is at most the same ratio for the intervals (0,b) and (−b,b), for all t > 0. Symmetric potentials increasing in x > 0 are allowed.
- **Relation to our drafts.** None of our theorems compares a domain with half of itself. The result is planar and has no uniformity in dimension. No overlap was found, and no citation was added.
- **A small confirmation.** Formula (2), p. 221, states Luttinger's inequality for every domain of finite volume and credits Luttinger.

## Brascamp, Lieb and Luttinger (1974), read the same day

J. Funct. Anal. 17 (1974), 227–237, [10.1016/0022-1236(74)90013-5](https://doi.org/10.1016/0022-1236(74)90013-5).

- **What it proves.** Theorem 3.4, p. 233, is the rearrangement inequality for a product of any number of nonnegative functions of several variables, evaluated at linear combinations of the variables. Theorem 1.2, p. 229, is the case of one variable.
- **The step Luttinger left open.** Lemma A.1, p. 233, proves that suitable repeated Steiner symmetrizations of a bounded measurable set converge in measure to the ball of the same measure. This is the limit that footnote 10 of the 1973 paper left without justification.
- **What it does not state.** It has no statement about heat traces. That step is Frank, Corollary 6, so both citations are needed.
- **Change.** The heat trace draft now cites Theorem 3.4 by number.
