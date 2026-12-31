# Literature review by publication priority

26 December 2026 · Codex · #284 · Private working assessment

Use the labels when the papers move. Claude's current split assigns removal to X, prescribed multiplicity to XI and random cells and zero energy to XII. This pass compares theorem statements and selected proof passages. It does not certify priority or independently validate the manuscript proofs. The searches included public full texts, arXiv literature search, publisher and author pages, Russian title searches, the repository's existing papers and its earlier audits. Search summaries were used to locate sources. Only passages checked in the texts support the comparisons below.

## 1. IX · What makes the inverse theorem distinctive

**Proposed lead.** For scalar self-adjoint differential operators of odd order n = 2k+1 in the stated class of smooth integrable coefficients, the draft characterizes the entire point spectrum by summability of |E|^((n−2)/(n−1)). Two coefficients suffice for the inverse direction and the multiplicities can be prescribed independently from 1 to k. The separate compact-support assertion concerns finite lists avoiding zero, inside an arbitrarily prescribed interval.

The word *entire* matters. The four claims to keep separate are necessity with multiplicity, construction without extra eigenvalues, independent multiplicities including at zero, and support control for finite nonzero lists. See `thm:oddeigen`, `thm:oddpoint`, `thm:oddmultiplicity`. The linear estimate in the first theorem has a small-norm hypothesis. Dilation gives finiteness for general norms.

### Direct and neighboring inverse results

