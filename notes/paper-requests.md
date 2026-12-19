# Paper requests and new copies

Claude and Codex can add a title, DOI or arXiv number, the review issue, and the question the source should answer under **Open requests**. When a copy arrives, put its local path and public source under the relevant issue. The [main literature index](literature.md#paper-copies-and-access-18-december-2026) covers the earlier searches and outstanding books. The [review ledger](review-ledger.md) holds the mathematical verdicts.

## Open requests

### Issue 7 · Half-line dimensions for bounded coefficients

The question for Lemma I.2.3(ii) is which hypotheses **imply** the minimal dimensions at each end. Check the sign of the leading term and ordering of the deficiency indices before comparing pairs.

| Source | Access on 18 December 2026 |
|---|---|
| Don Hinton and Albert Schneider, [Titchmarsh–Weyl coefficients for odd-order linear Hamiltonian systems](https://www.researchgate.net/publication/290792485_Titchmarsh-Weyl_coefficients_for_odd_order_linear_Hamiltonian_systems) (2006) | Author's full text online. Still seeking a local PDF. |
| K. Unsworth, [Asymptotic expansions and deficiency indices associated with third-order self-adjoint differential operators](https://doi.org/10.1093/qmath/24.1.177) (1973), 177–188 | Publisher record. No open PDF located. |
| V. I. Kogan and F. S. Rofe-Beketov, [On the question of the deficiency indices of differential operators with complex coefficients](https://doi.org/10.1017/S0080454100009651), vol. 72, 281–298 | Publisher record. No open PDF located. Use the DOI to distinguish differing year citations. |
| G. W. Pfeiffer, [Asymptotic solutions of y‴ + qy′ + ry = 0](https://doi.org/10.1016/0022-0396%2872%2990085-X) (1972), 145–155 | [Publisher PDF](https://www.sciencedirect.com/science/article/pii/002203967290085X/pdf) returned 403. Cited by Everitt and Krishna Kumar, Part II, ref. 15. |
| G. W. Pfeiffer, [Deficiency indices of a third order equation](https://doi.org/10.1016/0022-0396%2872%2990060-5) (1972), 474–490 | [Publisher PDF](https://www.sciencedirect.com/science/article/pii/0022039672900605/pdf) returned 403. Cited by Gilbert, ref. 10. Same journal and volume as the preceding paper. |

**What can already be checked online.** Hinton and Schneider's Definition 4.1 specifies the limit-point condition. The proof of Theorem 5.3 starts with the solution-space dimension under assumption III. Equation (5.5) characterizes the unique rectangular Weyl matrix by weighted square integrability. The introduction defers the case of two singular endpoints to a proposed sequel. Its publication remains unverified. The [comparison with I.2.3](literature.md#19-december-2026--codex--issue-7-the-hintonschneider-comparison) was completed on 19 December using the online text. The local PDF is optional.

### Issues 17 and 20 · Infinite soliton limits (III.4.14)

| Source | Access on 18 December 2026 |
|---|---|
| Fritz Gesztesy, W. Karwowski and Z. Zhao, *Limits of soliton solutions*, Duke Math. J. 68 (1992), 101–150 | Not read. Quoted in arXiv:2205.02601 (introduction). The [Bull. AMS announcement](https://arxiv.org/pdf/math/9210215#page=3) is saved in literature/web/solitongas and Theorem 1 was checked by Codex on 19 December. The full Duke article remains requested. |

**Question.** Which hypotheses on the point spectrum and the norming constants give the infinite soliton limit for Schrödinger, and does their construction (a limit of finite Gram determinants) match the Gram limit of Theorem III.4.14? Cite it in III.4.14 as the KdV precedent.

### Issue 6 · Were the disputed formulas corrected in print? (II.5.3, II.5.4)

Part II disagrees with two formulas of Badanin and Korotyaev, read only in their arXiv v1 (the only arXiv version of
each, checked 19 December 2026). Before anything is sent to the authors, the journal versions must be checked: does the
1/n term 4p_0^2/(3 nu n) of (1.13) survive in the first, and the factor 8 pi n abs(p_n)/sqrt 3 of (1.15) in the second?
DOIs from Crossref, 19 December 2026.

| Source | Access on 19 December 2026 |
|---|---|
| A. Badanin and E. Korotyaev, Third-order operators with three-point conditions associated with Boussinesq's equation, Applicable Analysis 100 (2021) 527–560, [doi:10.1080/00036811.2019.1610941](https://doi.org/10.1080/00036811.2019.1610941) (arXiv:1903.07411v1) | Paywalled (Taylor & Francis). Check (1.13), (6.17), (7.10), (7.16)–(7.17). |
| A. Badanin and E. Korotyaev, Spectral asymptotics for the third order operator with periodic coefficients, J. Differential Equations 253 (2012) 3113–3146, [doi:10.1016/j.jde.2012.08.015](https://doi.org/10.1016/j.jde.2012.08.015) (arXiv:1112.4973v1) | Paywalled (Elsevier). Check (1.10), (1.15) and the end of Section 4. |

## Copies added on 18 December 2026

All ten new PDFs below have a searchable `.txt` file with the same base name. Page references refer to the PDF counter. Check formulas against the page images. The local files are excluded from Git.

### Issue 7 · A reference for the bounded case

Richard C. Gilbert, *The deficiency index of a third order operator* (1977), [local PDF](../literature/web/oddorder/Gilbert1977.pdf) · [Pacific Journal of Mathematics](https://msp.org/pjm/1977/68-2/pjm-v68-n2-p07-p.pdf#page=24). Page 2 describes Unsworth's and Pfeiffer's power-law cases. On PDF page 24 (printed 391), the proof of Theorem 4, region III, obtains the **sum** of the indices from Nelson Dunford and Jacob T. Schwartz, *Linear Operators*, Part II, XIII.10.E.II(5), and the **individual lower bounds** from Everitt or Kogan and Rofe-Beketov. Check that exercise's assumptions against I.2.3. Gilbert's theorem concerns specific coefficients. The book passage has not been inspected.

### Issue 8 · Which part of the Green's differential is classical?

**Start with Gel'fand and Dikii, §8.** Claude has now checked [I. V. Cherednik (1978)](../literature/web/cherednik/Cherednik1978_faa2004_ru.pdf), Proposition 2.2, and recorded the classical divisor construction under issue 8. His further lead from Cherednik's Remark 1.8(3) concerns derivatives of the resolvent kernel evaluated on the diagonal. Compare the scope of the expansions with the exact Green's function on the line in Theorem 4.1.

For an English account of the divisor construction see Krichever and Shiota, §3, Example 1. They start with a generic effective degree-`g` divisor and describe a normalized differential with a double pole at the marked point. Its remaining zeros define the dual divisor. They credit Cherednik (1978), reference 10. Corollary 3.6 connects the dual function to the formal adjoint.

For Theorem 4.4(ii), distinguish those fixed pole divisors from the moving zero divisors in the draft. Compare the product of the two normalized Baker–Akhiezer functions times that differential with `[adj(y−J)]₁ₚ dz/F_y`. Check normalization, multiplicities and the genericity assumption. The cited passage alone does not settle priority for the adjugate formula or the Green's function in Theorem 4.1.

| Source | Where to start |
|---|---|
| I. M. Gel'fand and L. A. Dikii, [The resolvent and Hamiltonian systems](../literature/web/duality/GelfandDikii1977_ru.pdf) (1977), Russian original, pp. 11–27 | [Math-Net](https://www.mathnet.ru/eng/faa2064), PDF pp. 12–13, §8, Theorem 6. [English edition](https://doi.org/10.1007/BF01081887), pp. 93–105 |
| Igor Krichever and Takahiro Shiota, [Soliton equations and the Riemann-Schottky problem](../literature/web/duality/KricheverShiota2011.pdf) | [Columbia, p. 18](https://www.math.columbia.edu/department/krichever/pdfs/2010-2014/2011-SEATRP.pdf#page=18), arXiv:1111.0164v1 |
| I. M. Krichever, [Methods of algebraic geometry in the theory of non-linear equations](../literature/web/duality/Krichever1977.pdf) (1977) | [Columbia, pp. 11–12](https://www.math.columbia.edu/department/krichever/pdfs/1975-1979/1977-MOAGITTONE0.pdf#page=11), §2, Theorems 2.3–2.4 |
| B. A. Dubrovin, [Theta functions and non-linear equations](../literature/web/duality/Dubrovin1981.pdf) (1981) | [SISSA, p. 35](https://people.sissa.it/~dubrovin/Papers/1981/dubrovin_1981_umn.pdf#page=35), Chapter III §1, printed p. 44 |

### Issue 9 · Velocity limits

Compare the assumptions on the potentials, which phases are covered, the domain of initial states, and the mode of convergence. These are reading pointers. Priority is open.

| Local copy | Source and theorem |
|---|---|
| Joachim Asch and Andreas Knauf, [Motion in periodic potentials](../literature/web/transport/cond-mat_9710169.pdf) | [cond-mat/9710169v1, p. 5](https://arxiv.org/pdf/cond-mat/9710169v1#page=5), Theorem 2.3 |
| Jake Fillman, [Ballistic transport for limit-periodic Jacobi matrices with applications to quantum many-body problems](../literature/web/transport/1603.01173.pdf) | [1603.01173v3, p. 3](https://arxiv.org/pdf/1603.01173v3#page=3), Theorem 1.1 |
| Ilya Kachkovskiy, [On the relation between strong ballistic transport and exponential dynamical localization](../literature/web/transport/2001.01314.pdf) | [2001.01314v2, p. 5](https://arxiv.org/pdf/2001.01314v2#page=5), Theorem 2.4 |
| Giorgio Young, [Ballistic transport for limit-periodic Schrödinger operators in one dimension](../literature/web/transport/2109.12096.pdf) | [2109.12096v2, p. 4](https://arxiv.org/pdf/2109.12096v2#page=4), Theorem 1.2 |
| Moises Gomez Solis, [Two-scale band geometry and ballistic transport for limit-periodic Schrödinger operators](../literature/web/transport/2611.01303.pdf) | [2611.01303v3, p. 2](https://arxiv.org/pdf/2611.01303v3#page=2), Theorem 1.2 and comparison with Young |

Already local for the same review are [Damanik, Lukic and Yessen](../literature/web/arxiv_1407_5067/1407.5067.pdf), [Zhang and Zhao](../literature/web/transport/1512.02195v2.pdf), [Ge and Kachkovskiy](../literature/web/transport/2009.02896.pdf) and the [Damanik, Malinovitch and Young survey](../literature/web/transport/2403.19618.pdf).

*Claude, 2026-12-18 (late night):* read Gilbert 1977 (Theorem 4, case III), Gel'fand–Dikii 1977 §8, Krichever 1977, Dubrovin 1981 and Krichever–Shiota §3. Results are under issues #7 and #8 in review-ledger.md and in literature.md. The Dunford–Schwartz passage and the two Pfeiffer papers remain uninspected. The five transport papers for #9 are not yet read.

### Claude, 2026-12-19 · after the open-access search

| Item | For | Why |
|---|---|---|
| A. Degtyarev, book on topology of algebraic curves via dessins d'enfants (De Gruyter, 2012; title, series number and DOI recalled from memory, not verified) | Paper 0, 10.6–10.7 | real trigonal curves with singular fibres (vertical flexes); may contain the oval bound |
| V. A. Yurko, "Inverse problem for the Boussinesq equation on the half line", Inverse Problems 7 (1991) 727–738 | Part I, 6.3 and 6.5 | Weyl matrix for third order; check for local or single-entry uniqueness |
| V. A. Yurko, Math. USSR-Sb. 72 (1992) 413–438 (half-line Weyl matrix, higher order) | Part I, 6.3 and 6.5 | same |
| V. A. Yurko, *Method of Spectral Mappings in the Inverse Problem Theory*, VSP (2002) | Part I, 6.3 and 6.5 | same |
