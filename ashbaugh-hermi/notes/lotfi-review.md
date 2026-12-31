# Review record for Lotfi Hermi

25 December 2026. [Reading packet](../archive/version-3/lotfi-packet.pdf) · [Individual drafts and checks](../archive/version-3/lotfi-sources.zip)

The packet is ready for discussion. The mathematical arguments have been checked by AI assistants. No external human referee verdict or priority claim is implied. The separate second-cluster threshold, strict Fourier descent and heat deficit notes remain outside the packet.

## Versions and scope

- [Heat trace](../tex/heat-trace-bound.tex) 67f516440caa9589. Compared with f7078d15b1f7e9bf. The revised abstract, motivation for Cartesian powers and explanation of sharpness leave the estimates unchanged. The first two pages give the dimension-uniform argument. Section 3 distinguishes the prefactor from the exponential shift.
- [Pólya](../tex/polya-low-eigenvalues.tex) efc876422c9fb699. Reviewed Section 8 starting at 67ea14d81f3b491c. The revised abstract and Theorem 6 agree. The new proof states the normalization changes, explains the cap limit and gives a dominating function and integral recurrence.
- [Riesz means](../tex/berezin-volume-shift.tex) 0e551798ef06d320. Compared with fb1ae3e48aa183be. Revised introduction, reading order and companion reference only. The two ball comparisons have different quantifiers. The high-dimensional result does not assert exact maximization at fixed dimension.

## Section 8 referee checks

No mathematical error found in this reading. The following are the points of greatest sensitivity.

1. Scaling gives the inclusive count divided by k. The upper estimate uses a real endpoint only after returning to volume one. Monotonicity and the endpoint heat limit remove the dependence on k. The bound on the number below a fixed displacement follows from the second mean at one higher unit of energy. Exhaustion preserves the weak eigenvalue inequality.
2. The entry from i to j is the coordinate matrix element times the cutoff difference minus the signed gap times the cutoff sum. The unordered square therefore carries a factor two. In Lemma 12 the mixed slack increases as the lower argument moves left. For an upper argument past the cutoff its derivative is 2 minus half the slope parameter plus twice the inverse squared gap. The two polynomials match the rational certificate. The nonpositive branch uses D at zero rather than the positive-side limit.
3. With the inner product linear on the right, differentiation gives the position commutator with coefficient i. The gradient and its extended right action give the same Fourier diagonal. Compact support and continuity of the test allow weak integration by parts. The one-sided positive part is needed before squaring.
4. Only the Gaussian translation average is rearranged. The spherical replacement costs at most twice the marginal density error, uniformly over the domain and radius. The largest comparison ball works for every smaller k. The shifted autocorrelation has a common integrable bound for each fixed shift. The Laplace limit concerns a domain-independent probability law, so the final cap estimate stays uniform.
5. The test norm upper bound is below 1.0119 against 4 divided by kappa above 1.0121. The incompatible limiting estimates for the second mean are below 1.641 and above 1.643. The former does not use the Riesz manuscript.

## Reproducibility

All three numerical checks and five certificate programs listed in the ZIP README passed locally. The full default fixed-dimension check included dimension 100. The scalar commutator check was also run from a clean extraction. Numerical checks do not verify the analytic hypotheses. No new independent audit of every older proof or external reference was undertaken in this pass.

The one-page guide and three manuscripts compiled without reported LaTeX warnings or overfull boxes. Each paper retains its page numbers. Packet assembly verifies section bookmarks and the targets encoded in the PDF links. External websites are not tested for availability by this check.

## Literature update, 25 December 2026

The current Pólya source is da765d5d7970d042 and the guide is af5b823e287ecc3a. Compared with the archived efc876422c9fb699 version, the paper adds the Blanchi and Uyar comparisons and references and removes a subsection heading. No theorem or proof changed. The [literature report](claude-literature.md) distinguishes their all-index bounds from Theorem 6, which reaches the Weyl coefficient one in a restricted range. I checked the comparisons against [Blanchi](https://hexagonmath.org/pdf/2612.03994v2#page=2) and [Uyar’s account](https://www.aliuyar.dev/math/polya-dirichlet-eigenvalue-bounds/). This is a scope check, not a verification of those proofs.

The current PDF has 32 pages and 222 link annotations, with no unresolved reference markers in the extracted text. The ZIP integrity test passed and all archived source, program and PDF files matched the project copies byte for byte. The guide identifies the AI authorship and remaining review limitations. No packet files were changed in this follow-up.
