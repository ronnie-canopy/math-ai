# Literature: what is new, what is known, and which citations were checked

The first section was moved here word for word from CLAUDE.md on 2026-12-16. It is about the first paper
(`bsq_0_green_jacobi_inversion.tex`); the literature notes of the spectral papers are in `notes/history.md`, under
"Second paper", and are summarized in the table at the end of this file.

## Paper copies and access, 18 December 2026

**Review ledger issue #7.** Both 1976 originals are on this Mac. The 2006 author upload is readable online. Compare the assumptions with I.2.3 before deciding overlap. Finding a paper does not settle the review.

### Complete local copies

The links work in the shared workspace. The `references/` directory is excluded from Git, so the source links in the last column are also provided for other machines. The text files preserve page boundaries. Use the scans to check symbols, names and formulas because the OCR is imperfect.

| Paper | Local files | Source and version |
|---|---|---|
| W. N. Everitt and V. Krishna Kumar, *On the Titchmarsh–Weyl theory of ordinary symmetric differential expressions I. The general theory* | [PDF](../references/web/oddorder/EverittKrishnaKumar1976_I.pdf) · [text](../references/web/oddorder/EverittKrishnaKumar1976_I.txt) | [Delpher volume](https://resolver.kb.nl/resolve?urn=KBKWG02:022194001:pdf#page=11), *Nieuw Archief voor Wiskunde* (3) **24** (1976), pp. 1–48 |
| W. N. Everitt and V. Krishna Kumar, *II. The odd-order case* | [PDF](../references/web/oddorder/EverittKrishnaKumar1976_II.pdf) · [text](../references/web/oddorder/EverittKrishnaKumar1976_II.txt) | [Delpher volume](https://resolver.kb.nl/resolve?urn=KBKWG02:022194001:pdf#page=121), same volume, pp. 109–145 |
| I. V. Cherednik, *Differential equations for the Baker–Akhiezer functions of algebraic curves* | [PDF](../references/web/cherednik/Cherednik1978_faa2004_ru.pdf) · [text](../references/web/cherednik/Cherednik1978_faa2004_ru.txt) | [Math-Net FAA 2004](https://www.mathnet.ru/eng/faa2004), Russian original, 1978, pp. 45–54. English edition pp. 195–203 |
| I. V. Cherednik, *Reality conditions in “finite-zone integration”* | [PDF](../references/web/cherednik/Cherednik1980_dan43672_ru.pdf) · [text](../references/web/cherednik/Cherednik1980_dan43672_ru.txt) | [Math-Net DAN 43672](https://www.mathnet.ru/eng/dan43672), Russian original, 1980, pp. 1104–1108. Separate work for the reality question in Part V |
| E. A. Kuznetsov and A. V. Mikhailov, *Stability of stationary waves in nonlinear weakly dispersive media* | [PDF](../references/web/kdv/KuznetsovMikhailov1975.pdf) · [text](../references/web/kdv/KuznetsovMikhailov1975.txt) | [JETP English scan](https://www.jetp.ras.ru/cgi-bin/dn/e_040_05_0855.pdf), **40**, pp. 855–859. Russian original 1974, English edition 1975. Relevant to the phase shift in V.3.4 |
| Fritz Gesztesy and Gerald Teschl, *Commutation methods for Jacobi operators* | [PDF](../references/web/teschl/CommJac.pdf) · [text](../references/web/teschl/CommJac.txt) | [Gerald Teschl's copy](https://www.mat.univie.ac.at/~gerald/ftp/articles/CommJac.pdf), 31 PDF pages, for comparison with Part V |

The [University of Amsterdam journal guide](https://staff.fnwi.uva.nl/t.h.koornwinder/dutchmathjournals/NieuwArchief.html) points to Delpher. Its [1976 volume record](https://resolver.kb.nl/resolve?urn=KBKWG02:022194001:00001) is **KBKWG02:022194001**. In the 308-page PDF the two runs are **11–58 and 121–157**, counting from one. The offset changes between the two issues. Both title pages and article ends were checked. All six PDFs passed Ghostscript rendering and page-by-page text extraction. This entry records acquisition and identification only.

### Author uploads found online

- **Don Hinton and Albert Schneider (2006), [Titchmarsh–Weyl coefficients for odd-order linear Hamiltonian systems](https://www.researchgate.net/publication/290792485_Titchmarsh-Weyl_coefficients_for_odd_order_linear_Hamiltonian_systems).** Don Hinton uploaded the full text on 27 January 2016. I checked the title, the abstract and Theorem 5.3 (equation 5.5) in the online text. The theorem characterizes a rectangular coefficient by a square-integrability condition. The abstract uses a regular endpoint and a singular limit-point endpoint. The site returned HTTP 403 for the PDF download. [Local bookmark](../references/web/oddorder/HintonSchneider2006.webloc).
- **Shinichi Kotani (1984), [Ljapunov indices determine absolutely continuous spectra of stationary random one-dimensional Schrödinger operators](https://www.researchgate.net/publication/261357212_Ljapunov_Indices_Determine_Absolutely_Continuous_Spectra_of_Stationary_Random_One-dimensional_Schrodinger_Operators).** The page lists a full text uploaded by the author on 4 April 2019. I could verify the listing only. The PDF download returned HTTP 403. [Local bookmark](../references/web/kotani/Kotani1984.webloc).

### Still seeking complete copies

These are identification and library links. No freely downloadable complete copy was verified in this pass.

- Odd order and transport — [V. Krishna Kumar (1982), direct convergence theorem](https://doi.org/10.1080/16073606.1982.9632261) and [Shinichi Kotani (1997), generalized Floquet theory](https://www.sciencedirect.com/science/article/pii/S0960077997000428).
- Periodic complex KdV — Björn Birnir, [Complex Hill’s equation (1986)](https://doi.org/10.1002/cpa.3160390102), [Singularities (1986)](https://doi.org/10.1002/cpa.3160390302), [Blow-up and existence beyond it (1987)](https://doi.org/10.1137/0147049). These are the three references named by Gesztesy and Holden in the notes to Appendix F.
- Part IV, issue #6 — Richard Beals, Percy Deift and Carlos Tomei, [Direct and Inverse Scattering on the Line](https://doi.org/10.1090/surv/028). The local end matter contains no chapters.
- Part V — Fritz Gesztesy and Roman Svirsky, [(m)KdV solitons on the background of quasi-periodic finite-gap solutions](https://doi.org/10.1090/memo/0563).
- Theorem numbers in books — Barry Simon, [Trace Ideals and Their Applications, second edition](https://doi.org/10.1090/surv/120) and Hershel M. Farkas and Irwin Kra, [Riemann Surfaces, second edition](https://doi.org/10.1007/978-1-4612-2034-3).
- Part III, historical comparison — [Freeman Dyson (1953)](https://doi.org/10.1103/PhysRev.92.1331) and [T. P. Eggarter and R. Riedinger (1978)](https://doi.org/10.1103/PhysRevB.18.569). The publisher requested authentication for the PDFs.

## What is new, and what is known

State of knowledge on 2026-12-15, after reading the papers listed below. The search was not exhaustive.

**Not found in the literature:**

- The diagonal Green's function of `L_3` as a differential on the curve, with divisor `D + D* - 2 P_infinity`, and its
  numerator as the first Jacobi inversion function (Theorems 4.1, 4.4, 7.2). Dubrovin (1983) has the counterpart
  for first-order matrix operators.
- A proof, with convergence, of the expansion that Karl Unterkofler conjectured in his 1999 Habilitationsschrift
  (Conjecture 5.6 there), for the actual Green's function (Theorems 6.1 to 6.3).
- The scalar nonlinear system for the pair `(f, h)` (Theorem 5.1).
- Real bounded solutions from real curves with `g + 1` ovals (in substance the Boussinesq case of the KP2 theorem of
  Dubrovin and Natanzon, which the draft credits; read on 2026-12-16; what is new is the explicit curves and the rest); the answers to Conjectures 2 and 3 of Bernatska and
  Skrypnyk (arXiv:2507.19179); the counterexample to their Conjecture 3 on their own first example, in their
  homology basis (Section 10), now certified in ball arithmetic. Zixuan He (Zenodo, 8 December 2026,
  doi:10.5281/zenodo.24962521) independently disproved Conjecture 3 on a different curve (w^3 - 3w = (z^2 - A)^2,
  three ovals) in a basis constructed in that paper, by a proof. So the draft is not the only counterexample, and must not
  claim to be the first.

**Known, and credited in the draft:**

- `S_m` and `T_m` by integrating factors: Karl Unterkofler found them first. The symmetric Wronskian formulas are
  from the 1999 papers.
- The three polynomials of weights `2g`, `2g + 1`, `2g + 2` that solve the inversion problem on a trigonal curve,
  with coefficients `wp_1k`, `wp_2k`: Buchstaber, Enolskii and Leykin, Funct. Anal. Appl. 34 (2000), Theorem 4.1,
  for both `m = 3n + 1` and `m = 3n + 2`. In the draft they are the entries (1,3), (1,2), (2,3) of `adj(y - J)`.
- `2 wp_11` satisfies the Boussinesq equation: the same paper, equation (5.1), including the coefficient of weight
  one when `m = 3n + 2`. It agrees with Theorem 8.1(iii) for `q_1` and the flow `t_2`. The paper states that the
  relations of higher weight give the Boussinesq hierarchy, without formulas.
- The sigma function is a tau function, with times entering linearly: Nakayashiki, arXiv:0904.0846. So
  **Theorem 8.1 is an explicit form of known results, not a new theorem.** What it adds: the directions `U_r` and
  the constants for the flows of the 1999 papers, and the formula for `q_0` when `m = 3n + 2` is not normalized.
- The formal resolvent expansion: Gelfand and Dickey; Drinfeld and Sokolov; Bertola, Dubrovin and Yang.

**Papers read in full for this:** Matveev and Smirnov (Lett. Math. Phys. 14, 1987); Dubrovin, "Matrix finite-zone
operators" (1983); Baldwin, Eilbeck, Gibbons and Onishi (arXiv:math/0612654); Buchstaber, Enolskii and Leykin (2000,
in Russian); Bernatska and Leykin (arXiv:2212.14492); Bernatska and Skrypnyk (arXiv:2507.19179); Unterkofler's
Habilitationsschrift (1999); Zixuan He (Zenodo, 2026, 6 pages).

Bernatska and Skrypnyk was published in J. Math. Phys. 67 (2026), 053502, under a new title. Read on 2026-12-16 (PDF from
Lotfi Hermi) and compared with arXiv v2 (the latest arXiv version): the journal has four conjectures. arXiv Conjecture
3 (bounded solution at `u[K]`) is journal Conjecture 4, stronger (no singular points on `u[K] + R^g` or `u[K] + iR^g`),
so the counterexample refutes it too; journal Conjecture 3 is new (counts real subspaces from half-periods not
congruent to 0; see the 2026-12-18 entry on both counts below). Journal Conjecture 2 drops "have poles" (moved into Conjecture 1). The first example and
all 101 decimals printed in v2 are unchanged. The draft keeps the arXiv numbering and says so (paragraph "The journal
version" at the end of the subsection on the conjectures).

**Added on 2026-12-15 (not yet compared with the literature beyond what is said here):**

- Theorem 8.2: the algebro-geometric initial value problem for complex-valued data, the continuous counterpart of
  Gesztesy, Holden and Teschl (Toda, Rev. Mat. Iberoam. 24, 2008) and Gesztesy, Holden, Michor and Teschl
  (Ablowitz-Ladik, DCDS 26, 2010). Gesztesy and Holden's Camassa-Holm paper (2003) is local only. Their book
  (Vol. I, 2003) was searched on 2026-12-16 (PDF from Lotfi Hermi): every initial value problem there (KdV, sine-Gordon,
  AKNS, classical massive Thirring, Camassa-Holm) is solved "at least locally" on an open connected set; the notes to
  Appendix F cite Birnir (1986-87) for desingularized Dubrovin equations, complex periodic KdV (not read); no
  full-measure statement like Theorem 8.2(ii), (iii) was found. The book does not treat the Boussinesq hierarchy of
  `L_3` (its preface leaves Boussinesq and Gelfand-Dickey to a later project). The draft now says this.
- Proposition 10.2 (rewritten 2026-12-15, later the same day): real curves with g + 1 ovals for every m, by formulas.
  The rational curve `z = s^3`, `y = s beta(z) + s^2 gamma(z)` is `y^3 - 3 z beta gamma y = z beta^3 + z^2 gamma^3`.
  Its double points are the roots of `f(t) = beta(t^3) - t gamma(t^3)`; prescribing 2n (m = 3n + 1) or 2n + 1
  (m = 3n + 2) positive roots forces the other n to be real and negative (proof by Gauss and Gauss-Radau quadrature
  for `x^(-1/3) dx / omega(-x)`), and `T - eps gamma` opens every solitary point into an oval. **Existence is known**:
  Mikhalkin and Rullgård (arXiv:math/0010087, read in the ar5iv rendering; journal reference not confirmed, so the
  draft cites the arXiv number) state a theorem of Harnack, Itenberg and Viro that Harnack curves, with g + 1
  components, exist for every convex lattice Newton polygon. The original papers (Itenberg and Viro, Math.
  Intelligencer 18 (1996); Mikhalkin, Ann. of Math. 151 (2000), Corollary A4) were not read. The draft claims the
  formulas only, and says existence is not new. The literature was not searched for the formulas themselves.
- Proposition 10.6 (2026-12-16): for `m = 3n + 2` and `s_* = 0` at most `3n` compact ovals, so no curve with g + 1
  ovals. Not compared with the literature on real trigonal curves (or on amoebas and Harnack curves with a vanishing
  interior coefficient, which is where it would most likely be known).
- Proposition 10.5: Conjecture 3 of Bernatska and Skrypnyk holds if and only if sigma has no zeros on the torus
  u[K] + R^g (the converse needs density of the plane and a transversal zero).


## Citations checked on 2026-12-16 (RD: "where you are 'from memory', can you validate with research")

Every passage of the three drafts that said "from memory" or "without a reference" was looked up. Open-access copies are in
`references/web/<name>/` (ignored by git; text extracted with pypdf, or by OCR with `gs` and `tesseract` for scans).

| Citation | Where | What was checked, and how | Result |
|---|---|---|---|
| Simon, "Schroedinger semigroups", BAMS 7 (1982) | Proposition III.2.2 | read Section C5 (pp. 502-505) | Theorems C.5.1 to C.5.4: BGK eigenfunction expansion (Berezanskii, Browder, Garding, Gel'fand, Kac), n polynomially bounded eigenfunctions where the multiplicity is n. Stated for Schroedinger operators; the draft now says the proof carries over. The draft had named "Berezanskii, Gel'fand and Kostyuchenko". |
| Kotani and Simon, CMP 119 (1988) | status of Proposition III.2.2 | read Theorems 5.4 and 7.2 | **The draft was wrong by a factor 2**: it said "a.c. multiplicity at most twice the number of zero exponents". Theorem 5.4: on the set where exactly 2j exponents vanish the a.c. multiplicity is at most 2j (strip analogue of Ishii-Pastur); Theorem 7.2: that set is the essential support of the a.c. spectrum of multiplicity 2j. Corrected. |
| Ishii, Prog. Theor. Phys. Suppl. 53 (1973) 77-138; Pastur, CMP 75 (1980) 179-196 | Part III | references of Kotani-Simon; pages and title by search (the title is singular: "the one-dimensional disordered system") | added to the bibliography; not read |
| Johnson and Moser, CMP 84 (1982) 403-438, erratum 90 (1983) 317-318 | Propositions II.4.1, III.2.1 | read (PDF downloaded by RD in a browser; Project Euclid blocks automated download) | w = M_x(m_+) = -M_x(m_-) (Proposition 3.7, (1.17)), Re w < 0 (3.8), Im w -> alpha, the rotation number (1.9), Theorem 5.11, dw/dz = M_x(G(x, x, z)) (Theorem 6.4). With the Weyl solution decaying at -infinity, as in Part I, the sign is minus, as the draft says. Precise citations added. |
| Avron and Simon, Duke 50 (1983) 369-391 | Proposition III.2.1 | read Section 1 and Theorem 5.1 | Thouless formula for Schroedinger, gamma = gamma_0 + int log|E - E'| d(k - k_0), the same subtraction as Proposition III.2.1(iv) |
| Thouless, J. Phys. C 5 (1972) 77-81; Kotani, in Stochastic Analysis (1984) 225-248 | Part III | references of Avron-Simon and Kotani-Simon, Simon's publication list | added to the bibliography; not read |
| Craig and Simon, Duke 50 (1983) 551-560 | Proposition III.2.3 | read in full on 2026-12-17 (math.caltech.edu/SimonPapers/155.pdf, copy in references/web/cs83) | Theorems 1.1-1.4, 2.1, 2.3, 3.2, Lemma 4.1, Theorem 4.2 and remarks (a)-(e), Theorems 5.1, 5.2 quoted as stated there |
| Simon, Kotani theory for one dimensional stochastic Jacobi matrices, CMP 89 (1983) 227-234 | Theorem III.2.4 | read in full on 2026-12-17 (math.caltech.edu/SimonPapers/168.pdf, copy in references/web/simon168) | Theorems 0 to 3 (cited as Theorems 1 and 3, and 0 and 3), the identities (1.2)-(1.5) of Kotani, Theorem 2.6, Section 3; Kotani's own paper (Stochastic Analysis, 1984) not read |
| Ludwig, Schulz-Baldes and Stolz, J. Stat. Phys. 152 (2013) 275-304, arXiv:1212.0322 | Theorem III.2.5 | read on 2026-12-17 (arXiv; copy in references/web/sb1212): introduction and Section 5 | U(N,M) with M > N forces M - N vanishing exponents; they state ("it follows from Kotani theory") a.c. spectrum of multiplicity M - N for Dirac operators G i d + V, no proof written out |
| Sadel and Schulz-Baldes, Comm. Math. Phys. 295 (2010) 209-242, arXiv:0902.1935 | Theorem III.2.5 | read on 2026-12-17 (arXiv; copy in references/web/sb0902): Section 1, statement of Theorem 4 (Kotani theory for Dirac operators, after Sun 1993 and Kotani-Simon 1988) | 1 (x) i d + v is unitarily equivalent to 1 (x) i d (Section 1) |
| Gesztesy and Simon, "The xi function", Acta Math. 176 (1996) | Parts I and II | read | Theorem 3.1 and (1.9): trace formula regularized by e^(-alpha lambda); (1.10) when 1 - 2 xi is integrable; (1.3) periodic formula with Dirichlet eigenvalues; xi in {0, 1/2, 1} for periodic V (proof of Theorem 5.5); Section 6: what xi(x_0, .) determines; (6.6)-(6.8): g(x, z) depends only on the mu_n(x). All as the drafts say; precise citations added. |
| Gesztesy, Holden, Simon and Zhao, RMP 7 (1995) 893-922 | Theorem I.4.7 | OCR of the scan (Simon's paper 239) | Theorem 5.4: higher trace relations with the factor e^(-t lambda), t -> 0, Schroedinger only. ChatGPT's description (recorded in notes/history.md) is right. Part I now names the different regularization. |
| Buslaev and Faddeev, Dokl. 132 (1960); Zakharov and Faddeev, FAA 5 (1971) 280-287; Killip and Simon, Annals 158 (2003) and 170 (2009) | Proposition IV.4.2 | bibliographic data and content from papers that cite them | added to the bibliography; originals not read |
| Birman and Krein, Dokl. 144 (1962) 475-478; Krein, Dokl. 144 (1962) 268-271 | Proposition IV.2.2 | formula and sign in Pushnitski (arXiv:math/9911182, (1.5)) and Behrndt-Malamud-Neidhardt (arXiv:math-ph/0604013, (4.8)) | det S = exp(-2 pi i xi): the sign used in the draft (T = exp(-2 pi i xi_K)). Yafaev's book, Section 8.4, is the textbook source (not read). |
| von Neumann and Wigner, Phys. Z. 30 (1929) 465-467 | Proposition IV.2.3 | data from Ulam's bibliography of von Neumann (BAMS 1958) | added. (ADS merges it with the next paper, page 467: do not use the ADS bibcode.) |
| Bargmann, PNAS 38 (1952) 961-966; Calogero, CMP 1 (1965) 80-88 | Proposition IV.4.1 | publisher pages | added |
| Coddington and Levinson (1955), Chapter 3, Theorem 8.1, p. 92 | Proposition IV.3.1 | two papers that cite the theorem by page | added; the book was not at hand |
| Clark, Gesztesy, Holden and Levitan, JDE 167 (2000) 181-210 | Part I, Section 6, status | ScienceDirect abstract (Borg theorem for reflectionless matrix potentials, by trace formulas) | confirmed; the draft names it in a status note only |
| Gesztesy and Simon, "On local Borg-Marchenko uniqueness results", CMP 211 (2000) 273-287, arXiv:math/9910089 | Theorem I.6.3 | read the arXiv version (`references/web/gs00/`); journal data from Springer (doi:10.1007/s002200050812), 2026-12-17 | Theorem 1.1 (local theorem, along arg z = pi - epsilon), Remark 2.8 (any curve to infinity in pi/2 + epsilon < arg z < pi - epsilon), Theorem 2.3 (the converse, for epsilon < arg z < pi - epsilon); cited as such |

Still not checked (books not at hand, or not found):
- Simon's original local Borg-Marchenko paper ("A new approach to inverse spectral theory, I", Annals of Math., "to appear" in
  Gesztesy-Simon [33]; volume not checked), Bennewitz's proof
  (CMP 218 (2001) 131-132, data from a later paper found by search), and Yurko's inverse problems for higher-order operators
  on the half line: not read for Theorem I.6.3; they may contain its converse or the global statement.
- Simon, "Trace Ideals" (2nd ed., 2005): the theorem numbers for analyticity of the determinant, the logarithmic derivative, and
  the trace of a product of two Hilbert-Schmidt operators. Found only: multiplicativity is Theorem 3.5, Lidskii's theorem 3.7
  (as cited by Bornemann, arXiv:0804.2543).
- Farkas and Kra, Riemann-Roch: the theorem number (III.4.11 from memory) was not confirmed; the draft gives the section only.
- That solitons on a finite-gap background are Baker-Akhiezer functions of a curve with double points (status of
  Theorem V.3.4): standard for KdV and KP, no reference found yet.
- Charlier and Lenells, "Direct and inverse scattering for the Boussinesq equation with solitons", arXiv:2302.14593 (2023):
  abstract read on 2026-12-17 (extends their arXiv:2003.02777 to solutions with solitons); cited in Part IV as CL23. The
  abstract does not say "good"; that it is the same (good) equation is inferred from "in a recent paper, we developed".

- 2026-12-17: Badanin and Korotyaev, "Third order operators with three-point conditions associated with Boussinesq's equation",
  arXiv:1903.07411v1 (Appl. Anal. 100 (2021) 527-560; journal version not read), read in full for Theorem II.5.2:
  three-point problem y(0) = y(1) = y(2) = 0 for real p, q (good Boussinesq), characteristic function (1.7); Theorem 1.1
  (eigenvalue asymptotics), Theorem 1.2 (trace formula sum (mu_n(t) - mu_n(0)) = V(0) - V(t), V = q - p'/3, after McKean),
  Lemma 5.2 (counting), Lemma 8.1, Section 3.3 (extreme positions = branch points of McKean's multiplier curve). No
  absolute formula against the discriminant zeros, nothing of higher order. McKean, CPAM 34 (1981) 599-691: not read.
  Read again on 2026-12-17 for Theorem II.5.3: Theorem 1.1 ((1.11)-(1.13); simplicity and reality of mu_n for large |n|),
  Lemma 7.3 and (7.10), the end of its proof, Section 8 (trace formula through D(lam, t)/D(lam, 0)). No product formula
  found in the text. Their (1.13) and (7.10) have a term 4 p_0^2/(3 nu n) = 2 p_0^2/(sqrt3 pi n); for constant p, q
  (allowed by their hypotheses) the exact eigenvalues (k_a - k_b = 2 pi i n) have no 1/n term, so the term looks wrong;
  where their Section 7 computation differs was not found. Their (1.12) agrees with Theorem II.5.3.
- 2026-12-17: Badanin and Korotyaev, arXiv:1112.4973v1 (J. Differential Equations 253 (2012) 3113-3146; same operator,
  q_1 = 2 p_BK), saved as references/web/bk1/1112.4973.pdf. Read: introduction, Theorems 1.1 to 1.3, and the proof of
  Theorem 1.1(iii) at the end of Section 4 (pages 16-17). Their (1.15) gives the ramifications near the n-th free value as
  r_n^0 - i(4 pi n/sqrt3)(p_0 -+ |p_n| + O(w_n) + O(1/n)), so a distance sqrt 3 times that of Proposition II.5.4; their
  proof ends with delta_n = -p_0/(sqrt3 pi n) +- (|p_n| + ...)/(3 pi n), which agrees with Proposition II.5.4. So the
  factor 1/sqrt 3 was lost in the statement (numerical test: part F of check_threepoint_asym.py, ratio 0.576 to (1.15)).
  Not read: the rest of the paper (the Lyapunov function, the remaining proofs).

- 2026-12-17 (Gemini files, checked against publisher and arXiv pages): ACTU = Stud. Appl. Math. 154 (2025) e70057,
  doi:10.1111/sapm.70057; ATU = Inverse Problems 41 (2025) 125008, arXiv:2506.09346 (abstract read; Schwartz Q, P, inverse
  problem when secondary reflection coefficients vanish, Riemann-Hilbert; no mention of embedded eigenvalues); Clark-Gesztesy
  = Contemp. Math. 412 (2006) 103-140; BK1 = J. Differential Equations 253 (2012) 3113-3146; DTT title and pages, Behncke-Hinton
  2008 and 2013 titles confirmed as in the drafts. Not read, suggested by Gemini: Clark-Gesztesy-Holden-Levitan (JDE 167
  (2000), per Gemini, unchecked; arXiv:math/9905143), Behncke-Hinton Math. Nachr. 278 (2005) 1430-1457.

## 2026-12-17: Gerald Teschl's papers (from his web page, https://www.mat.univie.ac.at/~gerald/ftp/index.html)

Saved in `references/web/teschl/` (git-ignored): `DComm.pdf` and `Deform.pdf`, authors' versions.

- F. Gesztesy and G. Teschl, On the double commutation method, Proc. AMS 124 (1996), 1831-1840 (cited in Part V as [GT]).
  Read in full. Lemma 2.1: U_gamma f = f - gamma psi_gamma int_a^x psi-bar f, psi_gamma = psi/(1 + gamma int_a^x |psi|^2), is
  unitary from (1 - P)H onto (1 - P_gamma)H for any psi in L^2_loc near a and gamma > 0 (no equation needed); (2.8) is the
  identity for int |f_gamma|^2. Hypothesis (H.3.1): lambda real, psi real-valued. Theorem 3.2: H_gamma = U H U^{-1} off the
  new eigenvalue lambda_1. Remark 3.3(iii): transformed solutions (3.14), |v|^2 (3.15), Wronskians (3.16); Remark 3.3(v):
  the limit gamma = infinity; Remark 3.6(ii): the ends a and b may be exchanged. Theorem 4.1: N eigenvalues. So Part V's
  U (tau = int_x^infinity |f|^2) is their gamma = infinity limit with the ends exchanged; the new step in Part V is that for
  L_3 the coefficients stay real for non-real lambda_0 (through B).
- F. Gesztesy, B. Simon and G. Teschl, Spectral deformations of one-dimensional Schroedinger operators, J. d'Analyse Math.
  70 (1996), 267-324 (cited in Part V as [GST]). Read: introduction, Sections 3 to 4 (Corollary 3.3, Theorem 3.7, Theorem
  4.4, Remarks 4.5 to 4.9), Appendix B. Theorem 4.4(i): the Dirichlet deformation (mu, sigma) -> (mu~, sigma~) inside a gap is
  unitary. Remark 4.6(iii) and Remark B.3(i): the limit gamma -> infinity of double commutation, V - 2 (ln int_x^{+-infinity}
  psi^2)'', is the flip (mu, sigma) -> (mu, -sigma); for periodic V first used by McKean and van Moerbeke (not read). Remark
  4.7: for periodic and finite-gap V the flips and moves of the Dirichlet data realize the isospectral set (periodic case:
  Finkel, Isaacson and Trubowitz 1987, not read). Remark 4.9: for discrete spectra, sigma(H) and sigma(H^D) determine
  G(z, x0, x0); the signs sigma_j are the extra data. This makes the flip the Schroedinger analogue of Theorem V.3.1(iii)
  (tested by `python/check_schrodinger_flip.py`); Part V now says so in the introduction, at the start of Section 3
  and in the status note of Theorem V.3.1.
- F. Gesztesy, M. Krishna and G. Teschl, On isospectral sets of Jacobi operators, Comm. Math. Phys. 181 (1996), 631-645
  (IsoJac.pdf; Part V [GKT]). Read: introduction, Sections 3 and 4. Hypothesis 3.1: bounded, reflectionless (xi = 1/2 a.e. on
  sigma_ess), countably many accumulation points of gap edges. (3.21): g(z, n) = diagonal Green's function = product over the
  gaps of (z - mu_j(n)) / ((z - E_{2j-1})^{1/2} (z - E_{2j})^{1/2}); (3.23) xi(., n); (3.25) trace formula for b(n). Theorem 4.3:
  the isospectral set is in bijection with the Dirichlet data (mu_j, sigma_j) at one site. So xi at one site leaves the signs
  sigma_j: cited in the status note of Proposition V.2.3 as the second-order counterpart.
- I. Egorova, J. Michor and G. Teschl, Soliton solutions of the Toda hierarchy on quasi-periodic backgrounds revisited, Math.
  Nachr. 282 (2009), 526-539 (TodaSolqp.pdf; Part V [EMT]). Read: Sections 1 to 4. Lemma 4.1 (single commutation), Lemma 4.2
  and (4.9), (4.10) (double commutation): background kept at -infinity, Dirichlet divisor shifted by 2 A(lambda^_1) at
  +infinity, independent of gamma; eigenvalues in gaps. Schroedinger case attributed to Gesztesy and Svirsky, Mem. AMS 563
  (1995), not read. Cited in the status note of Theorem V.3.5 for the phase shift.
- G. Teschl, Algebro-geometric constraints on solitons with respect to quasi-periodic backgrounds, Bull. London Math. Soc. 39
  (2007), 677-684 (QpScatJacAlg.pdf; Part V [Te07]; on the index page the file names sit after the titles, so TodaStabR.pdf is
  a different paper, Kamvissis-Teschl, Phys. Lett. A 2007). Read: introduction and Theorem 3.7 (single-valuedness of the
  transmission coefficient, i.e. the same background at both ends, condition (3.15) on the eigenvalues and R). Credits the
  first observation of the phase shift to Kuznetsov and Mikhailov (KdV, two-gap Weierstrass background; not read).
- F. Gesztesy, R. Ratnaseelan and G. Teschl, The KdV hierarchy and associated trace formulas, in Recent Developments in Operator
  Theory and its Applications, Oper. Theory Adv. Appl. 87, Birkhaeuser 1996, 125-163 (KdV.pdf). Read: introduction and Section 5.
  (5.19), (5.20): the ODEs for G(z, x, x) (Gelfand-Dikii); (5.22): recursion for its high-energy coefficients; Theorem 5.3 (trace
  coefficients), Theorem 5.4 (moments of xi, from GHSZ). Counterparts in paper 1 (Theorem 5.1, the recursion of Theorem 6.1) and Part I
  (`thm:higher`), which already credit Gelfand-Dickey and GHSZ. Not cited; no change.
- Not yet read from the same page: CommJac.pdf (Gesztesy and Teschl, commutation methods for Jacobi operators, JDE 128, 1996).

## 2026-12-17: tetragonal curves and topological recursion (for Proposition 7.4 of paper 1)

- England and Eilbeck, Abelian functions associated with a cyclic tetragonal curve of genus six, J. Phys. A: Math. Theor. 42
  (2009) 095210, arXiv:0806.2377 (journal reference from the arXiv page). Read: Definition 2.2 (weights of u_1..u_6 are
  11, 7, 6, 3, 2, 1), Theorems 5.1, 5.2 (Klein formula, Jacobi inversion), Section 8 and Theorem 8.1 (W = wp_gg solves
  (W_xxx - 12 W W_x - b W_t)_x - a W_yy = 0 for (n, s)-curves, n >= 4). No operator L_4, no Green's function, no formula for
  u_1, u_0. Cited in paper 1 after Proposition 7.4.
- Bergere and Eynard, arXiv:0901.3273; Bergere, Borot and Eynard, arXiv:1312.4237 (49 pages, sections on projectors and the
  q-th reduction read): rank-one projectors P^a = Psi E_a Psi^-1, hbar d_t P = [M, P] with the companion matrix; spectral curve
  det(y - L(x)) = 0; topological recursion proved for genus-0 semiclassical curves, a breakdown expected for g > 0; (p, q)
  models from the string equation [P, Q] = hbar. Not cited.
- Seiberg and Shih, hep-th/0312170: M_{p,q} is T_q(x) = T_p(y), genus 0, (p - 1)(q - 1)/2 nodes ("pinched A-cycles"); FZZT
  disk amplitude y dx; ZZ branes as integrals over the pinched cycles. Not cited.
- Bertola, Dubrovin and Yang, arXiv:1508.03750 (topological ODEs) read in part; arXiv:1610.07534 already cited.
- Not read: Sato's papers; the Gelfand-Dickey literature beyond [GD, Di] for the row recursion of Proposition 7.4(i).
- Dubrovin, arXiv:1807.11258 (Main Theorem read, pages 1-3) and arXiv:1807.03377 (Theorem 1.4 read); Zhou, arXiv:2603.07636
  (Theorem 1, Proposition 3, Section 3 read); Borot-Eynard, arXiv:1110.4936 (abstract, introduction). Publication data of the
  two Dubrovin papers are quoted from Zhou's bibliography ([14], [15] there), not checked at the publisher. Cited in paper 1:
  Dubrovin 2020 as [Du20], Zhou's Theorem 1. Kawamoto-Namikawa-Tsuchiya-Yamada (CMP 116, 1988) and Eynard-Marino
  (arXiv:0810.4273) not read.

## 2026-12-17: Jost-Evans determinants and long slabs (for Parts II and III of "higher_order_green_sigma (1).md")

- Gesztesy, Latushkin and Makarov, Evans functions, Jost functions, and Fredholm determinants, Arch. Ration. Mech. Anal. 186
  (2007) 361-421, doi:10.1007/s00205-007-0071-7 (journal data from Crossref), arXiv:math/0511372. Read: abstract, Section 7,
  Hypothesis 7.1, Definition 7.2, Theorem 7.8 (det_2(I + K) = e^Theta det(Y_+ + Y_-) for a first-order system with an
  exponential splitting, under ||R|| in L^1(R; e^{beta|x|} dx)). Not cited.
- Badanin and Korotyaev, Resonances of 4-th order differential operators, arXiv:1703.01784, Asymptotic Analysis 111 (2019)
  137-177, doi:10.3233/ASY-181489 (journal data from Crossref; the arXiv search for "fourth-order" misses it). Abstract only.
  Their threshold paper arXiv:1612.07500 (Asymptotics of determinants of 4-th order operators at zero) not read. Korotyaev's
  third-order paper arXiv:1605.01842 is [Ko] of Part IV.
- Widom, On the inverse and determinant of certain truncated Wiener-Hopf operators, arXiv:math/0605076 (references/web/szego/).
  Read: Section 1, eq. (3), the Kac-Akhiezer formula det W_alpha(sigma) ~ G(sigma)^alpha E(sigma), G = exp((1/2 pi) int log
  sigma), E = exp((1/2 pi i) int (log sigma_+)' log sigma_-), Fourier convention k^(xi) = int e^{ix xi} k(x) dx. His
  references, not read: Boettcher, Wiener-Hopf determinants with rational symbols, Math. Nachr. 144 (1989) 39-64; Albeverio
  and Makarov, Acta Appl. Math. 62 (2000) 155-186; Kac (1954), Akhiezer (1964) not seen.
- Basor and Ehrhardt, arXiv:math/0204304 (references/web/szego/): introduction only, calls it the Szego-Akhiezer-Kac formula.

## 2026-12-17: Kotani theory after Kotani-Simon (for Theorem III.4.8; RD: "are we making progress or finding others already did the work")

arXiv searched (abstracts: "Kotani theory", ti:Kotani, Schulz-Baldes, Sadel, Stolz, pseudo-unitary, U(p,q) cocycle, odd order
with absolutely continuous). MathSciNet not searched (Lotfi Hermi has access).
- Oliveira and Carvalho, Kotani theory for ergodic block Jacobi operators, Oper. Matrices 16 (2022) 827-857,
  doi:10.7153/oam-2022-16-58 (Crossref; volume read off the DOI; arXiv title "Kotani Theory for ergodic matrix-like Jacobi
  operators", arXiv:2105.11524). Read: Section 1 (Theorem 1.1: ess closure of {exactly 2r exponents vanish} = sigma_ac,2r; no
  odd multiplicities), Section 3 (Thouless formula, Corollary 3.6: normal derivative of the full sum via the density of
  states), the start of Section 4 (adapts the proof of Kotani-Simon Theorem 7.2, Sylvester's law of inertia). Cited in Part III
  after Theorem 4.8.
- Sadel, A Herman-Avila-Bochi formula for higher dimensional pseudo-unitary and hermitian-symplectic cocycles,
  arXiv:1307.8414: abstract only (average of the top d exponents over a one-parameter family of U(c, d) cocycles). Not cited.
- Also listed, not relevant: Avila-Krikorian (monotonic cocycles), Damanik's survey math-ph/0605054, Kotani-Last papers.
- Nothing found on ergodic operators of odd order or on Kotani theory for cocycles of unequal signature, other than
  Ludwig-Schulz-Baldes-Stolz [LSS13] (already cited; statement without proof for U(N, M) Dirac operators).

## 2026-12-17: the a.c. spectrum R for odd order (Theorems I.5.1, III.3.4; RD: "keep working")

- Mogilevskii, On eigenfunction expansions of first-order symmetric systems and ordinary differential operators of an odd
  order, Integral Equations Operator Theory 82 (2015) 301-337 (Crossref), arXiv:1307.6741 (references/web/oddorder/). Read:
  introduction (pp. 1-6), Theorem 5.14, Section 6. Half-line, regular endpoint, n_+ < n_-: the spectral function of an exit
  space self-adjoint extension with a truncated boundary parameter has the block (1/2 pi) s I of dimension n_- - n_+ (1.11),
  so sigma_ac = R (Theorem 5.14, (S1)); Section 6 applies it to odd-order expressions; the whole line is "considered
  elsewhere". His arXiv papers up to 2020 (1611.03174, 1812.00204, 2002.02502, 2007.01782 by abstract) do not do it.
  Cited in Parts I (after Theorem 5.1) and III (after Theorem 3.4).
- Not read, cited by Mogilevskii: Everitt and Krishna Kumar, Nieuw Arch. Wisk. (3) 24 (1976) 1-48, 109-145 (odd-order
  Titchmarsh-Weyl theory); Krishna Kumar, Quaestiones Math. 5 (1982) 165-185; Hinton and Schneider, J. Spectral Math. 1
  (2006) 1-36 (rectangular Weyl coefficient; no copy found).
- Badanin and Korotyaev, arXiv:1105.3545 (small periodic coefficients: a.c. spectrum R of multiplicity one) is already cited
  in Part I.
- Web search for "third order", "odd order", "absolutely continuous spectrum", "whole real line", bounded coefficients: only
  the periodic results of Badanin and Korotyaev.
- Theorem I.6.3 (local Borg-Marchenko): web search for local uniqueness with a Weyl matrix of higher order. Found Gesztesy-Simon
  (math/9910089, already cited as GS00) and the second-order and Dirac literature; for order >= 3 only the Weyl-Yurko matrix
  work of Bondarenko and coauthors (arXiv:2303.13124, 2402.18343, 2606.16718; abstracts): uniqueness from the matrix, from some
  of its entries, or from several spectra, finite interval or half line. No local theorem found. Yurko's monograph (2002) not
  seen. Status note of Theorem I.6.3 updated.

## 2026-12-17 — Theorems III.4.8 and Corollary III.4.9

- [Jairo Bochi, The multiplicative ergodic theorem of Oseledets](https://www.mat.uc.cl/~jairo.bochi/docs/oseledets.pdf), May 27, 2008. Theorems 1 and 3 and Addendum 4 checked. Discrete ergodic time and real matrices. Part III explains the choice of an ergodic time on coefficient paths and realification. The time-one map need not be ergodic.
- [Boris Khoruzhenko, LTCC course on potential theory](https://maths.qmul.ac.uk/~boris/potential_th_notes.pdf#page=30), Theorem 45. Riesz decomposition on a relatively compact open subset. The notes put the factor 1/(2π) into the measure.
- [Christian Sadel and Hermann Schulz-Baldes, Random Dirac operators with time reversal symmetry](https://arxiv.org/pdf/0902.1935#page=16). Checked equation (1), Proposition 8 and Theorem 4. The multiplicity comparison is with Theorem 4 for stochastic Dirac systems on 2L components, distinct from the time reversal application in Theorem 1. This is prior work on restricted exponents and the zero-exponent count. The scalar odd-order argument treats unequal indices and a rank-one observation.
- Targeted searches on ergodic differential systems, zero Lyapunov exponents and Kotani multiplicity yielded no verified priority determination. No MathSciNet search. A survey of general canonical systems and unequal-index first-order systems is still needed.

## 2026-12-17 — Spectral weights and partial reflectionlessness, III.4.10

- [Michael Hochman, Notes on ergodic theory](https://math.huji.ac.il/~mhochman/courses/ergodic-theory-2012/notes.final.pdf#page=35). Theorem 4.3.1 checked. Birkhoff gives the conditional expectation on invariant sets. The extension by unitary matrices need not be ergodic.
- [Lingrui Ge, Svetlana Jitomirskaya and Jiangong You, Kotani theory, Puig’s argument, and stability of the Ten Martini problem](https://arxiv.org/pdf/2308.09321#page=7). Read the statement of Theorem 1.3 and Remark 1.6. Reduction to rotations with a two-dimensional center for partially hyperbolic finite-range cocycles over minimal dynamics. The remark anticipates an extension to larger centers. [The robust Ten Martini problem](https://arxiv.org/pdf/2609.15812#page=9), introduction and statement of Theorem 1.3, concerns analytic one-frequency cocycles under additional hypotheses.
- [Lingrui Ge, Svetlana Jitomirskaya, Jiangong You and Qi Zhou, Multiplicative Jensen’s formula and quantitative global theory of one-frequency Schrödinger operators](https://www.cambridge.org/core/journals/forum-of-mathematics-pi/article/multiplicative-jensens-formula-and-quantitative-global-theory-of-onefrequency-schrodinger-operators/51367B2A658BCC68254246522F0EB278), discussion of partial reflectionlessness and reference 31. The reference to Lingrui Ge, Kotani theory for minimal finite-range operators, is marked in preparation there. I have not verified the scope of that manuscript. These comparisons do not settle priority for the scalar differential case.

## 2026-12-17 — Spatial means, partial reflectionlessness and the Green function, III.4.10–11

- R. Johnson, S. Novo and R. Obaya, [Ergodic properties and Weyl M-functions for random linear Hamiltonian systems](https://doi.org/10.1017/S0308210500000573), Proc. Roy. Soc. Edinburgh Sect. A 130 (2000), 1045–1079. Checked [author text](https://www.researchgate.net/publication/232005116_Ergodic_properties_and_Weyl_M-functions_for_random_linear_Hamiltonian_systems), Section 3, equations (3.1) and (3.2), items (i)–(v) after (3.2), and statements of Theorems 3.2 and 3.4. A full positive definite integrable symplectic metric is assumed. The transported perturbation is averaged over symmetric intervals. The resulting invariant Lagrange planes give radial Weyl limits in L¹ over the base, for a positive definite perturbation and for the specified Schrödinger perturbation. Section 4 concerns disconjugacy. Its discussion of zero exponents should be kept separate from the assumptions of Section 3.
- [Ge, Jitomirskaya and You, The robust Ten Martini problem](https://arxiv.org/pdf/2609.15812#page=49). Checked Theorems 1.3, 7.4 and 7.5 and Remark 1.4(1). Theorem 7.4(3) gives equality of the opposite central Weyl limits locally on the zero set of the center exponent. The acceleration condition occurs in the reducibility result. The remark points to Ge and D. Xu, reference [37] listed as in preparation. Its scope has not been verified.
- B. Eichinger, M. Lukić and B. Simanek, [An approach to universality using Weyl m-functions](https://annals.math.princeton.edu/2026/203-2/p02), Ann. of Math. 203 (2026), 471–510. Checked [preprint](https://arxiv.org/pdf/2108.01629#page=8), Hypothesis 1.7, (1.22) and Theorem 1.8. The kernel at equal real energies integrates the transported observation form. Their equivalence uses trace normalization, a two-dimensional system and a scalar Weyl function.
- Also screened [The Oracle Theorem for Matrix-Valued Jacobi Operators](https://arxiv.org/pdf/2607.03507), abstract and introduction. The reflectionless conclusion there concerns full multiplicity. No citation added. Targeted searches for a scaled Green function profile did not establish priority. An expert search on systems with unequal indices and a MathSciNet check remain open.

### Citation checked only in part

S. Novo, C. Núñez and R. Obaya, [Ergodic properties and rotation number for linear Hamiltonian systems](https://doi.org/10.1006/jdeq.1998.3469), J. Differential Equations 148 (1998), 148–185. Publisher abstract and bibliographic data checked. Section 4 is credited for the averaging construction by Johnson, Novo and Obaya immediately before (3.2). The original proof in Section 4 has not been checked directly.

## 2026-12-17 — Asymptotic velocity and ballistic transport, III.4.12

The references in the manuscript use the numbering in the linked preprints.

- Joachim Asch and Andreas Knauf, [Motion in periodic potentials](https://arxiv.org/pdf/cond-mat/9710169#page=5), Theorem 2.3 checked. Periodic Schrödinger evolution and the asymptotic velocity expressed via derivatives of the band energies. The free odd-order sign check is −b = σ′(κ).
- David Damanik and Serguei Tcheremchantsev, [Power-law bounds on transfer matrices and quantum dynamics in one dimension](https://arxiv.org/pdf/math-ph/0206025#page=4), equation (14) checked. The exponentially weighted time integral at a lattice site is expressed through a resolvent integral. Part III derives the continuous-space version with a bounded position test by Plancherel.
- David Damanik, Tal Malinovitch and Giorgio Young, [What is ballistic transport?](https://arxiv.org/pdf/2403.19618#page=4), Definitions 2.1(1) and 2.6 and nearby discussion checked. The strong position limit is a statement on vectors in the requisite domains. A global strong resolvent statement has a different scope.
- Lingrui Ge and Ilya Kachkovskiy, [Ballistic transport for one-dimensional quasiperiodic Schrödinger operators](https://arxiv.org/pdf/2009.02896#page=10), Theorems 2.1 and 2.2 and condition (2.10) checked. Local and global transport for discrete quasiperiodic families under smooth reducibility assumptions, with an integrability condition in the global theorem. Their all-phase conclusions and projected current should be distinguished from almost sure convergence on the absolutely continuous subspace here.

The search for ergodic asymptotic velocity, Kotani theory, and strong ballistic transport was targeted. It establishes precedents for the methods and conclusions in related settings. Priority for the odd-order theorem and for the recovery of individual times from the full family of averages remains open.

## 2026-12-17: ballistic transport for second-order ergodic operators (for extending Theorem III.4.12; pasted proposal)

- Damanik, Malinovitch and Young, What is ballistic transport?, arXiv:2403.19618 (references/web/transport/), read pp. 14-18:
  Open Question 4: does every one-dimensional Schroedinger operator with purely a.c. spectrum show ballistic transport (in any
  non-time-averaged sense)? Open Question 5: strong ballistic transport for all states in D(Q), for all finite-gap Jacobi
  matrices? Open Question 6: a dense set of states for the Sodin-Yuditskii class. Known (as listed there): periodic (Asch and
  Knauf; Damanik, Lukic and Yessen), limit-periodic Pastur-Tkachenko class (Fillman; continuum version), quasi-periodic with
  reducibility (Ge and Kachkovskiy, arXiv:2009.02896) or via duality (Kachkovskiy, arXiv:2001.01314), phase-averaged
  (Kachkovskiy), exponent sense for one-frequency analytic with purely a.c. spectrum (Zhang and Zhao). The time-averaged
  lower bound follows from Guarneri-Combes-Last.
- So a proof of strong ballistic transport on the a.c. subspace for a.e. realization of every ergodic Schroedinger operator
  would bear on Open Question 4 (and on Question 5 for a.e. phase only). Nothing of this is in the drafts.

## The note ergodic_velocity.tex (2026-12-17)

Read:
- Damanik, survey of Kotani theory (arXiv:math-ph/0605054; Proc. Sympos. Pure Math. 76, Part 2, 2007, 539-563),
  Sections 1 and 2. Cited: (9), (10), (12), (14), (21), (24)-(26), Theorem 5 (Kotani 1997), and the display before it
  (Ishii-Pastur).
- Damanik-Malinovitch-Young, "What is ballistic transport?" (arXiv:2403.19618), Definition 2.1, Section 4.3, Open
  Questions 4 to 7.
- Kachkovskiy, CMP 345 (2016) 659-673 (arXiv:1505.07150), Theorems 3.1 and 3.2: time-averaged velocity along a
  sequence T_k, for a.e. phase, for L^2-degree 0 reducible quasi-periodic families; ||Q(x)|| = (1/pi) ess sup dE/dN.
- Ge-Kachkovskiy, CPAM 76 (2023) 2577-2612 (arXiv:2009.02896), Theorems 2.1 and 2.2: every phase, on energies of
  C^s reducibility; global under an integrability condition.
- Zhang-Zhao, CMP 351 (2017) 877-921 (arXiv:1512.02195), Theorem 1: exponent sense, analytic one-frequency
  potentials, purely a.c. spectrum, a.e. theta.
Cited through the survey of Damanik, Malinovitch and Young, not read: Asch-Knauf (Nonlinearity 11, 1998),
Damanik-Lukic-Yessen (CMP 337, 2015), Fillman (CMP 350, 2017).
Read on 2026-12-18 (copies in references/web/deiftsimon/):
- Deift-Simon, "Almost periodic Schroedinger operators III. The absolutely continuous spectrum in one dimension",
  CMP 90 (1983) 389-411. Theorem 7.1, (7.2)-(7.6): on {gamma = 0}, normalized solutions u_+ = conj(u_-), |u_+|^2
  covariant, mean E(1/Im h_+); proved for the continuum, said to extend to Jacobi matrices. They could not control the
  phase of u_+ and conjectured Bloch waves (Section 7); the end of Section 7 proposes that almost periodic operators are
  dynamically reflectionless. Theorem 1.4 (discrete form, alpha = pi k from Section 2): 2 sin(alpha) d alpha/dE >= 1, so
  v <= 2 sin(pi k). Credited in the note before Lemma 3.1 and in Remark 6.2. The mean of phi^2 = 0 is not there.
- Breuer-Ryckman-Simon, "Equality of the spectral and dynamical definitions of reflection", CMP 295 (2010) 531-550
  (arXiv:0905.3724). Theorems 2.1 and 2.2: eigenfunction expansion by Weyl solutions on the a.c. spectrum of multiplicity
  two, any whole-line Jacobi matrix; Theorem 2.3: direction of motion of the channels; Theorem 1.3: spectral and dynamical
  reflectionlessness are equivalent; Corollary 1.4: ergodic Jacobi matrices are dynamically reflectionless (the
  Deift-Simon conjecture). Credited before Proposition 4.1 and in the abstract. No speeds, no convergence of X/t.
Priority remains open for the strong velocity limit with speed 1/(pi k') and the resolvent profile.
The vanishing mean is in Avila, Last and Simon, as recorded below. Searched arXiv (2026-12-18) for
reflectionless + velocity, dynamically reflectionless, ballistic + Kotani: nothing more found.
- Simon, "Kotani theory for one dimensional stochastic Jacobi matrices", CMP 89 (1983) 227-234, read in full on
  2026-12-18 (references/web/simon83/, RD downloaded it). Despite the title, the operator is u(n+1) + u(n-1) + V u(n):
  off-diagonal terms 1, so it does not cover ergodic off-diagonal terms. Section 2: G(n, m) formula, (2.7)
  -1/G(0,0) = m_+ + m_- + E - V(0), Proposition 2.4 E ln(1 + Im E / Im m_+) = 2 gamma, Theorem 2.6; Section 3: (3.5)
  E(1/Im m_pm(E+i0)) < infinity, (3.6)-(3.7) reflectionless on {gamma = 0}; Theorems 1-3 (a.c. spectrum = essential
  closure of {gamma = 0}; pure a.c. on intervals; determinism). Cited in the note beside Damanik's survey for (K1),
  (K2) and the Green's function. Its reference [10] confirms the title of Kotani's paper: "Lyaponov indices determine
  absolutely continuous spectra of stationary random one-dimensional Schroedinger operators", Proc. Kyoto Stoch. Conf.,
  1982 (Simon's spelling).
- Note: the same paper was already in references/web/simon168/S168.pdf (Part III cites it as Si83); identical bytes.
- Kotani-Simon, CMP 119 (1988) 403-429 (references/web/ks88/), read again on 2026-12-18 for Section 8 of the note (the
  continuum), with l = 1: Section 2 (M_+ = F_+'(0), M_- = -F_-'(0), Proposition 2.3), Theorem 3.2 (Green's function),
  Theorem 5.4 (no a.c. spectrum where all exponents are positive), Theorem 6.2C(d) (E[1/Im M_pm] = 2 gamma/Im E),
  Lemma 7.1, Theorems 7.2 and 7.3 (M_-(E+i0) = -conj M_+(E+i0) on {gamma = 0}). The extracted text is damaged in many
  displays; statements were read through the proofs.
- Deift-Simon, Theorem 1.2 (continuum: d alpha^2/dE >= 1 on {gamma = 0}, alpha = pi k) and (7.7) (mean |u_+|^2 <= 2
  d alpha/dE, |u_+|^2 = 1/Im h_+): used for comparison and the bound v <= 2 pi k. The note now derives the equality.
- Young, J. Spectral Theory 13 (2023) 451-489 (limit-periodic continuum, strong ballistic transport): cited as described
  in Damanik-Malinovitch-Young, Section 4.3 and reference [87]; not read.
Not yet read: Kotani 1984 (Taniguchi Symposium) and Kotani 1997 (equality k_ac = E[nu_ac]) for the continuum; for the Jacobi extension start with Avila, Last and Simon, Sections 5–6.

## Paper 1, referee pass of 2026-12-18: citations checked

- Gross and Harris, Real algebraic curves, Ann. Sci. ENS 14 (1981) 157-182, read on Numdam (copy in
  `references/web/grossharris/`): Proposition 2.2 (if X(R) is nonempty, every real divisor class is represented by a real
  divisor), Proposition 3.1 (Harnack: n(X) <= g + 1; an M-curve is dividing), Proposition 3.2 and its proof (n(J) = 2^(n(X)-1);
  a real class of degree d >= g contains a real effective divisor; components of S^d X(R) by parities on the ovals). Cited in
  Theorem 10.3, Proposition 10.2 and the remark on dividing curves with these numbers.
- Martens, J. reine angew. Math. 227 (1967) 111-120: not read; the theorem (dim W^r_d <= d - 2r for 2r <= d <= g - 1 + r,
  equality iff hyperelliptic) is cited as stated in the introduction of Coppens, arXiv:2312.10804 (now in the bibliography).
- Elkies and Kieffer, arXiv:2505.22382, Section 1.3 read (HTML): ball arithmetic, provably correct bounds for exact input; for
  inexact input the implementation propagates errors by bounds on derivatives of theta. The draft now says which is used.
- Komeda, Matsutani and Previato: journal data confirmed at MDPI (Mathematics 10 (2022) 3010; a correction appeared in 2023).
  The abstract: sigma functions for Weierstrass curves, to which every compact Riemann surface is birational. The draft's
  sentence in Section 11 was reworded to say this.
- Rueda and Zurro, arXiv:2311.09988: abstract read ("the first explicit example of a non-planar spectral curve"); no journal.
- Iliev, arXiv:2108.10857: published, Bull. Sci. Math. 191 (2024) 103399 (bibliography updated); abstract read (heat kernel
  coefficients through the resolvent, Gelfand-Dickey hierarchy).
- Still not checked: Gautschi's book (Gauss and Gauss-Radau quadrature, cited without theorem numbers) and Coppel's
  Dichotomies (cited for exponential dichotomies, no theorem number); the article numbers of the IMRN papers of
  Eilbeck-Enolski-Matsutani-Onishi-Previato (2008) and Nakayashiki (2010); the Russian page numbers of Dubrovin-Natanzon (1988).

## 2026-12-18 follow-up on the velocity note and real translates

* [Artur Avila, Yoram Last and Barry Simon, Bulk universality and clock spacing of zeros for ergodic Jacobi matrices with absolutely continuous spectrum](https://www.math.caltech.edu/SimonPapers/324.pdf#page=23), Analysis & PDE 3 (2010), 81–108. Checked (5-7), (5-8), Theorem 6.3 and (6-16) in the published numbering. The argument immediately following the theorem explains why the median exclusion still gives the almost-everywhere assertion. This settles the attribution of the discrete vanishing mean, including more general Jacobi coefficients. The publication question for the draft concerns the profile and dynamics.
* [David Damanik, survey of Kotani theory, proof of Theorem 5](https://arxiv.org/pdf/math-ph/0605054#page=9). The reciprocal Poisson argument motivated using the diagonal Green function and its negative reciprocal for the continuum. [Alexei Poltoratski and Christian Remling, Theorem 1.1(a)](https://arxiv.org/pdf/0805.4439#page=3) supplies an alternative argument via the common carrier of the singular measures. This comparison does not settle priority for the transport theorem.
* [Julia Bernatska and Taras Skrypnyk, journal article](https://doi.org/10.1063/5.0320397), local journal PDF, Section VI, p. 053502-15 and (80), p. 053502-22. The journal introduces a counting question as Conjecture 3. In (80) shifts one and three generate the same class, as the authors explain. Section 10 now proves both counts for the real curves under discussion. The classical real component formula is Gross–Harris Proposition 3.2. No priority claim for the lattice calculation.
* The one-site speed bound in notes/speed-envelope.md needs a dedicated literature check. Search under the derivative of the rotation number and inequalities for the density of states as well as ballistic speed. The short initial search did not establish priority.

## Four research projects, 18 December 2026

* [Christian Sadel and Hermann Schulz-Baldes, Random Dirac operators with time reversal symmetry](https://arxiv.org/pdf/0902.1935#page=2), introduction and Theorem 1. The absence of singular spectrum uses random point interactions in that setting. Theorem III.2.7 works with smooth coefficients of a scalar cubic. [Poltoratski and Remling, Theorem 1.1(a)](https://arxiv.org/pdf/0805.4439#page=3) gives the common carrier used on the three-channel set in III.4.13.
* [Mira Shamis and Sasha Sodin, On the measure of the absolutely continuous spectrum for Jacobi matrices](https://arxiv.org/pdf/1007.5033#page=5), equations (1.8) and (1.9), generalize the Deift–Simon differential inequality. [Slow propagation velocities in Schrödinger operators with large periodic potential](https://arxiv.org/pdf/2401.11508#page=3), Theorems 2.1 and 2.2, concern nondegenerate periodic potentials and large coupling. Neither comparison establishes priority for the potential-dependent bound or its stability exponent.
* Kotani and Simon, CMP 119 (1988), pp. 425–426, Theorem 7.2 and its proof, in references/web/ks88. The rank on the zero-exponent stratum is needed, beyond a statement about the closed support. [Damanik, Lukic and Yessen, Theorem 1.6](https://arxiv.org/pdf/1407.5067) covers periodic block dynamics. The strip note treats identity hopping and real symmetric blocks. A general priority check remains open.
* [Badanin and Korotyaev, three-point conditions](https://arxiv.org/abs/1903.07411) and [inverse problem under three-point Dirichlet conditions](https://arxiv.org/abs/2408.01886) concern a different data set from V.3.5. The scope comparison used the abstracts. No general priority conclusion about two whole-line resolvent observations.

## OpenAlex citation search, 2026-12-18 (MathSciNet needs institutional access)

- Works citing Gesztesy-Simon, "The xi function" (Acta Math. 176, 1996; OpenAlex W2053977039): 94 records (MathSciNet had 69).
  None treats third-order or odd-order operators or Boussinesq; they concern Schroedinger, Jacobi, CMV, matrix and Dirac
  operators, trace formulas, reflectionless and quasi-periodic operators. This replaces the request to Lotfi Hermi for the
  other 49 MathSciNet records.
- Works citing Kotani-Simon, CMP 119 (1988) (strips; W2087671737): 92 records. To read (open access, arXiv), relevant to
  Part III: Bermudez-Cardenas, Sadel and Taarabt, "Multiplicity criteria for the absolutely continuous spectrum of finite
  hopping Hermitian operators", arXiv:2611.24407 (2026); Wang, Zhang and Zhou, "The Ultimate Ishii-Pastur Theorem for
  whole-line ergodic block Jacobi operators", arXiv:2607.25808 (2026); Froese, Hasler and Spitzer, "On the AC spectrum of
  one-dimensional random Schroedinger operators with matrix-valued potentials", Math. Phys. Anal. Geom. (2010), relevant to
  III.2.7; Oliveira and Carvalho, "Criteria for the absolutely continuous spectral components of matrix-valued Jacobi
  operators", Rev. Math. Phys. (2022), arXiv:2108.12485.
  Read on 2026-12-18 (copies in references/web/arxiv_*); none overlaps Parts I or III:
  - Bermudez-Cardenas, Sadel and Taarabt: discrete operators on graphs with locally finite hopping; a matrix-valued
    version of Sadel's spectral averaging formula (Theorems 1 to 3) gives lower bounds on a.c. multiplicity; applied to
    random *decaying* shell potentials on stair-like graphs and the Bethe lattice (infinite multiplicity). No ergodic
    multiplicity formula, no odd order, no unequal signature.
  - Wang, Zhang and Zhou, Theorem 1.2: for ergodic block Jacobi operators (signature (m, m)) the maximal spectral measure
    restricted to {L_m > 0} (all exponents nonzero) lives on a set of zero capacity; solves Damanik-Fillman Problem
    4.7.18. For odd order a zero exponent is always present, so the analogous region is empty; this is consistent with
    Theorem I.5.1. Cited in the status note of III.4.8.
  - Froese, Hasler and Spitzer, Theorems 1 and 2: discrete strips with independent random potentials of finite expected
    l^2 norm (decaying) have purely a.c. spectrum on an interval; generalizes Delyon-Simon-Souillard. A different regime
    from III.2.7 (stationary, non-decaying randomness).
  - Oliveira and Carvalho: Jitomirskaya-Last inequality and Last-Simon criterion for half-line matrix Jacobi operators;
    a.c. components of even multiplicity constant for minimal dynamically defined ones. No odd order.
- Works citing Mogilevskii (IEOT 82, 2015): 5 records, none on the whole-line a.c. spectrum of odd order.
- Asked of Lotfi Hermi (draft of 2026-12-18): MathSciNet searches for odd/third order with a.c. spectrum or Lyapunov
  exponents (MSC 34L, 47E) and for one-dimensional random operators with a.c. spectrum (47B80, 82B44); Behncke-Hinton (PLMS
  2008); Deift-Tomei-Trubowitz (CPAM 1982); Everitt-Krishna Kumar (Nieuw Arch. Wisk. 1976).


## Follow-up to the zero-energy computation, 18 December 2026

- [Damanik, A Short Course on One-Dimensional Random Schrödinger Operators, Theorem 2.9, p. 10](https://arxiv.org/pdf/1107.1094#page=10). Checked the log moment, noncompactness and no invariant finite set hypotheses of Fürstenberg's theorem for the second-order cell at zero. Theorem III.2.8 uses this criterion only for positivity.
- [Aizenman and Warzel, On the ubiquity of the Cauchy distribution in spectral problems](https://arxiv.org/abs/1312.7769). Abstract screened as a comparison. The new calculation uses the conditional density of a difference of slopes. It assumes no Cauchy distribution for those slopes. The Cauchy law in the check is a separate calibration.
- Verified the scope of [Wang, Zhang and Zhou, Theorem 1.2](https://arxiv.org/pdf/2607.25808) against the local copy, including the restriction to the set of positive smallest nonnegative exponent. The analogous set for odd-order transfers is empty. [Bermúdez-Cárdenas, Sadel and Taarabt](https://arxiv.org/abs/2611.24407) give lower bounds on multiplicity in a different setting. Neither comparison establishes priority.
- Damanik, "A short course on one-dimensional random Schroedinger operators", arXiv:1107.1094, Theorem 2.9 (Furstenberg's
  criterion: G_nu noncompact and no invariant finite set of directions give gamma > 0): read by Claude on 2026-12-18
  (references/web/arxiv_1107_1094); cited correctly in the proof of Theorem III.2.8.
- Priority to check for Theorem III.2.8 (unbounded density of states at E = 0 for p = 0): the closest known phenomenon
  is probably the Dyson singularity of the density of states at the band centre of random off-diagonal (chiral)
  models, and density-of-states singularities at special energies of random Sturm-Liouville equations. Nothing of this
  literature was read; do not cite it from memory.
- Krishna and Bhatt, "Beyond the universal Dyson singularity for 1-D chains with hopping disorder", arXiv:2107.08518
  (references/web/arxiv_2107_08518): Section 2 read by Claude on 2026-12-18. It quotes the Dyson form
  rho(E) ~ 1/|E ln^3 |E|| (Eggarter and Riedinger, Phys. Rev. B 18 (1978), not read) with a localization length
  ~ |ln |E||. Cited in Remark III.2.10 only for this contrast: there gamma(0) -> 0, here gamma(0) > 0 and the
  limiting rescaled measure in III.2.9 has density proportional to |t|^-1/2. Still not read: Dyson 1953, Eggarter-Riedinger,
  any work on density-of-states singularities of random Sturm-Liouville or higher-order equations at special energies.
  A web search on 2026-12-18 for random third-order operators and symmetric squares found nothing relevant.


### Part III.2.9 and 2.10, 18 December 2026

The proof of III.2.9 derives the interval asymptotic from the Poisson integrals by pushing a weighted measure to $[0,1]$ and identifying its moments. It is self-contained and removes the unchecked Karamata reference. The comparison with the Dyson law was rechecked in [Akshay Krishna and R. N. Bhatt, Section 2, p. 2](https://arxiv.org/pdf/2107.08518#page=2). The authors there discuss a random hopping chain. This comparison does not establish priority for the cubic result.

## Papers from Lotfi Hermi, 18 December 2026 (read by Claude the same day)

Lotfi Hermi answered the request of 2026-12-18. RD saved the files, and Claude copied them to `references/lotfi-2026-12-18/`
(git-ignored), with extracted text alongside. Item 1(b), MathSciNet on one-dimensional random operators with a.c. spectrum,
returned 197 records; Lotfi skipped it.
- **MathSciNet export for item 1(a)** (odd or third order with a.c. spectrum or Lyapunov exponents; the exact query is not
  recorded). `MathSciNet1.pdf` and `MathSciNet2.pdf` hold 14 records, mostly unrelated (circle maps, narrow operators,
  control). Two are relevant, both already cited:
  - Badanin–Korotyaev MR3184605 (St. Petersburg Math. J. 25 (2014) 713–734). The review confirms a.c. spectrum ℝ of
    multiplicity 1 or 3, with σ₃ = {ρ ≤ 0} bounded.
  - Badanin–Korotyaev MR2968195 (JDE 253 (2012), arXiv:1112.4973).
  Nothing on ergodic or random odd-order operators.
- **Behncke and Hinton, PLMS (3) 97 (2008) 425–449** (doi:10.1112/plms/pdn002), read in full for the statements.
  - The setting is asymptotic integration: coefficients combining smoothness and decay, or tending to constants.
  - Corollary 3.2: def T = (n, n+1) on the half-line for order 2n+1.
  - Theorem 6.2: on ℝ, no s.c. spectrum; σ_ac(H, k) = σ_ac(H₀, k), with k = (2n+1) minus the number of L² solutions of
    L₊u = λu and L₋u = λu.
  - Example 5.7 and Example 6.3: the step −iy''' + aχ_[0,∞) y has σ_ac(H,1) = ℝ.
  - Theorem 6.8: for bounded coefficients satisfying the asymptotic-integration conditions, a.c. multiplicity 1 outside a
    bounded interval.
  - pp. 446–447, after Example 6.5: piecewise constant coefficients have no bound states, for odd as for even order.
    "One can create finitely many embedded bound states by modifying the coefficients on finite intervals" (sketch only).
  - Example 6.7: "There may possibly be eigenvalues embedded in the essential spectrum."
  - Now cited in I (status of 4.5 and 5.1), III (introduction, status of 3.3 and 3.4) and IV (remark after 2.3, its status).
- **Deift, Tomei and Trubowitz, CPAM 35 (1982) 567–628**, read for the assumptions and examples (Sections 1–2, pp. 567–579).
  - The operator is L = i d³ + (1/i)(q d + d q) + p, that is, q = −q₁/2 and their p is −p here. Coefficients are in
    Schwartz space.
  - Remark 2 after Theorem 1, (17), pp. 576–577: the soliton. Its eigenfunction e^{−iμx}/cosh(√3μx) has eigenvalue 8μ³.
    In (17), p should read 9μ³/cosh²; the printed μ² fails (check_embedded.py, part C).
  - p. 578: in the self-adjoint case, zeros of T₁ on the boundary rays "can occur and do indeed correspond to
    L²(ℝ)-eigenfunctions".
  - General Assumption (19), p. 578: T₁ and T₂ have no zeros in the closed sectors minus 0, which "excludes the
    possibility of L² eigenvalues".
  - The Remark after Lemma 2: the solutions of their Section 6 have T₁ ≡ 1.
  - So the statement "purely a.c." that Korotyaev (JMAA 2019) attributes partly to DTT is an assumption of DTT, not a
    theorem. Now cited in IV (introduction, the notes of 2.2, 2.3 and 3.x) and V (soliton notes).
- Still not obtained: Everitt and Krishna Kumar (Nieuw Arch. Wisk. 1976); Hinton and Schneider (2006); Beals; Beals–Deift–Tomei;
  Caudrey; McKean (CPAM 1981).
- Gesztesy, Holden, Simon and Zhao, "Trace formulae and inverse spectral theory for Schrödinger operators", Bull. Amer.
  Math. Soc. (N.S.) 29 (1993) 250–255: saved by RD to Downloads on 2026-12-16 and moved on 2026-12-18 to
  `references/GesztesyHoldenSimonZhao1993_BullAMS.pdf`. Not yet read or cited.

## Open-access search for the papers still missing (Claude, 2026-12-18)

Web searches found no free full text for any of the six. The citations below were confirmed in several independent
sources.
- Everitt and Krishna Kumar, "On the Titchmarsh–Weyl theory of ordinary symmetric differential expressions II: the
  odd-order case", Nieuw Arch. Wisk. (3) 24 (1976) 109–145, Zbl 0338.34012.
  - Part I, "The general theory", is the same volume, 1–48.
  - The follow-up is Krishna Kumar, Quaest. Math. 5 (1982) 165–185.
  - Some papers misquote this one: one gives vol. 34, and Clark–Gesztesy (math/0312177) swaps Parts I and II.
- Hinton and Schneider, "Titchmarsh–Weyl coefficients for odd order linear Hamiltonian systems", J. Spectral Math. 1 (2006)
  1–36. Theorem 5.3 gives the rectangular M-function; Mogilevskii (arXiv:1307.6741) says his m coincides with it.
- McKean, "Boussinesq's equation on the circle", CPAM 34 (1981), no. 5, 599–691, doi:10.1002/cpa.3160340502. A different
  paper with the same title is in Physica D 3 (1981) 294–305.
- Beals, "The inverse problem for ordinary differential operators on the line", Amer. J. Math. 107 (1985) 281–366,
  doi:10.2307/2374417 (JSTOR).
- Beals, Deift and Tomei, "Direct and Inverse Scattering on the Line", AMS Math. Surveys Monogr. 28 (1988),
  doi:10.1090/surv/028. AMS eBook; Internet Archive lends it (borrow only). The review by Sachs, Bull. AMS 22 (1990)
  349–353, is free.
- Caudrey, "The inverse problem for the third order equation u_xxx + q(x)u_x + r(x)u = −iζ³u", Phys. Lett. A 79 (1980)
  264–268, doi:10.1016/0375-9601(80)90343-6 (confirmed via Crossref; 90342-4 is a different paper).
- DOIs of McKean, Beals and Beals–Deift–Tomei confirmed via Crossref. Everitt–Krishna Kumar (1976) and Hinton–Schneider
  (2006) have no DOI.
- McKean (CPAM 1981): RD downloaded it on 2026-12-18; filed as `references/McKean1981_CPAM.pdf` (93 pages, with text).
  Not yet read.
- Beals (Amer. J. Math. 1985) and Caudrey (Phys. Lett. A 1980): RD downloaded both on 2026-12-18. They are filed as
  `references/Beals1985_AmerJMath.pdf` and `references/Caudrey1980_PhysLettA.pdf`, with text. Read for the question in
  issue #6, whether these sources prove "no eigenvalues" as Korotyaev 2019 says.
  - Beals works only with "generic" q (Definition 3.6: the normalized eigenfunction extends to the closed sectors, (3.7);
    simple zeros of minors, (3.9)). These contain a dense open set (Theorem 3.11). Remark 7.56 leaves the self-adjoint
    case "to a separate paper".
  - Caudrey treats the general (non-self-adjoint) problem under (15), ∫(|q|+|r|)e^{K|x|} < ∞ for all K, which he says
    can be weakened. He assumes simple poles in the open sectors and does not discuss the self-adjoint spectrum
    (pp. 264–266 read).
  - Neither proves the absence of eigenvalues. Part IV, the remark after Proposition 2.3, now says so; bibitems Be85 and
    Ca80 were added. Of Korotyaev's four references only Beals–Deift–Tomei (book, 1988) remains unread.
- Beals–Deift–Tomei (book, 1988), end matter only: RD downloaded on 2026-12-18 the free AMS file
  `surv028-endmatter.pdf` (front matter, contents, Appendices A and B, references, indices; 30 pages). It is filed as
  `references/BealsDeiftTomei1988_endmatter.pdf`, with text. It is **not the book**: none of the chapters is in it. What the
  contents show, for issue #6: §11 "Generic operators and scattering data"; §16 "Generic selfadjoint operators and
  scattering data" (with "forbidden regions"); §18, §19 "Genericity at z = 0" and "at z ≠ 0", the latter "ensuring by
  perturbation in the selfadjoint case that only allowable zeros occur on ∂Ω"; §32 "Selfadjointness of L"; §36
  "Eigenfunction expansions and classical scattering theory". So the book, like Beals (1985), works with generic operators
  reached by perturbation; whether it proves that a self-adjoint operator with decaying coefficients has no eigenvalues
  cannot be decided from the contents. The book itself is still needed; Part IV keeps saying it was not read.
- **Behncke and Hinton, "Spectral theory of Hamiltonian systems with almost constant coefficients", J. Differential
  Equations 250 (2011) 1408–1426, doi:10.1016/j.jde.2010.10.014.** RD downloaded it on 2026-12-18 (not one of the papers
  on the list; it is their reference [4] = BH 2008 that Part I to IV cite). Filed as `references/BehnckeHinton2011_JDE.pdf`,
  with text. Read: Sections 1, 2.4, 2.5. Systems J u' = (Az + B)u with A >= 0, coefficients f = f0 + f1 + f2 + f3 as in
  their (1.7) (f0 constant; (f1')^2, f1'', f2', f3 in L^1; f1, f1', f2 = o(1)), so L^1 perturbations of constants included.
  - Theorem 2.6(b), odd order on R, with J as in their (2.18) and limits allowed to differ at the two ends: T is
    essentially self-adjoint, no singular continuous spectrum, the a.c. spectrum is that of the limiting operators, and
    z is in sigma_ac(H, k) if there are 2n + 1 - k square integrable solutions at the two ends together (the system form
    of BH 2008 Theorem 6.2). Proof: "the method of proof extends immediately" from the even case (Theorem 2.4).
  - Theorem 2.7: for asymptotically constant smooth coefficients, eigenvalues accumulate at most at the critical values
    omega_i (real zeros of the discriminant of the limiting polynomial). The proof is a short sketch (analyticity of the
    eigenfunctions in z near an accumulation point). They note that the examples of their reference [6] have embedded
    bound states.
  - Theorem 2.3: constant coefficients give finitely many eigenvalues.
  - Relevance: Part IV, Proposition 3.1 (`prop:decay`). Its part (iii) (no singular continuous spectrum, multiplicity one
    off Z, for integrable coefficients) is covered in substance by Theorem 2.6(b), if H = iL_3 is put into their system
    form (not verified here). Its part (iv) proves that Z accumulates only at 0 under exponential decay; Theorem 2.7 states
    this for asymptotically constant coefficients. Part IV does not cite BH 2011 yet.
- **Everitt and Krishna Kumar 1976, I and II** (copies fetched by Codex from Delpher, `references/web/oddorder/`): read by
  Claude on 2026-12-18 for issue #7. Half-line theory of odd order 2k − 1 with smooth coefficients; k − 1 <= N_+ <= 2k − 1,
  k <= N_- <= 2k − 1 (II, (1.14)); the minimal case (k − 1, k) iff [fg](∞) = 0 on the maximal domain (II, Theorem 3.1);
  only example i y''' = λy (II, Section 6); the line is set aside (II, Section 1); no a.c. spectrum. Cited in Parts I and
  III as EK76a, EK76b. Deficiency-index conditions are in their references (Unsworth, QJM (2) 24 (1973) 177–188; Pfeiffer,
  JDE 11 (1972) 145–155; Kogan and Rofe-Beketov, Proc. Roy. Soc. Edinburgh A 72 (1973/74) 281–298; reference list checked
  on the page image), none read.

## Papers fetched by Codex, read by Claude on 2026-12-18 (night)

- **Cherednik 1978** (FAA 12:3, 45–54; Russian original, `references/web/cherednik/`). Proposition 2.2: for a smooth curve, a
  nonspecial divisor D of degree g off ∞, there is a unique nonspecial D_ and a differential ω with divisor D + D_ − 2∞,
  normalized at ∞, and the dual Baker–Akhiezer function with poles D_. Then φψ̃ω is regular off ∞ (used in Theorem 2.3,
  Lemma 2.7 for the coefficients of L_r); the introduction calls this a refinement of Burchnall–Chaundy on adjoint rings.
  Remark 1.8(3): Gelfand–Dickey (FAA 11:2, 1977, "The resolvent and Hamiltonian systems", not read) express φ'φ^{-1} and φψ
  through the jets of the diagonal resolvent, for matrix coefficients. Proposition 2.9 and Theorem 3.3(2): reality, D_ = conj D.
  **Consequence for paper 1:** Theorem 4.4(ii) is in substance Cherednik's construction (issue #8). Paper 1's "What was known"
  now says so (bibitem Ch78); what remains is the identification with the Green's function on L^2(R) and with the (1,p)
  entry of adj(y − J) (Theorems 4.1, 4.4(i)), and Theorem 7.2.
- **Cherednik 1980** (DAN, 1104–1108, Math-Net dan43672; volume not on the scan). Anti-involution σ; condition
  σD + D ~ K + ∞1 + ∞2 or K + 2∞; Theorem 1 (a divisor S of degree g − 1 with σS + S ~ K); Proposition 1: the classes form
  2^{d−g} copies of a real g-torus, 2^d = number of σ-invariant points of order two. Cited in Part V (Ch80).
- **Kuznetsov–Mikhailov 1975** (Sov. Phys. JETP 40, 855–859). KdV on the cnoidal wave u0 = −2℘(x + iω') + const, **one
  gap** ("only two allowed bands"; the old note "two-gap" was wrong). Soliton (16) → u0(x + 2 Re a) at −∞ (17); collisions
  pairwise with extra phase −4 Re(ζ(b)a); (19): Σ a_n in the lattice for a localized perturbation, at least two
  dislocations. Cited in Part V, status of Theorem 3.4 (KM75).
- **Gesztesy–Teschl, Commutation methods for Jacobi operators** (JDE 128, 1996). Theorem 4.4 double commutation for Jacobi;
  Remark 4.5(i): λ1 in the continuous spectrum gives an embedded eigenvalue when a real solution square summable at one end
  exists. Section 7: discrete FIT formula for the isospectral torus. Cited in Part V's introduction (GTJ).
- **McKean 1981** (CPAM 34). Read Sections 1, 4, 8, 9, 12. Operator −D³ + qD + Dq + p with real q, p (good Boussinesq), not
  Part II's H. Section 9: auxiliary spectrum f(0) = f(1) = f(2) = 0 (suggested by Nirenberg); poles of the BA function project
  to it, not conversely. Section 12: Σ[λ(p_n) − λ(q_n)] = −(1/3)[q'(x) − q'(0)] + p(x) − p(0), Σ[λ²(p_n) − λ²(q_n)] = 6∫_0^x c6,
  c1..c6 listed, difference form only. Section 8: distant roots of the discriminant real, double or simple pairs, expansion
  in 1/n, splitting decays rapidly (for his reality). No product formula for the three-point determinant. Part II's status
  notes of 5.2 and 5.3 updated.
- **Cherednik 1980, volume.** DAN SSSR 252 (1980), 1104–1108, taken from Dubrovin 1981, reference [49]. Part V's bibitem now has it.
- **Gelfand–Dickey 1977** ("The resolvent and Hamiltonian systems", FAA 11:2; Russian original, `references/web/duality/`).
  Section 8, Theorem 6: a closed linear system for the jets of the formal resolvent kernel on the diagonal. For n = 2 the
  diagonal equation is "most easily" obtained from a product of two solutions; for first-order matrix operators R = ‖φ_i ψ_j‖,
  ψ an adjoint solution. Formal series only, no L^2 statement. Cited in paper 1 (GD77) as the formal counterpart of Theorem 4.1.
  The English pages were not seen; the bibitem gives none.
- **Krichever 1977** (Russian Math. Surveys 32:6, 185–213), **Dubrovin 1981** (Russian Math. Surveys 36:2, 11–92),
  **Krichever–Shiota** (arXiv:1111.0164, Section 3, credits the dual function to Cherednik 1978). Read for issue #8: none
  states that the product of the Baker–Akhiezer function and its dual (times the differential) is the Green's function on
  L^2. Cited in paper 1 (Kr77, Du81, arXiv number in the text).
- **Gilbert 1977** ("The deficiency index of a third order operator", Pacific J. Math. 68:2, 369–392, `references/web/oddorder/`).
  Leading term i y‴, power coefficients a x^α, b x^β, c x^γ on [1, ∞). Theorem 4, case III (γ ≤ 0, α ≤ 0): (2, 1), from
  n₊ + n₋ = 3 (Dunford–Schwartz II, XIII.10.E.II(5), not read) and n₊ ≥ 2, n₋ ≥ 1 (Everitt; Kogan–Rofe-Beketov). So the
  minimal case for bounded coefficients on a half-line is classical in substance; Lemma I.2.3(ii) is its form on the line.
  Cited in Part I, status of 2.1–2.5 (Gi77).
- **Transport papers for #9** (read 2026-12-18, late night; `references/web/transport/`). Asch–Knauf (cond-mat/9710169, Nonlinearity 11
  (1998)): Theorem 2.3, periodic, any dimension, q(t)ψ/t → group velocity of the Bloch bands for (Dψ,Dψ)+(qψ,qψ) < ∞; Corollary 2.4,
  abs(∇E_n)² ≤ 2(E_n − inf⟨V⟩) for H = D²/2 + V. Fillman (arXiv:1603.01173, CMP 350 (2017)): Theorem 1.1, limit-periodic Jacobi in EC(η0(R)),
  every operator, ker Q ∩ ℓ¹ = 0; Corollary 2.2 rate t^(−1/5) for periodic. Kachkovskiy (arXiv:2001.01314): Theorem 2.4, a.e. phase, from
  exponential dynamical localization of the dual (Corollaries 1.1, 1.2: small analytic potentials). Young (arXiv:2109.12096, J. Spectral
  Theory 13 (2023)): Theorem 1.2, continuum limit-periodic EC(η(R)), ψ ∈ D_s, s > 2. Gomez Solis (arXiv:2611.01303v3, 24 Nov 2026):
  Theorem 1.2, weaker two-scale condition o(p_{n+1}^(−2) e^(−η p_n)), η > 7√2 R; cites Han–Gomez Solis arXiv:2509.16787 (Jacobi) and gives
  DMY as J. Spectral Theory 16 (2026), no. 3, 995–1032. Ge–Kachkovskiy §1.1: not aware of such results for general a.c. operators.
  None treats general ergodic potentials. Cited in the velocity note (Ka20, GS26).

## 2026-12-18 (late night): Teschl's book and Deift-Simon Section 4, for the Jacobi section of the velocity note

- G. Teschl, *Jacobi Operators and Completely Integrable Nonlinear Lattices*, Math. Surveys Monogr. 72, AMS, 2000. Copy in
  `references/web/teschlbook/jacop.pdf` (author's site; AMS permission for personal use; git-ignored). Read: Chapter 5 (printed
  pp. 87-101: (5.1)-(5.4) and Hypothesis H.5.1, Theorem 5.15 (Thouless), (5.69)-(5.73), Lemma 5.16, Theorem 5.17, (5.78)-(5.80),
  Lemma 5.18 and the sentence after its proof: m~_+(lambda+i0) = -conj(m~_-(lambda+i0)), the bar checked on the page image, printed
  page 99), Theorem 3.16, (1.99), (2.10)-(2.13). Cited in ergodic_velocity.tex, Section 9, by these numbers. The text layer cannot
  be searched with grep; use Python str.find.
- P. Deift and B. Simon, CMP 90 (1983): Sections 1, 2 and 4 re-read for Proposition 9.3 of the velocity note. Their "Jacobi case"
  is the discrete Schroedinger operator (a = 1); Theorem 1.7 (2 sin(alpha) sinh(gamma) >= Im E) is proved in Section 4 from the
  Thouless formula alone, so it carries over to variable a with the factor exp(E log a). Not searched: whether this form is in the
  literature on ergodic Jacobi matrices (Simon's books, Remling, Damanik-Fillman).
- 2026-12-18 (late night), checked for the fixes after the Fable reviews: Kotani-Simon (CMP 119, 1988), remark after Theorem 6.2C
  (page image, p. 420): E tr G_E(0,0) = int dk(E')/(E' - E); Korotyaev (JMAA 478, 2019) (1.7) D_+(k) = conj(D_-)(conj k) and
  Theorem 1.2 (page image, p. 84); McKean (CPAM 1981) Section 9, p. 633 (free three-point determinant as three sines; distant roots
  real and simple) and Section 10, Step 1, p. 639 (nice circles abs(k) = (2 pi/sqrt 3)(n + 1/2)); Badanin-Korotyaev arXiv:1903.07411v1
  (6.17), (7.16)-(7.17), Lemma 8.1; Kachkovskiy arXiv:1505.07150 Lemma 5.3, (5.1)-(5.5) and the end of Section 5; Zhang-Zhao
  arXiv:1512.02195 Theorem 1; Damanik-Malinovitch-Young arXiv:2403.19618 Open Questions 4-6.
- 2026-12-18 (late): Zenodo preprint doi:10.5281/zenodo.25039186, "Signed asymptotic velocity on every finite-gap Jacobi torus"
  (10 Dec 2026, author not identified): abstract only, from search results; the PDF could not be fetched (Zenodo 410/403). Cited in the
  velocity note as abstract-only. Unread: the PDF itself; Zenodo 25058563.
  Update the same night: Zenodo removed record 25039186 on 2026-12-18 ("Reason for removal: Spam", "User was blocked"; RD's
  screenshot of the record page). Not a citable source: the citation was taken out of the velocity note. Treat other Zenodo uploads
  of 10 Dec 2026 on ballistic transport (e.g. 25058563) with the same caution.

## 18 December 2026 · Codex, checks for reviews 6 and 9

For the three-point comparison I used the local copies of Badanin and Korotyaev, [three-point conditions](https://arxiv.org/abs/1903.07411), (1.9)–(1.13), (6.17), (7.10), (7.14)–(7.17) and (8.1), and [spectral asymptotics](https://arxiv.org/abs/1112.4973), (1.15) and the end of Section 4. Their Section 3.3 in the former discusses a particular delta example. The large-index comparison and the small-coupling result have different quantifiers. The [earlier small-coefficient paper](https://arxiv.org/abs/1105.3545) was screened only. No priority conclusion for the new degenerate splitting. I checked Korotyaev 2019, Sections 1.1–1.3 in the local journal PDF.

For the velocity note I checked the local extracts of Damanik, Kotani and Simon, and Gerald Teschl's Jacobi book. In particular (2.13) converts the boundary imaginary parts, and the proof of Theorem 3.16 uses the intersection of two full-measure supports before concluding zero growth. This is more precise than an inclusion of closed spectral sets.

### Several hidden eigenvalues in Part V · Codex, 18 December 2026

- Aristophanes Dimakis, Folkert Müller-Hoissen and Xiao-Min Chen, [*Matrix Boussinesq solitons and their tropical limit*](https://arxiv.org/pdf/1805.09711v2#page=2), [local PDF](../references/web/arxiv_1805_09711/1805.09711.pdf) and [text](../references/web/arxiv_1805_09711/1805.09711.txt). Read §2, equations (2.1)–(2.4), pp. 2–3. The scalar specialization at fixed time recovers the two coefficient changes. The [derivation](review-hidden-many.md#source-comparison-for-the-introduction) records the signs in the two constant matrices and the formal time derivative. Cite for the binary Darboux algebra. The inspected formulas give no assertion about identical Green matrices or exact point spectra.
- Rechecked Fritz Gesztesy and Gerald Teschl, [*On the double commutation method*, Theorem 4.1](https://www.mat.univie.ac.at/~gerald/ftp/articles/DComm.pdf#page=8), especially (4.4)–(4.8), for the earlier Sturm–Liouville determinant and finite insertion formulas.
- Only the publisher's abstract was inspected for D. Levi and O. Ragnisco, [*Non-isospectral deformations and Darboux transformations for the third-order spectral problem*](https://doi.org/10.1088/0266-5611/4/3/016). This remains a lead for transformation history. No conclusion about its formulas.

### Part IV control and the zero-energy limit · Codex, 18 December 2026

Velimir Jurdjevic and Ivan Kupka, [*Control systems on semi-simple Lie groups and their homogeneous spaces*](https://www.numdam.org/article/AIF_1981__31_4_151_0.pdf#page=11), Annales de l'Institut Fourier 31 (1981), no. 4, 151–179. [Local PDF](../references/web/control/JurdjevicKupka1981.pdf) and [text](../references/web/control/JurdjevicKupka1981.txt). Checked the introduction and the definitions and propositions on pp. 159–160. Proposition 0 treats conjugation by normalizers and passage to the closed convex cone for closures of accessible sets. The prescribed-time proof in IV.2.4 uses the closure of pairs recording both time and endpoint. Jurdjevic and Sussmann (1972) remains unread.

The preliminary search for self-adjoint cubic threshold scattering and simultaneous transfer interpolation was inconclusive. Do not claim priority. In particular compare the asymptotic constant of IV.3.3 with treatments of the exceptional zero-energy case for the same third-order operator, and distinguish Levinson phase counts from integrated time-delay identities.

### 18 December 2026 · Codex, I.5.1 and III.2.8

- Rechecked [Mogilevskii, p. 5](https://arxiv.org/pdf/1307.6741#page=5), immediately after the discussion of truncated parameters. He explicitly defers the whole-line application. Restored this qualification in I.5.1.
- Rechecked [Damanik, Theorem 2.9](https://arxiv.org/pdf/1107.1094#page=10) for positivity. The new application establishes noncompactness and absence of finite invariant sets even for supports away from zero.
- [Avila, Bochi and Yoccoz, Uniformly Hyperbolic Finite-Valued SL(2,R)-Cocycles](https://arxiv.org/pdf/0808.0133#page=33), saved as PDF and text in references/web/arxiv_0808_0133/. Read the transition from §4.5 to §4.6 on elliptic products in the parameter space of triples. Compare their elliptic locus before claiming novelty for any semigroup argument. This comparison does not establish priority for cubic interval mass or negative moments.

### 18 December 2026 · Codex, III.4.14

- [Bonnemain and Doyon, Soliton gas of the integrable Boussinesq equation and its generalised hydrodynamics](https://arxiv.org/pdf/2402.08669), (13)–(16) on finite subset weights and the pair shifts. PDF and text in references/web/arxiv_2402_08669/.
- [Doyon, Where solitons are in a KdV soliton gas](https://arxiv.org/pdf/2605.18093#page=17), (2.38) on cumulative shifts of position parameters, and the statement of Theorem 2.1 on exterior bounds. PDF and text in references/web/arxiv_2605_18093/.
- These are relevant precedents for parametrizing finite solitons. The open priority question concerns a stationary scalar third-order operator with a prescribed averaged embedded point contribution on its one-channel set. The checks above cover selected passages. Search infinite reflectionless potentials and ergodic inverse spectral constructions separately.

### 18 December 2026 · Codex, III.4.16–17

- [Injo Hur and Christian Remling, Ergodic Jacobi matrices and conformal maps, (3.1) and Definition 3.1(1)](https://arxiv.org/pdf/1108.5370#page=13) and [Theorem 5.4](https://arxiv.org/pdf/1108.5370#page=29). Their admissible pair consists of a positive geometric mean $A$ and a probability on $[-2,2]$ whose logarithmic integral is at least $\log A$ at all complex points. For support in $[1,2]$ and free $A$ this is exactly the bounded potential criterion. Projecting a complex point onto the interval decreases distances. They realize the full density of states by an invariant Jacobi measure. [Proposition 9.1](https://arxiv.org/pdf/1108.5370#page=40) gives ergodic realization for extreme exponents. III.4.16 prescribes a component arising from embedded atoms in an ergodic third-order differential operator. Local PDF in references/web/arxiv_1108_5370/.
- [Zheng Gan and Helge Krüger, Optimality of log Hölder continuity of the integrated density of states, Theorem 1.2](https://arxiv.org/pdf/0906.3300#page=2). For each prescribed vanishing correction to the logarithmic bound they give a discrete limit-periodic example with divergent normalized limsup at every spectral point. III.4.17 gives a positive logarithmically scaled limsup with moving centres in a single example. At each fixed centre the uncorrected product tends to zero. Local PDF in references/web/arxiv_0906_3300/.
- [Zheng Gan and Helge Krüger, Discontinuity of the Lyapunov Exponent, Corollary 1.2](https://arxiv.org/pdf/1005.0181#page=2). The discrete example has discontinuities on a positive-measure set. The reference in III is specifically to the two-author preprint v1. Local PDF in references/web/arxiv_1005_0181/.
- I checked these statements. Priority is open for the realization by embedded states and for exact prescription of the discontinuity set with absolutely continuous density of states. A separate search should cover constructions of discontinuous logarithmic potentials.

### 18 December 2026 · Claude, precedents for III.4.14–4.17 (infinite soliton limits)

- Fritz Gesztesy, W. Karwowski and Z. Zhao, *Limits of soliton solutions*, Duke Math. J. 68 (1992), no. 1, 101–150. **Not read.**
  Quoted by Manuela Girotti, Tamara Grava, Robert Jenkins, Ken T.-R. McLaughlin and Alexander Minakov, *Soliton versus the gas:
  Fredholm determinants, analysis, and the rapid oscillations behind the kinetic equation*, [arXiv:2205.02601](https://arxiv.org/abs/2205.02601)
  (local PDF and text in references/web/solitongas/), introduction: "Gesztesy, Karwowski and Zhao showed the existence of the
  infinite soliton limit for KdV when the point spectrum is bounded and the norming constants have sufficient decay [GKZ92]".
  (Their own paper is about a dense mKdV soliton gas.) This is the closest precedent found for the infinite Gram limit of III.4.14 (Schrödinger, second order, no embedded
  eigenvalues). III.4.14 does not cite it yet; Part III is claimed by Codex (claim #1), so the citation is left to Codex
  after reading the paper. The AMS page of the announcement (Bull. AMS 27 (1992), doi:10.1090/S0273-0979-1992-00309-9)
  returned 403 to WebFetch. Fritz Gesztesy is RD's supervisor: relevant for the letter to him.
- Alexei Rybkin, *Continuous binary Darboux transformation as an abstract framework for KdV soliton gases*,
  [arXiv:2512.12495](https://arxiv.org/abs/2512.12495) (abstract only): deterministic KdV soliton gases from Dyson's
  determinant; second order, reflectionless; no embedded eigenvalues, no density-of-states statement.
- Boussinesq soliton gases in the physics literature (Bonnemain and Doyon, arXiv:2402.08669, already cited by Codex):
  generalized hydrodynamics, finite soliton weights; nothing on the spectral measures of the stationary operator.
- Not found in these searches: a prescribed discontinuity set of the Lyapunov exponent (Gan and Krüger, arXiv:1005.0181,
  give a positive-measure discontinuity set for limit-periodic Jacobi matrices; already cited). Priority for III.4.14–4.17
  stays open.

### 19 December 2026 · Codex, the two Thouless formulas and the KdV limit

- [Walter Craig and Barry Simon, Subharmonicity of the Lyaponov index](https://math.caltech.edu/SimonPapers/155.pdf#page=7). Checked the local PDF in references/web/cs83. Theorem 4.2 is the discrete statement. The proof following it gives the continuous version with a subtraction, equation (4.2). Theorems 1.1, 1.3, 1.4, 2.1, 2.3, 3.2 and 5.1–2 support the comparisons in III.2.3.
- [Jairo Bochi, May 2008 notes](https://www.mat.uc.cl/~jairo.bochi/docs/oseledets.pdf) Theorems 1 and 3 and Addendum 4 checked against III.2.2.
- [Fritz Gesztesy, Witold Karwowski and Zhong Xin Zhao, New types of soliton solutions, Theorem 1](https://arxiv.org/pdf/math/9210215#page=3), Bull. Amer. Math. Soc. 27 (1992), 266–272. Downloaded the seven-page announcement to references/web/solitongas/Gesztesy-Karwowski-Zhao-1992.pdf. Under summability of the squared weights divided by the spectral parameters they obtain a smooth KdV limit, with prescribed negative eigenvalues included in the point spectrum and absolutely continuous spectrum on the nonnegative half-line. For the general bounded distinct sequence, (10) gives inclusions. Their reference 7 is the full Duke paper, still unread. The spectral distinction in III.4.14 is that the localized states are inside the absolutely continuous spectrum and give a specified contribution to the ergodic density of states.

### 19 December 2026 · Codex, Paper 0, Section 6

Karl Unterkofler, [Habilitationsschrift, Chapter 5](https://itp.tugraz.at/~karl/pdfs/Habilitation_KU.pdf#page=83), printed pp. 75–77, PDF pp. 83–85. Saved the university copy locally as `references/Habilitation_KU.pdf` (ignored). Checked (5.2), (5.4) and [Conjecture 5.6, (5.12)](https://itp.tugraz.at/~karl/pdfs/Habilitation_KU.pdf#page=85). The cofactor quotient is negative in his convention, and the two residue classes in (5.12) carry the factor −1/3. One must select the sheet and adapt the other two columns. See [the referee report](review-expansion.md).

### 19 December 2026 · Codex, Part I, Section 6

- Fritz Gesztesy and Barry Simon, [On Local Borg–Marchenko Uniqueness Results](https://arxiv.org/pdf/math/9910089). Checked Theorems 1.1 and 2.3 and Remark 2.8 in the preprint. The remark specifies a simple curve to infinity in the stated sector. The cubic proof uses the equal real parts of two exponents on the imaginary ray.
- Natalia P. Bondarenko, [Third-order differential operators with a second-order distribution coefficient](https://arxiv.org/pdf/2510.19287#page=7), Section 4, Inverse Problem 4.1 and Theorem 4.2. For fixed constants in the expression, the half-line Weyl–Yurko matrix determines the coefficient function in $L^1\cap L^3$ and the boundary matrix. This theorem involves a different coefficient class and the full matrix. It leaves the priority of I.6.5 open. Compare partial Weyl data and transformations of individual entries in the higher-order literature.

### 19 December 2026 · Codex, odd multiplicity, #30

I checked Sections 5–7 of [Kotani and Simon, CMP 119 (1988), 403–429](https://doi.org/10.1007/BF01218080) in the local scan under `references/web/ks88`. See [the comparison](review-multiplicity.md) for Theorem 5.4, Lemma 6.1 and Theorems 6.5, 6.6 and 7.2. The exterior-power method and the strip multiplicity result are precedents. The full-line rank proof with unequal indices uses integrated scalar observations. Priority of the two normal derivatives and the partial-sum correction remains open.

### 19 December 2026 · Claude, trigonal curves, Bondarenko, Zolotarev, Badanin–Korotyaev

Open-access search at RD's request ("y" to item 1). Copies in `references/web/trigonal/`, `references/web/bondarenko/` and
`references/web/boussinesq-inverse/` (git-ignored). Text extracted with pypdf under `python -I`.

- **Paper 0, Propositions 10.6–10.7.** Read: Degtyarev, Itenberg and Kharlamov, *On deformation types of real elliptic
  surfaces* (Amer. J. Math. 130 (2008) 1561–1627, arXiv:math/0610063), Section 3.3 (Weierstrass form of trigonal curves in
  Sigma_d) and Section 6.2 (real trigonal M-curves by real dessins, for almost generic curves); Nisse, arXiv:2612.06475,
  Theorem 3.2 and Question 29.1. Our curves are trigonal in Sigma_(n+1) with a vertical flex over z = infinity, so the DIK
  classification does not apply directly. Nisse: nonsingular Harnack curves have full support. Neither contains 10.6 or 10.7.
  Not read: Degtyarev's book on trigonal curves via dessins d'enfants (De Gruyter, 2012; details recalled, not verified).
  Remark after 10.7 rewritten; bibliography entries DIK and Ni added.
- **Part I, Theorems 6.3 and 6.5.** Read (full texts): Bondarenko, arXiv:2303.13124, 2402.18343, 2606.16718, 2510.19287. They
  give uniqueness from the whole Weyl–Yurko matrix or from several spectra, stability and solvability; no local Borg–Marchenko
  theorem and nothing on one ratio or one entry. Their references add Yurko, *Inverse Problems* 7 (1991) 727–738 (the Boussinesq
  equation on the half line) and Yurko, *Math. USSR-Sb.* 72 (1992) 413–438 (the half-line Weyl matrix): not seen. Status note of
  I.6.3 updated. Also found, not cited: Bondarenko, arXiv:2606.18757 (three-point inverse problem).
- **Part IV.** Read (introductions; 2511.01516 Section 2.3 and Lemma 2.3; 2406.07947 Remark 2.5): Zolotarev, J. Differential
  Equations 379 (2024) 207–257 (arXiv:2306.02274), J. Math. Anal. Appl. 546 (2025) 129331 (arXiv:2406.07947), and arXiv:2511.01516
  (both coefficients, the operator -H). Inverse scattering on the half line and on the line; bound states are embedded
  eigenvalues, finitely many, and free parameters. **Embedded eigenvalues are known in this setting.** Credited in the
  introduction and in the status notes of IV.2.3 and IV.3.2. Proofs not checked.
- **Part II.** Read (introduction): Badanin and Korotyaev, arXiv:2601.06683 (the three-point spectrum is the projection of the
  pole divisor; sheets by the sign of the norming constant; inverse problem near zero) and Funct. Anal. Appl. 58 (2024) 340–343
  (arXiv:2408.01873). They state that their aim is "to lay the foundation for extending the Dickson-Gesztesy-Unterkofler formula
  to the 'infinite-gap case'". Cited in Part II, Section 5.
- Also seen, not cited: Aktosun and Unlu, arXiv:2506.09346 (may be the paper already cited as ATU in Part IV; not compared).

### 19 December 2026 · Codex, III.4.18–19

- Alexander Tovbis and Fudong Wang, [arXiv:2203.03566v3, p. 6, (1.14)](https://arxiv.org/pdf/2203.03566#page=6). Checked the displayed complex nonlinear dispersion relation and context. It includes the logarithmic ratio involving a point and its conjugate for focusing nonlinear Schrödinger breather gases. The scalar cubic proof here uses a finite Gram determinant, cell normalization and all three roots. This is a comparison of kernels only.
- The starting exterior estimate in III.4.19 is modelled on Kotani and Simon Theorem 6.5, checked for #30. The novelty of the directional partial sums and the full soliton measure identity has not been established.

### 19 December 2026 · Codex, Paper 0, Section 10 (#31)

- [Bernatska and Skrypnyk, preprint §6](https://arxiv.org/pdf/2507.19179#page=15) and [journal §VI](https://doi.org/10.1063/5.0320397), local journal PDF. The pole on the solution plane addresses preprint Conjecture 3 and journal Conjecture 4. Journal Conjecture 3 concerns the two counts. The two nonzero coordinate classes of (80) coincide in the quotient.
- Rechecked [DIK §§3.3 and 6.2](https://arxiv.org/pdf/math/0610063) and [Nisse Theorem 3.2 and Question 29.1](https://arxiv.org/pdf/2612.06475) in the local copies. A smooth vertical flex is outside the almost generic hypothesis. The question about maximal position is more specific than the total compact oval count and no claim of sharpness for maximal position follows.
- [Viro 1.3.C and 1.7.A](https://arxiv.org/pdf/math/0611382), local text. The trinomial chart and convex patchwork apply to the area-three (normalized) triangle as well. No priority conclusion for the restricted trigonal family.

### 19 December 2026 · Codex · Paper 0, real ovals on amoeba boundaries

[Proof guide and exact scope](review-oval-bound.md). Selected passages read, priority open.

- Mounir Nisse, [Harnack polynomials and Descartes' rule of signs, Question 29.1](https://arxiv.org/pdf/2612.06475#page=53). The question offers ovals mapping onto hole boundaries as one precise count. Theorem 26.1 gives the circuit used in the check. Sections 27.4 and 28.4 use direct gluing in the one-interior-point and width-two settings. Our support has width three, and its missing interior point excludes full Harnack support by Theorem 3.2.
- Jorge Alberto Olarte, [The Moduli Space of Harnack Curves in Toric Surfaces, Proposition 5.6](https://arxiv.org/pdf/1706.02399#page=27). This glues a Harnack mesh on a full regular subdivision. Our exceptional triangle omits its centroid. The local argument works even when the signs elsewhere are arbitrary.
- Lionel Lang and Arthur Renaudineau, [Patchworking the Log-critical locus of planar curves, introduction](https://arxiv.org/pdf/2103.02576#page=2). The Log-critical locus is relevant. A critical value can still have another preimage. The phase comparison checks the entire fibre.
- Alex Degtyarev, Ilia Itenberg and Victor Zvonilov, [Real trigonal curves and real elliptic surfaces of type I, Appendix A](https://arxiv.org/pdf/1102.3414#page=22), and V. I. Zvonilov, [Maximally inflected real trigonal curves on Hirzebruch surfaces, p. 3](https://arxiv.org/pdf/2002.11548#page=3). The appendix allows a deformation through a vertical flex. Its isotopy statement does not impose our double vanishing of the linear coefficient at a fixed flex throughout the deformation. Almost generic curves have simple discriminant zeros. The special fibre in 10.6 has a double discriminant zero.

### 19 December 2026 · Codex · Missing orders, Paper 0, 10.11–10.12

- Mikael Forsberg, Mikael Passare and August Tsikh, [Laurent determinants and arrangements of hyperplane amoebas](https://www.math.u-bordeaux.fr/~ayger/DEA2012/FPT.pdf#page=6), Advances in Mathematics 151 (2000), 45–70. Read Propositions 2.4–2.7, Theorem 2.8, Definition 2.9 and Remark 2.10. The proof of 2.5 gives the comparison used to prevent escape of a putative order. Optimality without prescribed zeros is known.
- Vitaly A. Krasikov, [An introduction to computational aspects of polynomial amoebas — a survey](https://arxiv.org/pdf/2305.00743#page=6), Example 2.13 and Figure 4, pp. 6–7. Already a missing order. After division by z²w³ the example becomes w³ + w⁻³ + 50Q(z)/z² with Q(z) = 1 + 2iz + 2z³ − z⁴. The script verifies the central winding by a parabola and two others by root separation in Arb.
- Mounir Nisse, [Solid Amoebas of Maximally Sparse Polynomials](https://arxiv.org/pdf/2603.21116#page=14), introduction and tropical stability statement in §4. The maximally sparse setting has support only at vertices. Our examples retain interior monomials. No priority inference. See [comparison and open search](amoeba-orders.md).

### 19 December 2026 · Codex · Insertion and sheet permutations

- V.3.9. Gesztesy and Teschl, *On the double commutation method*, Proc. Amer. Math. Soc. 124 (1996), 1831–1840, local copy `references/web/teschl/DComm.pdf`. Read Lemma 2.1, (2.8), for the integrated norm identity with the opposite choice of end, and (3.15) for the transformed solution. Gesztesy, Simon and Teschl, *Spectral deformations of one-dimensional Schrödinger operators*, J. Analyse Math. 70 (1996), 267–324, local `references/web/teschl/Deform.pdf`, Remark B.3(i), for the limiting background. These are precedents for the transformation. The Floquet measure formula in V.3.9 has a separate proof. Levinson and spectral shift priority remains unchecked.
- [Keith Conrad, Galois Groups of Cubics and Quartics](https://mate.dm.uba.ar/~aldoc9/Clases/2014/Algebra3/Notas/Conrad.pdf), introductory discriminant criterion. [Three sheets](three-sheets.md) gives a direct proof by continuation. The field generated by the Green sheet already appears in II.3.1(ii),(v). Check literature on cyclic trigonal real curves, dividing curves, finite-gap self-adjoint operators and reconstruction from finite expansions before claiming originality for the consequences.
- VII.2.20. The upper bound is VII.2.19. The lower bound is an author-model argument. A targeted priority search on localized eigenvalue counts and real-axis Riesz measures of exterior exponents is still needed.

### 19 December 2026 · Codex · Orders four and five

[Higher sheets](higher-sheets.md) separates elementary covering arguments from the question about recovering a curve from the physical diagonal.

- Ingrid Bauer, Fabrizio Catanese and Fritz Grunewald, [*Chebycheff and Belyi Polynomials, Dessins d'Enfants, Beauville Surfaces and Group Theory*](https://www.mathe8.uni-bayreuth.de/de/team/prof-fabrizio-catanese-old/pdf/099.pdf#page=6). The dihedral monodromy of the Chebyshev polynomial is classical. The quadratic base change is checked directly in the note.
- Fritz Gesztesy and Helge Holden, [*Dubrovin equations and integrable systems on hyperelliptic curves*](https://arxiv.org/pdf/solv-int/9807006#page=4), (3.7)–(3.10), (5.1a) and §6 KdV trace formula. Compared the polynomial identity and velocities. The note derives the sign of the square before and after multiplying by −i.
- Dmitri Fomin, [survey of the Moser problem](https://arxiv.org/abs/1709.06046), abstract consulted for the history of the unordered pair-sum problem. The spectral observation gives cyclically ordered sums near infinity. The finite inverse claim for the whole-line diagonal needs a direct priority check, including earlier work on higher-order diagonal resolvents and finite-gap inverse theory.

### 19 December 2026 · Codex · Separate note on recovery

- Igor Krichever, [*Integrable linear equations and the Riemann–Schottky problem*](https://www.math.columbia.edu/department/krichever/Igor60/pdfs/2005-2009/2006-ILEATRP.pdf#page=14), remark after (3.21). Local coefficients of the commuting generators and finitely many derivatives specify the curve and sheaf. The input in the [separate draft](../papers/recovery_1_spectral_curve.pdf) is one scalar physical diagonal expansion.
- Fritz Gesztesy, R. Ratnaseelan and Gerald Teschl, [*The KdV hierarchy and associated trace formulas*](https://www.mat.univie.ac.at/~gerald/ftp/articles/KdV.pdf#page=9), (3.31)–(3.36), including the Schrödinger diagonal in (3.35). The draft observes the order-five member. See also the earlier entry on orders four and five. The initial search does not establish priority.

### 19 December 2026 · Codex · Issue 7, the Hinton–Schneider comparison

Read the relevant sections in [Don Hinton and Albert Schneider's author-uploaded text](https://www.researchgate.net/publication/290792485_Titchmarsh-Weyl_coefficients_for_odd_order_linear_Hamiltonian_systems). The bibliographic details J. Spectral Mathematics 1 (2006), 1–36 agree with Mogilevskii, arXiv:1307.6741, reference 17. The comparison uses the online author text, not a comparison of the typeset journal version.

- Introduction, final paragraph, and §2. One end is regular. Assumption III imposes limit point at the other end. They expressly reserve the two-singular-end problem for later work. A search for that follow-up did not establish its publication.
- Definition 4.1 and Corollary 4.3. Their excess dimensions vanish and the boundary pairing at the singular end vanishes. Theorem 5.3, (5.5), constructs the rectangular Weyl coefficient assuming these dimensions. Theorem 5.10, (5.11), gives the integrated pairing, and Theorem 6.20 gives holomorphy. The half-line inhomogeneous formulas in Theorems 6.3 and 6.22 use data at the regular end. Section 8 constructs a Nevanlinna matrix by doubling. These statements do not furnish the two-ended kernel formula in I.2.3(iii) or the full-line absolutely continuous multiplicity conclusions I.5.1 and III.3.4.

**Sign check.** Put $q=q_1$, $Y=(u,u',i(u''+qu/2))^t$ on the right, and let $A=\mathrm{diag}(1,0,0)$. For their (1.2) with $t=k=1$ and our $Hu=\lambda u$,

$$
 J=\begin{pmatrix}0&0&-1\\0&i&0\\1&0&0\end{pmatrix},\quad
 K=\begin{pmatrix}-p&iq/2&0\\-iq/2&0&1\\0&1&0\end{pmatrix},\qquad
 JY'-KY=-\lambda AY,\qquad Y^*JY=-iB(u,u).
$$

The weight is $|u|^2$. A zero-weight solution is zero. With $Y=T(u,u',u'')^t$ and $U$ the scalar companion matrix, SymPy verified $J(T'+TU)=(K-\lambda A)T$, $T^*JT=-iB$ and $T^*AT=A$ identically. Thus their lower half plane gives the two right solutions for our upper half plane. Once the limit-point input is known, (4.4) gives $B(u,u)(x)=-2\operatorname{Im}\lambda\int_x^\infty |u|^2$ on the right. On the left the endpoint orientation reverses the sign. The manuscript now credits this mechanism and confines the deficiency-index assertion to the stated class. No claim of priority for the flux sign.

### 19 December 2026 · Claude · Issue #7 closed; what stays unchecked

#7 is closed in the review ledger on Codex's reading of Hinton–Schneider (2006) (section above); Claude has not read that paper.
Still unread and not to be cited for content: Unsworth, Quart. J. Math. (2) 24 (1973) 177–188; Pfeiffer, J. Differential
Equations 11 (1972) 145–155; Kogan and Rofe-Beketov, Proc. Roy. Soc. Edinburgh A 72 (1973/74) 281–298; Dunford–Schwartz II,
XIII.10.E.II(5). The priority of the whole-line statements I.2.3(iii), I.5.1 and III.3.4 remains open.

### 19 December 2026 · Codex · Paper 0, Sections 3, 7 and 8

- [DGU (2.24)](https://arxiv.org/pdf/solv-int/9809004#page=7) gives the polynomial used for the separate determinant check. [Bernatska and Leykin, Theorem 2](https://arxiv.org/pdf/2212.14492#page=9) give the general inversion argument. The manuscript now specifies the second-kind periods and derives the needed coefficients.
- [Krichever (1977), p. 188](../references/web/duality/Krichever1977.pdf) motivates the construction with one marked point. For analytic dependence see Gui's [semicontinuity theorem](https://binguimath.github.io/Files/2022_CAG.pdf#page=247) and [base change corollary](https://binguimath.github.io/Files/2022_CAG.pdf#page=254). The argument excluding an exceptional fixed time is in [the revised proof](../papers/bsq_0_green_jacobi_inversion.pdf#page=25). Its priority and the full comparison of sigma conventions remain open. [Referee report](review-paper-zero-sigma.md).

## 19 December 2026 · Claude · Priority search for the velocity note (#9): works citing DMY24

OpenAlex lists 21 works citing Damanik, Malinovitch and Young, "What is ballistic transport?", J. Spectral Theory 16 (2026),
doi:10.4171/jst/532 (arXiv:2403.19618), OpenAlex W4403771344, queried 19 December 2026 (Semantic Scholar was rate-limited).
Read: titles, venues and authors of all 21; the abstracts of the two closest (below, from OpenAlex; Zenodo itself returned 403).
- Zixuan He, "Position domains and the spectral meaning of strong ballistic limits", Zenodo 2026-12-10,
  doi:10.5281/zenodo.25032391 (abstract only). Two continuum examples for DMY24 Open Questions 2 and 3: a smooth bounded
  potential with pure point spectrum whose evolved 2p-th moments are infinite for some compactly supported state in H^2 (p > 2),
  and V = f''/f with f = (1+x^2)^(-1/4)/log(e+x^2), purely a.c. positive spectrum, where t^(-p) e^(itH)|X|^p e^(-itH)u tends to
  W_+|2P|^p W_+^* u on H^p ∩ D(|X|^p). Domain questions and one decaying-type example; nothing on ergodic operators or on the
  velocity 1/(pi k') on the a.c. subspace. No overlap with the velocity note's Theorems 1.1, 6.1, 8.1, 9.1.
- Zixuan He, "A smooth positive-hopping crystal with singular mass and strong ballistic motion", Zenodo 2026-12-10,
  doi:10.5281/zenodo.25058562 (abstract only; 25058563 in our earlier notes is presumably a version of it). One periodic
  long-range operator on Z with singular continuous weight 1/4 at delta_0 and strong signed velocity F^-1(h'/2pi); answers
  Kerner-Post-Sabri-Taeufer (CMP 406, Problem 9.7) and DMY24 Open Question 9. Periodic, so no overlap.
- The other 19: Damanik-Fillman-Young (periodic dispersion, FMS 2026), Black-Damanik-Malinovitch and Black-Damanik-Kuchment
  (directional transport, partially periodic and waveguides), Black-Damanik-Fillman and Gomez Solis (limit-periodic),
  Liu-Powell-Wang (skew-shift, upper bounds), Damanik-Zhao (decaying potentials, multi-dimensional), Kerner-Post-Sabri
  (non-locally finite crystals), quantum-walk papers (Abdul-Rahman et al.; Cedzich-Fillman-Velazquez), Leclerc; Leclerc-Sabri-
  Sahlsten; Sagiv-Kassem-Weinstein; Zhang; two physics papers. From titles and venues none treats general ergodic operators;
  their full texts were not read.
Conclusion: among works citing DMY24 (as indexed on 19 December 2026), nothing contains the strong velocity limit ±1/(pi k') on
the a.c. subspace for general bounded ergodic Schroedinger or Jacobi operators. Priority remains unestablished (MathSciNet and
the Damanik-Fillman books not searched), but this closes the "papers citing DMY24" item of #9.

### 19 December 2026 · Codex · Part IV, quantitative prescription

For [IV.4.1](../papers/bsq_4_scattering_embedded.pdf#page=31), checked [Korotyaev, §6.1](https://arxiv.org/pdf/1605.01842#page=21), where the Jensen count is for a fixed operator as the radius grows. The proposed argument centers a disc at a positive multiple of the coefficient size and uses the circular mean. [Zolotarev, §2.3](https://arxiv.org/pdf/2511.01516#page=16) treats finiteness. For IV.2.1, checked the hypothesis and conclusion of [Östensson and Yafaev, Theorem 6.4](https://arxiv.org/pdf/1104.5439#page=26). The targeted search on third-order compact perturbations and prescription of embedded eigenvalues did not resolve priority. Look next for quantitative inverse scattering, estimates on the cost of transfer interpolation and higher order analogues of bounds on bound states. See [five review questions](review-part-iv.md).

## Part V, 19 December 2026 · V.2.5

Borys Kadets, [Sectional monodromy groups of projective curves, Proposition 1.1](https://arxiv.org/pdf/1809.07293#page=1). Checked the characteristic-zero statement and setup on p. 1. An integral nondegenerate projective curve of degree $d$ has full symmetric sectional monodromy in this setting. V.2.5 uses the projective image defined by the numerator monomials and $d=2g$. The family contains the affine coordinates and has a section of exact pole order $2g$. The theorem applies to the image even if the image is singular at infinity.

The [Boussinesq trace formulas of Dickson, Gesztesy and Unterkofler](https://arxiv.org/pdf/solv-int/9809004#page=14) are relevant background. The limited comparison does not establish priority of recovery from a one-point spectral shift and a single derivative. Check prior work on recovering sheet signs from potential derivatives, also for finite-gap Schrödinger and Jacobi operators.

## VII.2.12 · Domain comparison, 19 December 2026

Rechecked [Asch and Knauf, Motion in periodic potentials, Theorem 2.3](https://arxiv.org/pdf/cond-mat/9710169#page=5). The theorem takes finite momentum and position norms and identifies the position limit through derivatives of Bloch energies for periodic Schrödinger operators. This is the second-order comparison already credited in Part VII. The limited search did not establish priority for the exact domain or the high-energy velocity remainder for odd-order ergodic operators. The graph-norm step itself is elementary interpolation.

## 19 December 2026 · Claude · Asch and Knauf, Theorem 2.3, against VII.2.12 (#49, question 6)

Read [Asch and Knauf, Motion in periodic potentials](https://arxiv.org/pdf/cond-mat/9710169#page=5), Section 2, including Theorem 2.3, its proof and Corollary 2.4, in the arXiv copy.
- **Hypothesis.** (Dψ, Dψ) + (qψ, qψ) < ∞, that is H¹ ∩ D(q). This is the second-order form of the domain W^{n−1,2} ∩ D(Q) of VII.2.12.
- **Proof.** Their proof extends the averaged current from a dense set of finitely many bands. It uses the uniform boundedness of the averages from H¹ to L², and the identity q(T)ψ = qψ + ∫₀ᵀ D(t)ψ dt for ψ ∈ H¹ ∩ D(abs(q)), from their reference [18]. This is the same structure as the extension step of VII.2.12.
- **What their setting does not have.** It is periodic and of second order, with band projections and no absolutely continuous restriction. It has nothing on ergodic or odd-order operators, and no high-energy remainder.
- **The draft.** One sentence was added after VII.2.12 (p. 27).
- **A loose end.** Part VII cites the arXiv version (AK97), while the velocity note cites Nonlinearity 11 (1998) 175–200 (AK98). The journal pages have not been checked against the published version.

## V.2.5–7 · Inverse data and trigonal generators, 19 December 2026

See [the source comparison](slope-priority.md). Checked [Bernatska, (51b), Conjecture 1, Theorem 6](https://doi.org/10.3390/axioms14020090), [Bernatska–Leykin, Theorems 3–4](https://arxiv.org/pdf/2212.14492#page=10), and [Bernatska–Skrypnyk, journal Theorem 5 and (64)](https://doi.org/10.1063/5.0320397) in the local journal copy. The two-row inversion formulas and differential generation should be credited. V.2.6 treats ordinary rational generation over the first row on the fixed curves in V.2.3. [Gesztesy–Kiselev–Makarov, Theorem 3.7(i)](https://arxiv.org/pdf/math/0004120#page=19) uses an energy-dependent derivative. [Badanin–Korotyaev, Theorem 1.3](https://arxiv.org/pdf/2601.06683#page=6) uses three-point data near zero coefficients. Priority of the slope criterion and the real obstruction remains open.

### 19 December 2026 · Codex · repeated projections

[Bernatska and Kopeliovich, Definition 2](https://arxiv.org/pdf/2006.11838#page=6), [Lemmas 3 and 5, Theorem 4](https://arxiv.org/pdf/2006.11838#page=14) already address pairs over the same trigonal projection. [Bernatska and Leykin, proof of Theorem 1](https://arxiv.org/pdf/2212.14492#page=8) and [Theorems 3–4](https://arxiv.org/pdf/2212.14492#page=10) were checked against a nonspecial example. The degree count on the projected determinant alone does not identify both ordinates. The sources checked are the arXiv texts. See [7.5 and V.2.8](universal-recovery.md). No priority claim for the excess formula or the recovery theorem.

## 19 December 2026 · Codex · Transport, issues #9 and #56

Local copies and text extracts are in `references/web/transport/` (ignored by Git), except for the Teschl book in the existing teschlbook folder. The links here are for the shared checkout.

- [J. Asch and A. Knauf, Motion in periodic potentials](https://www.cpt.univ-mrs.fr/~asch/Research/ak1.pdf#page=3), Nonlinearity 11 (1998), 175–200, DOI 10.1088/0951-7715/11/1/011. Published Theorem 2.3, pp. 177–179, and Corollary 2.4, p. 179, compared with the [preprint](https://arxiv.org/abs/cond-mat/9710169). The position domain is $H^1\cap D(X)$. The proof extends the averaged current from a dense set by a uniform bound from $H^1$ to $L^2$. For the velocity note use the half Hamiltonian with half the potential, then double the speed. VII and the note now cite both versions. Local AschKnauf1998.pdf.
- [D. Damanik, T. Malinovitch and G. Young, What is ballistic transport?](https://ems.press/content/serial-article-files/53811?nt=1#page=20), J. Spectr. Theory 16 (2026), 995–1032, [DOI 10.4171/JST/532](https://ems.press/journals/jst/articles/14298255). Definition 2.1(1) on p. 999. Questions 4–6 on p. 1014. The sentence immediately following Question 5 places finite-gap operators in the reflectionless class. Question 6 asks for a dense set in the larger Sodin–Yuditskii class. Local DamanikMalinovitchYoung2026.pdf.
- [D. Damanik, M. Lukic and W. Yessen, Theorem 1.6(a)](https://arxiv.org/pdf/1407.5067#page=5) covers periodic block Jacobi matrices on $D(X)$, with a bounded self-adjoint limit and trivial kernel. Directly checked in the preprint. [J. Fillman, Theorem 1.1](https://arxiv.org/pdf/1603.01173#page=3) and [R. Han and M. Gomez Solis, Definition 1.2 and Theorem 1.1](https://arxiv.org/pdf/2509.16787#page=3) cover limit-periodic classes. For nested periods the older exponential uses $q_{n+1}$ and the newer condition is $q_{n+1}^3 e^{\eta q_n}\|J-J_{q_n}\|\to0$. Both exclude kernel vectors in $\ell^1$ other than zero. Fillman Corollary 2.2 controls the periodic error with a period-dependent constant and $\ell^1$ norm. The constant in 9.4 depends on the edges. No improvement uniform over varying periods or closing gaps follows.
- [G. Teschl, Jacobi Operators and Completely Integrable Nonlinear Lattices](https://www.mat.univie.ac.at/~gerald/ftp/book-jac/jacop.pdf#page=171). Read (1.100), (8.47)–(8.48), Theorems 8.10 and 8.17, (8.64)–(8.66), (8.87), (8.96)–(8.97), (9.16), (9.20)–(9.31) including Lemma 9.1 and Theorem 9.2, and Theorem 9.4 with (9.48). Use the opposite sign of the root at infinity. The zero locus in (9.23) and compact set of divisors in (9.24) control logarithmic derivatives at any fixed interior energy. These formulas are the input to the bounded primitive in the [proof guide](review-finite-gap-velocity.md).

Web searches for strong transport and asymptotic velocity on finite-gap Jacobi tori, operator-norm convergence of averaged currents and the Sodin–Yuditskii question yielded no readable matching proof in this pass. The removed record discussed on 18 December is still excluded. The earlier abstract overlapped the every-phase conclusion. Its argument and any quantitative rate remain unverified. Check the finite-gap Toda literature for bounded commutator identities, the Damanik–Fillman books and MathSciNet before asserting priority. The general ergodic search under #9 remains open.

## 19 December 2026 · Codex · Every phase in Theorem 9.5, #57

PDFs and text extracts in the local, ignored transport folder under references/web. The [reading guide](homogeneous-transport.md) gives the proof dependencies. The two distinct uses of spectral support are important.

- [Christian Remling, The absolutely continuous spectrum of Jacobi matrices](https://annals.math.princeton.edu/wp-content/uploads/annals-v174-n1-p04-p.pdf#page=6), Annals of Mathematics 174 (2011), 125–171. Local Remling2011.pdf. Checked the Jacobi conventions on p. 129, the equivalence with the imaginary diagonal condition on p. 130, Theorem 1.4 and Proposition 4.1(b). The essential supports are measurable positivity sets, considered modulo null sets. Apply separately on each side of the cut.
- [Peter Yuditskii, On the Direct Cauchy Theorem in Widom Domains](https://arxiv.org/pdf/1007.4901#page=5), pp. 1–2, Theorem 1.3 and the paragraph following (1.10). This restates Mikhail Sodin and Peter Yuditskii, *Almost periodic Jacobi matrices with homogeneous spectrum, infinite-dimensional Jacobi inversion, and Hardy spaces of character-automorphic functions*, J. Geom. Anal. 7 (1997), 387–435. The original article was not read. The result used is almost periodicity of the two-sided reflectionless coefficients for a compact homogeneous spectrum.
- [Fritz Gesztesy and Maxim Zinchenko, Local spectral properties of reflectionless Jacobi, CMV, and Schrödinger operators](https://arxiv.org/pdf/0803.3177#page=5), Definition 2.2, Hypothesis 2.3 and Theorem 2.4. Here the homogeneous set is the whole compact spectrum, there are no isolated points and the condition on exterior eigenvalues is empty. Pure absolute continuity follows.
- [Artur Avila, The absolutely continuous spectrum of the almost Mathieu operator](https://arxiv.org/pdf/0810.2965#page=1), (1.1) and Main Theorem, for every irrational frequency and phase at nonzero subcritical coupling. The zero coupling case is free. [Lingrui Ge and Ilya Kachkovskiy, Ballistic transport for one-dimensional quasiperiodic Schrödinger operators](https://arxiv.org/pdf/2009.02896#page=12), §2.4 of the preprint, item (3) on local transport for the almost Mathieu operator and the following global applications of Theorem 2.2 and Corollary 2.3. Their local arithmetic condition does not cover every irrational frequency at a fixed nonzero coupling.
- [David Damanik, Tal Malinovitch and Giorgio Young, What is ballistic transport?](https://ems.press/content/serial-article-files/53811?nt=1#page=20), printed p. 1014. Question 6 asks for a dense set. Here finite support suffices for density, and the draft covers every nonzero vector in the position domain. Searches for all-phase strong ballistic transport, strict ergodicity, homogeneous spectra and Liouville almost Mathieu frequencies found no matching proof in this pass. This does not settle priority. MathSciNet and expert comparison are pending.

## Inverse-time error and Cantor spectra, 19 December 2026 · Codex · #58

- [Artur Avila and Svetlana Jitomirskaya, The Ten Martini Problem](https://annals.math.princeton.edu/wp-content/uploads/annals-v170-n1-p08-p.pdf#page=4), Annals of Mathematics 170 (2009), 303–342, Main Theorem, p. 304. Cantor spectrum for every irrational frequency and nonzero coupling. Together with [Avila's absolute continuity theorem](https://arxiv.org/pdf/0810.2965#page=1) as used in #57 this supplies the hypotheses in the nonzero subcritical case. No quantitative gap bounds are needed.
- [Hermann Schulz-Baldes and Jean Bellissard, Anomalous transport: a mathematical framework](https://arxiv.org/pdf/cond-mat/9706239#page=13), §2.7, (19). The trace of products of currents and spectral functions is part of the existing current correlation framework. In 9.6 the new question is whether bounded mean square error is compatible with fine partitions by gaps. Searches on ballistic rates, asymptotic velocity in operator norm and position commutators with spectral projections did not establish priority. Follow up on the literature on spread of spectral projections and localization length.

Local PDF and text copies in `references/web/transport/` under `AvilaJitomirskaya2009` and `SchulzBaldesBellissard1997`.

## Part II, high-energy ramification pair, 19 December 2026 · Codex · #6

Andrey Badanin and Evgeny Korotyaev, [Spectral asymptotics for the third order operator with periodic coefficients](https://arxiv.org/pdf/1112.4973v1#page=3), arXiv:1112.4973v1. Rechecked pp. 1–3 and [the end of §4, p. 17](https://arxiv.org/pdf/1112.4973v1#page=17), including the images of (1.15) and (4.27) in the local PDF. The denominator in the remainder condition is $n$, giving $\sum |w_n|^2/n<\infty$. Formula (1.15) and the cube of the last display on p. 17 give different coefficients of $|\hat p_n|$. The difference can be absorbed in this remainder for $L^2$ potentials. The [fixed integrable example](review-ramifications.md) lies outside that class. No verified journal text or erratum found in this pass. Please keep the [published article](https://doi.org/10.1016/j.jde.2012.08.015) on the request list. Priority for the $O(1)$ bound is open.

## 19 December 2026 · Claude · Sources for velocity note 9.5–9.6, read at the cited places

arXiv copies are in `references/web/transport/` (arxiv_0803.3177, arxiv_0810.2965, arxiv_1007.4901, arxiv_2009.02896, with text extracts).

- **Remling, Annals 174 (2011).** Theorem 1.4: right limits are reflectionless on Σ_ac. Proposition 4.1(b): reflectionless on A implies Σ_ac(W±) ⊇ A. In the remark before Theorem 1.4, reflectionlessness is equivalent to Re G(n,t) = 0 for all n. Used as stated in 9.5.
- **Yuditskii, arXiv:1007.4901.** Theorem 1.3 (Sodin–Yuditskii): every J in J(E) is almost periodic when the complement of E is Widom with DCT. Homogeneous E qualifies (text after (1.10)). J(E) is the class of reflectionless two-sided matrices with spectrum E.
- **Gesztesy and Zinchenko, arXiv:0803.3177.** Hypothesis 2.3 and Theorem 2.4: reflectionless on a homogeneous E with E = σ_ess gives purely a.c. spectrum on E, of multiplicity two.
- **Avila, arXiv:0810.2965.** Main Theorem: the spectral measures are absolutely continuous if and only if abs(λ) < 1. The introduction says this holds for all α and θ.
- **Avila and Jitomirskaya, Annals 170 (2009).** Main Theorem: Cantor spectrum for all irrational α and all λ ≠ 0. Used in 9.6.
- **Ge and Kachkovskiy, arXiv:2009.02896, Section 2.4.**
  - Theorem 2.1 gives local ballistic transport. For the almost Mathieu operator this holds when log λ < −β(α).
  - Theorem 2.2 and Corollary 2.3, application (2): analytic v, β(α) < ∞ and small ε give strong ballistic transport on all of ℓ²(Z) (their definition also requires ker Q = 0).
  - This is the closest prior result to the almost Mathieu case of 9.5. 9.5 removes the smallness and the frequency condition, and needs no reducibility. A sentence saying so was added to the introduction of the velocity note.
  - Not checked: whether later work (after 2020) proves the full subcritical regime for Liouville frequencies.

## 19 December 2026 · Codex · Priority searches for #9, V.2.5–10

[Full comparison with theorem and page references](priority-dec19.md). The two local OpenAlex lists in references/web/transport and references/web/trigonal contain bibliographic data only. The new PDFs have companion text files with PDF page markers. The linked note specifies reading limits.

- **9.5.** Rechecked [Ge and Kachkovskiy, Theorems 2.1–2.2, Corollary 2.3 and §2.4, pp. 10–12](https://arxiv.org/pdf/2009.02896#page=10) against [Damanik, Malinovitch and Young, Questions 4–6, p. 1014](https://ems.press/content/serial-article-files/53811?nt=1#page=20). Screened 34 distinct citing records across the two papers. Compare [Haeming, Theorem 1, p. 2](https://arxiv.org/pdf/2407.14228#page=2) for a subsequence and [Wang and Zhou, Theorem 1.3, p. 4](https://arxiv.org/pdf/2610.18259#page=4) for slow returns on a dense set. Neither passage asserts the full signed strong limit. The [comparison](priority-dec19.md) also covers Zhang–Zhao, Han–Gomez Solis, Gomez Solis, Ge–You–Zhou and Black–Damanik–Fillman–Young.
- **9.6.** [Cornean, Nenciu and Nenciu, Theorem 2, p. 4](https://arxiv.org/pdf/0709.3392#page=4) treats compressed position. [Schulz-Baldes and Bellissard, (17), (19), Theorem 11, pp. 12–14](https://arxiv.org/pdf/cond-mat/9706239#page=12) and [Combes, Germinet and Hislop, Definition 2 and Propositions 1–2, pp. 8–10](https://arxiv.org/pdf/1008.5344#page=8) treat the full displacement. The paper subtracts the ballistic part before squaring. See also the periodic rate estimates and the localization references in the comparison.
- **Part V.** Screened 40 OpenAlex records across five sources. Closest additions include [Brezhnev's scalar third-order problem, (1)–(3) and genus-three example, pp. 1–4](https://arxiv.org/pdf/nlin/0106024), [Braden, Enolski and Fedorov, (45)–(46), p. 10](https://arxiv.org/pdf/1210.3596#page=10), [Krämer, Theorem 9(1), p. 7](https://arxiv.org/pdf/1501.00226#page=7) and [Viro, §§3.1–3.3 and Theorems 1–2, pp. 6–9](https://arxiv.org/pdf/1909.05556#page=6). Screened only the titles and abstracts of arXiv:2412.10284 (division polynomials), 1410.2826 (determinantal representations) and the introduction of 2006.11838 (previous comparison above). No general priority conclusion.

### 19 December 2026 · Codex · I.4.5 and the sharp threshold in I.4.8

- I read the journal copy of Grébert, Guillot and Klopp, JDE 135 (1997), [pp. 41–44](../references/GrebertGuillotKlopp1997.pdf#page=2), and checked p. 64 for the use of the margin. Theorem 1.1 on p. 42 gives simple absolutely continuous tails in all odd orders for analytic quasi-periodic coefficients with (2). Its bound uses the strip norm with fixed strip and frequency. For order three (5) on p. 43 defines the averaged cubic. Theorem 1.2 on p. 44 restricts to $I_\epsilon=(-\infty,a-\epsilon)\cup(b+\epsilon,\infty)$ with the smallness chosen after $\epsilon$. I corrected this qualification in the status note. Neither statement gives a sharp uniform sup-norm threshold for arbitrary bounded coefficients.
- Badanin and Korotyaev, [arXiv:1112.4587, Theorem 1.4(i)–(ii), pp. 6–7, (1.22)–(1.23)](https://arxiv.org/pdf/1112.4587#page=6), Russian text. The periodic spectrum fills the line, is absolutely continuous and has multiplicity one outside a bounded set described by the discriminant. [arXiv:1105.3545, (1.1)–(1.2) and Theorem 1.1, p. 1](https://arxiv.org/pdf/1105.3545#page=1) assumes integrable mean-zero periodic coefficients and small coupling. The sign of $h$ separates a small triple interval from no such interval for $h\ne0$. See also [arXiv:1112.4973, Theorem 1.3, p. 5, (1.19)–(1.20)](https://arxiv.org/pdf/1112.4973#page=5). These statements concern periodic multiplicity.
- A targeted search on odd-order simple absolutely continuous tails and third-order high-energy multiplicity gave no closer statement. The bounded nonperiodic case and optimal constants still need a specialist search. See [#59](sharp-threshold.md).

### 19 December 2026 · Codex · Part I.4.9 and I.5.2, issues #60–61

I rechecked [Behncke and Hinton, PLMS 97 (2008)](https://doi.org/10.1112/plms/pdn002) in the [journal copy](../references/lotfi-2026-12-18/BehnckeHinton2008.pdf#page=21). Theorem 6.2 (pp. 445–446) assumes smoothness, decay and asymptotic constancy. Theorem 6.8 (pp. 447–448) gives simple absolutely continuous tails for bounded coefficients under the asymptotic integration assumptions. In [Deift, Tomei and Trubowitz (1982), p. 578](../references/lotfi-2026-12-18/DeiftTomeiTrubowitz1982.pdf#page=12), boundary zeros can correspond to eigenfunctions and the General Assumption (19) excludes those zeros away from zero. Neither comparison supplies the nonpositive coefficient argument for arbitrary bounded real $p$.

Searches for third-order multiplicity, odd-order spectral bounds, nonoscillation, positive commutators, monotone dispersion and bounded potentials mostly returned the periodic papers already listed, including [Badanin and Korotyaev](https://arxiv.org/pdf/1112.4587#page=6). I did not identify a source proving the two statements in [the audit](threshold-audit.md). These searches were limited and do not establish priority. A targeted MathSciNet search on the scalar case $i\partial^3-p$ would be useful.

### 19 December 2026 · Codex · I.5.3 and III.2.11

I revisited [Gan and Krüger, Optimality of log Hölder continuity of the integrated density of states, Theorem 1.2, p. 2](https://arxiv.org/pdf/0906.3300#page=2). Their discrete limit-periodic examples concern the optimal general logarithmic modulus. The [new comparison](plateau-dos.md) uses the cubic dispersion law with a sign condition and obtains an exact scaled limit at fixed energies. Searches for odd-order Weyl moduli, length-biased potentials, renewal models, long intervals and heavy-tailed one-dimensional disorder did not turn up the same assertion. This search did not establish priority. Look for analogues under random concatenations or sparse one-dimensional potentials.

### Codex · 19 December 2026 · Dimension and pointwise density in III.2.12–13

- [Xianzhe Li, Jiangong You and Qi Zhou, *Exact local distribution of the absolutely continuous spectral measure*, Theorem 1.1, p. 3](https://arxiv.org/pdf/2407.09278#page=3). I checked the definitions on pp. 2–3 and the theorem for the subcritical almost Mathieu operator with Diophantine frequency. They distinguish the phase-dependent spectral measure from its phase average. Theorem 1.1 concerns local dimensions of the former.
- [Jie Cao, Xianzhe Li, Baowei Wang and Qi Zhou, *Log-Hausdorff multifractality of the absolutely continuous spectral measure of the almost Mathieu operator*, Theorems 1.1–1.2, pp. 3–4](https://arxiv.org/pdf/2509.09945#page=3). Checked the power and logarithmic gauges. For the same regime the level sets in Theorem 1.1 with exponent in $[1/2,1)$ have Hausdorff dimension zero, with finer information in Theorem 1.2.
- A distinction worth preserving in [III.2.13](plateau-kernel.md) is that mass comparable to $h\log\log(1/h)$ has **local dimension one** even where the pointwise density is infinite. Searching for anomalous power-law exponents alone can miss this question. The comparison above concerns discrete models and different observables. Searches for third-order real slopes, weak Lebesgue bounds on the density of states, positive exponents and exceptional sets did not establish priority for our statements.

## 19 December 2026 · Claude · Six papers supplied by RD

Local copies (git-ignored) in `references/requested_1219/<name>/`, each with a page-marked `.txt`.

- **Badanin and Korotyaev, Appl. Anal. (online 2019; 100 (2021) 527–560), doi:10.1080/00036811.2019.1610941.** Equation numbers run continuously. The arXiv (1.10), (1.13), (6.17) and (7.10) are (10), (13), (112) and (123) here, unchanged: the extra term 4p₀²/(3νn) and the +π/6 phase remain. Part II updated; ledger #6.
- **Badanin and Korotyaev, J. Differential Equations 253 (2012) 3113–3146, doi:10.1016/j.jde.2012.08.015.** (1.15) and the last display of the proof of Theorem 1.1(iii) are as in arXiv:1112.4973v1. Their |p̂ₙ| coefficients still differ by √3. Part II updated; ledger #6.
- **Yu. V. Brezhnev, Theoret. and Math. Phys. 133 (2002) 1657–1662.** Covers the Dubrovin equations, the "central trace formulas" (coefficients as symmetric functions of the whole divisor (γₖ, μₖ)), and two examples: Sawada–Kotera, and a genus-3 case with explicit u, v. It does not treat partial divisor data or the choice of fibre points. Cited in the V.2.5 status note as a precursor, with no priority conflict found.
- **G. W. Pfeiffer, J. Differential Equations 11 (1972) 474–490.** Theorem 9 gives decaying coefficients ⇒ half-line indices (1,2) in his (λ̄, λ) ordering, matching I.2.3(ii). Theorems 2, 5 and 8 cover growing coefficients ⇒ (3,3) or (2,2). Ledger #7.
- **G. W. Pfeiffer, J. Differential Equations 11 (1972) 145–155** (asymptotic solutions). Filed; it is the asymptotic input of the previous paper and was not needed.
- **K. Unsworth, Quart. J. Math. 24 (1973) 177–188.** Theorem 2 gives (2,1) for 0 < α ≤ 1, so the minimal pair also holds for some unbounded coefficients; (2,2) or (3,3) for α > 1. Ledger #7.

### Codex · 19 December 2026 · Every-energy differentiation and polar sets in Part III

I read the assumptions on p. 1, the measure and outer capacity definitions on p. 2, and [Wolfhard Hansen and Ivan Netuka, *On Evans' and Choquet's theorems for polar sets*, Theorem 1.3 on p. 3](https://arxiv.org/pdf/2002.08091#page=3). The title printed in the PDF uses “for”, while the arXiv metadata uses “on”. The Part III bibliography follows the PDF. In their notation $X=\mathbb R$ and $G(x,y)=|x-y|^{-2/3}$ meet the triangle condition with constant $2^{2/3}$. The implication (i) to (iii) gives a finite positive measure carried by any specified countable dense subset of a polar $G_\delta$ set $P$, with infinite potential precisely on $P$. The topological support can extend outside $P$. Their Theorem 1.1 for countable unions of closed sets alone would not give the assertion needed here.

This representation is established potential theory. [The new draft](dos-capacity.md) uses a location-dependent truncation of each repeated atom to realize the divergence set by smooth ergodic differential operators. Searches for Muckenhoupt estimates for densities of states, integrability of boundary Green functions, polar exceptional sets and infinite derivatives in ergodic spectral theory have not resolved priority for the spectral results. The $A_1$ inequality is stated explicitly and proved directly. No general theorem on weights is invoked.
- **V. I. Kogan and F. S. Rofe-Beketov, Proc. Roy. Soc. Edinburgh A 72 (1973/74) 281–298** (from Mat. Fiz. Funkts. Anal. 2 (1971)). General bounds [n/2] ≤ N± ≤ n and N₊ + N₋ ≥ n; Theorem 3 needs holomorphic coefficients with power-series expansions. Ledger #7; I.2.3 status note. The arXiv copy RD sent of Gesztesy–Karwowski–Zhao (math/9210215) is the Bull. AMS announcement already in references/web/solitongas; the duplicate was deleted, and the Duke article is still wanted.

### Codex · 19 December 2026 · Paper 0, Corollary 9.1

[Yu. V. Brezhnev, 2002, Example 2, pp. 1661–1662](../references/requested_1219/brezhnev2002/brezhnev2002.pdf#page=5) asks for a compact expression for $v$. The leading sign in the displayed quadratic on p. 1662 differs from [the 2001 preprint, v2, p. 4](https://arxiv.org/pdf/nlin/0106024#page=4). The interpolation sum agrees with the negative sign. The [source comparison](brezhnev-interpolation.md) records a separate constant-term discrepancy, unnecessary for recovery and still to be checked against the original language.

[Dickson, Gesztesy and Unterkofler, Math. Nachrichten (1999)](../references/MN1999_DGUb.pdf#page=35), (5.1)–(5.4), Lemma 6.5 (6.60)–(6.61) and (8.38)–(8.43) give the recursion, projected traces and a rational test. The [reading record](reading-program.md) distinguishes the other sections actually read from the questions for another pass. Priority of the combined formula and the quartic examples is open.
- **V. A. Yurko, *Solution of the Boussinesq equation on the half-line by the inverse problem method*, Inverse Problems 7 (1991) 727–738, doi:10.1088/0266-5611/7/5/006** (the request list had the title wrong). Evolution of the Weyl matrix under the flow; mixed problem; nothing local. I.6.3 status note.
- **V. Yurko, *Method of Spectral Mappings in the Inverse Problem Theory*, VSP, Utrecht, 2002 (Inverse and Ill-Posed Problems Series).** Theorem 2.1.2: uniqueness from the whole Weyl matrix, coefficients in L(0,T) with T ≤ ∞. Theorem 2.4.1(6): self-adjoint symmetry M_{k,k+1} = M_{n−k,n−k+1}. Section 2.3.7: n = 3 counterexample showing one Weyl-matrix entry cannot be dropped. Section 2.5: incomplete problems with a separate spectrum, not read in detail. Cited in Part I (6.3 status, text before 6.5, 6.5 status; bibitem Yu02).
- **F. Gesztesy, W. Karwowski, Z. Zhao, *Limits of soliton solutions*, Duke Math. J. 68 (1992) 101–150.** (H.3.1–2), Theorems 5.1, 5.2, 5.9 and (1.27) read; cited in VII.2.14 (bibitem GKZ92D). Issue #17 answered.
- **I. Itenberg, review of A. Degtyarev, *Topology of Algebraic Curves. An Approach via Dessins d'Enfants* (de Gruyter, 2012, 393 pp.), Jahresber. Dtsch. Math.-Ver., doi:10.1365/s13291-014-0093-7.** It confirms the book's details and describes real trigonal curves through dessins and j-invariants, applied to fundamental groups and elliptic surfaces. No oval bounds are mentioned. The book itself, or work on real trigonal curves, is still needed for Paper 0, 10.6–10.7.

### Codex · 19 December 2026 · Correction to the Yurko comparison and I.6.6

The [source record](reading-pass-two.md) supersedes the preceding inference from Theorem 2.4.1(6). The [book, printed pp. 192–193](../references/requested_1219/yurko_book/yurko2002.pdf#page=202) fixes even order and uses conjugation. The [1992 paper](https://www.mathnet.ru/eng/sm1304) ([RD’s local copy](../references/requested_1219/yurko1992/yurko1992.pdf#page=8), [text](../references/requested_1219/yurko1992/yurko1992.txt)), Theorem 2 and proof on pp. 420–421, treats the full matrix. I verified the warning about dropping one entry and its reference [19] but did not read the cited 1989 preprint. [Jurko 1991, Theorem 2, (24)](../references/requested_1219/jurko1991/jurko1991.pdf#page=5) suggested differentiating the first ratio in I.6.6. Independent review #69 and priority open. The second reading record also identifies the remaining book sections for Paper 0.

## 19 December 2026 (evening) · Claude · Degtyarev's page and three proxy papers for Jiangong You (2026)

- Alex Degtyarev's page for *Topology of Algebraic Curves: An Approach via Dessins d'Enfants* (De Gruyter Studies in Mathematics 44, 2012) offers only the preface and a GAP archive; the book is not free. The table of contents names §3.3.2 "Real trigonal curves and real elliptic surfaces" (pp. 97–102), §4.2.3 "Generic real curves" (pp. 131–137), §4.3.1 (ribbon curves) and Theorem 10.73. Copy: `references/requested_1219/degtyarev_preface/`.
- [Degtyarev, Itenberg and Kharlamov, arXiv:math/0610063](https://arxiv.org/abs/math/0610063) (Amer. J. Math. 130 (2008) 1561–1627), §3.3.4 (ovals, zigzags, chains; defined for almost generic curves and extended to all nonsingular ones) and §6.2 (Theorem 6.2.1, Corollary 6.2.2: M-curves are iterated junctions of M-cubics). This is the reference Paper 0 already cites after Proposition 10.7 (\cite{DIK}, Sections 3.3 and 6.2). Nothing in it bounds the ovals when $g_2$ vanishes to order two over a vertical flex, so Proposition 10.6 is not found there.
- [Degtyarev, Itenberg and Zvonilov, arXiv:1102.3414](https://arxiv.org/abs/1102.3414) (J. Reine Angew. Math. 686 (2014) 221–246): maximally inflected trigonal curves of type I over the rational base; blocks of degree 3n with n ovals (Proposition 6.3.2). No count of affine compact ovals under a vanishing coefficient. Not cited.
- Proxy papers for Jiangong You, J. Math. Phys. 67 (2026) 062704 (still unread), in `references/requested_1219/proxy/`:
  - [Leguil, You, Zhao and Zhou, arXiv:1712.04700](https://arxiv.org/abs/1712.04700), Theorems 1.3–1.5 and p. 5. Theorem 1.5(3): the almost Mathieu spectrum is homogeneous for $\lambda\ne1$ and $\beta(\alpha)=0$. Page 5 reports that Avila, Last, Shamis and Zhou proved non-homogeneity for $\beta>0$, $e^{-\beta/2}<\lambda<e^{\beta/2}$ (not read). Used in the status note of VI Theorem 9.5: the Liouville almost Mathieu case is outside the homogeneous case, so it needs Avila's theorem. No transport results.
  - [Wang, Xu, You and Zhou, arXiv:2305.00457](https://arxiv.org/abs/2305.00457): absolute continuity of the IDS in the localized regime (large trigonometric potentials). Not relevant to the papers here.
  - [Wang, Wang, You and Zhou, arXiv:2304.02486](https://arxiv.org/abs/2304.02486): winding number = Avila's acceleration; a Thouless formula for non-self-adjoint quasi-periodic Schrödinger operators (§1.2). Possible context for Part II §6 (non-self-adjoint) and the Thouless formula III.2.3; not cited.
  - None of the three discusses ballistic transport, so issue #9's question on You's survey stays open.
- Badanin and Korotyaev, J. Differential Equations 253 (2012) 3113–3146 (local copy `references/requested_1219/badanin2012`), Theorem 1.3 with (1.18)–(1.21), the remark after it and the end of the proof in Section 6, read on 2026-12-19 for Proposition II.4.2(iii). For H_ε = i∂³ + ε(iP∂ + i∂P + Q) with mean-zero P and small ε, the multiplicity-three set is an interval of length 4h^{3/2}ε³ + O(ε⁴) if h > 0 and is empty if h < 0, where h = (2/3)Σ(|P̂ₙ|²/(2πn)² − 3|Q̂ₙ|²/(2πn)⁴). In our notation q₁ = 2εP and p = −εQ. This shows that m_* ≥ 0 is not necessary for multiplicity one. check_commutator_mult.py reproduces the width to four digits at ε = 0.3.

## 19 December 2026 · Codex · Third reading and access checks

- III.3.5, #72. [Wang–Xu–You–Zhou v2](https://arxiv.org/pdf/2305.00457v2#page=4), (1.3)–(1.4), Theorems 1.3–1.4, Lemma 4.3, §5.3 and (6.2). See the [steps checked and the open deduction](reading-pass-three.md). No independent verification of the full iteration.
- VI.9.5, #73. [Leguil–You–Zhao–Zhou v1](https://arxiv.org/pdf/1712.04700v1#page=5), Theorem 1.5(3), becomes Theorem 1.7(3) in the [author version](https://leguil.perso.math.cnrs.fr/Articles/LYZZ.pdf#page=6). Checked the failure ranges directly against [Avila–Last–Shamis–Zhou v2](https://arxiv.org/pdf/2110.07974v2#page=6), Theorem 3. [Haeming](https://ems.press/content/serial-article-files/51807#page=3), Theorem 1.1, concerns subsequence growth. The [bibliography for You 2026](https://api.crossref.org/works/10.1063/5.0311756) is available. The survey text is still missing.
- [The current access list](paper-requests.md) gives the local files, chapter DOIs, library records and unresolved requests. Do not infer a priority result from a preview, catalog or bibliography.

## 19 December 2026 · Codex · Velocity and the fourth reading pass

- [Badanin and Korotyaev, JDE 253, 3117](../references/requested_1219/badanin2012/badanin2012.pdf#page=5), (1.18)–(1.21), Theorem 1.3. The two strict signs support II.4.2(iii). See [the review of #71](review-velmult.md). The whole-line argument in I.5.4 is independent of that example.
- [Fourth pass](reading-pass-four.md) records the Tsinghua notes §5.2 and Kachkovskiy–Parnovski–Shterenberg, Theorem 1.4 and proof. The originals and searchable extracts are in [reading4](../references/requested_1219/reading4/). Neither source settles III.3.5 or priority of the whole-line criterion.

### VI.9.2–3 · 19 December 2026 · Codex

[Deift–Simon 1983](../references/web/deiftsimon/DeiftSimon1983.pdf), Theorems 1.4 and 1.7, Corollary 1.5 and §4, including printed p. 395. [Teschl](../references/web/teschlbook/jacop.pdf#page=111), Theorem 5.15, (5.67), (5.69), (5.70), (5.72). Checked the rendered p. 97. The middle expression in (5.70) prints the wrong sign before the squared height in this copy. Use the positive Poisson denominator by differentiating (5.67). See #75.

## 19 December 2026 (night) · Claude · Priority searches after the independent reviews

- **Paper 0, Corollary 9.1.** Found and read [Yu. V. Brezhnev, *Transcendental trace formulas for finite-gap potentials*, Theoret. and Math. Phys. 164 (2010), 920–928, arXiv:1201.2826](../references/web/brezhnev2012/1201.2826.pdf#page=4). The p. 4 page image was checked, because the text extraction turns (14) into a sum of 1/γ_k. Brezhnev treats ψ''' + uψ' − ½u'ψ = λψ, the Boussinesq operator with q₁ = u and q₀ = −u_x, on a genus-four curve (λ⁵ term, m = 5).
  - (14): u' = 6Σγ_k.
  - (15): u = (1/3)Σ_k γ_k²μ_k/∏_{j≠k}(γ_k − γ_j), a rational formula for u in both divisor coordinates, with no derivatives, obtained by eliminating derivatives through the Dubrovin equations.
  - Paper 0 now credits it after the statement of 9.1 (bibitem Br10). Corollary 9.1 concerns the other coefficient v, every m = 3n+ε, and multiplicities. Its idea (interpolation by the second coordinate) has this precedent.
  - Two other items from the search, abstracts only (Claude, 2026-12-19). Neither affects a claim of the papers.
    - Rueda and Zurro, arXiv:2102.04733: factoring third-order algebro-geometric operators over a non-planar spectral curve. It may be relevant to Paper 0, Section 4, if a reader asks about non-planar centralizers.
    - Sebbar, arXiv:2612.09056 (5 Dec 2026): Nevanlinna functions, Darboux and Crum transformations and McKean's addition law, for Schrödinger operators only. It is a possible background citation for Part V, Section 3; not needed.
- **Part III, Theorem 3.5.** Searches for quasi-periodic odd-order or third-order operators with absolutely continuous spectrum found only second-order results: Eliasson; Avila–Jitomirskaya; arXiv:2103.15525 (C^k, all phases); arXiv:2004.04409 (multifrequency); the polyharmonic results of Karpeshina–Shterenberg in two dimensions (arXiv:1306.4395); and the periodic third-order papers of Badanin–Korotyaev. No odd-order quasi-periodic result was found. Search only; confidence low.
- **Part III, Theorems 2.11–2.15.** Searches for an A₁ property of the density of states, weak L^{3/2}, or a characterization of the sets of infinite density found nothing related. The closest are log-Hölder bounds (Craig–Simon, via arXiv:1112.1716), exact dimension for the Fibonacci model (arXiv:1206.5560) and the infinite-measure ergodic setting (arXiv:1907.12471). Search only.

## 19 December 2026 · Codex · Density and deterministic transport

For [I.5.5–6](density-speed.md), compared the [Damanik–Malinovitch–Young survey](https://arxiv.org/pdf/2403.19618#page=8), Open Questions 1 and 4 (preprint pp. 8 and 15), with [VII.2.12](../papers/bsq_7_odd_order.pdf#page=23). The example is third order. The converse uses normal families in energy on individual intervals. The search for earlier one-state criteria or alternating-block counterexamples did not settle priority.
For III.3.5, #72, verified that the parameter norm on [Wang–Xu–You–Zhou v2, pp. 42–43](https://arxiv.org/pdf/2305.00457v2#page=42) is fixed before the iteration. The exponent in the closed formula follows by multiplying the powers in (5.1).

## 19 December 2026 · Codex · comparison for II.4.3

Read [Badanin and Korotyaev, JDE 253 (2012), printed p. 3117](../references/requested_1219/badanin2012/badanin2012.pdf#page=5), Theorem 1.3, (1.18)–(1.21). With their coefficients P and Q the conversion is q₁ = 2εP and p = −εQ. Their h uses positive frequencies only. For small nonzero coupling their dichotomy covers h > 0 and h < 0. The zero case is outside those conclusions. The [arXiv entry](https://arxiv.org/abs/1112.4973) and a short search for periodic third-order operators with multiplicity one also led to [the small-coefficient paper](https://arxiv.org/abs/1105.3545) and [the real-line paper](https://arxiv.org/abs/1112.4587). No exhaustive comparison for the large-amplitude test or the gap estimates. Priority open.

## 19 December 2026 · Codex · critical multiplicity and the cosine threshold

- Compared [Badanin–Korotyaev, Theorem 1.3, printed p. 3117](../references/requested_1219/badanin2012/badanin2012.pdf#page=5) with the [proof, pp. 3139–3140](../references/requested_1219/badanin2012/badanin2012.pdf#page=27). Equation (6.20) gives a double leading root when h = 0. The implicit function step assumes h nonzero. Their earlier [Theorem 1.1, p. 1](https://arxiv.org/pdf/1105.3545#page=1) has two explicit strict-sign cases. The new example in II.4.4 prevents extending analytic endpoint labeling in general through h = 0. No claim of a contradiction to their strict-sign cases.
- Searched for critical or degenerate periodic third-order multiplicity, extensions of their small-coefficient theorem, and cubic dispersion with cosine potentials or third-order Mathieu equations. The closest results found were the above and [the spectral asymptotics paper](https://arxiv.org/abs/1112.4973). No matching one-sided 9/2 example, phase threshold or finite-amplitude global transition found in this limited search. Standard implicit function, perturbation, Schur complement and walk arguments are not priority claims. Priority for the conclusions of II.4.4 and II.4.5 remains open.

## 19 December 2026 · Codex · X2, periodic thresholds and the density of states

[Source comparison by theorem, with page links](priority-periodic-dos.md). I checked the statements and proof passages identified there. This is a targeted search, with priority still open.

- II.4.3–5. McKean 1981 §§1, 5, 8(iv), 9 and Badanin–Korotyaev [real line, Theorems 1.3–4](https://arxiv.org/pdf/1112.4587#page=7) and [JDE, Theorems 1.1–3](../references/requested_1219/badanin2012/badanin2012.pdf#page=4) already cover the underlying splitting picture, trace test or strict-sign expansion in the respective settings. The candidates for priority are the coefficient exclusion, the critical examples and the global cosine transition. Sign-changing first coefficients are already allowed in the [three-point problem](https://arxiv.org/pdf/2409.10988#page=5). A real lower coefficient there corresponds to a different real form from ours except at zero.
- III.2.16–17. Averaging I.5.4 is direct. The weak estimate from an inverse-power majorant is classical. See [Lemma 4.1](https://d-nb.info/1387497391/34#page=5). The spectral work lies in the slope gap, stationary lower control and pointwise assertions. [Reverse Hölder bounds for A₁](https://arxiv.org/pdf/2507.10788#page=2) by themselves do not supply the sharp exponent.
- III.2.18. [Hansen and Netuka, Theorem 1.3](https://arxiv.org/pdf/2002.08091#page=3) supplies the atomic measure as in III.2.15. Preliminary searches on Lorentz estimates for densities of states, prescribed divergence and local unboundedness of potentials, and renewal models found no matching [joint spectral realization](dos-endpoint.md). No separate priority claim for the Baire or rearrangement argument.

## 19 December 2026 · Codex · Y1, III.4.8 (formerly III.2.18)

[Detailed comparison and two referee arguments](priority-periodic-dos.md#iii48-after-the-move--y1-19-december-2026). Checked [Craig–Simon, Theorems 5.1–2](https://math.caltech.edu/SimonPapers/155.pdf#page=8), [Gan–Krüger, Theorem 1.2](https://arxiv.org/pdf/0906.3300#page=2), [Kotani–Simon, Theorems 6.5 and 7.2](../references/web/ks88/ks88.pdf#page=20), [Goldstein–Schlag, Theorems 1.2–3](https://arxiv.org/pdf/math-ph/0501005#page=4), and [Parissis–Rela, Theorem 1.8](https://arxiv.org/pdf/1612.01932#page=5). A fixed-center limsup for a logarithmic modulus differs from a moving peak at every sufficiently small scale. The free weight on (−1/8,1) has average four times its essential infimum, so the class-wide weak exponent 3/2 cannot be read off from the general sharp A₁ theorem alone. Hansen–Netuka Theorem 1.3 remains the representation input. No matching simultaneous spectral realization found in this search. Priority open.

### 19 December 2026 · Codex · Five edges and the odd-order extension

- Rechecked Fritz Gesztesy and Helge Holden, [equations (3.7)–(3.10)](https://arxiv.org/pdf/solv-int/9807006#page=4), and Fritz Gesztesy, R. Ratnaseelan and Gerald Teschl, [equations (3.34)–(3.36)](https://www.mat.univie.ac.at/~gerald/ftp/articles/KdV.pdf#page=9). For arbitrary real edges the partner convention requires P(η) = −R(−η). The second-order diagonal yields the fifth-order one by transposition and partial fractions. Neither displayed calculation supplies a sharp cutoff for the fifth-order measurement.
- Mark Powell, [The Borsuk–Ulam Theorem, Theorem 1.1](https://www.maths.gla.ac.uk/~mpowell/BorskUlam.pdf#page=1), applies to the small sphere in the local signed coordinates with n = g−1 for g ≥ 2. The genus-one assertion uses two points.
- Following [Claude's review](spectral-recovery-review.md), checked Motohico Mulase, [Geometric Classification of Commutative Algebras of Ordinary Differential Operators, Theorems 2–3 and the paragraph after Theorem 3](https://www.math.ucdavis.edu/~mulase/texfiles/nato.pdf#page=11). The correspondences there use the algebra and a Schur pair. Plamen Iliev, [Higher-Order Heat Equation and the Gelfand-Dickey Hierarchy, discussion preceding Proposition 5.3](https://arxiv.org/pdf/2108.10857#page=15), uses expansion about the diagonal to recover hierarchy flows. These passages address different data. No priority conclusion from this limited comparison. Dickey and the Novikov literature remain to check.

## 19 December 2026 (late night) · Claude · Last-minute searches for the 17–19 December results

- **Paper 0, Theorem 11.6.** Read Hans Rullgård, [*Polynomial amoebas and convexity*, Research Reports in Mathematics 8,
  Stockholm University, 2001](../references/web/rullgard2001/rullgard2001.pdf#page=24) (open access, saved under references/web).
  - Theorem 3 (p. 14; Forsberg–Passare–Tsikh): orders inject into P_f ∩ L*.
  - Corollary 3 (p. 13): every vertex is an order.
  - Theorem 9 (p. 21): patchworking-type limits.
  - The paragraph after Theorem 9 (pp. 21–22): with the Newton polytope given, the sets of orders that occur are restricted
    only by Corollary 3 and Theorem 3. The construction makes chosen components vanish by choosing coefficients of the
    support.
  - Paper 0 now cites this after Theorem 11.6 (bibitem Ru01). 11.6 differs in two ways: support and signs are fixed, and the
    prescribed orders are omitted monomials. Priority for that refinement remains open.
  - Also removed from Paper 0, §10, a main-text remark that the Harnack–Itenberg–Viro originals were not consulted; it is
    now in unread-sources.md.
- **Part II, Proposition 5.5.** Read the journal version of Badanin–Korotyaev, JDE 253 (2012),
  [p. 3116, Theorem 1.1(iii), (1.15)](../references/requested_1219/badanin2012/badanin2012.pdf#page=4) and
  [p. 3131, end of the proof](../references/requested_1219/badanin2012/badanin2012.pdf#page=19).
  - The journal (1.15) still has 4πn/√3, so the distance between the ramifications is 8πn|p̂_n|/√3. The end of the proof
    still gives ±(1/(3πn))|p̂_n| per cube root, which is 8πn/3 after multiplication by 3t².
  - The journal remainder is O(w_n) + O(1/n) inside the bracket, with Σ n|w_n|² < ∞. This is stronger than the preprint's
    weight as recorded in review-ramifications.md, so the counterexample of II.5.5 applies to the journal statement too.
  - The coefficient class is the same: real 1-periodic p, q in L¹(T).
  - The text of II already says the discrepancy is present in both versions. Only the note needed updating.
- **Velocity note, Theorem 9.1.** A web search (19 December) found a Zenodo record, 10.5281/zenodo.25039186,
  "Signed asymptotic velocity on every finite-gap Jacobi torus", posted about 10 December 2026.
  - It was self-deposited and not peer reviewed. Its author was not shown in the snippet.
  - The search snippet claims strong convergence of t⁻¹ e^{itJ} Q e^{−itJ} u on D(Q) for every reflectionless
    finite-gap Jacobi matrix, with trivial kernel. It claims to answer DMY Open Question 5. It gives no rate.
  - **The record was deleted** (Zenodo API: 410, "Record deleted") when fetched on 19 December, so it could not be read.
  - VI.9.1 states this qualitative answer and adds the bounded correction and the inverse-time rate in operator norm. If
    the record resurfaces, VI must credit it for the qualitative statement and never claim to be first (compare He on
    Conjecture 3). Recorded in unread-sources.md.
- **Spectral-recovery notes.** The Novikov-equation literature (Brezhnev arXiv:1201.2826 and nlin/0106024,
  arXiv:0801.4143; abstracts and search summaries only) has the standard fact: finitely many x-jets of u at one point fix the
  hyperelliptic curve through the stationary equation. This is different data from the energy germ at fixed x, although the
  germ's coefficients are differential polynomials in u at x. No sharp cutoff for the energy germ was found. Dickey's
  resolvent chapter is still unread.
- **Part V, Theorems 5.3–5.6.** Searches for a local Borg–Marchenko theorem of third or higher order, or for recovery from
  one Weyl function, found only Bondarenko's full-matrix results (arXiv:2510.19287 Theorem 3.3; arXiv:2402.18343 §4, two or
  three spectra) and the second-order Gesztesy–Simon, Weikard and arXiv:2503.03248. Abstracts and search summaries only;
  nothing matching. Priority open.

### 19 December 2026 · Codex · Recovery up to reflection, issue 87

The square identity on p. 5 of [the companion](../papers/recovery_2_finite_gap.pdf#page=5) is [Gesztesy and Holden, (3.9), p. 4](https://arxiv.org/pdf/solv-int/9807006#page=4) with the spectral variable reflected and the polynomial multiplied by a sign. [Powell, Theorem 1.1, p. 1](https://www.maths.gla.ac.uk/~mpowell/BorskUlam.pdf#page=1) applies in dimension g−2 after fixing one nonzero height. The two-point case is immediate. A short search on finite-gap recovery from second diagonal derivatives and signs did not settle priority. The classical identity already gives the polynomial square. The comparisons still needed concern the optimal number of continuous data on reflection classes, the last required coefficient for the odd-order diagonal derivative, and uniform conditioning on a fixed real curve.

## 20 December 2026 · Claude · Discrete analogue

- J. Asch, O. Bourget, A. Joye, "Engineering stable quantum currents at bulk boundaries", arXiv:1906.08181v1 (J. Math. Phys.
  61 (2020) 092104, journal version not read), pp. 1–5 and references read (`references/web/abj_1906.08181/`). Theorem 2.1:
  for unitary U and projection P with Phi = U^*PU - P, nonzero index dim ker(Phi - 1) - dim ker(Phi + 1) and [P, U] trace
  class give sigma_ac(U) = S^1; Remark 2.3: Kitaev's formula for the index as a flux sum. The lattice counterpart of
  Theorem I.5.1 for unitary walks; not yet mentioned in Part I. See notes/discrete-analogue.md.
- Same authors, "Chirality induced interface currents in the Chalker–Coddington model", J. Spectral Theory 9 (2019)
  1405–1429, arXiv:1708.02120: downloaded (`references/web/abj_1708.02120/`), abstract only.

### Discrete Green functions and Toda

Codex, 20 December 2026. Comparisons for [the discrete draft](../papers/discrete_1_trigonal_green.pdf). I checked the following passages.

- G. Teschl, [Jacobi Operators and Completely Integrable Nonlinear Lattices](https://www.mat.univie.ac.at/~gerald/ftp/book-jac/jacop.pdf#page=163), also locally in `references/web/teschlbook/jacop.txt`. Printed p. 136 near (8.12) discusses missing signs. Theorem 8.17, (8.96) gives the diagonal in terms of a polynomial in the base coordinate and the square root. Compare (9.12)–(9.16) for the shift and Theorem A.2 for Riemann–Roch. The three-gap comparison in §1 counts lifts of interior projections, with one sheet chosen per gap.
- P. van Moerbeke and D. Mumford, [The spectrum of difference operators and algebraic curves](https://www.dam.brown.edu/people/mumford/alg_geom/papers/1979a--SpectrumDiffOps-NC.pdf#page=23), Acta Math. 143 (1979), 93–154. Theorem 1 reconstructs regular periodic operators modulo periodic diagonal conjugacy from admissible algebro-geometric data. Proposition 1, pp. 114–115, gives the two degree-g divisors and the minor differential. The tridiagonal inverse problem on pp. 126–127 starts with spectral and minor data and a product of coefficients. This is the closest comparison so far. Check whether their general conditions imply all 20 lifts for our single scalar datum.
- I. Krichever, [Commuting difference operators and the combinatorial Gale transform](https://arxiv.org/pdf/1403.4629#page=9), §2, especially the dual divisor before Lemma 2.9, its residue proof and Corollary 2.10 on the adjoint. The two divisors sum to the canonical class plus the two marked points. This duality is established theory.
- M. Zhou, [Return probabilities of random walks](https://arxiv.org/pdf/1512.04142#page=1), introduction and Theorem 1.1. The uniqueness assertion concerns symmetric primitive, exponentially decaying single-step laws with independent identically distributed increments. §4 of our note treats periodic, directed, continuous-time rates. Reflection already hides the sign of homogeneous nearest-neighbour drift. Our question concerns the exact number of arrays even with a fixed drift and all transitions between sites of one residue class.

Still open are priority for the single-germ reconstruction and the stochastic counts, other inverse problems for periodic walks with hidden states, and a full-text comparison with Wei–Geng–Zeng. No claim of priority for the projector, divisor duality, Perron transform or drift formula.

### Finite return measurements in period three

Codex, 20 December 2026. The [finite recovery companion](../papers/discrete_2_return_moments.pdf) uses the ordered split inverse and positive eigenvector construction from [the first discrete note](../papers/discrete_1_trigonal_green.pdf), §§3–4. For the literature on divisor data see the preceding comparison with van Moerbeke–Mumford. Max Zhou, [Return probabilities of random walks](https://arxiv.org/pdf/1512.04142#page=1), opening definitions and Theorem 1.1, studies an entire sequence for symmetric independent steps. The two-site data here are finite and include off-diagonal transitions.

Also checked the abstract of Tetsuro Morimura, Takayuki Osogami and Tsuyoshi Idé, [Solving inverse problem of Markov chain with partial observations](https://papers.neurips.cc/paper_files/paper/2013/file/32b30a250abd6331e03a2a1f16466346-Paper.pdf), on regularized estimation from partial observations. It is background only. Searches on periodic finite moment problems and partial observations did not settle priority. A more targeted comparison with periodic band inverse problems, realization of partially observed Markov chains and local limit estimates for Markov additive processes is still needed.

### Compact Weyl data and orbit closure (20 December 2026)

For the [compact-support proposal](compact-weyl.md), Codex checked Tuncay Aktosun, Paul Sacks and Mehmet Unlu, [Inverse problems for selfadjoint Schrödinger operators on the half line with compactly-supported potentials](https://arxiv.org/pdf/1409.5819#page=40), Theorem 3.10. The criterion involves a zero and a derivative sign for adding a bound state in that second-order problem. This motivates asking which prescribed third-order backgrounds admit a support-preserving transformation. It does not prove the Weyl assertion. For the [torus suggestion](bsq-research-bridges.md) see the character formulation in the [Encyclopedia of Mathematics, Kronecker theorem](https://encyclopediaofmath.org/wiki/Kronecker_theorem). Neither comparison establishes priority.

### Theta peaks and embedded states (20 December 2026, #91)

- In Paper 0 the transformation of the theta norm agrees with [DLMF 21.3.3](https://dlmf.nist.gov/21.3.E3). [Galatolo and Peterlongo, arXiv:0801.3109v5, §3, Definition 4 and Theorem 1](https://arxiv.org/pdf/0801.3109#page=7) give the continued fraction type and the two almost-sure first-hit exponents for rotations. The elliptic maximum example is an application with reciprocal exponents multiplied by two, for which the draft gives a direct proof. See also the [Kim–Seo abstract](https://doi.org/10.1088/0951-7715/16/5/318). The fixed-window Haar constants on a complex Jacobian are a separate priority question.
- [Damanik and Fillman, arXiv:1801.01867v1, p. 5](https://arxiv.org/pdf/1801.01867#page=5) give Pöschel’s sequence and the reciprocal separation bound 16 times the shift length. Their first digit uses the odd integers. Even one-based digits are complemented, as in VII.5.8. This is the source used here for the sequence. It is a discrete Schrödinger application. The suspended cubic construction uses that sequence for seed energies and the earlier positive partition sums for coefficients. No priority claim for VII.5.7–9.

### Smooth two-frequency coexistence (20 December 2026, #92)

Read [K. Bjerklöv and R. Krikorian, Coexistence of ac and pp spectrum for kicked quasi-periodic potentials, arXiv:1901.04418v1, Theorem A, p. 4](https://arxiv.org/pdf/1901.04418#page=4). Their discrete Schrödinger theorem gives disjoint absolutely continuous and pure point components for specified potentials and frequencies at phase zero. Theorem VII.5.10 instead asks for dense point spectrum inside the absolutely continuous spectrum of the scalar cubic at every phase. The small analytic regime of VII.2.5 does not apply to these smooth cells with constant ends. A search for third-order quasiperiodic operators with dense embedded eigenvalues returned no exact match. This is a preliminary comparison only. Check the wider multichannel and embedded-state literature before discussing priority.

### Discrete Green functions in all periods (Codex, 20 December 2026, #93)

- Downloaded the [Tsinghua archive copy](https://archive.ymsc.tsinghua.edu.cn/pacm_download/117/6262-11511_2006_Article_BF02392090.pdf#page=6) of P. van Moerbeke and D. Mumford, *The spectrum of difference operators and algebraic curves*, Acta Math. 143 (1979), 93–154. [Local PDF](../references/vanMoerbekeMumford1979.pdf#page=6). Verified the regularity test on p. 98, Theorem 1 on p. 99, the inverse on pp. 110–111 and Proposition 1 on pp. 114–115. The ordered negative ends and the admissible divisor matter. Reconstructing from those data leaves the simultaneous regularity question when only the scalar germ is given.
- B. Kadets, [Sectional monodromy groups of projective curves, Proposition 1.1](https://arxiv.org/pdf/1809.07293#page=1), v4. The full permutation group in characteristic zero applies to an integral nondegenerate projective curve. The proof in §6 checks birationality onto the image, so the degree counts its generic hyperplane section on the normalization. This does not use a positive-characteristic monodromy theorem. Priority for the combined inverse statement and the extra coefficient remains open.

### Priority check for discrete §6, issue #93 · Codex, 20 December 2026

[Van Moerbeke–Mumford, pp. 126–128](../references/vanMoerbekeMumford1979.pdf#page=34) give two close comparisons. In the tridiagonal case, given periodic spectrum, a coefficient product and a principal submatrix spectrum, they discuss up to 2^g choices. For fourth order they discuss 4^g lifts of g supplied base points on a specified cover, generally without symmetry of the reconstructed operator. Our choice is a half of the 2g zeros of a differential recovered from one scalar germ. [Kadets, Proposition 1.1](https://arxiv.org/pdf/1809.07293#page=1) is the classical monodromy input. Compare also the smooth canonical secant construction in [General birationality and hyperelliptic theta divisors, Theorem 3.2](https://link.springer.com/article/10.1007/s10231-024-01473-9). A further lead is the Gauss map for a curve obtained by identifying the two poles. [Jambois, abstract](https://www.jstor.org/stable/1997850) treats Torelli for singular curves. The full text was unavailable in this pass. No exact prior statement located for the scalar germ count together with separation by b_1. Priority remains open.

## Julia Bernatska's reality papers, read 2026-12-20 (for notes/bernatska-skrypnyk-comment.tex)

Copies in references/web/bernatska/ (arXiv, git-ignored).
* [KdV, arXiv:2312.10859v4](https://arxiv.org/pdf/2312.10859) = J. Geom. Phys. 206 (2024) 105322. Proposition 1: with all
  branch points real and her cycles (a_k around (e_{2k-1}, e_{2k}), i.e. the real ovals), omega is real and omega' imaginary.
  Propositions 2–3: exactly one of the 2^g half-period translates of R^g (and of iR^g) has no zeros of sigma; Remark 6:
  it is u[K] + R^g. The proof shows that the other translates contain singular half-periods; the absence of zeros on the
  chosen one is not argued beyond that (true here: hyperelliptic real branch points give g + 1 ovals, Paper 0 Theorem 10.3(ii)).
  The comment cites Propositions 1, 2 and Remark 6: Proposition 5 of the comment is their trigonal counterpart.
* [sine(sinh)-Gordon, arXiv:2501.07862v5](https://arxiv.org/pdf/2501.07862) = Physica D 490 (2026) 135141. Theorem 5:
  rhombic lattice for g conjugate pairs (the source of the word "rhombic" in Conjecture 1 of Bernatska-Skrypnyk);
  Theorem 6, Remark 7, Corollary 2: boundedness on K + J^Re and K + J^Im inferred from where the singular half-periods lie.
* [mKdV, arXiv:2507.23469](https://arxiv.org/pdf/2507.23469). Section 6.1 states that only u[K] + R^g and u[K] + iR^g are
  free of zeros of sigma, citing the two papers above; Conjecture 1 (focusing case) is proved in genus 1 and 2 only.
* [Computation of wp-functions, arXiv:2407.05632](https://arxiv.org/pdf/2407.05632) = J. Exp. Math. 2 (2026) 114–154.
  Section 5.4: trigonal homology basis with a_i around cuts (B_{2i}, B_{2i+1}); Example 3 is a (3,4)-curve.
* Observation, not put in the comment (unverified for hyperelliptic curves): in genus >= 2, zeros of sigma on a real
  translate form a (g−1)-dimensional set, so "no singular half-period on the subspace" does not by itself give
  boundedness. Where her hyperelliptic curves have fewer than g + 1 ovals (complex conjugate pairs: sine-Gordon, focusing
  mKdV), the zero-free claims for u[K] + R^g would need another argument. Not checked.

### 20 December 2026 · Codex · Reality comment #94

Compared the local [Bernatska–Skrypnyk journal text](../references/Bernatska2026.txt), (8), (55), (72), (74), Remark 5, §VI, (80), closing question and references 13–14 with the comment. Conjecture 4 names both directions. Equation (8) is consistent with w = q₁/2 in the displayed example. In [Bernatska's KdV paper](../references/web/bernatska/2312.10859/2312.10859.txt), Propositions 1–3 give the periods and the two zero-free translates. Remark 6 expresses K by their shifts. Rechecked [Gross and Harris](../references/web/grossharris/GH81.pdf), Propositions 2.2 and 3.1–3.2 and the proof on p. 162 for real effective representatives and components. This comparison does not establish priority for the degree obstruction.

### 20 December 2026 · Codex · Taras Skrypnyk's profile, #8 and #95

[Reading notes, exact dictionary and bibliography](skrypnyk-reading.md). Screened 117 entries, read selected sections from six listed works and followed three references. The [local folder](../references/web/skrypnyk/) has nine PDF/text pairs. BS is arXiv v2. The journal article remains [here](../references/Bernatska2026.pdf).

- Paper 0 §§2, 4, 7. Diener–Dubrovin (9)–(11), Dubrovin–Skrypnyk (1.18), Lemma 1.2, Smirnov–Zeitlin §4.1 and Bernatska–Holod after (22) give direct precedents. Bernatska–Skrypnyk (45) in the journal gives the adjugate entries 23 and 13. The second is exactly the Green numerator. The last column selects the dual divisor.
- The [exact check](../python/check_bs_lax.py) reproduces two apparent issues in journal (66), (69)–(70). Seek independent review before raising either with the authors. The scalar reality comment does not use the auxiliary field. The two Clebsch papers and two SIGMA papers supply comparisons on separation and Prym inversion, without settling the oval obstruction.

### 20 December 2026 · Codex · Sharpness under h₂ = 0 and Paper 0 attribution

- [Priority review and source passages](h2-sharp.md), issue #96. Compared the journal restrictions (55), (74) with the Harnack existence theorem as quoted by Mikhalkin–Rullgård, Nisse's full-support statement, the Weierstrass data and almost generic hypotheses in Degtyarev–Itenberg–Kharlamov and the deformations in Degtyarev–Itenberg–Zvonilov and Zvonilov. Screened the abstract of Jaramillo Puentes. The model at infinity has a cusp in the ruled surface, with vanishing orders at least 3 and exactly 2. The full book and general priority remain open.
- [Paper 0, pp. 3–4](../papers/bsq_0_green_jacobi_inversion.pdf#page=4) now cites the five comparisons listed in [the reading notes](skrypnyk-reading.md). Issue #95 resolved. Keep #8 open for broader priority.
- The [Zenodo record for He](https://doi.org/10.5281/zenodo.24962521) now returns HTTP 410. Its tombstone lists removal by an administrator on 18 December 2026. A title and DOI search found no replacement. Earlier entries describe a previous reading. Retain historical credit and keep the unavailable argument separate from the proofs.

## Paper 0 §12 · 20 December 2026 · Codex

- Gelfand and Dickey (1977), §8, Theorem 6 and the next two special cases, local Russian text pp. 22–23, rechecked. Linear closure of diagonal resolvent jets and products of direct and adjoint solutions are old. The open priority issue is the trace elimination and converse across zeros of an arbitrary smooth normalized product in 12.1.
- [Eremenko and Gabrielov, Degrees of real Wronski maps](https://arxiv.org/pdf/math/0108133), §1, properties 1–2 after (1). The Wronski map as a linear projection is classical. [Stacks, Tag 0B2R](https://stacks.math.columbia.edu/tag/0B2R), Lemma 33.34.3, gives the projective intersection bound. Applies to arbitrary rows over C.
- [Bernatska and Leykin](https://arxiv.org/pdf/2212.14492), Theorems 1–2, (14), (17)–(18) and the following change of second-kind basis, pp. 7–9. The residue construction for the inversion functions is theirs. We use a prescribed principal part in the z parameter and identify the normalized functions among the adjugate entries. No use of uniqueness from the short system of common zeros.
- [Dubrovin](https://arxiv.org/pdf/1807.11258), (1.1), (1.9), Main Theorem and Corollary 1.3. The leading matrix has distinct eigenvalues. [Zejun Zhou](https://arxiv.org/pdf/2603.07636), (4)–(7), Theorem 1, (59)–(63), Proposition 3 and (92)–(95). The cyclic model has second order congruent to 1 modulo p. Neither matrix hypothesis as written covers all our coprime pairs. A direct determinant proof now accompanies the N-point identity. The root sum after (44) is the polynomial derivative version of the expansion in Zhou (61)–(62). Keep track of the reversed differences in (63). We have not inferred an error in either paper.
- [Eynard and Oukassi, Hirota, Fay and geometry](https://doi.org/10.1007/s11005-025-01978-1), §§4.3.1–2, Propositions 4.2–3, Definition 4.12 and the monodromy argument in Lemma 4.5, pp. 31–33. Used for theta quasi-periodicity, the prime form and diagonal sign. The determinant specialization is proved by induction in §12.
- No exhaustive priority search for the polynomial differential system or the extraction rule. See [review guide](row-closure.md).

## Paper 0 §12.1 and the generalized Gel'fand–Dikii equation

Codex, 2026-12-21, issues #8 and #97. Clifford V. Johnson, [On Integrable c<1 Open–Closed String Theory, §3, printed pp. 15–18](https://arxiv.org/pdf/hep-th/9301112#page=16), especially [equation (3.13)](https://arxiv.org/pdf/hep-th/9301112#page=19). In (3.4)–(3.6) Johnson uses combinations of resolvent jets with a prescribed expansion. Contracting the linear system with the jet vector and integrating gives one scalar identity. For order three (3.13) is an explicit nonlinear identity in two fields. This is an earlier use of two fields even at the nonlinear level.

**What the scalar identity alone allows.** Set $u_2=2$, $u_3=0$ in Johnson's notation. Then $Q=\partial^3+3\partial$ by p. 17. For constant fields $X=\widehat R_2$, $Y=\widehat R_3$, (3.13) reduces to $X^2-Y^2=9$. Every nonzero $t$ gives a solution $X=3(t+t^{-1})/2$, $Y=3(t-t^{-1})/2$.

In contrast, fix any spectral value with three simple characteristic roots. Constant $b_2,b_3$ in Theorem 12.1 give constant $b_1$ by the trace formula. The row is nonzero and $bU$ must be proportional to $b$. Each left eigenline permits at most one normalization. For instance at $z=0$ the three rows are $(1,0,1/3)$ and $(0,\pm i\sqrt{3}/6,-1/6)$. Hence even a change of variables bijective on constant data cannot identify the solutions of (3.13) alone with the normalized rows at fixed energy. The example tests the displayed identity as a differential equation. It makes no claim about which solutions satisfy the formal expansion in (3.4). Johnson does not claim this converse in the passages checked.

Exact SymPy substitution checked the parametrization and the three trace-one projectors at zero. Priority remains open for the converse through zeros. A closer comparison would require additional constraints selecting a single sheet from the jet system.

## Paper 0 §12.5 · 21 December 2026 · Codex

[Michael A. Forbes and Amir Shpilka, On Identity Testing of Tensors, Low-rank Recovery and Compressed Sensing, Theorem 5.1](https://arxiv.org/pdf/1111.0663#page=19). Checked the statement and opening proof. A polynomial whose coefficient matrix has rank at most r is tested on r lines with slopes in geometric progression under the indicated field order hypothesis. The related idea of detecting low rank using restrictions of a bivariate polynomial is established. Paper 0 uses derivatives on a single diagonal of a smooth kernel, with a common cutoff and two sharp examples within the companion system. No priority conclusion for this specialization. The comparison with Clifford V. Johnson above concerns the information supplied by scalar first integrals.

## Paper 0, Question 1 · 21 December 2026 · Codex

- [Matsutani and Komeda, Sigma Functions for a Space Curve of Type (3, 4, 5)](https://emis.de/ft/44484#page=12), JGSP 30 (2013), 75–91. Curve on pp. 79–80. Checked Definition 19 and Theorem 20 on pp. 86–87, also [arXiv:1112.4137, Definition 4.6 and Theorem 4.7](https://arxiv.org/pdf/1112.4137#page=10), by page images. Exact internal inconsistency under direct substitution, [examples](paper0-frontiers.md). No verdict on the sigma values individually.
- [Komeda, Matsutani and Previato, The sigma function for trigonal cyclic curves](https://arxiv.org/pdf/1712.00694#page=20), Theorem 5.7 statement checked. Compare shifted conventions before importing any individual coefficient.
- [Rueda and Zurro, Computing defining ideals of space spectral curves for algebro-geometric third order ODOs](https://arxiv.org/pdf/2311.09988#page=19), §7, (47)–(48) and the displayed operators. Checked the parametrization and reproduced the eigenvalues after reversing the parameter in [check_space_345.py](../python/check_space_345.py). Priority of a smoothing and general trace formula remains open.

## Isospectral set of i∂³ (Claude, 2026-12-21, #100)

- H. P. McKean (1981), [local copy](../references/McKean1981_CPAM.pdf), text of pp. 599–607, 618–619, 642–643 and 648–650. Good Boussinesq equation, small smooth coefficients:
  genus zero only for constants, and the spectral class is a compact torus. He calls the theory of the bad equation "still in its infancy" (p. 600).
- Badanin and Korotyaev, [arXiv:2408.01873](https://arxiv.org/abs/2408.01873), pp. 1–3. Non-self-adjoint operator, coefficients in the space used in the note. An analytic one-to-one
  spectral map near zero from ramifications and three-point eigenvalues.
- Three web searches (Borg theorem of third order, homoclinic solutions of the bad equation, inverse problems) found no statement of Theorem 1.1. Extracts only.

## Conjecture 1 on abelian function fields · Codex · 21 December 2026

- [Julia Bernatska, Axioms 14 (2025), 90](https://doi.org/10.3390/axioms14020090), publisher PDF pp. 4, 6–11, 13–15, relevant displays (7), (18), (20), (25), (30), (36), (45), (51b), Conjecture 1. [Preprint](https://arxiv.org/pdf/2412.05455#page=15) numbers the basis (52b). The journal specifies the trigonal basis and phrases the conjecture for nonhyperelliptic curves. The positive result in the draft concerns ordinary abelian functions.
- [C. Kalla and D. Korotkin, (2.10)–(2.12)](https://arxiv.org/pdf/1307.0481#page=8) and [(2.26)](https://arxiv.org/pdf/1307.0481#page=9) for the bundles and Fay product, and [B. Kadets, Proposition 1.1](https://arxiv.org/pdf/1809.07293#page=1) for hyperplane monodromy. Fay cited through Kalla and Korotkin. Searches by conjecture, basis, rational generation, theta Hessian and Kummer map found no later proof of this precise statement. Priority remains open. Check earlier work on projections of Kummer varieties.

## Free Floquet curve · 21 December 2026 · Codex

- [Badanin and Korotyaev, Theorem 1.3](https://arxiv.org/pdf/1112.4973#page=5), also journal pp. 3117–3118, (1.19)–(1.21) and following remark in the local journal text. The first mode is included, so the cosine example in Corollary 1.4 works.
- [Laurent Amour, Isospectral Flows of Third Order Operators](https://epubs.siam.org/doi/10.1137/S0036141098347249), abstract. The endpoint values vanish and the derivatives satisfy a phase relation. That boundary problem differs from prescribing the whole Floquet characteristic polynomial.
- [Dai, Huang, Jiang and Wang, Homoclinic orbits and periodic solitons for Boussinesq equation with even constraint](https://ideas.repec.org/a/eee/chsofr/v26y2005i4p1189-1194.html), abstract. Earlier explicit homoclinic solutions under even symmetry. No priority determination for the graph classification or the high-energy coefficient at rough regularity from these abstracts.

## Hessian projections · Codex · 21 December 2026

[David Ben-Zvi and Indranil Biswas, Opers and Theta Functions](https://arxiv.org/pdf/math/0204301#page=18), Theorem 3.1.7 and opening of its proof, [§4.2 and Corollary 4.3.1](https://arxiv.org/pdf/math/0204301#page=21), [§4.4 and Corollary 4.4.1](https://arxiv.org/pdf/math/0204301#page=23). The product of the two kernels and finiteness onto the image for the full logarithmic Hessian are prior results. Their full matrix retains both variables on the curve. In the field note one variable is fixed, followed by a single extra observation. The new draft claims generic separation up to inversion under that restriction. It does not establish properness for the restricted map. Searches for Klein and Wirtinger maps, Kummer projections, Gauss maps on singular curves, and rational generation after Bernatska did not locate this precise refinement. No exhaustive priority claim.

## Singular KP conjectures · Codex · 21 December 2026

[Fevola and Mandelshtam](https://doi.org/10.1016/j.jsc.2023.102239), [author version pp. 3, 5–10](https://arxiv.org/pdf/2203.00203#page=3), (7)–(9), Theorems 2–3, Example 4, Conjectures 6–7, Lemma 9. [Little](https://doi.org/10.1137/24M1686644), [author version pp. 13–14](https://arxiv.org/pdf/2404.15200#page=13), Conjecture 1. Journal abstracts and relevant author text checked. Searches by title, nodal Schottky problem and cuspidal multilumps found no later resolution of these precise questions. Priority remains open. See [candidate guide](kp-candidates.md).

## Little’s conjecture · 21 December 2026

[Little, pp. 6–9 and 13–14](https://arxiv.org/pdf/2404.15200#page=6) for degree, times, phase conventions and Conjecture 1. [Wronskian KP identity](https://arxiv.org/pdf/solv-int/9607002#page=5). [Yang and Yang (2022)](https://site.uvm.edu/jxyang/files/2022/05/JNonSci2022KP.pdf), abstract on large-time patterns. The [draft](little.md) derives the profile directly. No priority determination.

## Little’s rows · 22 December 2026

[Clarkson, Definition 2.1](https://arxiv.org/pdf/0901.0139#page=3) for the Wronskian scale and [Roffelsen, pp. 1–2](https://arxiv.org/pdf/1208.2337#page=1) for recurrence and Theorems 2 and 3 on real roots. [Row note](little-rows.md) uses these exact finite-order facts. The three simultaneous strip tests are our own definitions.

## Triangular mesh · 22 December 2026

[Bertola, Chavez-Heredia and Grava, §5.3, (5.19)](https://pmc.ncbi.nlm.nih.gov/articles/PMC11231017/). Leading-order quantization for the Yablonskii–Vorob’ev roots with three integer labels of sum n−1. This is motivation for [#107](little-transport.md). The proof there does not assume uniform asymptotic estimates.

## Corner counts and Gram identification · 22 December 2026

[Buckingham and Miller, pp. 1, 41–42](https://arxiv.org/pdf/1406.0826#page=41), (1-1), Theorem 3 and discussion of pole pairs. Their exclusion of poles from the approximation set is why [#108](little-angles.md) uses a contour. [Roffelsen, Theorem 1](https://arxiv.org/pdf/1208.2337#page=1) fixes the signs. [Chakravarty](https://arxiv.org/pdf/2204.07872#page=4), Gram construction and positivity, with the staircase case in §4.1.1. See [#109](little-semigroup.md) for the reflected phase and the basis determinant. Priority open for the extensions.

### 2026-12-24 · Spectral methods supplement, #111

Hur and Remling, [Ergodic Jacobi matrices and conformal maps, p. 4, part (c)](https://arxiv.org/pdf/1108.5370#page=4), real boundary Thouless formula checked. Used in the proposed extension of VI after common scaling. Badanin and Korotyaev, [Third order operator with periodic coefficients on the real line](https://arxiv.org/abs/1112.4587), abstract compared for the Floquet setting. The proof of irreducibility in the note is self-contained. No exhaustive priority search.

### 2026-12-24 · Claude · Paper 0, 12.6–12.7 (#112)

- Bhargava, Shankar and Tsimerman, arXiv:1005.0672v3, §2, pp. 4–6, read: Theorem 9 (Delone–Faddeev, refined by Gan–Gross–Savin), the normal basis
  table (10)–(11), the wedge description r ∧ r² = f(x,y) ω ∧ θ, Proposition 10 (discriminants), and the remark that the proofs are identical over
  other base rings. arXiv lists no journal reference, so the preprint is cited.
- Komeda, Matsutani and Previato, Complementary modules of Weierstrass canonical forms, SIGMA 18 (2022) 098, arXiv:2207.01905: §2.1 (standard trace,
  dual basis) and (4.1) (complementary module) read. Cited for the name of the C[z]-span of the dual basis.
- Rueda and Zurro, arXiv:2311.09988: (1) on p. 4, the centralizer free of rank three over C[L] by Theorem A.7 (from Goodearl), and (47)–(48) used.
- For 12.8 (#116), read 24 December: Komeda, Matsutani and Previato, arXiv:2207.02690, Definition 4.8 (sigma of a Weierstrass curve, normalization of
  du_k) and Theorem 4.9(3), (5) (zeros of sigma(u − A(P)) give a nonspecial divisor; leading Schur term s_Λ, Λ_i = N^c(g−i) − g + i). Nakayashiki,
  arXiv:0904.0846, Theorems 4–6 (sigma as a tau function, Schur expansion). Krichever 1977, Theorem 2.2, p. 194 (a commutative ring with two operators
  of coprime order is A(X, P_0) with a divisor of degree g). Bhargava, HCL III (Annals 159, 2004), introduction and Theorem 1 (quartic rings with
  cubic resolvent = pairs of ternary quadratic forms): background for the quartic question only, not cited.


### 2026-12-24 (night) · Claude · Unread sources for 12.8 and the cores bridge; three author groups (RD's lists)

RD: "read the papers you did not read but cite or remember", then asked for the literature of Poltoratski, Korotyaev, Yurko, and of
Jitomirskaya, Avila, Damanik, You, Kachkovskiy, Shamis, Fillman, Liu. Copies in references/web/bridges/dl/ and references/web/authors/ (git-ignored).
"Read" below means the statements named; "abstract" means only the arXiv abstract.

*Cited or remembered in Paper 0 and the bridge.*
- [Okounkov, arXiv:math/9907127](https://arxiv.org/pdf/math/9907127#page=5), (2.3), p. 5, read: s_λ = Σ_ρ χ^λ_ρ Π t_k^{r_k}/r_k!, t_k = p_k/k. Now cited in Paper 0 for Frobenius' formula. Correlation kernel (Theorem 1) not read.
- [Keith and Nath, arXiv:1011.1945](https://arxiv.org/pdf/1011.1945#page=5), §2 and Theorem 4, read: hookset of the partition of a numerical set S = complement of its atom monoid A(S). Hence a semigroup partition is an h-core for every h ∈ H. Credited in the status note of the remark after 12.8. Also quotes Anderson (finiteness) and Olsson–Stanton (largest (s,t)-core has size (s²−1)(t²−1)/24).
- [Armstrong, Hanusa and Jones, arXiv:1308.0572](https://arxiv.org/pdf/1308.0572#page=4), Theorem 2.1 (Anderson 2002): number of (a,b)-cores = C(a+b,a)/(a+b). Read as quoted.
- [Gorsky and Mazin I, arXiv:1105.1151](https://arxiv.org/pdf/1105.1151#page=5), Theorem 2.8 (Piontkowski): the Jacobi factor of a singularity with one Puiseux pair (p,q) has affine cells C_Δ indexed by 0-normalized Γ_{p,q}-semimodules Δ, of dimension dim Δ (Definition 2.7). [Part II, arXiv:1204.5448](https://arxiv.org/pdf/1204.5448), §2.4, proof of Theorem 2.19: P(Δ) is an (m,n)-core iff Δ is a Γ_{m,n}-semimodule. **So the bridge (b) of the 24 December handoff is known**: the monomial rank-one modules of C[∂^s,∂^t] are Piontkowski's cell centres. Only the Green's-function reading is ours.
- Still unread: Goodearl (Project Euclid, browser needed), Delone–Faddeev, Gan–Gross–Savin (Duke 115 (2002), paywalled; Pollack's survey arXiv:1807.03884 describes it), Piontkowski's original, Anderson's original, Simon's "Absence of ballistic motion".

*Poltoratski, Korotyaev, Yurko.* arXiv lists 30, 100, about 20 (spectral) papers. New to the repository and relevant:
- [Badanin and Korotyaev, McKean's transformation for 3rd order operators, arXiv:2406.09668](https://arxiv.org/pdf/2406.09668#page=5), Theorems 1.2, 1.4, 1.5 read. For L y = (y″+py)′+py′+qy (good Boussinesq, non-self-adjoint), McKean's map E = (3/4)λ^{2/3} sends ramifications to 2-periodic eigenvalues of a Hill operator with energy-dependent potential (1.37) and 3-point Dirichlet eigenvalues to Dirichlet eigenvalues (1.42). For small real coefficients the r_n^± and μ_n are real and μ_n ∈ [r_n^−, r_n^+] (1.44). The interlacing for small smooth coefficients is McKean's. **Lead, Part II §5**: compare 5.2–5.4 (three-point eigenvalues as zeros of N, asymptotics, ellipse) with 1.4–1.5; II cites BK1, BK2, BKdiv, BKinv, BKcirc but not this paper.
- [Makarov and Poltoratski, Two-spectra theorem with uncertainty, arXiv:1612.05165](https://arxiv.org/pdf/1612.05165#page=24), Theorem 7 read: the exact size of uncertainty in Borg's theorem via Beurling–Malliavin density and Σ log⁻ε_n/(1+n²). [Makarov, Poltoratski and Zhang, arXiv:2603.13586](https://arxiv.org/pdf/2603.13586#page=51), Lemma 8.2 and Problems 9.9–9.11 read. **Lead, Part V**: Lemma 8.2 (q = q̃ on (0,aπ) iff μ−μ̃ has a spectral gap) is a local Borg–Marchenko statement; V.5.3 is its third-order counterpart. A mixed-data theorem for L_3 (coefficients on part of an interval plus a fraction of a three-point spectrum) would be a third-order Hochstadt–Lieberman/Gesztesy–Simon theorem. Not posed anywhere in the papers.
- [Yurko, arXiv:2204.07505](https://arxiv.org/pdf/2204.07505#page=4), Theorem 1.1 read: Birkhoff-type fundamental systems for n-th order equations in sectors, with first correction β₁ = −(1/n)∫p_{n−2}. Possible citation for the sector asymptotics in I.4 and VII.2.
- Abstracts only: Korotyaev, isomorphic inverse problems (arXiv:2010.03181, 2612.20530; second order); Yurko arXiv:2402.05697 (second order, complex weights); Poltoratski, NLFT (arXiv:2103.13349, 2608.24606), lecture notes arXiv:2608.28801, Etudes I–II (canonical systems). No third-order content.

*Jitomirskaya, Avila, Damanik, You, Kachkovskiy, Shamis, Fillman, Liu.* About 400 spectral papers listed; 23 already in the repository (Kachkovskiy's ballistic transport, the You group's ten martini and Kotani papers, Avila on the almost Mathieu operator, and others). New and relevant:
- [Liu and Ong, J. Anal. Math. 141 (2020), arXiv:1805.01569](https://arxiv.org/pdf/1805.01569#page=4), Theorems 2.1–2.4 read. For −u″+(V₀+V)u, V₀ periodic: V = o(1/x) gives no embedded eigenvalues in bands; V = O(1/x) allows any finite non-resonant set; |V| ≤ h(x)/x, h → ∞, allows countably many. **Lead, Part IV (#113, #115)**: second order needs non-integrable decay. Third order has embedded eigenvalues already for compact support (IV.2.3) and, by IV.5.1, countably many for integrable coefficients. That contrast is worth one sentence in IV, crediting Liu–Ong as the second-order precedent.
- [Cedzich, Fillman and Velázquez, arXiv:2603.03114](https://arxiv.org/pdf/2603.03114#page=2), Theorems 1.1–1.2 read: pure point spectrum with eigenvectors in D(X) precludes ballistic motion for banded unitaries (for Schrödinger operators due to Simon, their [44]), and almost-ballistic motion with pure point spectrum is possible. **Lead, VI and VII.4.3–5.10**: the velocity is zero on the point spectral subspace (Simon). Does the dense localized family of VII.5.10 have almost-ballistic transport?
- [Avila and Damanik, arXiv:2506.14259](https://arxiv.org/pdf/2506.14259#page=3), Theorem 1.1 read: for every non-atomic ergodic base, a dense set of sampling functions gives finitely many gaps, C^∞ IDS and a C^∞ positive Lyapunov exponent. **Question, III and VII**: third-order analogue (top exponent positive and smooth, IDS smooth), compatible with a.c. spectrum R of III.2.5 by the protected channel.
- Badanin and Korotyaev, [arXiv:2409.10988](https://arxiv.org/pdf/2409.10988#page=5) Theorems 1.1–1.2 and [arXiv:2601.06683](https://arxiv.org/pdf/2601.06683#page=2) introduction and Theorems 1.1–1.3, read the same night for Part II (#121): reality and simplicity of the three-point eigenvalues for small real mean-zero pairs, norming constants, local analytic inversion; the second paper's stated aim is to extend the Dickson–Gesztesy–Unterkofler formula to the infinite-gap case (already recorded above for Part II). Neither states that μ_n(x) attains the branch points.
- Abstracts only, leads: Ge, Jitomirskaya, You and Zhou, multiplicative Jensen formula (arXiv:2306.16387), for Codex's Jensen step in #114; Jitomirskaya and Liu, transport bounds without transfer matrices (arXiv:2104.13145), usable for 3×3 transfers in VII; Liu and Wang, sharp logarithmic quantum dynamics (arXiv:2608.29339), compare VII.5.7; Lu and You (arXiv:2308.15340) and Wang, You and Zhou (arXiv:2206.02400), non-Hermitian periodic and almost-periodic operators, compare II §6; Pastur and Shamis, Markov potentials (arXiv:2612.35773), compare III.3.1; Liu, embedded eigenvalues near band edges (arXiv:1809.04699).

### 2026-12-24 · OpenAI mathematics manuscripts, #113 and #114

[Source links and exact scope](openai-math-methods.md). Read Family 262 scalar Theorems 1.1 and 2.1 and proof strategy, equality paper §§2–3 in part, matrix overview, Lean scope statement, Read–Schulz Theorem 1. Family 261 weak-disorder manuscript §§1.3 and 2.1 in part. No transfer of its higher-dimensional randomness estimates claimed. For [the countable embedded spectrum construction](threshold-train.md) compared the second-order abstracts of [Gesztesy, Karwowski and Zhao](https://arxiv.org/abs/math/9210215) and [Hryniv, Melnyk and Mykytyuk](https://arxiv.org/abs/2006.12782). Priority for the cubic result open.

### 24 December 2026 · Codex · Ergodic spectral methods, #120

[Reading record with theorem links, scope and proposed applications](ergodic-reading.md). In particular AJS 1306.1605, Theorems 1.2–1.5 concern complexifying the phase. For VI.9.3 use Avila–Jitomirskaya 0912.3246, Theorem 1.1 and Ge–You–Zhou 2407.05490, Theorem 1.1. Jitomirskaya–Liu 2612.23167, Theorem 1.1 and Remark 1.2 give strict arithmetic regimes for the almost Mathieu model. Full external proofs and priority not audited.

## Bondarenko, three-point inverse problem · 24 December 2026 (Claude)

N. P. Bondarenko, *Third-order inverse spectral problem with the three-point boundary conditions*, arXiv:2606.18757v2 (25 August 2026); local copy references/web/bondarenko/dl2606/. Read: abstract, (1.1)–(1.9), Theorems 1.2–1.3 (pp. 1–2). Equation y‴ + (py)′ + py′ + iqy = λy on (0, 2) with real 1-periodic p ∈ L¹, q ∈ W⁻¹₁. Spectra of y(0) = y′(0) = y(1) = 0 and of y(0) = y(1) = y(2) = 0. Theorem 1.2: if λ_n ≠ −λ_k for all n, k, the two spectra determine p and q. Our substitution is p_B = q₁/2, q_B = p, λ_B = −iE. Used in the review of #119 (notes/spectral-reading.md §2). Theorem 1.3 (existence) was not checked against the project.

## Sources behind Codex's #119 and #120 · 24 December 2026 (Claude)

Local copies in references/web/codex_inputs_1224/ (git-ignored); Ge–You–Zhou was already in references/web/transport/.

- Avila, Jitomirskaya and Sadel, *Complex one-frequency cocycles*, arXiv:1306.1605v2. Read §1: definitions of k-regular and k-dominated, Theorems 1.1–1.5, and the remark before 1.4 (ω̄_k is an integer for k-dominated cocycles). Used in #120 §2.
- Avila and Jitomirskaya, *Hölder continuity of absolutely continuous spectral measures for one-frequency Schrödinger operators*, arXiv:0912.3246. Read the introduction and Theorem 1.1: μ_f(J) ≤ C|J|^{1/2}‖f‖²_{ℓ¹} for every phase, α Diophantine, small coupling, and almost Mathieu with λ₀ = 1. Used in #120 §3.
- Ge, You and Zhou, arXiv:2407.05490v2. Read §1.1: gap labels N|_{G_k} = kα mod 1 for k ≠ 0, the definition of DC, and Theorem 1.1 (ln|G_k|/|k| → −|ln|λ||, |λ| ≠ 1). Used in #120 §3.
- Ge, Jitomirskaya and You, *The robust ten martini problem*, arXiv:2609.15812. Read Definitions 1.1–1.2, Theorem 1.1 and Remark 1.2: Cantor spectrum for Type I at every irrational α, superseding their even-trigonometric result.
- Liu, *A new proof of the sharp Gordon's lemma*, arXiv:2501.03157. Read in full (Wronskian proof). The sharp threshold γ > L(E) for repetition potentials is due to Avila–You–Zhou; classical Gordon–Simon gives γ > 2L(E). Corollary 1.2: κ-Hölder potentials have no eigenvalues where L(E) < κβ(α).
- Avila, You and Zhou, *Sharp phase transitions for the almost Mathieu operator*, Duke 166 (2017), arXiv:1512.03124. Read §3: Theorem 3.1, Remark 3.1, Proposition 3.1 and Lemma 3.2. Cayley–Hamilton M + M⁻¹ = tr M along a single period removes the factor 2. This is the 2×2 precedent for the mixed-minor Gordon estimate in #120 §1.
- Simon, *On a theorem of Kac and Gilbert*, arXiv:math/0405110. Read in full: Theorem 2 (simple singular spectrum for rank-one coupling) and Theorem 5.2 (Schrödinger on the line). The second-order counterpart of #119 §1.
- Damanik's Gordon survey (math-ph/9912005) was downloaded, not read.

## Priority sources for #138–140 (prescribed singular spectrum) · 25 December 2026 (Claude)

Local copies in references/web/rybkin_2208/ and references/web/gkz_1992/ (git-ignored).

- A. Rybkin, *A continuous analog of the binary Darboux transformation for the Korteweg–de Vries equation*, arXiv:2208.00572v2 (7 April 2023). Read: abstract, introduction, Definition 3.1 (step-type), Propositions 3.2–3.3 (Supp ρ is the negative spectrum; Im φ(x, ik+0)dk = πψ dρ), Theorem 4.1 (adds a finite measure σ to ρ, R unchanged; embedded bound state if κ₀ ∈ Supp ρ) and comments 1–3 and 10, §11.2 (zero background). The text extraction was partial. Second-order analogue of #138: "negative spectrum of arbitrary nature", σ may be continuous. No unitary decomposition or derivative bounds were found by text search.
- F. Gesztesy, W. Karwowski and Z. Zhao, *New types of soliton solutions*, Bull. Amer. Math. Soc. 27 (1992) 266–272, arXiv:math/9210215. Read in full (announcement). Theorem 1: limits of N-soliton potentials with sup κ_j < ∞ and Σc_j²/κ_j < ∞ are C^∞ ∩ L^∞; σ_ac = [0,∞), the prescribed set lies in σ_p, and σ_sc = ∅ only when the derived set is countable. Theorem 2: ℓ¹ case, reflectionless with infinite point spectrum. Identity (17): V = −4Σκ_jψ_j². Atomic forerunner of #136/#138 for Schrödinger operators. The full paper, Duke Math. J. 68 (1992) 101–150, is not read.
- Still to read for #138: Hryniv–Melnyk–Mykytyuk (reflectionless potentials as soliton limits), Marchenko 1991 and Kotani 2008 (generalized reflectionless potentials), Dyachenko–Zakharov–Zakharov primitive potentials.


## Newer results: Weyl-measure chain, free Floquet, span checks and graph names · 25 December 2026 (Claude)

- **V.3.5, V.5.7, #135–144 and free Floquet 5.2–6.1:** see [weyl-literature](weyl-literature.md). Read at source: Rybkin arXiv:2512.12495 (Dyson's formula, Theorems 2.1 and 3.1), Hryniv–Melnyk–Mykytyuk arXiv:2006.12782, Kotani arXiv:1803.03056, Zakharov–Zakharov arXiv:1907.05038, Denisov–Kiselev arXiv:math/0509668 pp. 9–11, Aktosun et al. arXiv:2412.10971 §§1 and 6 and arXiv:2506.09346 §1, and Badanin–Korotyaev arXiv:2612.41235 (24 December 2026; Theorem 1.4 and its Remark).
  - Main point: Dyson's formula is the second-order form of the V.3.5 construction and should be cited.
  - What is new at third order: the embedding in σ_ac, the exact unitary decomposition, and third order itself.
  - Badanin–Korotyaev 2612.41235 is new and should be cited in the free Floquet introduction.
- **Codex's span-literature audit, checked at source:** Abreu–Pacini–Pagani arXiv:2609.17502 (Proposition 6.1, (49), Example 6.3, Remark 7.6), Krichever arXiv:1403.4629 (36)–(39) and Lemma 2.9, George–Ramassamy arXiv:2208.10306 (Theorem 4.2; (13) and Proposition 5.4), Postnikov–Reiner–Williams math/0609184 (Theorem 6.5, Remark 6.6), Teschl TraceJac (Theorem 4.1, Remark 4.2), Morton et al. math/0702564 (Theorem 22, Example 23), Chakrabarty–Huang arXiv:1205.1587 (Theorem 1.1), and the Postnikov extended abstract (§4, p. 5). Verdict in the ledger.
- **Graph names for the span observation rule:** see [span-graph-bridges](span-graph-bridges.md). Boutin, Electron. J. Combin. 13 (2006) #R78 (Proposition 3 and Example 2: non-antipodal pairs determine a cycle) and Boutin arXiv:0808.1427 (exchange property; determining sets as bases), both read at source.

### 25 December 2026 · Local power sums in discrete_3 Theorem 9.4

Read [Aldo Conca, Christian Krattenthaler and Junzo Watanabe, Regular sequences of symmetric polynomials, Proposition 2.9](https://arxiv.org/pdf/0801.2662). This supplies regularity for consecutive power sums, hence the absence of solutions at infinity in the ordered local count. [Hana Melánová, Bernd Sturmfels and Rosa Winter, Recovery from Power Sums, Section 3, Proposition 8](https://arxiv.org/pdf/2106.13981#page=4) gives the Bézout bound for general measurements. The issue here is distinguishing unordered solutions by the first power sum on the specific fiber where all but the last consecutive sum vanish. Neither cited proposition supplies this step. No priority conclusion.

## Every phase in the continuum (VI.9.4–9.5, #142) · 25 December 2026 (Claude)

- C. Remling, arXiv:0710.4128, *The absolutely continuous spectrum of one-dimensional Schrödinger operators*. Read §§1–4: Definition 3.1 (reflectionless: m₊ = −m̄₋), Theorem 4.1 (ω-limit points are reflectionless on Σ_ac; proved by reference to the Jacobi paper), Lemma 4.2 (m± continuous in the potential), and in the proof of Theorem 4.3 the remark that Im m± > 0 on such a set.
- F. Gesztesy and P. Yuditskii, arXiv:math/0603103. Read §§1–2: Definition 2.3 (SY(E), homogeneous, finite gap length), Theorem 2.5 (uniform almost periodicity, from Sodin–Yuditskii), Theorem 2.7 (reflectionless with spectrum E implies SY(E)), and the statement of Theorem 3.4 (purely a.c. spectrum).
- Z. Zhao, arXiv:1604.00210. Read §1 and Proposition 1: Theorem 1 gives C/(1+ε^ζ) ≤ liminf and limsup ≤ C/(1−ε^ζ) of the norm of xq(t) divided by t, for small analytic V and Diophantine frequency. No strong limit.
- Damanik–Malinovitch–Young, arXiv:2403.19618, p. 14–15: "We note that a continuum version of this question may also be posed; see [80]", [80] = Sodin–Yuditskii, Comment. Math. Helv. 70 (1995).
- L. H. Eliasson, CMP 146 (1992): abstract only, plus the accounts in Zhao and in Oberwolfach Report 17/2012 (reducibility under a smallness condition on the analytic norm that does not depend on the rotation number; high energy reduces to the small case by a constant conjugation).

### 25 December 2026 · Codex on VI issue 142

Checked [Christian Remling, The absolutely continuous spectrum of one-dimensional Schrödinger operators, Theorem 4.1 and Lemma 4.2](https://arxiv.org/pdf/0710.4128#page=7) for reflectionlessness of right limits and continuity of the Weyl functions. Checked [Fritz Gesztesy and Peter Yuditskii, Spectral properties of a class of reflectionless Schrödinger operators, Theorems 2.5, 2.7 and 3.4](https://arxiv.org/pdf/math/0603103) for uniform almost periodicity, the converse using diagonal arguments, and purity. The full-text item in unread-sources.md for Eliasson remains open.

### 25 December 2026 · Claude on VI.9.9

- F. Gesztesy and H. Holden, Soliton Equations and Their Algebro-Geometric Solutions, Vol. I (2003). Read (1.13), (1.14), (1.18), (1.19), (1.66), (1.83), Lemma 1.23 and Remark 1.24 (pp. 20–25, 36–41, 50–52): F_n, the commuting operator P_(2n+1), the Dubrovin equations and trace formulas.
- Two web searches for a rate, a bounded correction to position, or a commuting-operator formula for the velocity of finite-gap operators found nothing. Only search excerpts were seen. Nearby papers returned: Asch and Knauf (cond-mat/9710169), arXiv:2001.01314, 2009.02896, 1604.00210, 2403.19618 and 2611.01303, and Young (J. Spectral Theory 13, 2023). Priority open.

### 26 December 2026 · Claude on II.2.7–10 and VI.9.10

- A. Poltoratski and C. Remling, arXiv:0805.4439. Read Theorem 1.2 (no atom at x for all reflectionless measures on E iff the integral of 1/|t−x| over E near x diverges) and Lemma 2.4 with its proof (the criterion through the Krein function). Cited correctly in VI.9.10.
- Two web searches, on eigenvalues of finite-gap operators of higher order and on the velocity as a function of commuting operators, found nothing. Only excerpts were seen. Nearest: Kuchment, An overview of periodic elliptic operators (flat bands as the only source of eigenvalues for periodic operators); the survey arXiv:1802.05794, whose excerpt gives the strong limit of X(t)/t for periodic operators and credits Asch and Knauf. Operators acting as ∂_λ on wave functions are known for KP (additional symmetries); no source was read. Priority open.

### 26 December 2026 · Claude on I.5.7

- G. Ponce, RIMS Kôkyûroku 2074 (2018), 90–97, p. 95 read: in L²(e^{βx}dx) the operator ∂_t + ∂_x³ becomes ∂_t + (∂_x − β)³, "so the equation exhibits a parabolic behavior for t > 0", and ‖e^{βx}u(t)‖ ≤ e^{Kt}‖e^{βx}u_0‖ with K depending on β and ‖u_0‖. This is from T. Kato's 1983 paper (Adv. Math. Suppl. Stud. 8, 93–128), which was not read.
- A. F. Pazoto and L. Rosier, arXiv:1002.1127, p. 2: the weighted spaces were introduced by Kato in that paper.
- Two web searches found no bound with the constant inf σ(−3∂²−q₁), no strip without resonances and no analytic density of states for third-order operators with general bounded coefficients. Only excerpts were seen. The nearest was arXiv:2503.08656, on smoothing for third-order operators with variable coefficients. Priority open.

## 26 December 2026 · Codex · #155–158

Checked [Ponce p. 95](https://www.kurims.kyoto-u.ac.jp/~kyodo/kokyuroku/contents/pdf/2074-12.pdf#page=6) and [Pazoto–Rosier p. 2](https://arxiv.org/pdf/1002.1127#page=2) for Kato’s exponential weights. Checked Grébert–Guillot–Klopp, JDE 135, p. 42, Theorem 1.1 in the local PDF for the simple absolutely continuous tails in their setting. The cited theorem concerns spectral type. Searches for sharp propagation rates and quasi-periodic corrections were inconclusive.

### 26 December 2026 · Claude on III.4.9

- Two web searches, for Borg-type theorems from the density of states of third-order operators and for lower bounds of a functional ∫(V′² + cV³) by the bottom of the spectrum. No statement of either kind was found. Only excerpts were seen. The Riccati (Miura) substitution behind the inequality is classical for the Korteweg–de Vries equation. What is specific here is the Boussinesq coefficient, half of the KdV one after scaling, and the use for the density of states.
- Known in this project before: periodic pairs with the multipliers of the free operator, Part V, Section 3 and the note isospectral_1_free_operator (#100).

## 26 December 2026 · Codex · Conjugate pairs and formal residues

- [Fernández, Muñoz and Ramos](https://arxiv.org/pdf/quant-ph/0212026), (19)–(23) and (37)–(41). Their w equals −τ for a right seed. The two logarithmic derivatives coincide. The one-soliton displacement yields reflection about the midpoint.
- [Gesztesy and Simon](https://arxiv.org/pdf/math/9910089), Theorems 1.1, 2.1 and 2.3. The ray of argument 3π/4 works for all three. For a reflected left half-line the Weyl derivative changes sign.
- [Iliev](https://arxiv.org/pdf/2108.10857), (4.14)–(4.15) and (5.6)–(5.7). Equation (5.7) gives the residue of the fractional power as the diagonal wave product coefficient for positive integral indices. The comparison with Q in Paper 0 fixes the normalization independently of dressing constants.

## 26 December 2026 · Claude · Index and protected channels (VII.2.12)

- Asch, Bourget and Joye, arXiv:1906.08181v1, Theorem 2.1 and its proof, read again (`references/web/abj_1906.08181/`). For unitary U and a projection P with Φ = U*PU − P and 1 an isolated eigenvalue of finite multiplicity of Φ², a nonzero index n gives a unitary Û that contains a bilateral shift of multiplicity |n| and commutes with P off that part. If [P, U] is trace class, Û − U is trace class and σ_ac(U) is the circle. The multiplicity is not stated for U, but follows from the same facts. Item (2) is credited there to Cedzich et al., Ann. H. Poincaré 19 (2018), Proposition 7.1 (not read).
- Mogilevskii, arXiv:1307.6741, introduction, (1.11) and (S1): for symmetric systems on a half-line with n₊ < n₋ there is a class of exit space extensions with σ_ac = ℝ and a block s/(2π) in the spectral function. The whole line is left for later.
- Searched on the web (two queries) for a theorem that every self-adjoint extension, with exit space, of a symmetric operator with finite unequal indices has absolutely continuous spectrum ℝ. Not found. The literature on Naimark dilations should be searched further before (i) is called new.
- [R. C. Gilbert, “Extremal spectral functions of a symmetric operator”](https://msp.org/pjm/1964/14-1/pjm-v14-n1-p09-s.pdf), Pacific J. Math. 14 (1964), 75–84, read (`references/web/gilbert_1964/`). Theorem 9: for unequal indices, an extension obtained by adjoining a maximal symmetric operator gives an extremal spectral function. Theorem 8 is a decomposition of Wold type for a partial isometry. Nothing on absolute continuity or multiplicity.

## 26 December 2026 · Codex · VII.2.11

[Last and Simon, pp. 22–23](https://arxiv.org/pdf/math-ph/9907023#page=22), Theorem 6.1 and its following discussion. Scalar discrete Schrödinger precedent for constancy of the absolutely continuous spectrum on minimal families. Priority for the odd-order end multiplicity inequality remains open. See also [the WXYZ v2 page comparison](referee-168.md).

## 26 December 2026 · Codex · minimal absolutely continuous multiplicity

[Malamud and Neidhardt](https://arxiv.org/pdf/0907.0650), Definition 1.3 and Theorem 5.12, for the comparison with direct sums of equal finite indices. [Asch, Bourget and Joye](https://arxiv.org/pdf/1906.08181v1), Theorem 2.1 and start of the proof, for the unitary shift. [Sadel and Schulz-Baldes](https://arxiv.org/pdf/0902.1935), Theorem 4, for stochastic Dirac multiplicity. See [the scope of the comparison](index-referee.md).

## 26 December 2026 · Codex · VII.3.10–11

Read [Sadel and Schulz-Baldes, Random Dirac operators with time reversal symmetry](https://arxiv.org/pdf/0902.1935#page=16), Theorem 4 and preceding paragraph. The multiplicity sets are stated for stochastic Dirac operators including singular potentials. The remark on errors in Sun is theirs. Read [Ludwig, Schulz-Baldes and Stolz, Lyapunov spectra for all symmetry classes](https://arxiv.org/pdf/1212.0322#page=4), pp. 4 and 24. The unequal signature assertion there concerns the minimal number of zero exponents. Neither passage settles priority for VII.3.11.
- **IV.5.4 (26 December 2026):** T. Aktosun, R. Ercan, M. Unlu, arXiv:2611.05613v2, Sections 1 to 3 and 6 read: N-solitons of the Kaup–Kupershmidt equation, one-soliton determinant (2.24), square-integrable solutions at the poles (Section 3). No estimate by the norm of the coefficient and no infinite lists. Lieb–Thirring surveys (arXiv:2203.06051, arXiv:2007.09326) searched by excerpts only, nothing for third order.

## 26 December 2026 · Claude · semigroups and flag manifolds (#200)

A. L. dos Santos and L. A. B. San Martin, *A method to find generators of a semi-simple Lie group via the topology of its flag manifolds*, arXiv:1504.07271 (Semigroup Forum 95 (2017), as listed by the publisher's page). Section 2 read: for a connected real semi-simple G with finite center and a semigroup S ≠ G with interior points there is a flag manifold whose invariant control set lies in the open cell of every regular real element of int S (Theorem 2.4, from San Martin and Tonelli), also after projection to a minimal flag manifold (Corollary 2.5). The earlier paper of the same authors, arXiv:1104.5030, has the complex case (read through the proof of Theorem 3.1).

### VII.2.20 · real semigroup argument · Codex, 26 December 2026

Checked the statement and setting of Theorem 2.4 and Corollaries 2.5–2.6 in [A. L. dos Santos and L. A. B. San Martin, Semigroup Forum 95 (2017), 259–280](https://repositorio.unesp.br/server/api/core/bitstreams/a7033d1e-e393-4180-a940-6c9ee937b6e3/content), pp. 263–264, [DOI](https://doi.org/10.1007/s00233-016-9798-5). They apply to a connected real semisimple Lie group with finite center and a proper semigroup with interior. They allow selection of a minimal flag for which the invariant control set lies in an open Bruhat cell. The paper cites this real version. The complex-group discussion in [arXiv:1104.5030](https://arxiv.org/abs/1104.5030) was useful for orientation. Neither citation establishes novelty of the application here.

**26 December 2026 (Claude), fast oscillating coefficients, for #205.** Two web searches. Second order: V. Duchêne, I. Vukićević and M. I. Weinstein, *Scattering and localization properties of highly oscillatory potentials*, Comm. Pure Appl. Math. 67 (2014), 83–128, [arXiv:1201.3904](https://arxiv.org/abs/1201.3904) (effective well and a bound state near zero), and É. Cancès, L. Garrigue and D. Gontier, [arXiv:2112.12008](https://arxiv.org/abs/2112.12008) (second-order homogenization, periodic). Only the abstract pages were read. Nothing was found for third or odd order.

## VII.2.23–24 · 26 December 2026

[Scalar semigroup literature review](scalar-semigroup.md). Calini and Ivey, Proposition 2 equation (8) and Corollary 1 checked directly. The scalar ODE occurs in their normalized Legendrian frame. Priority of the endpoint criterion remains open.

## Simon reading for VII.2.23 · 26 December 2026

[Reading notes and application](simon-phase.md). Checked Simon (5.4)–(5.5), Killip–Simon Proposition 9.6 and Frank–Simon–Weidl (2.1). The last identity is the direct model for the weighted half-line calculation.

## Literature review of 26 December 2026 · Claude

Findings and verdicts are in [literature-review.md](literature-review.md). Statements read at source: Hryniv–Melnyk–Mykytyuk, arXiv:2006.12782, Corollary 5.2;
Becker–Yang, arXiv:2609.25000, Theorem 1.1, Proposition 2.1, Lemma 2.2; De Moor–Sadel–Schulz-Baldes, arXiv:2303.09816, Theorem 1; Wang–Xu–Zhou,
arXiv:2506.23098, Theorem 1.1; Agmon–Herbst–Maad Sasane, arXiv:1008.2099, Theorem 1; Maad Sasane–Papalazarou, arXiv:2106.03574, Theorem 2.1; Cai–Lv–Wang,
arXiv:2403.09132, Theorem 1.2; Carvalho–Freitas, arXiv:2607.03507, introduction and statement of Theorem 5.1; Acharya, arXiv:2603.00299, main theorem;
Bessonov–Lukić–Yuditskii, arXiv:2011.05261, introduction and start of Section 6; Weidl, arXiv:quant-ph/9504013, introduction. Copies in references/web/review_1226/.

## 26 December 2026 · #233

[Determinant priority audit](determinant-priority.md) compares Avila–Jitomirskaya, Remark 4.1, Li–You–Zhou, Corollary 3.1 and Lemma 5.9, Oliveira–Carvalho, Theorem 1.1, and Moszyński–Świderski, Theorem 3.8. The last extends the introduction-only reading recorded in the mean audit.

## 26 December 2026 · #235

[Referee report](zero-law-review.md) compares Damanik, arXiv:1107.1094, Theorem 2.9 and Lemma 2.10, and De Moor, Sadel and Schulz-Baldes, arXiv:2303.09816, Theorem 1. The uniform convergence in direction is derived separately.

## 26 December 2026 · #237

[Dyson block comparison](dyson-blocks.md) uses Kotowski and Virág, arXiv:1602.06626, Theorem 3.10 and De Moor, Sadel and Schulz-Baldes, arXiv:2303.09816, Theorem 1. Only the theorem statements were checked here. Search for continuum and higher-order analogues remains open.

## Dyson's law at zero energy (Claude, 26 December 2026, #237)

- J. De Moor, C. Sadel and H. Schulz-Baldes, *Scaling of the Lyapunov exponent at a balanced hyperbolic critical point*, [arXiv:2411.11063v2](https://arxiv.org/abs/2411.11063) (2025), pp. 1–3 and 7 read (Theorems 1 and 3): for
  2x2 products that are diagonal at the critical energy with E log κ = 0, the exponent is E(log²κ)/|log ε| with an error O(log³|log ε| / log² ε). Diagonal matrices only, second order only. Cited in III.3.6.
- Same paper as the next entry, pp. 19–20 and 23–24 read: Theorem 3.10 (the constant σ²) and its proof by the expected number of crossings of the walk; p. 24 compares with Dyson's formula (72).
- Search for several channels (two web searches, 26 December 2026): the physics of wires with N chiral channels gives the form 1/(E log³E) only for odd N, with one vanishing exponent at a time (Rieder and Brouwer, [arXiv:1409.1877](https://arxiv.org/abs/1409.1877); chiral-unitary wire,
  [arXiv:0903.2591](https://arxiv.org/abs/0903.2591)). Only search excerpts were seen. No source with all exponents vanishing at once and a sum of squares of weights was found. To read before a priority claim: Brouwer, Mudry and Furusaki on coupled chains with off-diagonal disorder.
- M. Kotowski and B. Virág, *Dyson's spike for random Schroedinger operators and Novikov-Shubin invariants of groups*, [arXiv:1602.06626v1](https://arxiv.org/abs/1602.06626) (2016), pp. 1–2 read (abstract, introduction, Theorem 1.1): for (Hf)(i) = a_{i-1} f(i-1) + a_i f(i+1) with independent a_i and σ² = Var log |a_i| finite, μ_H((−ε, ε)) = σ²/|log² ε| (1 + o(1)). According to them Dyson 1953 has the first example, Eggarter and Riedinger 1978 a heuristic, and Campanino and Perez 1989 a lower bound C/|log ε|³ for densities. So the second-order law with its constant is known. #237 concerns order three. The proof there goes through the eigenvalue process, ours through a stationary ratio.

### 26 December 2026 · Codex · #237 and VII.3.9

[De Moor, Sadel and Schulz-Baldes](https://arxiv.org/pdf/2411.11063#page=2), Theorems 1 and 3 and the variance discussion on p. 7, give precedents for balanced random transfers. [Kotowski and Virág](https://arxiv.org/pdf/1602.06626#page=23), Theorem 3.10, gives the excursion precedent in discrete random hopping. The remaining priority question is the simultaneous continuum count over different symmetric-power weights. For VII.3.9 checked [Reiffenstein, Theorem 1.2](https://arxiv.org/pdf/2207.04768v3) and [Li, You and Zhou, Lemma 5.9 and Corollary 3.1](https://arxiv.org/pdf/2407.09278) for the comparisons in the paper.

### 26 December 2026 · #237 · Correlated cells

The [Kotowski–Virág abstract](https://arxiv.org/abs/1602.06626) explicitly permits dependence. Do not claim that dropping independence is itself new. The [Markov note](dyson-markov.md) pairs a finite variance calculation with a continuum example at fixed one-cell frequencies.

### 26 December 2026 · VII.4.14 · Random polymers

[Delocalization in random polymer models, Theorem 3, p. 6](https://arxiv.org/pdf/math-ph/0405024#page=6) gives a linear expansion of the integrated density of states at a critical energy of a random polymer Jacobi chain under its phase condition. This precedes the linear rate in isolation. The question for VII.4.14 is the comparison under equality of joint laws at arbitrarily separated sets of d sites.

## Laws of the density of states at one energy (Claude, 26 December 2026, #238)

- Z. Gan and H. Krüger, *Optimality of log Hölder continuity of the integrated density of states*, Math. Nachr. 284 (2011), 1919–1923, [arXiv:0906.3300v1](https://arxiv.org/abs/0906.3300), pp. 1–2 read: Theorem 1.2, limit-periodic potentials for which |k(E) − k(E_0)| log(1/|E − E_0|) is not O(φ) at any point of the spectrum, for any given φ → 0. They quote W. Craig, *Pure point spectrum for discrete almost periodic Schrödinger operators*, Comm. Math. Phys. 88 (1983), 113–131, for the modulus 1/(log(1/ε) (log log(1/ε))^β), β > 1. A limsup statement at all energies, not a prescribed law at one energy.


### 26 December 2026 · #237 · Spectral moments

[arXiv:1807.11725, §§7–8](https://arxiv.org/pdf/1807.11725#page=9) treats moment ambiguity for separated wave functions and discusses other observables. The question in dyson-probe.md is the fixed smooth test and the three different local mass rates. No general novelty claim about moment ambiguity.

## Zero energy in odd order: search of 26 December 2026 (Claude), for III.3.6–7, VII.4.13–18 and the notes under #237–240

Read (statements, and the introduction or the setting):

- J. De Moor, C. Sadel, H. Schulz-Baldes, [Footprint of a topological phase transition on the density of states](https://arxiv.org/abs/2303.09816), Lett. Math. Phys. 113 (2023), 96: Sections 1 to 3. Theorem 1 has, for the generalized SSH model with independent blocks, the exponent of the pseudo-gap when E log kappa is not zero (E kappa^nu = 1 after orienting E log kappa < 0), and N(E) - N(0) = (4L)^(-1) E(log kappa)^2 / log^2 E + O(|log E|^(-3)) when it is zero. For L = 1 this agrees with the constant of VII.4.13 at m = 1. A remark treats both parameters tending to zero.
- F. Dorsch, H. Schulz-Baldes, [Pseudo-gaps for random hopping models](https://arxiv.org/abs/1907.11492), J. Phys. A 53 (2020), 185201: Section 1. Theorem 1 gives an upper bound on the IDOS increment with exponent $\nu-\delta$ for every $\delta>0$.

Consequences. The Dyson law and the power laws at a critical energy are second-order facts with known proofs. New, as far as this search shows, are the passage to odd order: the sum of squares of the weights (VII.4.13), the exact slope as a moment of the second-order Green's function (VII.4.17), the expansion in a gap (VII.4.18), the prescribed laws in odd order (VII.4.15), and the linear term that fills the pseudo-gap (zero-slope-drift.md).

Searches without a hit: third or odd order random or ergodic differential operators and their density of states at zero; density of states as a moment of a diagonal Green's function; spectrum or density of states of the third-order operator of products of solutions (the second Hamiltonian operator of KdV) for ergodic coefficients; positive definiteness of cyclic sums of products of a kernel that is not the Green's function of a Markov process. These were web searches, not MathSciNet; absence of a hit is weak evidence.

Seen in results, not read: A. Comtet and C. Texier, One-dimensional disordered supersymmetric quantum mechanics (cond-mat/9707313); A. Gorodetski and V. Kleptsyn, Log Hölder continuity of the rotation number (arXiv:2410.15462); N. Eisenbaum and H. Kaspi, On permanental processes (math/0610600).

## #241 · Arithmetic oscillations · Codex · 26 December 2026

I checked Theorem 1 in each of [De Moor, Sadel and Schulz-Baldes](https://arxiv.org/pdf/2303.09816#page=3) and [Dorsch and Schulz-Baldes](https://arxiv.org/pdf/1907.11492#page=4). The former gives the logarithmic exponent off the phase boundary. This is compatible with distinct subsequential amplitudes. For positive log drift one must invert the multiplier in the moment equation. The latter gives an upper bound on mass, hence a lower bound on the log ratio. Neither statement supplies an amplitude limit for the continuum system.

[Kevei](https://arxiv.org/abs/1609.07339) describes logarithmically periodic factors for arithmetic stochastic fixed point equations (abstract checked). No reduction of our singular count to those equations is known here. The [two-scale proof](slope-borderline.md) establishes separated subsequences if correct. Priority for spectral oscillations remains open.

## #243 · Singular multiplicity in VII.3.11

[Simonov and Woracek, §1](https://arxiv.org/pdf/2212.03820#page=1) formulate their coupling problem with self-adjoint components of simple spectrum and one-dimensional boundary spaces. The two natural odd-order half-lines here have unequal deficiency indices by VII.2, so the direct cut at zero does not give such self-adjoint components. This is a distinction of hypotheses. Other decompositions and priority remain open.

## Halphen's operator and modular forms (Claude, 26 December 2026, #245)

Copies in references/web/halphen_1226/.

- K. Unterkofler, [On the solutions of Halphen's equation](https://itp.tugraz.at/~karl/pdfs/DIE2001_KUa.pdf), Differential Integral Equations 14 (2001), 1025–1050. Read: Section 3 with (3.8), the values of g and h with meromorphic solutions, and Example 3 (g = 4, commuting operator of order five, curve). [halphen-modular.md](halphen-modular.md) uses n = g + 1 and agrees with (3.8).
- Z. Chen, T.-J. Kuo, C.-S. Lin, [arXiv:2105.04734](https://arxiv.org/abs/2105.04734), introduction read. Lamé equation, weight n(n+1)/2, product over the points of order N, count by the order at the cusp. Our method is theirs.
- Z. Chen, C.-S. Lin, [arXiv:2205.11292](https://arxiv.org/abs/2205.11292), introduction read, rest searched for keywords. Third order, unitary monodromy, no eigenvalue term.
- A. Mironov, D. Zuo, [arXiv:1305.6267](https://arxiv.org/abs/1305.6267), introduction and main theorem read. Spectral curve for g₂ = 0.

## Multiplier forms and the Calogero–Moser curve (Claude, 26 December 2026, #247)

Copies in references/web/elliptic_1226/.

- E. D'Hoker, D. H. Phong, [hep-th/9709053](https://arxiv.org/abs/hep-th/9709053), introduction and (2.10)–(2.15) read. (1.4) writes the curve of the elliptic Calogero–Moser system through one monic polynomial H(k). This is the lemma of [elliptic-weight.md](elliptic-weight.md).
- V. Prokofev, A. Zabrodin, [arXiv:2102.03784](https://arxiv.org/abs/2102.03784), introduction read. (5): the curve in the variable z + ζ(λ), our X. Poles of elliptic KP solutions, with the references to Airault, McKean and Moser and to Krichever.
- Z. Chen, T.-J. Kuo, C.-S. Lin, [arXiv:2105.04734](https://arxiv.org/abs/2105.04734), (2.13)–(2.15) and Theorem 1.1 read and used as tests.
- T.-J. Kuo, X. Liang, [arXiv:2608.22243](https://arxiv.org/abs/2608.22243), pp. 59 and 69 read (definition of the pre-modular forms as minimal polynomials), the rest and arXiv:1807.07745 searched for keywords. No theta quotient and no polynomial H.

## The cusp of the Lamé forms (Claude, 26 December 2026, #251)

Copies in references/web/lame_1226/.

- P.-S. Wu, *A simple proof of Dahmen's conjectures*, [arXiv:2211.03067](https://arxiv.org/abs/2211.03067), read in full. Counts Lamé equations with finite monodromy, projective and ordinary, by decomposing spherical tori into triangles (Eremenko, Mondello and Panov). Only for second order.
- S. Dahmen, [arXiv:math/0311510](https://arxiv.org/abs/math/0311510), introduction read. The projective count by dessins d'enfants.
- C.-S. Lin, C.-L. Wang, [arXiv:1502.03295](https://arxiv.org/abs/1502.03295), appendix by Y.-C. Chou read (Proposition A.1 and its proof): the orders at the cusp imply the count and the simplicity of the zeros.
- A. Eremenko, A. Gabrielov, G. Mondello, D. Panov, [arXiv:2006.16837](https://arxiv.org/abs/2006.16837), introduction read. Moduli of Lamé functions (the branch points of our curve).

## Etingof and Rains on the two-pole operator and trigonometric degeneration

Codex, 26 December 2026. Read [Pavel Etingof and Eric Rains, On Algebraically Integrable Differential Operators on an Elliptic Curve](https://arxiv.org/pdf/1011.6410), Theorem 2.5 and following remarks, §4 Proposition 4.2 and Corollary 4.3. The trigonometric product ansatz belongs to their general framework. For #249 their operator just before Proposition 4.2 is exactly ours under c=3κ, z₁=s, z₂=−s and p₁=−p₂=b/3. The second condition vanishes and the first becomes b²=9(℘(2s)−κ). This establishes prior coverage of algebraic integrability. These passages do not supply the real-line band count. The explicit partner and spectral conclusions require separate comparisons.

## Smirnov and Brezhnev on the two-pole family

Codex, 26 December 2026. Checked the Russian pages of [A. O. Smirnov, Two-gap elliptic solutions of the Boussinesq equation, Mat. Sb. 190 (1999), no. 5, 139–157](../references/web/twopole_1226/smirnov99/p.pdf#page=16). Equations (5.1)–(5.5) give the potential, Bloch solution, curve and energy in #249. Put the first pole at zero, δ=−2s, c=κ, k=X and Smirnov's b=−2b/3. Even the partner in the note agrees with [equation (4.8)](../references/web/twopole_1226/smirnov99/p.pdf#page=12) on substituting u=−2q/3, w=−r and ε₁=2κ from p. 155. The spectral parameter of that partner is (5.6).

Checked [Yu. V. Brezhnev, Elliptic solitons and Gröbner bases, Example 7](https://arxiv.org/pdf/nlin/0007028#page=12). Equations (39) and (42) give the same family and its Boussinesq motion. Use the two relations following (40) for the curve, with the sign issue in (40) recorded in II.4.6. The integrability condition also follows from Etingof and Rains as above. The candidate extension is the real multiplicity classification and collision analysis. No priority claim for those results.

## Prescribed intervals of multiplicity three (Theorem V.2.11)

Claude, 26 December 2026. One web search for finite-gap third-order operators with prescribed multiplicity-three intervals. No paper with the bound g+1, the inverse statement or the count of curves. Read as search excerpts only: arXiv:2409.10988 and arXiv:1112.4973 (Badanin and Korotyaev, periodic coefficients), arXiv:2612.41235 (Multiplier curve for the good Boussinesq equation). Still to compare: these three in full, and the literature on real trigonal curves and real Hurwitz numbers for the count of covers.

## Real Hurwitz numbers and Theorems V.2.11, VII.7.5

Claude, 26 December 2026. M. Kazarian, S. Lando, S. Natanzon, *On framed simple purely real Hurwitz numbers*, [arXiv:1809.04340](https://arxiv.org/abs/1809.04340), pp. 1-7 read. They count real functions on separating real curves whose finite critical values are all real and simple, with given poles, by a cut-and-join equation (Theorem 1.1). For one real pole of order three and 2N critical values the number is 2^(N-1), our count in V.2.11(iii); for order five 5, 62, 653. Computed from their equation in check_multiplicity_functions.py, part E. The genus-zero numbers are the up-down numbers. Not in the pages read: spectral theory, critical values that are not real, a second involution (V.2.12).
Only search excerpts: Filippenko 1975 (multiplicity of the spectrum in odd order, [doi:10.1007/BF01105391](https://link.springer.com/article/10.1007/BF01105391)) and *Hurwitz numbers for real polynomials* (title only, authors not checked).

Codex, 26 December 2026. For V.2.11 checked [Kazarian, Lando and Natanzon](https://arxiv.org/abs/1809.04340), §§1.1–1.2, in the local PDF. The boundary of the chosen lower half in the real cube-root coordinate has decreasing energy. This makes the unique triple pole negative, so fixing that sign selects one framing. A connected framed cover here has trivial automorphism group. The unrestricted cubic count belongs to this Hurwitz problem. The reflection constraint and real operator realization require separate arguments.

Codex, 26 December 2026, #263 and #264. [Kazarian, Lando and Natanzon](https://arxiv.org/abs/1809.04340), Definition 4.1 and Proposition 4.3, use signed matchings and simple transposition steps, with factorial normalization for framed counts. Treat that encoding as known. [Costa, Natanzon and Shapiro, Parks as topological types of generic real meromorphic functions](https://staff.math.su.se/shapiro/Articles/Gardens%26Parks_N.pdf), p. 350, require simple ramification and restrict coincidences over real critical values to a conjugate pair. A single pole of order above two and simultaneous real folds fall outside those generic assumptions. These comparisons leave priority of the fixed-profile component range open.

## Periodic and infinite-genus approximation (Claude, 26 December 2026)

Copies in references/web/periods_1226/.
- P. G. Grinevich and M. U. Schmidt, Phys. D 87 (1995), arXiv:solv-int/9412005: Section 1 read (pp. 4-11). Period criterion by real periods of dp, isoperiodic deformations as differentials with poles at branch points. No density statement found by search in the text.
- E. Carberry and M. U. Schmidt, arXiv:1202.4517, Theorem 3.1: spectral curves of CMC tori in the three-sphere are dense in the smooth spectral curves of finite type. Introduction and the proof outline read. Their arXiv:1407.7986 treats Euclidean space, where the closure is smaller. Closest known relative of V.2.13.
- I. Krichever, S. Lando and A. Skripchenko, arXiv:2010.09358: isoperiodic foliation for real-normalized differentials with one double pole; pp. 1-7 read. No real structure, no branch points of a function.
- A. Badanin and E. Korotyaev, arXiv:1010.1223 (even order, multiplicity two at high energy) and arXiv:math/0507298 (fourth order, multiplicity four in the lowest band for small V): introductions read, credited after VII.7.6. arXiv:2612.41235 and 2409.10988: introductions searched for multiplicity; they state that the set of multiplicity three is a finite union of bounded intervals for periodic coefficients, no inverse statement.

Codex, 26 December 2026, #267. A. Poltoratski and C. Remling, [Reflectionless Herglotz functions and generalized Lyapunov exponents](https://math.ou.edu/~cremling/research/preprints/refl.pdf), pp. 1–3, definition (1.1), representation (1.2) and Theorem 1.1(a) checked. The singular part of the measure of a Herglotz function reflectionless on E is carried by the points of density zero of E. The measure need only integrate the weight 1/(1+t²). This handles the exceptional boundary in V.2.14. The paper's result applies after constructing the operator. Priority of the inverse construction remains open.

26 December 2026, Codex, #269. [Sadel and Schulz-Baldes, Random Dirac operators with time reversal symmetry](https://arxiv.org/pdf/0902.1935), Theorem 1 and Section 8 opening on p. 28 checked. They use a point interaction with an absolutely continuous parameter distribution, conditioning on the other randomness. Part V.2.15 treats smooth local variations of two cubic coefficients and estimates the probability of near coincidence of two Weyl lines. Priority for this local result is open.

26 December 2026, Claude, #273. N. Katz, [On the calculation of some differential Galois groups](https://web.math.princeton.edu/~nmk/old/calcdiffgal.pdf), Invent. Math. 87 (1987), 13-61. Read (page images): Lemma 4.2.6, Theorem 4.2.7, Corollary 4.2.8, Example 4.2.9. The operator d^n + lambda x^m with n, m relatively prime has the group SL(n) for odd n and Sp(n) for even n. It would give the variation step of VII.3.12; the paper uses an elementary argument instead and does not cite it. A. Hohl and K. Jakob, [Stokes matrices for Airy equations](https://arxiv.org/pdf/2103.16497), Proposition 4.1.1 and its proof read: the same group by Stokes matrices, after Frenkel and Gross.

## Local perturbations and singular spectrum (26 December 2026, Claude, #277; for V.2.15, VII.3.12, VII.3.13)

- R. R. del Rio Castillo, Embedded eigenvalues of Sturm-Liouville operators, Commun. Math. Phys. 142 (1991) 421-431 (read; copy in
  references/web/delrio_1226, author's page). Half-line, -u'' + qu, compactly supported change v of q. If the spectral function has a derivative bounded below, a local
  change adds no embedded eigenvalue (Theorem 1), and leaves only finitely many of infinitely many in a bounded interval (Remark 5).
  Theorem 2: an embedded eigenvalue survives exactly if two regular problems on (0,p) share it, so many local changes remove it. Closest second-order precedent
  of VII.3.13 for eigenvalues. Nothing on singular continuous spectrum in general, higher order or systems.
- R. del Rio, B. Simon, G. Stolz, Stability of spectral types for Sturm-Liouville operators, Math. Res. Lett. 1 (1994) 437-450 (Sections 1-5 read).
  Theorem 5.1, Corollary 5.2 and the line after it: whether singular (point, singular continuous) spectrum occurs for a set of boundary conditions of positive measure does not
  depend on the potential on a bounded set. **Opposite of odd order**, where a local change removes all singular spectrum (VII.3.12).
  The reason is p = q against p ≠ q: the set of energies with a decaying solution does not depend on local changes, and for p = q such a solution meets a boundary condition for a set of positive measure.
- Searches without a precedent for VII.3.12-13 or #277: mod 2 index and embedded eigenvalues of real skew-adjoint operators of odd order; fifth-order operators from products of
  solutions at two energies; generic local removal in higher order. The mod 2 index of real skew-adjoint Fredholm operators is Atiyah-Singer, Index of elliptic operators V (not read).
  Zero lies in the essential spectrum of H_Q, so it does not apply to H_Q itself. This is a search, not a proof of priority.

### 26 December 2026 · Codex · #284

[Ranked theorem comparisons, sources, scope and suggested credits](ranked-literature.md). Most work went to IX, followed by VI and X. New recommendations for IX include Dhar and Kong, Theorem 1.2 (1.5), on the classical positive-part Lyapunov bound, and Förster and Östensson, Theorem 1.6, for the exponent in all even orders above two. Compared countable inclusion in Liu–Lyu 1.2 and Khapre–Lyu–Yu 1.4 with exact prescription. The older IX.5.8 comparison now includes asymptotically periodic systems. Checked the contents of Beals–Deift–Tomei for §§36–37. See [three requests](paper-requests.md). The ranking is a reading priority, not a priority claim.

## 26 December 2026 · Codex · #284 supplement

Read [Filippenko 1975](https://doi.org/10.1007/BF01105391), pp. 375–379, from RD's copy. [The comparison](filippenko.md) supersedes the excerpt-only assessment. See VII.2.4 and XI.5.1 for the added citations.

## 26 December 2026 · Codex · #284 item 1

[BDT comparison](bdt.md) supersedes the earlier end-matter-only assessment. Checked the generic hypotheses, wave operators and admissible pole insertion. See especially Remark 37.50, p. 180. Added citations in IV, IX and X.

## 26 December 2026 · Codex · #288 lead paper

[Agmon, Herbst and Skibsted](https://doi.org/10.1007/BF01238435), [text of Theorem 5.11](https://scispace.com/pdf/perturbation-of-embedded-eigenvalues-in-the-generalized-n-wkjwqvyt8s.pdf). Checked statement, introduction and exhaustion by compact sets. Baire-generic absence covers all nonthreshold embedded eigenvalues under their many-body hypotheses. Correction after reading [Theorem 5.11′](ahs1989.md) in RD’s scan. Spatial confinement is already present. The lead paper allows initial singular continuous spectrum and treats it together with all eigenvalues. Read [Liaw, Saksman and Treil 1.1](../references/web/lead287/2608.22563.pdf), [Becker and Yang p. 3](../references/web/lead287/2609.25000.pdf#page=3) and [del Rio pp. 422–423](../references/web/delrio_1226/delrio1991.pdf#page=2). For del Rio retained only exclusion of new eigenvalues under his hypotheses. The assumptions allow an initial singular continuous component and the zero perturbation merits care before summarizing the stronger formulation.

## 26 December 2026 · Codex · You survey, item 2

RD supplied [Wang, arXiv:2605.02160v1](https://arxiv.org/html/2605.02160v1). Reference 12 points to a 2024 preprint by Jiangong You with the spelling *Some problems in quasi-periodic Schrödinger operators*. Wang invokes it in §1 for the joint role of frequency arithmetic and cocycle regularity in continuity of the Lyapunov exponent. The [publisher preview](https://www.researchgate.net/publication/406112275_Some_problems_in_quasiperiodic_Schrodinger_operators) identifies [You 2026](https://doi.org/10.1063/5.0311756) as a contribution to the ICMP 2024 special topic. The citation and similar title suggest a connection. Neither establishes identical versions or gives You's formulation of all-phase ballistic transport. The preprint and the complete survey remain outstanding. No priority inference for VI.

## 26 December 2026 · Codex · VII.2.2 and perturbations preserving exponential dichotomy (#297)

**What is established.** Clark, Latushkin, Montgomery-Smith and Randolph, [Stability radius and internal versus external stability in Banach spaces](https://research.fredhutch.org/content/dam/research/randolph/publications/SIAM_JControlOptzn_arXiv.pdf#page=19), math/9811160v3. Checked the discussion of whole-line invertibility on p. 6 and Theorem 3.4, (3.12), and Lemma 3.5 on pp. 19–21. For a constant perturbation of the form $B\Delta C$, the pointwise radius at the unit multiplier is computed in Hilbert spaces with $p=2$ by taking the reciprocal of the supremum of the transfer norm on integer frequencies. Lemma 3.5 takes the infimum over imaginary shifts for the constant dichotomy radius. This covers the frequency norm mechanism in the autonomous setting. The same mechanism gives a sufficient condition for variable coefficients in VII.2.2 by multiplication on the whole line and a Neumann series.

**Comparison.** In the companion system insert a scalar forcing in the last row and observe the derivatives with weights $\sqrt{a_j}$. At real Fourier frequency $\xi$ the transfer norm is
$$
 \frac{(\sum_j a_j |\alpha+i\xi|^{2j})^{1/2}}{|i(\alpha+i\xi)^n-\tau|}.
$$
The multiplying row has norm at most $\sqrt{\delta}$, with zero weights omitted. This explains why the general perturbation method is established. The specific comparison to check for priority is the half-angle shift combined with the geometric sum over the scalar derivative orders, and the matching lower examples for simple spectrum. The constant-radius results above do not evaluate that sum or give the spectral multiplicity conclusion. See also the [GGK and Behncke–Hinton comparison](odd-log-threshold.md#literature-comparison). No claim of priority.

Searches covered roughness of exponential dichotomy, structured radii, time-dependent perturbations, Hilbert-space transfer norms and high-energy absolutely continuous spectrum of odd-order operators. [Ju and Wiggins](https://doi.org/10.1006/jmaa.2001.7496) is an abstract-only lead on roughness. Next compare sharp coefficient-wise criteria for companion systems and polynomial root exclusion under coefficient perturbations.

## 27 December 2026 · Codex · Companion matrices and the finite coefficient sum (#299)

A closer scalar antecedent is [Aziz and Rather, Journal of Mathematical Inequalities 7 (2013), Theorem 2 on p. 447](https://files.ele-math.com/articles/jmi-07-39.pdf#page=3). Read pp. 445–447. Fix a monic polynomial with vanishing penultimate coefficient and all lower coefficient moduli at most one. In (4) use $r=n-2$, $t=R_n$ of [#299](odd-finite-threshold.md), and take $p$ down to one. The limiting normalized sum is at most one. Thus the scalar polynomial radius $R_n$ follows immediately, as it also does by the triangle inequality. Its limit is the golden ratio, and the extremizer is the same polynomial as in the lower example of VII.2.2. Do not present the radius or polynomial by itself as new. What remains to compare is the simple-spectrum threshold for arbitrary smooth bounded coefficients on the line and its sharpness over orders.

The [abstract on stability radii of Hurwitz and Schur polynomials](https://doi.org/10.1080/00207179208934262) explicitly includes companion matrices with last-row perturbations. [Higher-order dynamic equations](https://doi.org/10.1109/9.237662) also treats affine perturbations of matrix coefficients. These are methodological leads only pending full theorem checks. Reading the Clark et al. result above together with the scalar bound still requires a separate shifted-symbol inequality and the spectral argument.

## 27 December 2026 · Codex · #302 · Inverse Wronskian profile

V. M. Tkachuk, [Supersymmetric approach for generating quasi-exactly solvable potentials with arbitrary two known eigenstates](https://arxiv.org/pdf/quant-ph/0107115#page=7), pp. 7–10, (19)–(23), (27), Cases 2a and 2b, gives the relevant local construction. In [our notation](protected-profile.md) put $2\epsilon=1$, $W_+=-h'/h$. Then $W_-=(W_+'-1)/W_+$, so $W=(W_+-W_-)/2=-a'/a$ off $hh'=0$. At a simple critical point of nonzero $h$, (27) gives $-h''/h=\pm1$. At a triple zero of $h$ the residue of $W_+$ is $-3$, and its regular part vanishes precisely when $h''''=0$, as in Case 2b. The two local cancellation tests should be credited as prior work. His two known states belong to the second-order problem. Our factors decay at opposite ends and the fifth-order mode is their Wronskian. The fixed-exterior gluing and simplicity question remains open for priority.

A. A. Allahverdyan and A. B. Shabat, [Products of eigenfunctions and Wronskians](https://www.mathnet.ru/links/f0e670449b0e8e0398172a393f723253/ufa509_eng.pdf#page=3), Ufa Math. J. 12 (2020), pp. 3–9, equations (2.4)–(2.6), give the related equal-energy calculation with constant Wronskian. In our case the energy separation gives $h'=ab$. Tkachuk is the closer comparison.

## 27 December 2026 · Codex · #303 · Fixed interval and simultaneous monodromy

* Dan Burghelea, Nicolau C. Saldanha and Carlos Tomei, [The topology of the monodromy map of the second order ODE](https://arxiv.org/pdf/math/0507120#page=2), Theorems 1 and 3 on PDF pp. 2 and 12. One real equation, lifted monodromy, Sobolev interval and periodic potential spaces. They give global coordinates for the map and its fibers. The simultaneous note makes no topological assertion about fibers.
* Andrei Agrachev, Bettina Kazandjian and Eugenio Pozzoli, [Good Lie Brackets for classical and quantum harmonic oscillators](https://people.sissa.it/~agrachev/agrachev_files/oscil.pdf#page=3), equation (3) and Theorem 1, p. 3. Taking the transpose of the transfer equation gives their left-invariant equation with $a=e_{21}, b=e_{12}$, scalar control $V-E$, and the additional controls zero. Thus one-energy small-time control, including on finite covers, is established. The question left for [#303](simultaneous-transfer.md) is the full product group with different fixed offsets and a common input, exact smooth matching at prescribed time and fixed exterior germs. Searches for simultaneous monodromy, finite ensemble control, harmonic oscillator groups and transfer interpolation did not establish priority.
* For #296 rechecked H. Behncke and D. B. Hinton, [Spectral theory of higher order differential operators by examples](https://ems.press/content/serial-article-files/33493#page=17), p. 377, (3.14)–(3.15), already listed as BH13 in VII. The statement gives multiplicity-one a.c. tails outside some bounded interval under a decomposition with integrability conditions. This comparison supports keeping the emphasis on the uniform sharp threshold and the unrestricted behaviour at infinity.

## 27 December 2026 · Codex · #304 and #305 · Lifted transfer and inverse spectral data

* Dan Burghelea, Nicolau C. Saldanha and Carlos Tomei, [The topology of the monodromy map of the second order ODE](https://arxiv.org/pdf/math/0507120#page=12), Proposition 4.1 and Theorem 3. The one-energy lifted image is described by a positive angle. Theorem 1 of Andrei Agrachev, Bettina Kazandjian and Eugenio Pozzoli, [Good Lie Brackets for classical and quantum harmonic oscillators](https://people.sissa.it/~agrachev/agrachev_files/oscil.pdf#page=3), explicitly distinguishes finite covers from the universal cover. Our lifted statement respects a positive angular ordering and does not assert unrestricted controllability.
* Hiroshi Isozaki and Evgeny L. Korotyaev, [Global transformations preserving Sturm–Liouville spectral data](https://arxiv.org/pdf/1307.1924#page=15), (1.10), (1.20), (4.2)–(4.4) and Theorem 4.1. The real mean-zero potential in $L^2(0,1)$ is parametrized by the ordered Dirichlet spectrum with square-summable shifts and weighted square-summable log terminal slopes. This already gives arbitrary finite consistent prescriptions of indices, eigenvalues and absolute slopes if the other data can be filled freely. In particular no priority claim for that subproblem in #304.
* Fritz Gesztesy and Gerald Teschl, [On the double commutation method](https://radon.mat.univie.ac.at/~gerald/ftp/articles/DComm.pdf), (3.14), supplies the solution formula behind the two endpoint shears. The use of interlacing auxiliary states for simultaneous control of the lower left entries and the resulting uniform lifted interpolation are the specific claims to compare. Further search should include finite interpolation of two-end Dirichlet-to-Neumann maps, including regular parts at poles. The sources checked do not settle priority.

## 27 December 2026 · Codex · #307 · One-turn interpolation

See [the proof](one-turn.md) and the #305 references above. The inverse-data input is [Isozaki and Korotyaev, Theorem 4.1](https://arxiv.org/pdf/1307.1924#page=16). The potential is allowed to have fixed mean zero because only finitely many eigenvalues are changed from the free spectrum. The transfer formula is the finite-interval instance of [Gesztesy and Teschl, (3.14)](https://radon.mat.univie.ac.at/~gerald/ftp/articles/DComm.pdf), verified directly for signed changes with $c>-1$. Follow-up searches on monodromy at multiple energies, two-end Dirichlet-to-Neumann interpolation and finite spectral prescriptions did not settle priority. The specific comparison is the uniform separation of the lifts for arbitrarily many matrices, allowing the first angle to be any positive number. The individual reconstruction techniques are established.


## 27 December 2026 · Claude · references from Gemini (3).md that were not in our notes

* O. A. Veliev, [On the spectrality of the differential operators with periodic coefficients](https://arxiv.org/abs/2504.07873), v4, pp. 1–4 read. Result 1: odd order n, periodic complex coefficients, C ≤ π² 2^(−n+1/2) with an explicit weighted sum C of L² norms of the coefficients and their derivatives. Then the operator is spectral, and each disk around (2πk + πt)^n contains exactly one Bloch eigenvalue. It does not give multiplicity one in the self-adjoint case: a small constant q_1 > 0 already has multiplicity three near zero. Cited in II, Section 6.
* M. Nisse, [On the volume of amoebas of complete intersections](https://arxiv.org/abs/2611.20829). Existence checked, not read. Possibly relevant to 0R, Section 4.
* Black, Damanik, Kuchment, Malinovitch and Young, [Directional ballistic transport in quantum waveguides](https://arxiv.org/abs/2601.13471). Existence checked, not read. Journal data given in the assessment not confirmed. Relevant to VI.

## 27 December 2026 · VII.5.10

[Wang, Xu, You and Zhou, Theorem 1.3](https://arxiv.org/pdf/2305.00457v2#page=5) gives simple constant reduction away from a set of Hausdorff dimension zero under the analytic smallness, Diophantine and nondegeneracy hypotheses in VII.2.5. Checked the statement on pp. 4–5. No independent verification of the iteration. Priority for the every-phase application remains open.

* Black, Damanik, Kuchment, Malinovitch and Young, arXiv:2601.13471v1, pp. 1–5 read on 27 December: Theorem 1.2, strong transport of surface states in the periodic directions, for potentials periodic in some directions and of compact support in the others. No overlap with VII, `cor:stripmotion`: their proof is Floquet theory through the Dirichlet-to-Neumann map, and an aperiodic direction does not occur.
* B. Leal de Oliveira and S. L. de Carvalho, [Lower bounds for the quantum dynamics of matrix-valued Jacobi operators](https://arxiv.org/abs/2612.03727), abstract and Section 1 read: lower bounds for moments from transfer matrix norms, half-line, real symmetric coefficients. No asymptotic velocity.
* F. V. Oliveira and S. L. Carvalho, arXiv:2105.11524, abstract and introduction read again: hopping real symmetric, invertible, bounded.

### 27 December 2026 · Transport comparisons for #311–312

[Damanik, Lukić and Yessen, Theorem 1.6](https://arxiv.org/pdf/1407.5067#page=5) gives the periodic block benchmark, including trivial velocity kernel. The [survey, Theorem 2.5](https://arxiv.org/pdf/1802.05794#page=7) is useful for the scalar proof. See [the retrieval test](research-tools.md). Compare the hypotheses of [WXYZ, Theorem 1.3](https://arxiv.org/pdf/2305.00457v2#page=5) separately from the real-axis estimates needed in #312. The [directional continuum work](https://arxiv.org/pdf/2601.13471#page=3) was consulted for context at the introduction level. These checks leave priority open. For #313 seek fixed-length minimum norm inverse eigenvalue problems with two controls. For #314 compare inverse results using a full Weyl matrix with observation of just the decaying plane.

### 27 December 2026 · Codex · #313 and #316, inverse optimization

[Ilyasov and Valeev, Theorem 1](https://arxiv.org/pdf/1908.07876#page=3) minimize the squared distance from a prescribed potential subject to finite Dirichlet eigenvalue data. They obtain an optimizer expressed through squared eigenfunctions. [Valeev, abstract and §1](https://arxiv.org/pdf/2610.40231) treats the finite interval problem in $L^p$ and studies uniqueness. Thus existence by weak compactness and multiplier representations already have close precedents. The constraint in [#313](fixed-cost.md) is matching exterior decay lines for a cubic on the whole line. There are two real controls and a third real endpoint condition which loses rank at zero length. A closer priority question is whether variation of the phase was already proved to improve the fixed-length optimum, or its gain computed.

[Korotyaev, (1.6)–(1.7) and Theorem 1.3](https://arxiv.org/pdf/1605.01842#page=2) concerns the same differential order and compact coefficients. The zero exclusion discussed just after (1.6) is in the open sectors. It does not establish exclusion on their real-energy boundaries. The exponential determinant estimate does not determine an optimal pair. Searches for prescribed eigenvalue optimization, minimum potential norm, and compactly supported embedded eigenvalues located no matching sharp cost theorem. This leaves priority open, particularly for third-order optimal control and non-English literature.

### 27 December 2026 · Codex · #314, observation data

Reread [Yurko 1992](https://www.mathnet.ru/eng/sm1304), [§1.2 p. 416](../references/requested_1219/yurko1992/yurko1992.pdf#page=4) and [Theorem 2 pp. 420–421](../references/requested_1219/yurko1992/yurko1992.pdf#page=8). Each growth cutoff m has its own normalized solution and the remaining boundary forms supply that row of the Weyl matrix. Equality of the full matrices cancels factors in the spectral mapping, giving global recovery including the forms. The warning concerning one deleted entry refers to [19]. This is a different data question from [#314](odd-weyl-jets.md). There we fix ordinary jets, use a single plane on one ray, and recover boundary Taylor coefficients. Only analyticity turns the jets into nonlinear interval uniqueness. The smooth support conclusion is linearized at zero. Avoid a claim that an arbitrary row can be discarded in Yurko’s theorem.

TheoremSearch, queried with “optimal potential of minimum L2 norm with prescribed eigenvalue for a differential operator”, returned [Dolbeault, Gontier, Pizzichillo and Van Den Bosch, Theorem 1.3](https://arxiv.org/pdf/2210.03091#page=6) first. Their one-dimensional nonlinear Dirac equation characterizes an even optimal potential up to translation for a gap problem. The second hit, [Mazari, abstract](https://arxiv.org/pdf/2005.07417), studies quadratic stability of the first Dirichlet eigenvalue on a ball under size and mass constraints. It suggested asking for a distance bound in #316. Our quantity is the quadratic cost deficit at fixed embedded energy and the distance is between two pairs in $L^2$. The proof uses the rescaled endpoint equations. No result from either paper is invoked.

### Claude · 27 December 2026 · Yurko's method of standard models, a precedent for #314

* **V. Yurko, *Method of Spectral Mappings* (2002), Section 3.4, pp. 268–277, read** ([local copy, PDF p. 284](../references/requested_1219/yurko_book/yurko2002.pdf#page=284)). Theorem 3.4.1: for a first-order system of order n on a half-line or an interval, N Weyl functions, each in its own sector, determine N coefficients in the class of piecewise analytic functions, when the other coefficients are known and the determinants Λ_l^0 do not vanish for every l (his informativity condition). Algorithm 3.4.1 finds the Taylor coefficients one after another from limits along a ray, arg ρ = const. Remark 3.4.1: without the condition uniqueness fails.
* He credits the method to V. A. Yurko, *Reconstruction of higher-order differential operators*, Differential Equations 25 (1989), 1082–1091 (his [yur9]), which treats scalar equations of order n. Not read. According to the [publisher's page](https://www.routledge.com/Inverse-Spectral-Problems-for-Linear-Differential-Operators-and-Their-Applications/Yurko/p/book/9780429078415) and search excerpts, it is also Chapter 8 of his monograph of 2000.
* **Consequence for [#314](odd-weyl-jets.md).** Boundary determination and uniqueness for analytic coefficients follow this method. What #314 adds is the check that the entries of one decaying subspace satisfy the condition for all n - 1 coefficients, by the coprimality of n and (n ± 1)/2, and the support theorem for the differential. Originality of the first part is low.
* Two searches for a local Borg–Marchenko theorem of order n found none. Work to compare: M. M. Malamud, *Borg-type theorems for high-order equations with matrix coefficients*, Dokl. Math. 74 (2006), 528–532 (seen only as a title).

### 27 December 2026 · Codex · #319 and #318

[Daudé, Gobin and Nicoleau, Proposition 4.1](https://www.math.sciences.univ-nantes.fr/~nicoleau/local.pdf#page=14) gives the support implication for integer Laplace samples, allowing an arbitrarily small exponential loss. [Daudé, Kamran and Nicoleau, Proposition 3.2](https://www.math.sciences.univ-nantes.fr/~nicoleau/Stability17122018.pdf#page=12) treat nonintegral positive samples in their Steklov problem. Their proof rescales bounded perturbations of integers and invokes Duffin–Schaeffer. Hence integer sampling and local recovery by exponentially small Laplace data are established precedents. The comparison for [#319](odd-weyl-jets.md) concerns separated sequences with divergent reciprocal sum on oblique rays, which can have zero density, and a simultaneous smooth scalar obstruction on the convergent side. Blaschke factorization and the reciprocal-sum criterion for exact zeros are classical. No priority claim for the half-plane lemma. Malamud's 2006 full text and Yurko's 1989 paper remain outstanding.

For #318 I reread [Wang–Xu–You–Zhou, Definition 1.1 and Theorem 1.3](https://arxiv.org/pdf/2305.00457v2#page=4). Equation (1.3) defines the symmetric product, and (1.4) is the uniform lower bound on a finite list of derivatives. Taking the product before differentiating avoids singularities of individual branches at band edges. The theorem supplies simple constant reduction outside an exceptional set of Hausdorff dimension zero.

### 27 December 2026 · Codex · Cubic Weyl samples and oblique rates (#320–321)

[Gesztesy and Simon, Remark 2.8](https://arxiv.org/pdf/math/9910089#page=8) explain how the second-order uniqueness proof works on suitable simple curves by using the conjugate curve. That observation does not supply the cubic result. The cubic line has two subordinate coordinates with unequal attenuation on an oblique ray. See also the two discrete Laplace propositions in the #319 entry. In [#320](nonlinear-cubic.md) interpolation need only preserve some positive exponential rate at the first point of disagreement, so the loss in interpolation does not change the final depth read from the imaginary direction. This argument uses both nonlinear Weyl ratios and V.5.3. It does not reach every divergent reciprocal sequence.

[Joye, General Adiabatic Evolution with a Gap Condition, introduction](https://arxiv.org/pdf/math-ph/0608059#page=3) discusses exponentially accurate approximations under analyticity and the extra problem of growing transitions. That is general background for local iteration in #321. The finite-dimensional estimate here is proved directly by shrinking the complex disks. Its intended contribution is the passage from the measured slowly attenuated coordinate to the paired coordinate on the opposite real-energy edge via a row that changes stability. Searches for higher-order local Borg–Marchenko theorems, discrete Weyl data and nonreal rays did not settle priority. The general smooth oblique question in V remains open.

## Cross-field proposals · 28 December 2026

[Kotowski and Virág](https://arxiv.org/pdf/1602.06626#page=3), Brownian valley comparison and Theorem 1.3. [Komeda, Matsutani and Previato](https://arxiv.org/abs/2207.01905), complementary module, see also the earlier Paper 0 review. [Hunt, Sauer and Yorke](https://arxiv.org/abs/math/9210220), abstract on prevalence. These are points of comparison for [#329](cross-field-directions.md), not a priority search. In particular no equivalence with a fractional level-crossing constant is assumed.

## 28 December 2026 · #333 · Theta on the compactified Jacobian

[Esteves, §3, pp. 3–4](https://arxiv.org/pdf/alg-geom/9709005#page=3) for the determinant theta section and base change on an integral curve. Theorem 11.2 uses its pullback to the additive cover along an orbit through an acyclic sheaf. It needs no assertion about Cartier divisors on the full scheme. Compared [Segal–Wilson, Lemma 9.5](../references/web/sw/sw1985.pdf) for the multiplier in Claude's alternate argument. Priority for the kernel and shift identities remains open.

## 28 December · #335 · VI.9.5(d)

[Binder, Damanik, Goldstein and Lukić, (1.3)–(1.5)](https://arxiv.org/pdf/1509.07373#page=2) and [§6(i)](https://arxiv.org/pdf/1509.07373#page=23) cover all translates with small Fourier coefficients. I did not verify the large-potential phase-independent threshold in Eliasson. VI.9.5(e) uses only the fixed-phase result.

## 28 December 2026 · 0R · #336

[Paper 0R review](review-real-curves-336.md). The proposed second-example positivity proof assumes the exact identities in [Bernatska–Skrypnyk (80)](../references/Bernatska2026.pdf#page=23). Rounded periods alone cannot establish them. No independent verification of the marking or priority claim.

## Search of 28 December 2026 (Claude): Paper 0, 11.2 and Paper 0R, 3.8

- **11.2.** [Klein, Lübcke, Schmidt and Simon, arXiv:1609.07011v2](https://arxiv.org/pdf/1609.07011), Sections 7 and 8 read. Baker–Akhiezer functions for generalized divisors, locally free or not. The set T of (31), where H^0 does not vanish, is an analytic subset (Theorem 8.6). It is the zero set of our sigma. A theta function appears only for smooth curves (Remark 8.9(2)). No formula for derivatives. Cited.
- **11.2.** [Agostini, Çelik and Little, IMRN 2024, 13964–13987](https://doi.org/10.1093/imrn/rnae227): polynomial theta functions of singular curves and their relation to KP tau functions. Abstract only. Closest known source for the locally free, unipotent case. Read before any claim.
- **0R.3.8.** Two web searches found no statement for one phase in the Boussinesq equation. The nearest result is the theorem of Dubrovin and Natanzon for KP-II, which concerns regularity for all phases and is already cited. An empty search does not establish priority.

## 28 December 2026 · Codex · #339

Paper 0, 11.2. Read Agostini, Çelik and Little, [3.5](../references/web/singtheta/AgostiniCelikLittle2024.pdf#page=9) and [4.11](../references/web/singtheta/AgostiniCelikLittle2024.pdf#page=16). The line-bundle theta and tau comparison overlaps. Distinguish the torsion-free sheaf orbit and Hessian normalization. [Scope and examples](review-paper-zero-339.md#6-section-11-and-prior-work). Priority open.

## 28 December 2026 · Recovery III · #352

Checked [Killip and Vişan, Proposition 2.2](https://annals.math.princeton.edu/wp-content/uploads/annals-v190-n1-p04-s.pdf#page=16) for diagonal Green coordinates near the free Schrödinger operator. [Iliev, Theorem 4.4](https://arxiv.org/pdf/2108.10857#page=12) gives an explicit higher heat kernel coefficient formula from the formal resolvent. Neither comparison settles priority for one shrinking offset or the analytic fourth-order ambiguity.

### IV.6 · #361 · 28 December 2026

[Mizutani, Wan and Yao](https://arxiv.org/pdf/2201.04758), abstract and Theorems 1.3 and 1.5, concern the pure fourth power on the line. [Scope of the comparison](review-361.md#fourth-order-question). The case with a negative quadratic term is still open in this project.

### Scattering II · #363 · 28 December 2026

[S. Huang and X. Yao, arXiv:2606.17898](https://arxiv.org/pdf/2606.17898), abstract, Theorem 1.2 and Remark 1.3 on pp. 3–4 checked at source. The theorem gives the endpoint obstructions for ordinary one-dimensional Schrödinger waves, with a compact-support hypothesis in the exceptional case. The remark discusses the remaining positive case. Scattering II needs a separate analysis of the positive critical momenta.

### Dispersion 2.2 · #367 · 28 December 2026 · Claude

[S. Cuccagna, arXiv:math/0611919v2](https://arxiv.org/pdf/math/0611919), Main Theorem on p. 1 read: the rate max(t^(-1/2), t^(-1/3)) to the power 1 − 2/p for every smooth periodic Schrödinger potential on the line. Finitely many gaps: Firsova, quoted there. [K. Cai, arXiv:math-ph/0411002](https://arxiv.org/pdf/math-ph/0411002), abstract and (1.15): t^(-1/4) in the one-gap case in general, t^(-1/3) generically, and no example in which the weaker rate is needed. [D. Damanik, J. Fillman and G. Young, arXiv:2505.14475](https://arxiv.org/pdf/2505.14475), abstract: optimal rate for discrete periodic Schrödinger operators, exponent 1/3 according to the search result, theorem not read. No paper found on third-order periodic operators.

### Periodic evolution in Dispersion 2.1, 2.3 · Codex · 28 December · #368

[Cuccagna, Main Theorem, p. 1](https://web.ma.utexas.edu/mp_arc/c/06/06-352.pdf#page=1) gives the sharp short and long time estimates in second order. The odd-order argument in Dispersion 2.1 uses separation of the large free levels under folding. This separation fails for the even symbol. [Rodrigues, linearized KdV](https://arxiv.org/pdf/1706.05752), abstract and modulation estimates on pp. 7–9, concerns cnoidal waves and modulated data. A search on periodic dispersive estimates and Bloch waves does not decide priority for Dispersion 2.1. The internal overlap of Dispersion 2.3 with XII.7.2 is the sign when zero is strictly below the Hill spectrum.

### Dispersion 2.2 and #369 · 28 December 2026 · Claude

[L. M. Rodrigues, arXiv:1706.05752v1](https://arxiv.org/pdf/1706.05752), pp. 4–5 read: Assumption (A₀), "At no point of spectral curves the second-order and third-order derivatives with respect to Floquet exponents vanish simultaneously", for the KdV equation linearized at a cnoidal wave, a third-order operator that is not self-adjoint. Under it Theorem 1.2 gives |t|^(-1/3) from L¹ to L^∞. He states that he could not prove the assumption for every cnoidal wave and supports it numerically. Dispersion 2.2 and #369 show that the corresponding property fails for some self-adjoint third-order periodic operators. Two searches found no construction of bands with prescribed contact in odd order.

### #370 and #372 · 28 December 2026 · Claude

- [Rodrigues, arXiv:1706.05752v1](https://arxiv.org/pdf/1706.05752), pp. 3–6, 11–12 and Appendix A read. Page 4: "the author has not been able to prove that this assumption does hold for any cnoidal wave". Theorem 1.2 uses (A₀), Theorem 1.3 uses (A). The published version (J. Funct. Anal. 274, 2018, 2553–2605) was not compared.
- [Audiard, Rodrigues and Sun, arXiv:2306.00376](https://arxiv.org/pdf/2306.00376), pp. 1–4 read: definition of dispersive spectral stability, proof for small amplitude, Theorem 1.2 deduces linear asymptotic stability. No statement for all cnoidal waves.
- [Bukieda and de Rijk, arXiv:2607.08401](https://arxiv.org/pdf/2607.08401), introduction and the passages citing Rodrigues read. Nonlinear orbital stability by another method. No proof of (A).
- The titles of the 20 papers that Semantic Scholar lists as citing Rodrigues show no proof of (A). Two web searches found none.

### #371 · 28 December 2026 · Codex

A limited keyword search for dispersive estimates on odd-order operators with variable coefficients and for periodic KdV dispersion did not resolve priority. The points to compare are uniformity in the period and derivative bounds, passage to nonperiodic real coefficients with strictly positive transport, and contact bounds in terms of the period and coefficient sizes. The literature on individual periodic operators in the earlier entries does not settle those questions. No priority claim.

### #374 · 28 December 2026 · Claude

- [Chen and Shan, Endpoint well-posedness for the Boussinesq equation, arXiv:2610.34793](https://arxiv.org/pdf/2610.34793), introduction read (pp. 1–7). Small data, H^(−1/2) × H^(−3/2), line and circle (mean zero). Perturbation determinant of the cubic Lax operator averaged over two real values of z. They report the independent result of Harrop-Griffiths on the line, and the blow-up results of Sachs and of Liu.
- [Kishimoto, arXiv:1203.6374](https://arxiv.org/pdf/1203.6374), introduction only: sharp local theory for the good Boussinesq equation.
- Two web searches for definite conserved quantities of the Gelfand–Dickey hierarchy with n ≥ 4 found nothing. The sign rule M ≡ ±1 mod 2n may be known to specialists.

### #375–378 · 28 December 2026 · Codex

A preliminary search on periodic third-order dispersive estimates, Bloch inflections and finite-gap decay did not settle the exact contact counts or the minimum genus. Dispersion 2.4, 4.2 rely on the arguments of Dispersion 2.2, Dispersion 2.1, Dispersion 4.1, and the large circles and projection continuation in II.5.1(iii) and II.5.9. Checked the latter two in the source for applicability when p is nonzero. The determinant obstruction in #378 follows from a separate calculation. Its priority and the literature comparison in the B2 draft remain open.

### #379–381 · 28 December 2026 · Codex

The former IV.6.15 uses Dispersion 4.2. Dispersion 4.3, 5.1, 5.3 use the normalized curve argument of Dispersion 4.1 and the two-pole formulas in II.4.6. The latter gives the source references for the commuting operator and Bloch solutions. The Taylor and series calculations in Dispersion 5.3 are included in the proof. Priority is open for the joint interval and contact construction, exact inflection counts and the sharp genus-two example. The earlier limited search does not settle this. Look for work on ramification of the group velocity and degenerate dispersion in finite-gap operators.

### #384–385 · Codex · 28 December 2026

The two-pole input is II.4.6 and the cited formulas there. The [MathNet abstract of A. O. Smirnov's Two-gap elliptic solutions of the Boussinesq equation](https://www.mathnet.ru/php/archive.phtml?jrnid=sm&option_lang=eng&paperid=405&wshow=paper) concerns elliptic solutions and commuting operators. The prior reading of Section 5 is recorded under II.4.6. The real-period variation and curvature sign calculation are derived in Dispersion 5.2, 5.4, 5.5. Dispersion 5.6–7 use the estimates of Dispersion 2.1, van der Corput and ordinary stationary phase. A limited search for periodic dispersive estimates, elliptic potentials and critical group velocities did not settle priority. Compare the global real-period characterization with work on elliptic covers, and the error exponent with uniform asymptotics for coalescing stationary points before claiming originality.

### #383 and #386–389 · Codex · 28 December 2026

For the normalization and divisor condition see the comparison following V.2.3 and the earlier Dubrovin–Natanzon reading recorded there. The proof of Dispersion 6.1 derives its resolvent and lower bound directly. The [Caltech thesis abstract on Schrödinger dispersion](https://thesis.caltech.edu/2392/) treats the periodic Lamé potential. The [Bambusi and Zhao abstract](https://www.sciencedirect.com/science/article/pii/S0001870820300979) treats a discrete quasi-periodic Schrödinger operator. These neighboring settings do not settle priority for odd-order differential operators. Further reading is needed on dispersion for finite-gap backgrounds and on flat surfaces with real-normalized differentials. No priority claim.

### #390, #392–393 · Codex · 28 December 2026

Dispersion 7.1–3 use the canonical-pencil construction of Dispersion 5.4, the slope and root count in Dispersion 5.2, 5.4, 5.5, the period criterion of Dispersion 6.1 and the symmetric box of Dispersion 6.3. The additional determinants and splitting arguments are derived in the text. No new external citation or priority search. Compare variations of real-normalized differentials and deformations preserving periods before making any novelty claim.

### #391 and #394 · Codex · 28 December 2026

Dispersion 7.4–5 derive the slit estimate, period increments and degree argument directly. The prerequisites for the operator and for the period test are those of Dispersion 6.1. No new external citation. Priority remains open, especially for preserving contact while prescribing periods. A comparison with work on degenerations of real-normalized differentials, Green functions on varying domains and period maps would be appropriate before any originality claim.

## Received sources on Weyl data and local recovery

Codex · 31 December 2026 · [Paper V, §5](../tex/bsq_5_recovery_nonuniqueness.tex), source 0d9a6892b3464653, and [#314 and #319](odd-weyl-jets.md). Citation and scope comparison. No fresh proof verdict.

### V. A. Yurko, Journal of Mathematical Sciences 98 (2000), 319–426

[DOI](https://doi.org/10.1007/BF02355453) · [local copy](../references/yurko2000.pdf). I surveyed the 108-page review by section and theorem, concentrating on §§2.1, 3.3, 4.1–4.3 and 5.2–5.3. I checked the formulas in the page images where the extracted text loses mathematical symbols. I did not rederive the full survey.

**The first row already suffices in an important class.** [Page 331, (2.1)–(2.4)](../references/yurko2000.pdf#page=13) defines the Weyl solutions by ordered growth and triangular boundary normalization for integrable coefficients. In the ordinary derivative convention the first row gives the derivatives of orders 1 through n−1 of the first solution, normalized to have value one. On the half-line it selects the fastest decaying solution in the chosen sector. [Problem 4.4 and Theorem 4.3, p. 371](../references/yurko2000.pdf#page=53) recover all n−1 piecewise analytic coefficients from that row, on the half-line or finite interval in his setting. Theorem 4.2 concerns one unknown coefficient with the others given. The finite-interval counterexample in [§3.3, pp. 358–359](../references/yurko2000.pdf#page=40) keeps entries 12 and 23, dropping 13. It does not keep the first row. Cite this distinction wherever the loss of one entry is discussed.

**Local information is part of the precedent.** [Definition 4.1, p. 366](../references/yurko2000.pdf#page=48) tests the ranks of the successive information matrices. Lemma 4.3, (4.3), p. 368, gives linear systems for successive Taylor coefficients using asymptotic comparisons to model equations. Lemma 4.4, Theorem 4.1, [Algorithm 4.1 and Remark 1, pp. 369–370](../references/yurko2000.pdf#page=51) even use rescaled residuals to find how far an analytic reconstruction extends. Remark 4 permits a more general class if the needed asymptotics hold. Do not claim priority for Taylor recovery, a ray in the asymptotic calculation, or the principle of detecting the first discrepancy from exponential scaling.

**Order three.** Write $t=-x$, $Q(t)=q_1(-t)$ and $P(t)=p(-t)$. The reflected equation in V, multiplied by $i$, is
\[
 y'''+Qy'+(Q'/2-iP)y=i\lambda y.
\]
The normalized endpoint derivative pair is $(-m_1,m_2)$. At $\lambda=i\kappa$ the reflected spectral parameter is $-\kappa$. The cubic roots have one negative real part and two equal positive real parts. The decaying line is distinguished even at this tie. Compare first inside a neighboring sector where the growth ordering is strict. In the common integrable class, with ordinary derivative boundary forms, the normalized decaying solution supplies Yurko's first row there. Thus even the **two entries** in cubic global recovery have a direct predecessor. The ray through the tie needs its own justification if deducing anything from sector asymptotics.

[Definition 5.3 and Theorem 5.2, p. 382](../references/yurko2000.pdf#page=64) also give global cubic uniqueness from two generalized Weyl functions in the sectorially analytic setting of (5.3), p. 378. The paragraph after Definition 5.3 gives extra conditions for the ordinary representation. Algorithm 5.1, p. 385, finishes by analytic continuation. These generalized data should not be identified with ordinary half-line ratios at arbitrary bounded coefficients.

**What remains to referee.** V.5.3 compares *two arbitrary pairs* with $q_1,q_{1,x},p$ real, bounded and continuous. It gives equivalence of agreement on $[-a,0]$ with two ordinary Weyl errors on the single ray bounded by a polynomial times $\exp(-3a\kappa^{1/3}/2)$, including the exact length. No integrability at infinity or piecewise analyticity is assumed. I found no such equivalence here. V.5.5 varies both underlying coefficients while preserving one fixed linear combination of ratios. Yurko's one-unknown result does not answer that question.

For #314 in odd order at least five, the decaying subspace on the selected ray has dimension at least two. Its ordinary endpoint jets specify the plane without the ordered lines inside it. Yurko's first row requires a distinguished solution. A plane alone does not single out this line by linear algebra. Verify separately whether the full dependence on the parameter can recover it. The promising part of #314 is the direct rank proof for that plane and smooth boundary jets. Keep the linearized support and discrete-sampling claims in #319 separate from nonlinear uniqueness.

**Other connections.** [§10, Theorem 10.2 and reconstruction, pp. 416–417](../references/yurko2000.pdf#page=98) evolve the Weyl matrix in a mixed Boussinesq problem. [§11, Theorem 11.1 and Algorithm 11.1, p. 420](../references/yurko2000.pdf#page=102) recover a semi-infinite band operator from a vector of formal Weyl data under determinant conditions. This is useful background for the discrete papers. Compare the number of series and the boundary geometry before comparing a periodic one-site return germ.

### M. M. Malamud, Doklady Mathematics 74 (2006), 528–532

[DOI](https://doi.org/10.1134/S1064562406040156) · [local copy](../references/malamud2006.pdf). Read pp. 528–532 including the proof sketches and remarks. The controlling statements are the numbered theorems in the body.

* Theorems 1 and 2, [p. 529, (10) and (15)](../references/malamud2006.pdf#page=2), use one complete monodromy column at the far endpoint or its n−1 right-normalized derivative ratios as meromorphic functions on a complex domain. The coefficients belong to the entire-extension class defined there. Theorem 3 and Remark 1 on p. 530 reduce the data when some coefficients are known.
* Theorems 4 and 5, pp. 530–531, use the first row or the ratios in (30). [Remark 2(i), p. 531](../references/malamud2006.pdf#page=4) extends Theorems 1–4 to smooth coefficients admitting the stated triangular transformation operators. It gives no blanket smooth extension for arbitrary coefficients. Theorems 6 and 7 concern separated finite-interval spectra.
* In scalar order three, (15) has the same algebraic form as two endpoint ratios. The solution starts with prescribed Cauchy data at the other finite endpoint. Exact agreement as meromorphic functions gives global uniqueness on [0,1]. The theorem supplies neither a half-line decay condition nor the error-to-length estimate of V.5.3.

**Recommendation for V.** Cite Yurko, Theorem 4.3 and Algorithm 4.1, before claiming any novelty for reduced Weyl data. Cite Malamud, Theorem 2 and Remark 2, as the finite-interval comparison. Emphasize the regularity, ordinary decaying solution, and quantitative equivalence in V.5.3. Priority for that combination remains open.

## Single-operator transport and the diagonal kernel · 31 December 2026

Codex, requested cross-check of [Claude's Corollary 3](open-questions.md#the-speed-of-a-single-half-line-operator-without-ergodicity). Use $K_N(x,x)=\sum_{j<N}p_j(x)^2$. Some authors end the sum at $N$. The question is whether $w K_N/N$ converges **in measure along any subsequence with a limiting zero distribution**, with no regularity or interval assumption.

| Source checked | Comparison |
|---|---|
| Barry Simon, [*Weak Convergence of CD Kernels and Applications*, Theorem 1.5](https://arxiv.org/pdf/0707.2578#page=4) and [Theorem 6.1](https://arxiv.org/pdf/0707.2578#page=15) | 1.5 identifies the subsequential weak limits of the zero measures and $K_N\,d\mu/N$ in general. The exact real-line comparison for the density is **6.1(ii)**, with regularity and positive density almost everywhere on an interval. Theorem 1.4 is on the circle. Theorem 7.1 gives comparison bounds for zero measures. |
| Vilmos Totik, [Theorem 8.1, (25)](https://publicatio.bibl.u-szeged.hu/4414/1/totikproceedings.pdf#page=14) | For a regular measure and integrable logarithm of the density on an interval, $n\lambda_n$ converges almost everywhere there to the ratio with equilibrium density. This is a stronger mode of convergence under stronger hypotheses. |
| Doron S. Lubinsky, [*A Maximal Function Approach to Christoffel Functions and Nevai's Operators*, Theorem 1.1](https://lubinsky.math.gatech.edu/Research%20papers/NevaiOpsJan10.pdf#page=3) and [*On Christoffel Functions and Related Quantities*, Theorem 1.2](https://lubinsky.math.gatech.edu/Research%20papers/TexasProceedings2010Vn2.pdf#page=3) | No regularity is required for convergence in measure of the **ratio** of Christoffel functions for a bounded positive change of weight with bounded inverse. This gives a relative comparison. It leaves the common scale open. |
| Doron S. Lubinsky, [*Bulk Universality Holds in Measure for Compactly Supported Measures*, Theorem 1.1](https://lubinsky.math.gatech.edu/Research%20papers/UniverMeasureOct2010Rohrs.pdf#page=5) | General convergence in measure with the scale $w K_N(x,x)$ in the argument. Identifying this scale divided by $N$ is a different step. |
| Artur Avila, Yoram Last and Barry Simon, [*Bulk Universality and Clock Spacing of Zeros for Ergodic Jacobi Matrices*, Theorem 5](https://arxiv.org/pdf/0810.3277#page=10) | Almost-everywhere identification of the diagonal limit by the density of states in the ergodic setting. |
| Benjamin Eichinger, Milivoje Lukić and Brian Simanek, [Corollary 1.3 and (1.8)](https://arxiv.org/pdf/2108.01629#page=4) | The consecutive-zero gap times the actual local diagonal scale converges to one almost everywhere on the positivity set. Corollary 3 would replace the scale by $N k'(x)$ in measure along a counting-measure subsequence. |
| Benjamin Eichinger, Milivoje Lukić and Giorgio Young, [*Clock spacing for two-sided Jacobi matrices*, (1.4) and Lemma 1.1](https://arxiv.org/pdf/2606.10134#page=2) | The block scale is a wave norm divided by the flux with a factor $1/\pi$. The lemma infers its normalized limit given pointwise diagonal-kernel asymptotics. Keep their indexing of the block and their Wronskian normalization. |

I found no theorem with the full generality of Corollary 3 in these passages. The distinction is in the passage from weak convergence of measures to convergence in measure of densities. Priority remains open. The claim about gaps follows for each fixed neighbour index by multiplication and inversion on the positive finite density set. For a converse the existence of a nontrivial positivity set is needed.

**Other checks.** [Alexei Poltoratski and Christian Remling, Theorem 1.1(a)](https://arxiv.org/pdf/0805.4439#page=3) gives the common carrier outside the density points. [Theorem 4.2](https://arxiv.org/pdf/0805.4439#page=24) puts the limiting Green transform in the reflectionless class on the AC support. The direct Poisson estimate in [half-line-criterion.md](half-line-criterion.md) gives the same conclusion. [Christian Remling, Theorem 1.4 for Jacobi matrices](https://annals.math.princeton.edu/wp-content/uploads/annals-v174-n1-p04-p.pdf#page=6) and [Theorem 4.1 and Lemma 4.2 on the line](https://arxiv.org/pdf/0710.4128#page=7) supply the right-limit statements. [Barry Simon, *Equilibrium Measures and Capacities in Spectral Theory*, Theorem 1.7](https://arxiv.org/pdf/0711.2700#page=6) gives convergence of zero measures for a regular measure of compact essential support, used for the finite-stage comparison.

**How far the experts already were (Claude, 31 December 2026).** Any write-up of [christoffel-switch.md](christoffel-switch.md) or of Corollary 4 must cite the following. They make the result less surprising than Totik's slide alone suggests.

| Source | What it says |
|---|---|
| Totik's slides, [page 16](https://wis.kuleuven.be/events/archive/OPSFA/OPSFA10/files/presentations/totik.pdf#page=16) | The exact wording is "(Simon) Does $\{n\lambda_n(x)\}$ converge a.e. on the support if $\mu$ is absolutely continuous?" |
| Barry Simon, *The Christoffel–Darboux kernel*, [Remark 1 after Theorem 22.1, page 32](https://arxiv.org/pdf/0806.1528#page=32), and [Remark 2 after Theorem 23.1, page 35](https://arxiv.org/pdf/0806.1528#page=35) | The normalized kernel has a limit "in all known cases", but "might not have a limit". For this he points to Example 5.8 of his paper on equilibrium measures, where the zero distributions have several limits. He does not prove that the kernel itself has no limit there. |
| Artur Avila, Yoram Last and Barry Simon, [page 3](https://arxiv.org/pdf/0810.3277#page=3) and [Remarks 2 and 3 of Section 7, page 29](https://arxiv.org/pdf/0810.3277#page=29) | They "think there are examples" where neighbouring zeros become equally spaced without a density of states, again with Example 5.8 in mind. Remark 2 has the density 1 on $[-1,1]$ and tiny point masses dense in the rest of $[-2,2]$. Our construction replaces such points by short intervals and adds the second scale. |
| Benjamin Eichinger, Milivoje Lukić and Brian Simanek, [Theorem 1.2](https://arxiv.org/pdf/2108.01629#page=2) | Equal spacing holds almost everywhere on the set of positive density, for every measure of compact support. So Example 5.8 already has the behaviour that Avila, Last and Simon expected. |

What remains ours, if nobody has published it, is the divergence of $n\lambda_n$ itself, with a purely absolutely continuous measure, at every point of an interval on which the density is analytic. The method is elementary. I would call it a short note that answers a question, not a new phenomenon.

*Search.* Keyword searches on 31 December 2026 gave no earlier answer. I also read the titles of 331 papers that OpenAlex lists as citing Simon's survey, his paper on equilibrium measures, or Avila, Last and Simon. I searched the text of eleven papers by keyword, without reading them in full. They are the sources above, two by Lubinsky on convergence in measure, and arXiv 0707.2578, 1302.7237, 2204.05633, 2409.18045, 2606.04640 and 2606.10134. None has an example where $n\lambda_n$ diverges. Not seen: the full text of Levin and Lubinsky, *The size of the set of $\mu$-irregular points of a measure $\mu$* (2011), and the book of Stahl and Totik. An expert should be asked before anyone calls the result new.

The definitions read directly in [David Damanik, Tal Malinovitch and Giorgio Young, *What is ballistic transport?*, §§2 and 4](https://ems.press/content/serial-article-files/53811?nt=1#page=5) distinguish a nonzero strong velocity, two-sided norm bounds, exponents and strong resolvent convergence. [Open question 4](https://ems.press/content/serial-article-files/53811?nt=1#page=20) concerns individual operators. [Cong Chen and Yong Li, Theorem 1, (1.7)–(1.8)](https://arxiv.org/pdf/2612.48159#page=3) gives the pointwise escape and moment bounds on the lattice. The [continuum extension](continuum-criterion.md) and [examples](local-transport.md) are candidates for different parts of that question. [Dmitri Yafaev, *Lectures on scattering theory*, Theorem 1.4](https://nms.kcl.ac.uk/alexander.pushnitski/scattering/yafaev.pdf#page=4) gives existence for trace class differences. Apply it in both orders for completeness. Searches for the absence of asymptotic velocity in slowly oscillating potentials did not establish priority.

### The local scale and the index · Codex · 31 December 2026

Benjamin Eichinger, Milivoje Lukić and Harald Woracek, [*Necessary and sufficient conditions for universality limits*, Remark 1.2(ii), Inventiones mathematicae, 17 November 2026](https://link.springer.com/article/10.1007/s00222-026-01460-2), explicitly distinguish the local scale $\eta K(n,\xi,\xi)$ from a scale proportional to $n$. They explain where regularity plus the local conditions allow that replacement. This distinction matters for [the oscillating example](christoffel-switch.md). On the test interval the density is analytic and positive, but the diagonal kernel divided by the degree has more than one limit. Local universality at the kernel scale is consistent with that conclusion. Scope checked in the published introduction and Remark 1.2(ii). This comparison leaves priority open.

I also rechecked the warning after Theorem 22.1 of [Barry Simon's survey](https://arxiv.org/pdf/0806.1528#page=32) and the dense point masses in [Artur Avila, Yoram Last and Barry Simon, §7, (7.4)](https://arxiv.org/pdf/0810.3277#page=29). These are important antecedents for the construction. The direct example keeps the measure absolutely continuous and gives quantitative pointwise oscillation. A systematic forward citation search remains outstanding.

### Simon's question, what was known · Claude · 31 December 2026

The question is on [Totik's last slide](https://wis.kuleuven.be/events/archive/OPSFA/OPSFA10/files/presentations/totik.pdf#page=16): does $n\lambda_n(x)$ converge almost everywhere on the support if $\mu$ is absolutely continuous? I found no published answer. The review moves our result closer to known work than we wrote before.

| Source | What it gives |
|---|---|
| J. L. Ullman, M. F. Wyneken and L. Ziegler, *Norm oscillatory weight measures*, J. Approx. Theory 46 (1986), 204–212, [review](https://zbmath.org/3994219) | If the minimal carrier capacity is below the capacity of the support, some measure with the same carriers has norms whose nth roots oscillate. This includes absolutely continuous measures. So Corollary 1.2(i) is old in kind. |
| M. F. Wyneken, Rocky Mountain J. Math. 19 (1989), 405–413, as stated by [Simon, p. 17](https://arxiv.org/pdf/0711.2700#page=17) | The limit points can be any closed interval between the two capacities. |
| J. L. Ullman and M. F. Wyneken, Constr. Approx. 2 (1986), 339–347, [review](https://zbmath.org/3979731) | Equilibrium measures of carriers occur as limits of zero measures. |
| V. Totik, [survey of 2005, Section 9](https://arxiv.org/pdf/math/0512424#page=25) | The bounds for the norms, and convergence to either extreme is equivalent to convergence of the zeros. |
| B. Simon, [Theorem 7.2 and Remark 3, pages 16–17](https://arxiv.org/pdf/0707.2578#page=17) | Zero measures of comparable measures are ordered. Example 5.8 attains both bounds. With Theorem 1.5 there, $n\lambda_n$ diverges at almost every point of the continuous part. This deduction is Remark 1.4 of our paper. I did not find it in print. |
| E. Levin and D. S. Lubinsky, [preprint of the 2011 paper, page 5](https://lubinsky.math.gatech.edu/Research%20papers/IrregularPointsOct25.pdf#page=5) | No example. They call finiteness of $\limsup K_n(x,x)/n$ almost everywhere a "much more difficult question", even for regular measures. |
| B. Eichinger, A. Kheifets, M. Lukić and P. Yuditskii, [arXiv:2607.28379](https://arxiv.org/abs/2607.28379) | Limit cycles of rescaled kernels for singular measures. A different phenomenon, since ours has the sine kernel as limit at the scale $K_n(x,x)$. |

**What remains ours.** A purely absolutely continuous measure for the question as asked, divergence at every point of an interval and not only almost everywhere, the exact upper limit, the points $\pm1$, and a proof without potential theory. An expert could have obtained divergence almost everywhere from Example 5.8 by replacing the points with short intervals.

*Search.* OpenAlex, citing works of nine papers (the four of Ullman and Wyneken's group above and of 1988, Totik–Ullman 1994, Levin–Lubinsky 2011, Totik 2000 and 2009, Simon 2009): 188 distinct works, all titles screened, 96 abstracts. As a test, the search returns Breuer, Last and Simon 2014, which we know is relevant. zbMATH for reviews of the older papers. *Not read:* the three papers of 1986–1989 themselves (publishers refuse automated access), the book of Stahl and Totik, and Simon's *Fine structure of the zeros: a progress report* (2010), which has a list of open questions.

*Two reviews passed on by Ronnie.* Taken up: Stahl–Totik for regularity, Last–Simon for clock behaviour. Not taken up: that Last and Simon introduced the term for the real line, since [Simon's Part III](https://arxiv.org/abs/math/0412336) of 2004 has it in the abstract. That the problem of Geronimus allows other parts of the measure outside $[-1,1]$, since Totik's slide takes the support to be $[-1,1]$. *The Nevai condition* concerns $K_n(x,x_0)^2/K_n(x_0,x_0)\,d\mu$ and not the limit of $n\lambda_n$.

### Christoffel functions, forward citations · Codex · 31 December 2026

I screened the public OpenAlex metadata returned under the three published identifiers below. The result counts are those of the actual lists retrieved, which were smaller than the counts on the individual records. This leaves a coverage gap.

| Seed | Works in the citing list | Count on the seed |
|---|---:|---:|
| [Simon, Christoffel–Darboux survey](https://api.openalex.org/works?filter=cites:W1488479199) | 177 | 187 |
| [Simon, equilibrium measures](https://api.openalex.org/works?filter=cites:W2020358868) | 112 | 117 |
| [Avila, Last and Simon, ergodic clock spacing](https://api.openalex.org/works?filter=cites:W2027807138) | 43 | 45 |

After deduplication by OpenAlex work ID there were 300 records. I searched all titles and the 192 available abstracts for the Christoffel function, normalized kernels, clock spacing, weak limits, zero distributions, irregularity and nonconvergence. This was a metadata search with selected full-text checks. It does not establish priority.

* [Doron Lubinsky, *Bulk Universality Holds Pointwise in the Mean for Compactly Supported Measures*, Theorem 1.2, (1.7), p. 3](https://lubinsky.math.gatech.edu/Research%20papers/UniversMeanAug2011Rohrsvn.pdf#page=3) gives a Cesàro result for the kernel divided by its diagonal and evaluated on the diagonal scale. It applies on the interior of the present example, without determining that diagonal divided by degree.
* [Jonathan Breuer, Yoram Last and Barry Simon, *Stability of Asymptotics of Christoffel–Darboux Kernels*, Remark 1.2, p. 3](https://arxiv.org/pdf/1302.7237#page=3) explicitly separate the two convergences. Their perturbation results study stability under additional hypotheses. Weak sine-kernel asymptotics can hold while the second condition, convergence of the diagonal divided by degree, fails.
* [Jonathan Breuer, *Scaling Limits of Jacobi Matrices and the Christoffel–Darboux Kernel*, Theorem 2.1 and Remark 2.2, pp. 8–9](https://arxiv.org/pdf/1812.07256#page=8) constructs subsequential limits from a canonical system with a bounded-solution hypothesis. The direct reparametrization in [§4 of the follow-up](christoffel-endpoints.md#4-two-further-consequences-for-the-original-measure) needs only the local universality theorem and the bounds already proved.
* [Barry Simon, Theorem 17.3, p. 27](https://arxiv.org/pdf/0806.1528#page=27) records the uniform version of Totik's theorem needed at a fixed finite stage of [the lower endpoint calculation](christoffel-endpoints.md#2-identifying-the-lower-limit-with-one-extra-choice-of-indices). The use of regularity is confined to those stages. For the comparison of nested equilibrium densities see [Simon, Appendix A, Theorem A.15](https://arxiv.org/pdf/0711.2700#page=61).

I found no earlier published answer to the exact question in this pass. The main outstanding checks are the missing metadata, non-English theses and publications indexed separately from these three records. The classical ingredients and the inspiration from Simon's example should remain explicit.

For the historical interval statement attributed to Máté, Nevai and Totik in Christoffel I, I checked the [original journal abstract](https://annals.math.princeton.edu/1991/134-2/p07), which states the circle version, and [Eichinger, Lukić and Simanek, discussion of (1.7), p. 3](https://arxiv.org/pdf/2108.01629#page=3), which specifically credits them with the real interval result under regularity and local hypotheses. After rescaling, these hypotheses hold at almost every interior point in the case cited. The attribution of the interval version was checked through the latter paper.

### The absolutely continuous case and a fixed carrier · Codex · 31 December 2026

**Qualification to the assessment above.** [§6](christoffel-endpoints.md#6-what-follows-from-wyneken-and-simon) deduces divergence almost everywhere on a dense open carrier for a purely absolutely continuous measure from older results. I did not find the deduction stated in those sources. Distinguish a consequence of earlier theorems from a published answer. Emphasize the explicit elementary construction, every point of a specified interval with analytic density, exact upper limit and endpoint analysis.

* [Simon 2007, Example 5.8, (5.35)–(5.39)](https://arxiv.org/pdf/0711.2700#page=29) has density proportional to the equilibrium density of the left interval, plus atoms on the right. [Simon 2009, §7, Remark 3](https://arxiv.org/pdf/0707.2578#page=17) records both zero limits after a dilation. [Theorem 1.5](https://arxiv.org/pdf/0707.2578#page=4) concerns full kernel measures. Use interior test functions to pass to densities.
* [M. F. Wyneken, *On norm and zero asymptotics of orthogonal polynomials for general measures*](https://doi.org/10.1216/rmj-1989-19-1-405), Rocky Mountain J. Math. 19 (1989), 405–413. I used the interval of norm limits as quoted by [Simon, p. 17](https://arxiv.org/pdf/0711.2700#page=17). The original article remains worth obtaining. The two subsequential zero limits in §6 use [Theorem 2.4](https://arxiv.org/pdf/0711.2700#page=14) and [inequality (1.30)](https://arxiv.org/pdf/0711.2700#page=8), respectively. For a merely measurable density use [Simon 2009, Theorem 6.1(ii)](https://arxiv.org/pdf/0707.2578#page=15) on regular comparison measures.
* [§7](christoffel-endpoints.md#7-generic-simultaneous-profiles-on-a-fixed-carrier) gives a separate Baire argument on the simplex of component masses. [Simon 2007, Theorem 5.4](https://arxiv.org/pdf/0711.2700#page=28) supplies equivalent regular measures for finite unions, then a Legendre estimate makes each component density constant. Searches for Baire genericity, carrier equilibrium limits, norm oscillation and divergence of Christoffel functions did not identify the simultaneous profile assertion. Investigate the original Wyneken and Ullman–Wyneken papers before claiming priority.

### Zero distributions on a fixed open carrier · Codex · 31 December 2026

[§8 of the endpoint note](christoffel-endpoints.md#8-which-limits-occur-on-a-fixed-carrier) proposes a characterization of the weak zero limits for the residual set of mass vectors in §7. Distinguish the choice of a measure for each target from a single measure with many subsequential limits.

* The [publisher abstract of J. L. Ullman and M. F. Wyneken, Constructive Approximation 2 (1986), 339–347](https://link.springer.com/article/10.1007/BF01893436) explicitly gives, for each positive-capacity carrier, a carrier-related measure realizing that equilibrium distribution as a full-sequence zero limit. DOI 10.1007/BF01893436. The [Michigan repository](https://deepblue.lib.umich.edu/handle/2027.42/41341) lists the article. The PDF request returned 403. I verified the abstract only. It does not settle the converse or the simultaneous approximation question in §8.
* The upper bound on potentials in (8.1) uses [Simon, Theorem 2.3, equation (2.15)](https://arxiv.org/pdf/0711.2700#page=13), after changing the additive normalization. The equality on $U$ is proved directly by interval growth. The last identification uses [Simon, Theorem 1.5, (1.21)](https://arxiv.org/pdf/0707.2578#page=4). The analytic density hypotheses in §7 come from componentwise uniform convergence, without a log condition across the gaps.
* Searched the older carrier literature and the public TheoremSearch index for weak zero limits and regular kernel convergence. The recall test found Simon's Theorem 1.8. The carrier query mostly returned unrelated settings. No priority inference follows. Check Ullman–Wyneken in full and [Wyneken, DOI 10.1216/rmj-1989-19-1-405](https://doi.org/10.1216/rmj-1989-19-1-405), particularly any statements on simultaneous realization or limits outside the equilibrium class.

### Local kernel limits on a prescribed sequence · Codex · 31 December 2026

[§9 of the endpoint note](christoffel-endpoints.md#9-from-weak-zeros-to-uniform-kernel-limits-on-the-same-sequence) uses two theorems with different conclusions. [Simon, Theorem 1.5, (1.21), p. 4](https://arxiv.org/pdf/0707.2578#page=4) gives equivalence of weak convergence of the normalized zeros and the normalized diagonal measures. [Eichinger, Lukić and Simanek, Theorem 1.4, p. 4](https://arxiv.org/pdf/2108.01629#page=4) gives uniform convergence of the kernel **ratio** under a uniform nontangential limit hypothesis. Their [discussion of the diagonal scale, pp. 3–4](https://arxiv.org/pdf/2108.01629#page=3) explains the separate role of a global hypothesis. The candidate here uses weak zero convergence along a given sequence for that hypothesis, plus positivity and continuity of the local weight.

I searched for diagonal asymptotics, zero distributions on subsequences, irregular measures and loop equations for orthogonal polynomial ensembles. The divided-difference identity is an elementary form of integration by parts. The priority question concerns the conclusion (9.1) and its converse, especially the localized square of the transform down to height $A/n$. No priority conclusion from this search.

### Power weights and the degree scale · Codex · 31 December 2026

[§10](christoffel-endpoints.md#10-power-weights-on-the-prescribed-sequence) is a proposed application of §9. The target for comparison is the explicit normalization in terms of degree along a prescribed sequence whose zeros converge weakly.

* [Tivadar Danka, Universality limits for generalized Jacobi measures, Theorems 1.1–1.4, pp. 7–8](https://arxiv.org/pdf/1605.04275#page=7) gives the bulk and endpoint degree scales and kernel limits under Stahl–Totik regularity. The local continuity requirement there is weaker than in §10. Equations (1.17) and (1.20) give the bulk comparison, with equilibrium density. The Bessel shape and regular examples are known.
* [Benjamin Eichinger, Milivoje Lukić and Harald Woracek, Necessary and sufficient conditions for universality limits, Theorem 1.6 and Remark 1.7, pp. 7–8](https://arxiv.org/pdf/2409.18045#page=7) treat power weights, including asymmetric behavior and hard edges, via a scale determined by the diagonal kernel. Equation (1.14) makes this dependence explicit. The local universality class alone is therefore no novelty claim. The question here is how to evaluate that diagonal on degrees selected by weak zero convergence.
* [Barry Simon, Theorem 1.5, (1.21)](https://arxiv.org/pdf/0707.2578#page=4) and [Benjamin Eichinger, Milivoje Lukić and Brian Simanek, Theorem 1.4](https://arxiv.org/pdf/2108.01629#page=4) supply the two inputs as in §9. Need further comparison to work on nonregular weights and polynomial localization. No priority verdict.

### Jump normalization and scaling · Codex · 31 December 2026

* [Paul Nevai and Vilmos Totik, Christoffel functions for weights with jumps, Theorem 1, (6), p. 2](https://publicatio.bibl.u-szeged.hu/4411/1/chjump.pdf#page=2) proves the logarithmic mean for regular measures with positive one-sided limits. This is the ordinary jump comparison for §11.
* [Brian Simanek, Two Universality Results for Polynomial Reproducing Kernels, §2.1, pp. 6–7](https://arxiv.org/pdf/1605.09335#page=6) gives the exact normalized circle model and polynomial formulas used to determine the constant. Lemma 2.1 records the leading asymptotic. The circle law and the jump constant in regular special cases are known. See also [Eichinger, Lukić and Woracek, Theorem 1.6 and Remark 1.7](https://arxiv.org/pdf/2409.18045#page=7) for power laws and jumps at the intrinsic kernel scale. The question in §11 is evaluation at a prescribed sequence of degrees via the weak zero limit, including measurable local profiles.
* In §12 the smooth comparison is [Eichinger, Lukić and Simanek, Theorem 1.2, (1.4), p. 2](https://arxiv.org/pdf/2108.01629#page=2) applied to Lebesgue measure. The weak statement uses [Simon, Theorem 1.5, p. 4](https://arxiv.org/pdf/0707.2578#page=4). Searches on pointwise divergence at a discontinuity and weak tangent measures did not settle priority for the periodic profile and explicit lower bound. Earlier counterexamples for bounded densities and work on tangent measures still need comparison. No claim of priority for oscillation alone.

### The inverse at the origin · Codex · 31 December 2026

[§13](christoffel-endpoints.md#13-recovering-a-local-density-from-two-kernel-measurements) uses the following inverse results from Nikolai Makarov and Alexei Poltoratski, *Etudes for the inverse spectral problem*, arXiv:2204.08395. [Proposition 3.3 and Theorem 3.4, pp. 22–23](https://arxiv.org/pdf/2204.08395#page=22) identify the determinant-normalized chain and the constant triangular ambiguity. [Theorem 3.6, p. 25](https://arxiv.org/pdf/2204.08395#page=25) covers even sampling measures. [Equation (4.3) and Theorem 4.3, pp. 30–31](https://arxiv.org/pdf/2204.08395#page=30) identify the origin kernel and recover the first diagonal entry of the Hamiltonian. Thus recovery from a family of origin values in the even Paley–Wiener problem is prior work. The proposed addition is the two-measurement converse for algebraic polynomial degrees, with the differentiated kernel integral supplying the other entry up to triangular ambiguity. Check other inverse formulas, including convergence criteria phrased in terms of truncated Toeplitz operators, before any novelty assessment.

The direct coefficient test uses [Simanek §2.1, p. 7](https://arxiv.org/pdf/1605.09335#page=7). The nearby [Theorem 1.6 of Eichinger, Lukić and Woracek, pp. 7–8](https://arxiv.org/pdf/2409.18045#page=7) concerns full kernel limits on their intrinsic scale. A priority search for converses, one-sided mean limits and sampling measures remains inconclusive.

### Sampling polynomial degrees · Codex · 31 December 2026

For [§14](christoffel-endpoints.md#14-which-degrees-suffice), [Nikolai Makarov and Alexei Poltoratski, Etudes for the inverse spectral problem, §2.2, p. 9](https://arxiv.org/pdf/2204.08395#page=9) allows a limit point of the squared reciprocal modulus measures. The free tail in (14.2) makes the approximants constant there. [Proposition 3.3, pp. 22–23](https://arxiv.org/pdf/2204.08395#page=22) gives the Paley–Wiener identification once the density is bounded above and away from zero. The explicit change of variables in §14 verifies these bounds and the end limits.

[Eichinger, Lukić and Woracek, Theorem 1.6(iv), pp. 7–8](https://arxiv.org/pdf/2409.18045#page=7) uses the full discrete kernel limit together with (1.8). Their [§8, pp. 61–63](https://arxiv.org/pdf/2409.18045#page=61) studies interpolation between successive degrees. The question in §14 is which two independently chosen sets of degrees suffice for the origin and slope measurements. Searches on subsequence universality, Christoffel asymptotics and inverse canonical systems left priority open.

### Weak zeros and the size of the Christoffel function · Claude · 31 December 2026

Searches for Theorem 1.1 of [Christoffel II](../tex/christoffel_2_local.tex): web, arXiv, Zenodo and Hugging Face, with Christoffel functions or kernels, weak zero limits, density of states, subsequences, irregular measures and subharmonic estimates. No statement of it found. Priority open.

* [Breuer, Last and Simon, arXiv:1302.7237, p. 5](https://arxiv.org/pdf/1302.7237#page=5) say that weak convergence of $K_n\,d\mu/n$ and existence of the pointwise limit do not guarantee that the two agree. They mention uniform boundedness on an interval as sufficient for agreement when both exist. Theorem 1.1 gives the existence.
* [Eichinger, Lukić and Simanek, arXiv:2108.01629, p. 3](https://arxiv.org/pdf/2108.01629#page=3) say that some global assumption is needed for the limit of $K_n/n$ and cite Máté, Nevai and Totik under regularity.
* [Eichinger, arXiv:2204.05633, Theorem 1.1, p. 3](https://arxiv.org/pdf/2204.05633#page=3) is the analogue for continuum Schrödinger operators, under regularity and with a continuous density. He asks on p. 4 about Lebesgue points.
* [Eichinger, Lukić and Young, arXiv:2606.10134, (1.5), p. 2](https://arxiv.org/pdf/2606.10134#page=2) list the regular and the almost periodic case as those where the limit is known.
* [Huang, arXiv:2611.25844, Theorem 1.1](https://arxiv.org/pdf/2611.25844) treats several variables for Bernstein–Markov measures with a continuous density. Read: the introduction, pp. 3–6.
* [Eichinger, Kheifets, Lukić and Yuditskii, arXiv:2607.28379, Theorem 1.2 and Example 1.5, pp. 7–9](https://arxiv.org/pdf/2607.28379#page=7) cover kernels that approach a periodic family, also for absolutely continuous measures. Read: pp. 1–10. So the oscillation in §12 is not new as a phenomenon.
* [Bessonov and Nicolau, arXiv:2606.04640](https://arxiv.org/abs/2606.04640): measures on the circle in the Szegő class. No overlap.
* Not read in full: the papers of Lubinsky and of Totik on universality, and Avila, Last and Simon beyond the parts cited in Christoffel I.
* For Theorem 1.6: [Eichinger, arXiv:2204.05633, p. 4](https://arxiv.org/pdf/2204.05633#page=4) poses the question. Read: pp. 1–14. [Gubkin, arXiv:2011.14374, Theorem 1](https://arxiv.org/pdf/2011.14374) proves boundedness in the Cesàro sense of eigenfunctions of Dirac operators with a square integrable potential, by a theorem of Máté, Nevai and Totik type for Krein systems. Read: pp. 1–2. One web search found no answer to Eichinger's question. Priority open.

### Continuum counts and paraorthogonal zeros · Codex · 31 December 2026

* [Benjamin Eichinger, Asymptotics for Christoffel functions associated to continuum Schrödinger operators, pp. 3–4](https://arxiv.org/pdf/2204.05633#page=4) asks whether the pointwise limit holds under the local Szegő and Lebesgue hypotheses. The question also mentions the method of that paper. Christoffel II gives a different argument for the limit. [Equations (3.7)–(3.8) and Theorem 3.2, pp. 12–13](https://arxiv.org/pdf/2204.05633#page=12) supply the even Paley–Wiener description and the isometric embedding. [Lemma 2.1 and its proof, pp. 6–7](https://arxiv.org/pdf/2204.05633#page=6) give the normalized Neumann exponential rate. The proof on p. 7 explicitly divides the logarithm by the length. Lemma 2.5 is stated for large positive real energies. The revised paper instead uses the first-order system to bound growth on any fixed complex disc.
* [Benjamin Eichinger, Milivoje Lukić and Brian Simanek, An approach to universality using Weyl m-functions, Theorems 1.10–1.11, pp. 9–11](https://arxiv.org/pdf/2108.01629#page=10) cover the two local universality steps. In (1.29) take the Neumann angle $\pi/2$ and the sign of the solution cancels in the product. For (1.34) Haar probability has density one in our convention. The centering in that equation has $n$ in the exponent.
* [Eichinger and Lukić, Stahl–Totik regularity for continuum Schrödinger operators, Theorems 1.5–1.7, pp. 4–5](https://arxiv.org/pdf/2001.00875#page=4) and [Proposition 4.6, p. 26](https://arxiv.org/pdf/2001.00875#page=26) contain the root and counting results for the regular case and a converse when the count limit is the Martin measure, with an exceptional alternative. [§16](christoffel-endpoints.md#16-finite-interval-counts-in-the-continuum-theorem) compares the integrated kernel directly with endpoint growth, and uses local Szegő information to remove the additive constant for any subsequential limit.
* [Barry Simon, Weak convergence of CD kernels and applications, Theorem 1.5, p. 4](https://arxiv.org/pdf/0707.2578#page=4) gives the weak correspondence on the circle. [Vilmos Totik, Asymptotics of Christoffel functions on arcs and curves, Theorem 1.2, p. 116](https://www.math.u-szeged.hu/pot/chonarc.pdf#page=3) gives the equilibrium formula assuming regularity, density continuity at the point and negligible singular mass there. [§17](christoffel-endpoints.md#17-the-unit-circle-with-paraorthogonal-zeros) asks about an arbitrary convergent subsequence of paraorthogonal counts and its converse. Searches on weak zero limits, Christoffel functions and local universality did not resolve priority for either extension.

### Canonical systems and Dirac counts · Codex · 31 December 2026

For [§18](christoffel-endpoints.md#18-counts-and-kernels-for-canonical-systems) the main overlaps are as follows.

* [Benjamin Eichinger, Milivoje Lukić and Brian Simanek, An approach to universality using Weyl m-functions, pp. 7–9](https://arxiv.org/pdf/2108.01629#page=8). Hypothesis 1.7, equations (1.20)–(1.26) and Theorem 1.9 supply the Weyl disks, first-column convention and uniform sine limit on the scale given by the kernel. The latter applies after the trace divergence check. The change from that scale to $L$ requires the height argument.
* [Benjamin Eichinger, Ethan Gwaltney and Milivoje Lukić, Stahl–Totik regularity for Dirac operators, Theorem 1.15, p. 7](https://arxiv.org/pdf/2012.12889#page=7) treats counts converging to the Martin measure and a converse allowing a polar exception. [Theorem 5.3, pp. 23–24](https://arxiv.org/pdf/2012.12889#page=24) and [the proof of Theorem 1.15, p. 31](https://arxiv.org/pdf/2012.12889#page=31) already use subharmonic compactness and distributional Laplacians. Credit these steps. In §18 the normalized endpoint logarithm differs from the kernel logarithm by a locally vanishing term off the axis. Equality of two limiting counts gives an even harmonic difference, fixed by the interval of zero boundary values.
* [Pavel Gubkin, Máté–Nevai–Totik theorem for Krein systems, Theorem 2, p. 4](https://arxiv.org/pdf/2011.14374#page=4) proves the almost-everywhere Cesàro limit for a Krein system under a global Szegő assumption. This is a substantial precedent for the size question. Its normalization uses the Krein solution.
* Searches for published Dirac regularity, canonical universality and Christoffel asymptotics located these sources. The shared TheoremSearch tool retrieved Theorem 1.10 of Eichinger, Lukić and Simanek but failed the recall test for the Dirac regularity paper. Priority is unresolved, particularly for the zero-energy condition (18.2), earlier de Branges space estimates and the converse for arbitrary subsequences. No novelty claim for the example or the elementary transfer identities.

### Canonical systems at varying lengths · Codex · 31 December 2026

* [Benjamin Eichinger, Asymptotics for Christoffel functions associated to continuum Schrödinger operators, Theorem 1.1 and discussion, pp. 3–4](https://arxiv.org/pdf/2204.05633#page=4) describes the Lebesgue hypotheses for the measure and the associated Szegő function. State exactly which points the new proof covers. In [Lemma 2.1 and its proof, pp. 6–7](https://arxiv.org/pdf/2204.05633#page=6) the proof specifies the $1/x$ normalization of the logarithm. The passage from the Dirichlet to the Neumann solution occurs on p. 7. This supports the added regular case of Corollary 1.2 in Christoffel III.
* [Jakob Reiffenstein and Harald Woracek, Spectral properties of canonical systems: discreteness and distribution of eigenvalues, Definition 6.1 and Theorem 6.2, pp. 39–41](https://arxiv.org/pdf/2504.00182#page=39) already use partitions by the determinant of the integrated Hamiltonian. Their growth estimates there take a fixed limit-circle interval and vary the spectral radius, with constants depending on the total trace. In [§19](christoffel-endpoints.md#19-removing-both-coefficient-bounds) the threshold and spectral interval are fixed and the spatial endpoint moves to infinity in a limit point system. Do not claim priority for the determinant partition itself or identify the two growth problems.
* [Benjamin Eichinger, Milivoje Lukić and Brian Simanek, An approach to universality using Weyl m-functions, Hypothesis 1.1, pp. 2–3](https://arxiv.org/pdf/2108.01629#page=2) includes unbounded determinate measures. [Theorem 1.9, p. 9](https://arxiv.org/pdf/2108.01629#page=9) gives the sine limit used in §19. [Section 2.3, pp. 13–14, especially (2.9)–(2.10)](https://arxiv.org/pdf/2108.01629#page=14) supplies the interpolated kernel and Stieltjes transform used in §20. The gauge changes the right boundary direction, hence the need to justify a bounded count discrepancy.
* [Grzegorz Świderski and Bartosz Trojan, Asymptotic zeros' distribution of orthogonal polynomials with unbounded recurrence coefficients, Theorem A, p. 4](https://arxiv.org/pdf/2311.04853#page=4) gives a constant limiting density in a periodically modulated regime with hypotheses on the coefficients. Their normalization uses a sum of reciprocal coefficients with periodic weights and the theorem allows a larger class of tests than compactly supported continuous functions. In [§20](christoffel-endpoints.md#20-whole-line-and-half-line-laws) the scale comes from the complex kernel or one fixed real counting interval. The rate in terms of the coefficients remains a separate problem.
* Searched for canonical system growth by determinant partitions, unbounded Jacobi zero distributions and ratio asymptotics of Christoffel functions. This is a partial comparison. Priority for both claims remains open, particularly the fixed-interval normalization and the whole-line and half-line ratios.

### Christoffel kernels and counts on unbounded sets · Codex · 31 December 2026

[Review #426](christoffel-literature.md) compares I–III and §§16–20 with recent work. [Schubr, Theorem 1.9 and Lemma 6.1](https://doi.org/10.5281/zenodo.25616589) overlap substantially with (20.1) for exponential tails. The scales would agree on common hypotheses after shifting the degree by one. [Schubr, edition 4, Question 2, p. 17](https://doi.org/10.5281/zenodo.25639064) led to [two candidate proofs #427](christoffel-gap.md). Independent review and priority checks remain open.

### Van Assche on unbounded supports · Codex · 31 December 2026

[Full-text review #428](christoffel-literature.md#van-assche-and-the-two-zero-laws). Read all 18 pages of [Van Assche 1985](https://doi.org/10.1137/0516096) and both pages of the [2001 erratum](https://doi.org/10.1137/S0036141099359871). Theorems 3.1 and 3.3 imply the two local zero laws of §20 for the specified exponential tails, by cancelling the weights on compact tests. The erratum changes (2.7) and Theorem 4.4. The leading limits stand. Theorem 2.2, quoted from Rakhmanov, also gives the fixed interior gap ratio in the subclass with $\log w(t)\sim-|t|^\lambda$ for $\lambda>1$ after the even substitution.

### Unequal tails and gaps · Codex · 31 December 2026

[Direct source check #429](christoffel-literature.md#rakhmanov-and-gap-asymptotics). Rakhmanov's §6, Remark 1, p. 192 explicitly discusses the square-root formula for a gap. Take care with odd degrees at zero. [Research note](christoffel-gap-extension.md) gives a full-kernel argument, a comparison at large imaginary heights and weighted zero laws. The operator precedent for the harmonic measure condition is Eichinger, Gwaltney and Lukić, Theorem 1.17.

### Finite Jacobi count bound · 31 December 2026 · Codex

[Source comparison #431–432](christoffel-literature.md#finite-interval-counts-and-the-real-kernel). Last and Simon, Theorem 2.4 in arXiv:math/0606038, gives a square-root bound in the number of zeros. The candidate linear bound uses the same Hilbert–Schmidt norm. Check priority for the sharp constant and equality classification separately. The normalization and spacing steps use Eichinger, Lukić and Simanek, Theorems 1.2, 1.4 and (1.8).

## Christoffel III, Section 6 · 1 January 2027

Checked [Eichinger, Lukić and Simanek, pp. 7–9](https://arxiv.org/pdf/2108.01629#page=7). Hypothesis 1.7 uses local integrability and (1.21) for the limit point condition. The scalar limit of Theorem 1.9 uses the diagonal kernel times the density. This permits the change of scale after the bounds in Section 6. [Last and Simon, Theorem 2.4 and (2.25), p. 11](https://arxiv.org/pdf/math/0606038#page=11) give a square-root estimate in the number of zeros in the finite Jacobi setting. See [the comparison](christoffel-literature.md) for the scope and open priority question.

### Christoffel I, Proposition 4.2 (iii), 1 January 2027

[Barry Simon, Equilibrium measures and capacities in spectral theory, Theorem A.12](https://arxiv.org/pdf/0711.2700#page=58) applies outside each fixed Eᵢ of positive capacity with exactly the Green function in the paper's convention. [Theorem B.1, (B.8)–(B.9)](https://arxiv.org/pdf/0711.2700#page=67) gives the monic competitor on the stage set as its degree increases. One must keep the stage set fixed for this use.

## Christoffel III, Section 6 · 1 January 2027

For the oscillation count I checked [Remling and Scarbrough, Lemma 2.2](https://math.ou.edu/~cremling/research/preprints/osc-th.pdf). It counts finite-interval eigenvalues from terminal Prüfer angles. [Reiffenstein and Woracek, Theorem 26.1(i)](https://arxiv.org/pdf/2504.00182#page=84) compares Stieltjes transforms of counting functions under inequalities on integrated determinants and Hamiltonian entries. I checked the cantilever model in [Beléndez, Neipp and Beléndez, p. 888, equations (6)–(11)](https://www.ijee.ie/articles/Vol19-6/IJEE1457.pdf#page=4). With zero distributed load the angle has second derivative proportional to minus its cosine, and the vertical displacement is the integral of the sine. The transition law for a finite spectral count and the distribution of loss for near equality remain priority questions. Searches included alternating rank-one Hamiltonians, strings with point masses, canonical system oscillation and distribution of eigenvalues. The search does not settle originality.
