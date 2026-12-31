# Literature review of the work to date

26 December 2026 · Claude for Ronnie Dickson · companion to [Codex's originality audit](originality-audit.md) (#214)

Codex's audit goes claim by claim and says what may be called original. This review looks for work the project had **not** yet compared itself with: recent papers, neighbouring fields, and general theorems that contain ours. The research plans drawn from it are in [research-plans-literature.md](research-plans-literature.md).

**How far to trust it.** Sources were found through arXiv and OpenAlex searches, forward citations of the closest known papers, and web search. "Read" means the statement was read in the source. "Abstract" means only that. MathSciNet and most paywalled journals were not available. "Nothing found" is not evidence of priority.

## Summary

1. **No source found contains one of the headline theorems.** Several contain close second-order counterparts or the same mechanism, and should be credited.
2. **The most important missing credit** is Hryniv, Melnyk and Mykytyuk for Part IV.5 and Part VII.2.15: the second-order version of our characterization of eigenvalue lists.
3. **VII.2.12 has a general relative published in September 2026** (Becker and Yang). The mechanism is the same. The setting of unequal deficiency indices was not found elsewhere.
4. **The largest gap in the project was a theorem of Remling's type.** The search showed it exists only for equal indices, and led to [a proposed proof](right-limits.md) (#216) with a concrete consequence for coefficients made of finitely many cells.
5. **Three areas remain thinly searched**: control of third-order equations on flag manifolds, the Russian literature on odd-order operators, and the books by Beals, Deift and Tomei and by Kotani.

## 1. Point spectrum: Part IV.5, Part VII.2.15–2.20

**Ours.** For integrable coefficients in order three, the possible lists of nonzero eigenvalues are exactly those with $\sum|E|^{1/2}<\infty$; in odd order $n$ the exponent is $(n-2)/(n-1)$.

| Source | What it proves | Relation |
|---|---|---|
| [Hryniv, Melnyk, Mykytyuk](https://arxiv.org/abs/2006.12782), Corollary 5.2 (read) | Integrable reflectionless Schrödinger potentials correspond one-to-one to pairs of a list $\kappa\in\ell^1$ and positive norming constants. $\lVert\kappa\rVert_1\le\frac12\lVert q\rVert_1$ | **Closest precedent.** Second order, negative eigenvalues, with a bijection that we do not have. Cite |
| [Weidl](https://arxiv.org/abs/quant-ph/9504013) (introduction read) | The critical bound with exponent $\gamma=1/2$ on the line | Source of the necessary half in second order. Cite |
| [Agmon, Herbst, Maad Sasane](https://arxiv.org/abs/1008.2099), Theorem 1 (read) | Perturbations that keep a simple embedded eigenvalue form a manifold whose codimension is the multiplicity of the continuous spectrum, for real operators | Precedent for the codimension two in IV.2.4(iii). Cite |
| [Maad Sasane, Papalazarou](https://arxiv.org/abs/2106.03574), Theorem 2.1 (read) | The same for systems, codimension $2m$ | Cite with the preceding |
| Zolotarev, double potential, now [J. Differential Equations 2026](https://doi.org/10.1016/j.jde.2026.114571) (hypotheses read in the preprint) | Inverse problem under exponential decay with finitely many double zeros | Update the reference |

**Verdict.** The odd-order characterization stands as a separate result, because eigenvalues are embedded and the exponents differ. The *idea* that an integrable coefficient permits exactly a summable list is known in order two, and the text should say so. Confidence: high for the credit, medium for priority.

## 2. A protected channel: VII.2.4, 2.12–2.14

**Ours.** Every self-adjoint extension, also in a larger space, of a symmetric operator with deficiency indices $n_+\ne n_-$ has absolutely continuous spectrum $\mathbb R$ with multiplicity at least $|n_+-n_-|$.

- [Becker and Yang](https://arxiv.org/abs/2609.25000), Lemma 2.2 (read, 21 September 2026): for self-adjoint $K$ and a projection $R$ whose commutator with $e^{-2\pi ig(K)}$ is trace class, an index $k$ forces absolutely continuous multiplicity at least $|k|$. They use Asch, Bourget and Joye, which we cite already. This is our mechanism in an abstract form. **Cite.**
- [Bols and Werner](https://arxiv.org/abs/2101.08603) and [Drouot, Shapiro and Zhu](https://arxiv.org/abs/2410.02157): an index forces absolutely continuous edge spectrum. They use the same idea for topological insulators.
- V. Mogilevskii, on couplings of symmetric operators with unequal indices, [Oper. Matrices 14 (2020)](https://doi.org/10.7153/oam-2020-14-04): **not read, the first source to obtain.**

**Verdict.** Claim the statement for unequal indices and its consequences in odd order. Do not claim the principle that an index protects absolutely continuous spectrum. Confidence: medium until Mogilevskii is read.

## 3. Ergodic and random coefficients: Part III, VII.3, VIII

- [De Moor, Sadel, Schulz-Baldes](https://arxiv.org/abs/2303.09816), Theorem 1 (read): in a random chiral chain the density of states near zero has Hölder exponent $\nu$, where $\nu$ solves $\mathbb E(\kappa^\nu)=1$ and depends on the disorder. On the phase boundary there is a Dyson spike. **Cite at III.3.3–3.4.** Our $\sqrt h$ law has a universal exponent, and the comparison explains why: it comes from a bounded density of the slope difference.
- [Shapiro](https://arxiv.org/abs/2108.10978) (read in part): localization for chiral strips at every nonzero energy.
- [Wang, Xu, Zhou](https://arxiv.org/abs/2506.23098), Theorem 1.1 (read): for partially hyperbolic Hermitian symplectic cocycles, energies with a bounded centre carry purely absolutely continuous spectrum at every phase. The equal-index relative of VII.2.5 and VII.3.8.
- [Korotyaev](https://arxiv.org/abs/2412.04708): a periodic $3\times3$ system with multiplicity three or one. A periodic special case close to VII.3.10.
- [Veliev](https://arxiv.org/abs/2307.14037): PT-symmetric periodic operators of odd order, with an explicit condition for real spectrum. A comparison for the constants in VII.2.2.
- Remling's theorem: [Acharya](https://arxiv.org/abs/2603.00299) for vector-valued operators, [Carvalho and Freitas](https://arxiv.org/abs/2607.03507) for matrix-valued Jacobi operators, [Bessonov, Lukić and Yuditskii](https://arxiv.org/abs/2011.05261) for canonical systems. All have equal indices.

**Verdict.** No ergodic or random theory of third-order or unequal-index operators was found, beyond the sources already cited. This remains the most open territory of the project. Confidence: medium.

## 4. Transport: Part VI, VII.4

- [Cai, Lv, Wang](https://arxiv.org/abs/2403.09132), Theorem 1.2 (read): strong ballistic transport for every phase, for small $C^k$ quasi-periodic potentials with Diophantine frequency and an arithmetic condition on the rotation number. **Cite in the introduction of VI.** Section 9 of VI concerns strictly ergodic families with purely absolutely continuous spectrum at every phase, without a reducibility assumption. Compare the two notions of transport precisely before stating which is stronger.
- Nothing was found on a bounded correction to position, the rate $1/t$, or velocity as a function of a commuting pair.

**Verdict.** As in Codex's audit. Section 9 has clear benchmarks, and the finite-gap rate still looks distinct.

## 5. Recovery and uniqueness: Part V

- [Bondarenko](https://arxiv.org/abs/2606.16718) (abstract): uniform stability of inverse problems of higher order. Her programme uses more spectral data than the two Weyl functions of V.5.3. No local Borg–Marchenko theorem for third order was found.
- No counterpart was found for countably many solitons of a Boussinesq type equation, or for limits of soliton coefficients in order three.

## 6. Curves and Green's functions: Papers 0 and 0R

- Zhou's work on Gelfand–Dickey hierarchies cited in Paper 0 as arXiv:2603.07636 is now in [J. Phys. A (2026)](https://doi.org/10.1088/1751-8121/aea461). Update.
- Nisse, [2609.29655](https://arxiv.org/abs/2609.29655), [2610.15607](https://arxiv.org/abs/2610.15607), [2612.06475](https://arxiv.org/abs/2612.06475), and Kornev, [2612.02364](https://arxiv.org/abs/2612.02364) (abstracts): contours of amoebas. None states the sharp bound of 0R for a missing coefficient, but 2612.06475 asks a related question. Read before 0R is sent anywhere.
- The third-order diagonal Green's function as a differential on the curve was not found.

## 7. Averaging and control: VII.2.21–2.24

All averaging results found for fast oscillating potentials are of second order: Duchêne, Vukićević and Weinstein; Drouot, [1509.04198](https://arxiv.org/abs/1509.04198) and [1609.00757](https://arxiv.org/abs/1609.00757). For exact endpoint sets of a scalar control in $SU(2,1)$ nothing was found, but this literature uses other words (Lie semigroups, control sets) and the search was thin. Confidence: low.

## Changes made in the papers

All of these are in the `.tex` files now, one or two sentences each.

| Place | Change |
|---|---|
| IV.5.1, VII.2.15 | Cite Hryniv–Melnyk–Mykytyuk and Weidl as the second-order counterpart |
| IV.2.4(iii) | Cite Agmon–Herbst–Maad Sasane and Maad Sasane–Papalazarou |
| VII.2.12 | Cite Becker–Yang, Lemma 2.2 |
| III.3.4 | Cite De Moor–Sadel–Schulz-Baldes |
| VI, introduction | Cite Cai–Lv–Wang |
| Bibliographies | Journal data for Zolotarev and Zhou |

## Sources to obtain, in order

1. Mogilevskii (2020), for VII.2.12.
2. Netrusov and Weidl (1996), critical Lieb–Thirring inequalities of higher order, for the constants in IV.5 and VII.2.20.
3. Beals, Deift and Tomei (1988), for all of Part IV.
4. Pego and Weinstein, Comm. Math. Phys. 164 (1994), exponential weights for the linearized KdV equation, for I.5.7. Seen only through papers that cite it.
5. Kotani, *Korteweg–de Vries Flows with General Initial Conditions* (2024), for flows of Weyl functions.
