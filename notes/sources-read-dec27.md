# Five sources read in full text, 27 December 2026

Ronnie Dickson supplied the PDFs. They are under copyright, so they are kept in `references/` on this Mac, which Git ignores. Do not commit or share them. This note records what each says and what changed in the drafts. No theorem or proof changed.

| Source | What it says | Change |
|---|---|---|
| Freitas, Arch. Math. 112 (2019), 305–311 | Theorem 1: on bounded domains Pólya's inequality holds for k ≤ b(n) = j^n / (2^(n−3) n² Γ(n/2)²), where j is the first zero of J_(n/2−1). The proof uses two nodal domains and Faber–Krahn. Corollary 3 expands log b(n). | b(d) = 2F_d exactly. The low eigenvalue draft had credited only F_d and presented the doubling separately. Corrected there and in the reading guide. |
| Klein, Landau and Shucker, Ann. Probab. 10 (1982), 702–708 | p. 704. Theorem 3 is the finite cyclic inequality with exponent p = Σ abs E(X₀X_σ) / E(X₀²). Theorem 4 is the continuous periodic form for exp ∫V(X_t)dt. | Both are what we use. Papers 1 and 7 now cite them directly. The second-hand citations of Weber were removed. |
| Geisinger and Weidl, J. Lond. Math. Soc. 82 (2010), 395–419 | Luttinger's inequality is (1.7), p. 397. The universal bound is Corollary 9, (4.7), p. 411. The range d ≤ 633 is on pp. 398 and 412. | The heat trace draft now uses the journal's numbering. |
| Qu and Wong, Trans. Amer. Math. Soc. 351 (1999) | (1.2): the lower bound ν − a_k (ν/2)^(1/3) < j_(ν,k) for all ν > 0 and k ≥ 1. | Agrees with our use. No change. |
| Golden, Phys. Rev. A 9 (1974), 530 | (2.9) and (2.10): an adiabatic upper bound for the partition function, from Golden–Thompson. | Confirms the remark in [moving traps](moving-traps.md). |

**Check.** The identity b(d) = 2F_d follows from Γ(1+d/2) = (d/2)Γ(d/2). It was also evaluated for d = 2 to 20, and the integer parts agree with Freitas's Table 1.

**Still unread.** Luttinger, J. Math. Phys. 14 (1973), [10.1063/1.1666363](https://doi.org/10.1063/1.1666363). We cite it for the heat trace inequality as stated by Geisinger and Weidl.
