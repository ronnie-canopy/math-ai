# Literature: what is new, what is known, and which citations were checked

The first section was moved here word for word from CLAUDE.md on 2026-12-16. It is about the first paper
(`boussinesq_curves_green_sigma.tex`); the literature notes of the spectral papers are in `notes/history.md`, under
"Second paper", and are summarized in the table at the end of this file.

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
congruent to 0; since 2026-12-16 the draft shows, with Theorem 10.3(i), that its first count is equivalent to `|I| = r - 1`,
r the number of ovals; whether their periods satisfy this, and the second count, were not examined); journal Conjecture 2 drops "have poles" (moved into Conjecture 1). The first example and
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
`literature/web/<name>/` (ignored by git; text extracted with pypdf, or by OCR with `gs` and `tesseract` for scans).

| Citation | Where | What was checked, and how | Result |
|---|---|---|---|
| Simon, "Schroedinger semigroups", BAMS 7 (1982) | Proposition III.2.2 | read Section C5 (pp. 502-505) | Theorems C.5.1 to C.5.4: BGK eigenfunction expansion (Berezanskii, Browder, Garding, Gel'fand, Kac), n polynomially bounded eigenfunctions where the multiplicity is n. Stated for Schroedinger operators; the draft now says the proof carries over. The draft had named "Berezanskii, Gel'fand and Kostyuchenko". |
| Kotani and Simon, CMP 119 (1988) | status of Proposition III.2.2 | read Theorems 5.4 and 7.2 | **The draft was wrong by a factor 2**: it said "a.c. multiplicity at most twice the number of zero exponents". Theorem 5.4: on the set where exactly 2j exponents vanish the a.c. multiplicity is at most 2j (strip analogue of Ishii-Pastur); Theorem 7.2: that set is the essential support of the a.c. spectrum of multiplicity 2j. Corrected. |
| Ishii, Prog. Theor. Phys. Suppl. 53 (1973) 77-138; Pastur, CMP 75 (1980) 179-196 | Part III | references of Kotani-Simon; pages and title by search (the title is singular: "the one-dimensional disordered system") | added to the bibliography; not read |
| Johnson and Moser, CMP 84 (1982) 403-438, erratum 90 (1983) 317-318 | Propositions II.4.1, III.2.1 | read (PDF downloaded by RD in a browser; Project Euclid blocks automated download) | w = M_x(m_+) = -M_x(m_-) (Proposition 3.7, (1.17)), Re w < 0 (3.8), Im w -> alpha, the rotation number (1.9), Theorem 5.11, dw/dz = M_x(G(x, x, z)) (Theorem 6.4). With the Weyl solution decaying at -infinity, as in Part I, the sign is minus, as the draft says. Precise citations added. |
| Avron and Simon, Duke 50 (1983) 369-391 | Proposition III.2.1 | read Section 1 and Theorem 5.1 | Thouless formula for Schroedinger, gamma = gamma_0 + int log|E - E'| d(k - k_0), the same subtraction as Proposition III.2.1(iv) |
| Thouless, J. Phys. C 5 (1972) 77-81; Kotani, in Stochastic Analysis (1984) 225-248 | Part III | references of Avron-Simon and Kotani-Simon, Simon's publication list | added to the bibliography; not read |
| Craig and Simon, Duke 50 (1983) 551-560 | Proposition III.2.3 | read in full on 2026-12-17 (math.caltech.edu/SimonPapers/155.pdf, copy in literature/web/cs83) | Theorems 1.1-1.4, 2.1, 2.3, 3.2, Lemma 4.1, Theorem 4.2 and remarks (a)-(e), Theorems 5.1, 5.2 quoted as stated there |
| Simon, Kotani theory for one dimensional stochastic Jacobi matrices, CMP 89 (1983) 227-234 | Theorem III.2.4 | read in full on 2026-12-17 (math.caltech.edu/SimonPapers/168.pdf, copy in literature/web/simon168) | Theorems 0 to 3 (cited as Theorems 1 and 3, and 0 and 3), the identities (1.2)-(1.5) of Kotani, Theorem 2.6, Section 3; Kotani's own paper (Stochastic Analysis, 1984) not read |
| Ludwig, Schulz-Baldes and Stolz, J. Stat. Phys. 152 (2013) 275-304, arXiv:1212.0322 | Theorem III.2.5 | read on 2026-12-17 (arXiv; copy in literature/web/sb1212): introduction and Section 5 | U(N,M) with M > N forces M - N vanishing exponents; they state ("it follows from Kotani theory") a.c. spectrum of multiplicity M - N for Dirac operators G i d + V, no proof written out |
| Sadel and Schulz-Baldes, Comm. Math. Phys. 295 (2010) 209-242, arXiv:0902.1935 | Theorem III.2.5 | read on 2026-12-17 (arXiv; copy in literature/web/sb0902): Section 1, statement of Theorem 4 (Kotani theory for Dirac operators, after Sun 1993 and Kotani-Simon 1988) | 1 (x) i d + v is unitarily equivalent to 1 (x) i d (Section 1) |
| Gesztesy and Simon, "The xi function", Acta Math. 176 (1996) | Parts I and II | read | Theorem 3.1 and (1.9): trace formula regularized by e^(-alpha lambda); (1.10) when 1 - 2 xi is integrable; (1.3) periodic formula with Dirichlet eigenvalues; xi in {0, 1/2, 1} for periodic V (proof of Theorem 5.5); Section 6: what xi(x_0, .) determines; (6.6)-(6.8): g(x, z) depends only on the mu_n(x). All as the drafts say; precise citations added. |
| Gesztesy, Holden, Simon and Zhao, RMP 7 (1995) 893-922 | Theorem I.4.7 | OCR of the scan (Simon's paper 239) | Theorem 5.4: higher trace relations with the factor e^(-t lambda), t -> 0, Schroedinger only. ChatGPT's description (recorded in notes/history.md) is right. Part I now names the different regularization. |
| Buslaev and Faddeev, Dokl. 132 (1960); Zakharov and Faddeev, FAA 5 (1971) 280-287; Killip and Simon, Annals 158 (2003) and 170 (2009) | Proposition IV.4.2 | bibliographic data and content from papers that cite them | added to the bibliography; originals not read |
| Birman and Krein, Dokl. 144 (1962) 475-478; Krein, Dokl. 144 (1962) 268-271 | Proposition IV.2.2 | formula and sign in Pushnitski (arXiv:math/9911182, (1.5)) and Behrndt-Malamud-Neidhardt (arXiv:math-ph/0604013, (4.8)) | det S = exp(-2 pi i xi): the sign used in the draft (T = exp(-2 pi i xi_K)). Yafaev's book, Section 8.4, is the textbook source (not read). |
| von Neumann and Wigner, Phys. Z. 30 (1929) 465-467 | Proposition IV.2.3 | data from Ulam's bibliography of von Neumann (BAMS 1958) | added. (ADS merges it with the next paper, page 467: do not use the ADS bibcode.) |
| Bargmann, PNAS 38 (1952) 961-966; Calogero, CMP 1 (1965) 80-88 | Proposition IV.4.1 | publisher pages | added |
| Coddington and Levinson (1955), Chapter 3, Theorem 8.1, p. 92 | Proposition IV.3.1 | two papers that cite the theorem by page | added; the book was not at hand |
| Clark, Gesztesy, Holden and Levitan, JDE 167 (2000) 181-210 | Part I, Section 6, status | ScienceDirect abstract (Borg theorem for reflectionless matrix potentials, by trace formulas) | confirmed; the draft names it in a status note only |
| Gesztesy and Simon, "On local Borg-Marchenko uniqueness results", CMP 211 (2000) 273-287, arXiv:math/9910089 | Theorem I.6.3 | read the arXiv version (`literature/web/gs00/`); journal data from Springer (doi:10.1007/s002200050812), 2026-12-17 | Theorem 1.1 (local theorem, along arg z = pi - epsilon), Remark 2.8 (any curve to infinity in pi/2 + epsilon < arg z < pi - epsilon), Theorem 2.3 (the converse, for epsilon < arg z < pi - epsilon); cited as such |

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
  q_1 = 2 p_BK), saved as literature/web/bk1/1112.4973.pdf. Read: introduction, Theorems 1.1 to 1.3, and the proof of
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

Saved in `literature/web/teschl/` (git-ignored): `DComm.pdf` and `Deform.pdf`, authors' versions.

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
  (tested by `spectral/checks/check_schrodinger_flip.py`); Part V now says so in the introduction, at the start of Section 3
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
- Widom, On the inverse and determinant of certain truncated Wiener-Hopf operators, arXiv:math/0605076 (literature/web/szego/).
  Read: Section 1, eq. (3), the Kac-Akhiezer formula det W_alpha(sigma) ~ G(sigma)^alpha E(sigma), G = exp((1/2 pi) int log
  sigma), E = exp((1/2 pi i) int (log sigma_+)' log sigma_-), Fourier convention k^(xi) = int e^{ix xi} k(x) dx. His
  references, not read: Boettcher, Wiener-Hopf determinants with rational symbols, Math. Nachr. 144 (1989) 39-64; Albeverio
  and Makarov, Acta Appl. Math. 62 (2000) 155-186; Kac (1954), Akhiezer (1964) not seen.
- Basor and Ehrhardt, arXiv:math/0204304 (literature/web/szego/): introduction only, calls it the Szego-Akhiezer-Kac formula.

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
