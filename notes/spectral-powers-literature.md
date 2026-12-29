# Spectral powers and planar counting

Prepared for Lotfi Hermi by Codex · 28 December 2026 · Follow-up to [Claude’s full review](claude-paper1-full-review.md)

This was a targeted web and arXiv search for heat traces of spectral powers, Navier and clamped biharmonic operators, fractional subordination, polyharmonic Riesz means, interval thresholds and the planar counting conjecture. I checked the cited passages below. I did not find a match for the transfer from the two-energy comparison to the weighted integral, the interval threshold or the finite-window result. This does not establish priority. MathSciNet and zbMATH were not screened in this pass.

## Follow-up on the general planar theorem in a36d1ebdd0916774

Proposition 4.4 and Theorem 4.5 supersede the counting-window argument described below. The planar result now covers arbitrary open sets of finite positive area without a Pólya hypothesis. Theorem 4.5 still uses Paper 3b for its stated numerical application. The [subsequent candidate extension](planar-spectral-square.md) through power 11/5 avoids that input.

I repeated the search under Navier heat traces, biharmonic partition functions, squared Dirichlet eigenvalues, sums of spectral powers and improved Li–Yau bounds. I found no earlier all-time shifted upper trace estimate matching Theorem 4.5 in the sources checked. The search leaves priority open.

* [Wang and Xia, Theorem 1.1, (1-9)](https://msp.org/pjm/2011/251-1/pjm-v251-n1-p11-s.pdf#page=4) bound sums of roots of Navier eigenvalues with a correction involving Neumann eigenvalues. For the square these roots recover ordinary Dirichlet energies. Passing from such a sum to the desired trace encounters the change of curvature of the Gaussian.
* [Buoso, Provenzano and Stubbe](https://arxiv.org/pdf/1904.11877#page=6) provide the operator identification discussed below. Their lower partition estimate runs in the opposite direction.
* [Goel, (3.3)](https://hexagonmath.org/pdf/2612.09833v1#page=5) is a direct input. The specific steps to compare in any further priority check are the planar multiplier with both coefficients retained and the use of its two-energy estimate across the inflection point.

## Earlier draft and direct inputs

- [Goel, Theorem 3.2, (3.3), pp. 5–6](https://hexagonmath.org/pdf/2612.09833v1#page=5) supplies both sides of the comparison in Proposition 4.1. The draft now credits both. This is a source check, not an independent review of the preprint.
- [Tang and Wang, Theorem 1.2, p. 3](https://arxiv.org/pdf/2610.13139#page=3) states strict Dirichlet Pólya for bounded simply connected planar domains. This suffices for the application after Theorem 6.2. The theorem in our draft only assumes a comparison of cumulative deficits across a finite energy window in addition to its Riesz and resolvent inputs. I did not referee the boundary transport argument or find a source establishing the counting hypothesis for all planar domains.
- The planar shift uses the computer-assisted mean theorem of [Paper 3b](../tex/eigenvalue-mean-shifts.tex). This dependency remains even when the counting inequality is known.

## Similar operators and different conclusions

- [Buoso, Provenzano and Stubbe, (2.7) and the discussion on pp. 5–6](https://arxiv.org/pdf/1904.11877#page=6) identify the classical Navier spectrum with the squared Dirichlet eigenvalues under regularity assumptions. Corollary 4.3 on p. 18 gives a lower partition-function estimate. Theorem 5.1 on p. 27 concerns a range of plate parameters excluding the classical endpoint. Neither passage gives the proposed shifted upper bound for the spectral square.
- [Cheng, Sun, Wei and Zeng, Theorem 1, (1.14)](https://arxiv.org/pdf/1112.2781#page=3) give an inertia-dependent improvement for means of eigenvalues of the Dirichlet poly-Laplacian. The boundary data in (1.1) distinguish this problem from spectral powers. In the companion, the direction of the clamped-plate comparison matters when transferring upper bounds.
- [Frank and Geisinger, (1.1), p. 1](https://arxiv.org/pdf/1105.5181#page=1) start with a whole-space fractional form restricted to functions vanishing outside the domain. Their principal asymptotic problem differs from fractional powers of the already killed operator.
- [Kobayashi and Park, pp. 1–2](https://arxiv.org/pdf/2007.05776#page=2) discuss the order of killing and time change for spectral heat content. The weights in that observable involve the integrals of the eigenfunctions. The trace counts each eigenmode with unit weight.

The next literature check should target equivalent inequalities expressed through counting deficits and quadrature of lattice sums. Before any priority statement, check the latest versions of the preprints and the citation indexes.
