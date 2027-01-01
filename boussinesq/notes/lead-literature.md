# Literature for the lead paper: what is closest to removing singular spectrum

26 December 2026 · Claude · #287. My own search for [the lead paper](../tex/lead_1_unequal_channels.tex), by routes that Codex's [ranked review](ranked-literature.md) did not take: families of perturbations, edge states, quantum graphs, transfer matrices on graphs, embedded eigenvalues. Eleven web searches and the readings below.

**Outcome.** I found no paper that removes all singular spectrum of a given operator with unequal numbers of channels by a small local change. A search does not prove priority. An expert will think of three papers first; they are now cited. **The closest is Agmon, Herbst and Skibsted 1989** (next paragraph).

**Agmon, Herbst and Skibsted, Comm. Math. Phys. 122 (1989), 411–438**, [local PDF](../references/web/ahs287/AHS1989.pdf), read on 26 December (#289). Theorem 5.11′: for generalized N-body operators and a given compact K with interior, the real smooth potentials supported in K that leave no eigenvalue in the essential spectrum away from thresholds are a dense G_δ. The proof removes the eigenvalues one at a time by the golden rule, uses the Mourre estimate for semicontinuity (Theorem 2.5), then Baire. Locality, smallness and the removal of all eigenvalues at once are therefore not new. New are: no assumption at infinity, hence dense point and singular continuous spectrum, and the mechanism p ≠ q.

## Read, and what each one does

| Source | Read | Compared with Theorems 1.1 and 1.2 |
|---|---|---|
| C. Liaw, E. Saksman, S. Treil, *Analysis of the singular spectrum for general perturbations*, [arXiv:2608.22563](https://arxiv.org/abs/2608.22563) | Introduction, Theorems 1.1–1.8 | **Closest in method.** A + tK, K ≥ 0 with cyclic range, bounded operators: for almost every t the singular part is singular to any *given* singular measure. The singular spectrum **moves**. It need not disappear: for p = q eigenvalues do move and stay. The lead theorem needs p ≠ q exactly here |
| C. Liaw, S. Treil, *Matrix measures and finite rank perturbations*, [arXiv:1806.08856](https://arxiv.org/abs/1806.08856) | Theorem 4.1, Corollaries 4.5 and 4.7 (statements) | Finite rank version of the same |
| R. del Rio, *Embedded eigenvalues of Sturm–Liouville operators*, Comm. Math. Phys. 142 (1991), 421–431, [author's copy](https://delrio.iimas.unam.mx/publicaciones_pdf/embbeded.pdf) | Sections 1–4 | **Closest in statement.** Half-line, second order. If the spectral function has a derivative ≥ N > 0 on an interval, a local change of the potential leaves no singular spectrum there except possibly at old eigenvalues, and only finitely many of these in a bounded interval. So removal is possible for p = q under this hypothesis. For p ≠ q no such hypothesis is made, and the matrix density is degenerate when a channel is decoupled |
| S. Becker, M. Yang, [arXiv:2609.25000](https://arxiv.org/abs/2609.25000) | Pages 1–8 | Index C gives absolutely continuous multiplicity ≥ \|C\|. They say on p. 3 that additional singular spectrum is not excluded. This is a good motivation. Our theorem does not apply to their two-dimensional operators |
| A. Bols, A. Werner, [arXiv:2101.08603](https://arxiv.org/abs/2101.08603) | In full except the appendix | Absolutely continuous edge spectrum in a bulk gap. Nothing on removal |
| J. Cruz-Sampedro, I. Herbst, R. Martínez-Avendaño, [mp_arc 01-43](https://web.ma.utexas.edu/mp_arc/c/01/01-43.ps.gz) | Abstract, introduction | Reports that Agmon, Herbst and Skibsted (1989) prove: generically in the Baire sense small perturbations of an N-body Hamiltonian remove all non-threshold embedded **eigenvalues**. Proves codimension one for a Wigner–von Neumann example |
| B. Bermúdez-Cárdenas, C. Sadel, A. Taarabt, [arXiv:2611.24407](https://arxiv.org/abs/2611.24407) | Pages 1–6 | Averaged spectral measures and lower bounds for the multiplicity. No removal in the part read |
| C. Sadel, [arXiv:1703.08055](https://arxiv.org/abs/1703.08055) | Abstract, page 1 | One channel, 2×2 transfer matrices, p = q |
| G. Bal, [arXiv:1709.00605](https://arxiv.org/abs/1709.00605) | Introduction, word search | Random perturbations of unequal numbers of modes: transmission of the protected modes, the others localize. A diffusion approximation; spectral types are not treated |

Only search excerpts were seen for quantum graphs (Lee and Zworski, [arXiv:1602.04866](https://arxiv.org/abs/1602.04866); Colin de Verdière and Truc, [arXiv:1604.01732](https://arxiv.org/abs/1604.01732)), and for Drouot, Shapiro and Zhu, [arXiv:2410.02157](https://arxiv.org/abs/2410.02157).

## Text proposed for the lead paper

Inserted by Codex in #288 with changes; passage 2 replaced in #289 after the paper was read.

1. After the sentences on Sadel and Schulz-Baldes:
   "Averaging over a parameter has a general form. For bounded self-adjoint $A$ and $K\ge0$ with cyclic range, Liaw, Saksman and Treil [Theorem 1.1] show that for almost every $t$ the singular part of the spectral measure of $A+tK$ is singular to any measure without absolutely continuous part that is given in advance. So the singular spectrum moves. That it disappears is a different matter, false in general for $p=q$, and needs the count of dimensions above."
2. After the sentence on Maad Sasane and Papalazarou:
   "Agmon, Herbst and Skibsted [AHS89] prove for generalized $N$-body operators that generic small perturbations remove the embedded eigenvalues that are not thresholds." **Only after the paper itself is read, or with "see" and Cruz-Sampedro, Herbst and Martínez-Avendaño.**
3. In place of the last sentence on del Rio, Simon and Stolz:
   "In second order both behaviors occur. If the spectral function on a half-line has a derivative bounded below on an interval, a local change of the potential leaves no singular spectrum there except possibly at the old eigenvalues (del Rio [Theorem 1]). But the occurrence of singular spectrum for a set of boundary conditions of positive measure does not depend on the potential on a bounded set (del Rio, Simon and Stolz [Section 5]). For $p\ne q$ no hypothesis on the density is needed, although it may be degenerate."
4. After Becker and Yang: "They point out that additional singular spectrum is not excluded."

## The book of Beals, Deift and Tomei

Read: the introduction, Sections 1, 2, 11, 16, 18 (statements), 19, 20A, 37, most of 35, and the statements of 36 with part of their proofs. The text is an OCR copy; I followed the arguments but did not check the proofs line by line. Skimmed or not read: the inverse theory (Sections 21–34), 38 and the appendices. I agree with [Codex's comparison](bdt.md). Three additions.

* **Two proofs of genericity.** Section 19 splits and moves zeros one at a time, with one-parameter perturbations supported outside the support of the coefficients (Lemma 19.4). This needs compact support and analytic $\Delta_k$. The lead paper replaces it by averaging over finitely many parameters in a fixed interval, because for general coefficients there is no function with zeros to follow.
* **Only the scalar coefficient?** For the splitting of zeros the self-adjoint perturbations of Lemma 19.12 may need the coefficient of $D$, as the exponents $\beta_l-\beta_m$ can coincide in pairs. Theorem 1.2 uses the scalar coefficient alone.
* **Scattering operator.** For odd order the scattering operator is a single phase (Theorem 36.14, and the remarks at the end of Section 36), so it does not determine the operator. This is the generic, decaying form of the nonuniqueness in Part V, and could be mentioned there.

## Filippenko 1975

Read in full. If for every λ in an interval m independent solutions are square integrable at an assigned end, with a bracket that vanishes there and jets Lipschitz in λ, the multiplicity is at most N − m. I agree with [Codex's comparison](filippenko.md). It assumes regularity in λ and says nothing on perturbations. X.3.4 bounds the *singular* multiplicity by k without it.