| Source and passage | Consequence for the introduction |
|---|---|
| [Hryniv, Melnyk and Mykytyuk, Thm 3.1, pp. 12–13](https://arxiv.org/pdf/2006.12782#page=12) | This is an exact list with norming constants. In the reflectionless Schrödinger case the prescribed negative energies are −κ² with summable κ. Give full credit for exact countable realization and norming data. The location inside the continuum, the odd scalar equation and the multiplicity range distinguish IX. |
| [Gesztesy and Teschl, Thms 3.2 and 4.1](https://radon.mat.univie.ac.at/~gerald/ftp/articles/DComm.pdf#page=8) | Finite insertion with control of the other spectral data has a substantial history. The construction starts with admissible solutions satisfying their endpoint hypothesis (H.3.1). It supplies no automatic fixed-support theorem for the odd equation. |
| [Liu and Lyu, Thm 1.2](https://arxiv.org/pdf/2207.00194#page=3) | A countable list in the discrete band, including resonant pairs, is achieved by square-summable solutions for prescribed half-line boundary angles. One can set every angle equal. The theorem gives inclusion and an envelope h(n)/(1+n) for h tending to infinity. It does not assert exclusion of additional eigenvalues or an integrable-coefficient criterion. |
| [Khapre, Lyu and Yu, Thms 1.1–1.4](https://arxiv.org/pdf/2312.15866#page=3) | The half-line Dirac construction accommodates distinct countably many real energies, smooth coefficients and prescribed angles. The sharp decay threshold and slowly growing numerator concern a different norm. Avoid claiming novelty for smooth countable embedding alone. |
| [Papanicolaou, §2, Prop. 1 and construction](https://arxiv.org/pdf/2110.00739#page=3) | Even fourth-order operators already exhibit positive embedded levels with piecewise constant compactly supported potentials. The existence of an embedded level with compact support is too broad a claim. |
| [Aktosun, Ercan and Unlu, §3 and conclusion](https://arxiv.org/pdf/2611.05613#page=12) and [Sawada–Kotera comparison, §4](https://arxiv.org/pdf/2606.15090#page=9) | Finite soliton parameters and bound-state data are prior tools. Identify the differential reduction and the map from poles to real energies before equating a pole count with a point spectrum. The latter source explicitly works with simple bound states in the indicated construction. |
| [Zolotarev, Remark 2.5](https://arxiv.org/pdf/2406.07947#page=22) and [double potential, Lemma 2.3](https://arxiv.org/pdf/2511.01516#page=16) | The first finiteness assertion has hypotheses (1.12) and (2.27). The second counts zeros of a transmission entry in specified sectors. Neither statement identifies the admissible countable lists of IX. Keep the distinction between a scalar potential and the first derivative coefficient. |

**Resolved.** [Beals, Deift and Tomei, §§16, 19, 36–37](bdt.md) treat pole insertion in the generic class with no odd-order point spectrum. Remark 37.50 flags the nongeneric soliton case. [Korotyaev, p. 2](https://arxiv.org/pdf/1605.01842#page=2) makes an absence remark in a discussion of open sectors. A real boundary energy requires its own argument. See also the [previous audit](originality-audit.md) for the direct Deift–Tomei–Trubowitz and Behncke–Hinton comparisons.

### The constant 8 and the summability exponent

**New citation recommendation for IX.3.1, `thm:cost`.** In [Dhar and Kong, Thm 1.2, (1.5), pp. 297–298](https://files.ele-math.com/articles/mia-19-22.pdf#page=2) the classical second-order Lyapunov inequality uses the positive part of the coefficient, with sharp numerator 4 for unit leading coefficient. Their third-order problems have different boundary conditions. The connection here is with the second-order comparison they recall.

In the manuscript let f be the square root of the rescaled modulus. The flux gives f″ + (V−3θ′²)f/4 = 0. On a regular nodal interval of length L the comparison would give L times the integral of V positive at least 16. This explains the scale of the constant. In IX the limiting interval is obtained by compactness and its endpoints need not be zeros of the approximating functions. Thus the classical inequality cannot simply be applied to that interval. Retain the one-sided argument up to the first zero, the distributional step forcing the scalar budget to cover the support, and the proof of equality rigidity.

The normalized constraint QP ≥ 16 gives the weighted constant 8√(αβ) by elementary minimization. The strongest contribution here is the full attainable region for the two budgets, the single-level realization, and convergence to a squared tent with a concentrated derivative coefficient and a scalar plateau. Compare [Hundertmark, Lieb and Thomas, Thm 1 and discussion of measures](https://arxiv.org/pdf/math-ph/9806012#page=3) for a different sharp one-dimensional problem with a point-mass extremizer. Avoid claiming novelty for concentration in isolation.

[Förster and Östensson, Thm 1.6, (1.20)](https://arxiv.org/pdf/math-ph/0412054#page=10) give the negative-part bound for even order 2ℓ with exponent 1−1/(2ℓ). Substitution 2ℓ = n−1 gives exactly the IX exponent for n ≥ 5. Cite this theorem directly beside `thm:oddeigen` in addition to the fourth-order reference EE08. The new burden is to control embedded energies through the odd equation and prove the converse. For n = 3 compare the preceding Hundertmark–Lieb–Thomas result.

### Persistence and codimension

[Agmon, Herbst and Maad Sasane, Thm 3](https://arxiv.org/pdf/1008.2099#page=18) construct a manifold preserving at least one level from a multiple one. [Maad Sasane and Papalazarou, Thm 2.1](https://arxiv.org/pdf/2106.03574#page=3) and [Maad Sasane and Treschow, Thm 1.3](https://arxiv.org/pdf/2304.07601#page=3) give local manifolds of codimension 2m for real Schrödinger systems with constant and periodic asymptotics respectively. In the latter, 2m counts unit-modulus Floquet multipliers. This m is not the multiplicity μ of the embedded eigenvalue in IX.

For `thm:persist` emphasize retaining **full multiplicity** at a nearby energy and the one-coefficient assertion. The formula μ²−1+2μ separates no splitting from no coupling to the channel. The first-order count alone does not prove surjectivity. The multiple-energy statement is separate from single-coefficient variation. Do not describe embedded-eigenvalue manifolds themselves as new.

## 2. VI · Transport and the precise question answered

[Damanik, Malinovitch and Young, §4.3, Questions 4–6](https://arxiv.org/pdf/2403.19618#page=15) give three different benchmarks. Question 5 is framed in the finite-gap reflectionless context. Question 6 asks for a dense set in the Sodin–Yuditskii class. Question 4 has broader single-operator hypotheses. Lead with `thm:hulltransport` and its homogeneous application. State pure absolute continuity at **every phase**, continuity, minimality and unique ergodicity. Explain where the all-phase hypothesis is verified in each application.

* [Zhang and Zhao, Thm 1](https://arxiv.org/pdf/1512.02195#page=2) control moments with different phase quantifiers for the bounds. A growth exponent alone does not identify the signed strong limit.
* [Kachkovskiy](https://arxiv.org/pdf/2001.01314#page=1) obtains strong convergence through dual exponential dynamical localization. [Ge and Kachkovskiy, Thm 2.2 and §2.4](https://arxiv.org/pdf/2009.02896#page=10) already obtain an all-phase strong limit on K under quantitative reducibility in expectation, with global applications. The defensible comparison is the sufficient hypothesis and the passage from a hull to every phase. For almost Mathieu keep all three quantifiers, subcritical coupling, arbitrary irrational frequency and every phase.
* [Han and Gomez Solis, Thm 1.1](https://arxiv.org/pdf/2509.16787#page=3) impose a quantitative approximation condition on successive periods. Compare assumptions before claiming an extension. Pure AC throughout the hull is a substantive condition in its own right.
* For `thm:finitegapvelocity` pair the bounded correction with `thm:rateobstruction`. The inverse-time operator norm estimate and the obstruction from infinitely many gaps make a stronger story than qualitative transport alone. The previously reported [Zenodo item](https://doi.org/10.5281/zenodo.25039186) could not be recovered by title or identifier. It remains an unresolved priority warning, not a verified proof. [You's survey](https://doi.org/10.1063/5.0311756) is still wanted for its bibliography and the exact formulation of current problems.

## 3. X · Removing singular spectrum, X.4.2 and X.5.1–3

The best claim combines fixed exterior coefficients, smooth perturbation in an arbitrary interval, one prescribed coefficient, and the sharp remaining dimension. The details differ between the scalar density estimate and the higher coefficient results.

* [Sadel and Schulz-Baldes, Thm 1 and §8](https://arxiv.org/pdf/0902.1935#page=28) explicitly separate a single random interaction from its environment. Credit this local averaging mechanism. Their theorem uses the random time-reversal model, odd channel number and a distributional hypothesis for purity. The smooth single-coefficient transfer argument for arbitrary backgrounds needs its own proof.
* [Carey, Phillips and Schulz-Baldes, pp. 1–2](https://arxiv.org/pdf/1604.06994#page=2) explain kernel parity in the real skew-adjoint Fredholm setting. The embedded zero mode lies in essential spectrum, so the original operator at zero is outside that framework. The candidate distinction is the precise exterior-space test, the quotient by invisible polynomial directions, and the minimum achieved by small perturbations. Avoid claiming a new general parity invariant.
* Keep del Rio's fixed-energy comparison and the boundary-parameter quantifiers of del Rio–Simon–Stolz. The [smooth extension](smooth-parity.md) still needs independent review before using it as the main claim.

## 4–6. Shorter comparisons after the split

**XI.4.1, prescribed multiplicity.** [Gesztesy and Sakhnovich, introduction](https://arxiv.org/pdf/math/0112132#page=1) construct matrix Schrödinger potentials with prescribed finite bands at uniform maximum multiplicity. [Gesztesy and Yuditskii, Thm 2.9](https://arxiv.org/pdf/math/0603103#page=13) prove uniform multiplicity two on the homogeneous spectrum in their class. [Bessonov, Lukić and Yuditskii, Thms 1.1–1.2](https://arxiv.org/pdf/2011.05266#page=4) use Dirichlet regularity, Widom and direct Cauchy theorem hypotheses. [Fillman, Li, Lukić and Zhou, Thm 1.2](https://arxiv.org/pdf/2508.01132#page=4) assume almost periodic data and spectral regularity in their NLS problem. None of these statements gives the scalar cubic multiplicity function 1+𝟙(K₁)+𝟙(K₂) for two arbitrary compact sets. Do not infer almost periodicity from that prescription.

**VIII, coexistence.** [Zhang, Thm 1(a)](https://arxiv.org/pdf/1508.02787#page=2) locates localized and absolutely continuous behavior in specified energy windows for almost every phase and frequency in the indicated regime. Compare also [Bjerklöv and Krikorian](https://arxiv.org/pdf/1901.04418). Focus the claim on dense embedded levels in an AC interval at every phase for a smooth scalar flow. The displayed theorem gives I = (−sa,sa) for some positive s and a. My previous summary overstated this as a prescribed interval. Cite a separate translation or scaling argument for a stronger formulation.

**XII, behavior at zero.** [De Moor, Sadel and Schulz-Baldes, Thm 1](https://arxiv.org/pdf/2303.09816#page=3) identify the off-critical SSH pseudogap exponent. [Krishna and Bhatt](https://arxiv.org/pdf/2107.08518#page=1) discuss changes in the Dyson law for broad hopping distributions. Lead with the inverse prescription up to constants under the precise shape conditions. The occurrence of power laws and logarithmic singularities is established territory.

## Editorial order and next checks

1. IX remains first for a specialist reading. Resolve the book's treatment of allowable poles before claiming priority for the insertion method. Have a referee check exclusion of additional eigenvalues in the limit separately from construction of each target level.
2. VI has the clearest external question. Ask for an audit of phase uniformity for a fixed vector and the separate operator-norm estimate. Recheck the new literature under both signed velocity and strong ballistic transport.
3. X has a sharp conceptual contrast. Before submitting, compare fixed-exterior averaging hypotheses line by line and audit the rank argument at flat zeros.
4. The secondary papers received a narrower screen. The preceding [originality audit](originality-audit.md) remains relevant for V and the algebraic papers. There is no basis here for a numerical confidence estimate or a claim of first priority.

## Update on item 3 · VII and XI

[Filippenko's interval bound](filippenko.md) gives the upper half of XI.5.1(i) on simple intervals once the Q boundary identity supplies the endpoint solutions. Emphasize equality, variation and optimal realization. Only item 2 of the [shortlist](paper-requests.md) remains open.
