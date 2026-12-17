# CLAUDE.md: Boussinesq curves, Green's functions and sigma functions

Read README.md first. It says what each file is and how to run things.

## What this is

- A draft mathematics paper by Ronnie Dickson (RD), written with Claude in December 2026. It follows up RD's two
  1999 papers with Fritz Gesztesy and Karl Unterkofler on the Boussinesq hierarchy (Math. Nachr. 198, 51-108, and
  Rev. Math. Phys. 11, 823-879, arXiv:solv-int/9809004).
- It is personal work. It has nothing to do with RD's employer or its data. Keep its files out of any work folder.
- The repository is private: https://github.com/ronnie-canopy/boussinesq. Nothing has been posted publicly. On 2026-12-15 RD
  emailed the two PDFs to Lotfi Hermi, now a professor, for a first opinion. They were graduate students together:
  Mark Ashbaugh was Lotfi's PhD supervisor and Fritz Gesztesy was RD's. Lotfi works mostly with Mark Ashbaugh on
  eigenvalue problems for Laplacians, and also with Fritz, so he is not an expert on the novelty question for paper 2
  himself; he has library access to MathSciNet and to paywalled papers. RD decides when anything else is shared.

## Rules for working here

- **Write self-contained text** (RD: "who is their? These comments are not self contained"). Name people and papers
  in full, in the paper, in commit messages and in replies. Not "their conjecture" but "Conjecture 3 of Bernatska and
  Skrypnyk (arXiv:2507.19179)".
- **Do not overstate what is new.** RD asked three times whether the paper is new work or a survey. The list under
  "What is new, and what is known" below is the current answer. Before adding a claim of novelty, read the paper
  that is most likely to contain it. If it cannot be read, say so in the draft's wording.
- **Validate against known results in the literature** (RD, 2026-12-15: "that adds confidence to output"). Where a
  method or formula has a special case that is already published (second-order operators, Lame, free or constant
  coefficients, the examples of other papers), test the code on that case too, and say so in the status note.
- **Every formula in the paper is backed by a script** in `checks/`, or the README says it is not. A new formula
  gets a check before it goes in. Prefer exact rational arithmetic to floating point.
- **The `.tex` file is the source of truth.** On the Mac the PDF is built with LaTeX by `sh tools/build_pdf.sh`, which
  must report no overfull boxes or undefined references (`--no-status` builds a copy of the second paper without
  its status notes, to send). On Windows `tools/build_pdf.ps1` builds it through HTML.
  After a build, look at the pages that changed.
- RD's Mac has LaTeX (TeX Live 2026); the `.tex` compiles cleanly with `latexmk` (first done 2026-12-15). Keep the
  HTML converter in `tools/` working too: it understands only the commands the paper uses, and prints any command it
  did not understand.
- Python: on Windows `C:\venvs\BaseVenv\Scripts\python.exe`; on RD's Mac the uv base environment
  `~/Documents/GitHub/.venv.nosync/bin/python` (it has python-flint for the certified checks). Lint with
  `ruff check --fix`. Never run `ruff format`.
- Papers by other authors that RD saves in this folder are listed in `.gitignore` and are not committed (publishers'
  copyright). Add a new one to `.gitignore` before the next commit.
- Text copied from a PDF can be unreadable when the fonts are encoded oddly. The Russian original of Buchstaber,
  Enolskii and Leykin (2000) was like this: split it into one-page PDFs and read the pages as images.

## Notation of the paper

- `L_3 = d^3 + q_1 d + (1/2) q_1' + q_0`. `P_m` commutes with it, `m = 3n + 1` or `3n + 2`.
- Curve: `F(z, y) = y^3 + S_m(z) y - T_m(z) = 0`. Genus `g = m - 1`. Weights: `z` has 3, `y` has `m`.
- `J` is the matrix of `P_m` on the jets `(psi, psi', psi'')` of solutions of `L_3 psi = z psi`. `F(z, y) = det(y - J)`.
- The gaps are the positive integers that are not of the form `3a + mb`. For a gap `k`, `phi_k` is the monomial of
  weight `2g - 1 - k`, and `du_k = -phi_k dz / F_y`.
- The Green's function on the diagonal is `(F_m y + alpha_m) / F_y`, and `F_m y + alpha_m` is the (1,3) entry of
  `adj(y - J)`.
- `D(x)` is the divisor of zeros of the Baker-Akhiezer function, `D*(x)` that of the adjoint equation.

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

## Open, for RD

- Fritz Gesztesy was RD's PhD supervisor, so RD can write to him directly; no introduction is needed.
- Gerald Teschl was a graduate student at the same time as RD (RD, 2026-12-16), so RD can write to him directly too. He is the
  coauthor of the double commutation paper that Theorem 6.8 of the second paper extends: the natural person to ask
  whether the case of a non-real spectral parameter is known. Nothing has been sent.
- Lotfi Hermi has sent the requested papers (RD, 2026-12-16). On the Mac they are in `literature/` (ignored as a whole by
  `.gitignore`, never committed): `GesztesyHolden1994.pdf` (Rev. Math. Phys. 6), `GesztesyHolden2003_Vol1_book.pdf` (the
  book, Vol. I, 519 pages) and `GesztesyHolden2003_Vol1_excerpt.pdf` (9 pages), `Bernatska2026.pdf` (J. Math. Phys.
  version of Bernatska and Skrypnyk), `Baldwin2008.pdf` (journal version of Baldwin, Eilbeck, Gibbons and Onishi),
  `GrebertGuillotKlopp1997.pdf` (J. Differential Equations version), and
  `MathReviewsGesztesySimonXiFunction69articles.pdf` (MathSciNet: the 69 papers citing Gesztesy and Simon, "The xi
  function"). All have text that `pypdf` extracts (the 1994 paper only a little: probably scanned). Item 1 can start.
  Literature check with these papers, done on 2026-12-16 (Mac): see the notes on Bernatska and Skrypnyk, Baldwin et al.,
  Gesztesy-Holden 1994 and the book, Gesztesy-Holden-Simon-Zhao and Grebert-Guillot-Klopp in this file. The MathSciNet
  file holds full records for only 20 of the 69 citing papers (the most recent, 2014-2026); none is about third-order or
  odd-order operators. Still to obtain: the other 49 records (a second page of the MathSciNet list); Behncke and Hinton
  (Proc. London Math. Soc. 2008); Dubrovin, "Theta functions and non-linear equations" (Russian Math. Surveys 36,
  1981: sufficiency in the theorem of Dubrovin and Natanzon); Cherednik (Funct. Anal. Appl. 12, 1978); Deift, Tomei and Trubowitz
  (Comm. Pure Appl. Math. 35, 1982), and Beals, Deift and Tomei (the inverse scattering book for third-order operators,
  cited by Grebert-Guillot-Klopp as [BDT]); Simon, "Trace Ideals" (theorem numbers); Gesztesy-Holden-Simon-Zhao itself;
  Birnir (1986-87); Johnson and Moser (1982); Gesztesy and Teschl's double commutation paper is already read.
- On 2026-12-15 RD emailed Lotfi Hermi a request for the paywalled papers listed in this file (Gesztesy-Holden RMP
  1994, the J. Math. Phys. version of Bernatska-Skrypnyk, the Gesztesy-Holden book Vol. I, Grebert-Guillot-Klopp,
  the BEGO journal reference) and a MathSciNet search for papers citing Gesztesy-Simon "The xi function" on
  odd-order operators. Waiting for the reply.
- Fritz Gesztesy and Karl Unterkofler have not seen the draft. Karl's conjecture and formula are central to it:
  RD is considering asking him to be a coauthor.
- The `beta` misprint in the 1999 Math. Nachr. paper is confirmed (2026-12-15): the printed factor after (5.15) is
  `(2/3) q1 F G - (z - q0) F^2`, and `checks/check_beta_misprint.py` shows that only the full beta gives an exact
  derivative. The paper is `MN1999_DGUb.pdf` (in `.gitignore`), from Karl Unterkofler's page
  https://itp.tugraz.at/~karl/pdfs/ . That folder also has the 1999 Rev. Math. Phys. paper, the Gelfand-Dickey
  paper (ReMP1994_GRUWb.pdf: matrix traces only, no spectral trace formulas), his Habilitationsschrift, and
  example notes ExamplesL_3P_r.pdf and ExamplesL_4P_5.pdf (commuting pairs with elliptic coefficients and their
  curves: test cases of higher genus, mostly with real q0, so non-self-adjoint).
- Write to Julia Bernatska and Taras Skrypnyk before anything is public: the draft says their Conjecture 3 fails on
  their own first example.
- That counterexample is certified by `checks/check_conjecture3_certified.py` (ball arithmetic). Not certified: the
  identification of their homology basis from five printed digits, and the sigma-theta relation (standard theory).
- Proposition 7.3 is tested for p = 4, m = 5 by `checks/check_anyp.py`, apart from Theorem 2 of Bernatska and Leykin.
- Question 3 of the draft (curves with `g + 1` ovals): answered for every `m` by Proposition 10.2 (see above) and
  `checks/check_m_curves.py`, rewritten on 2026-12-15 with no numerical search (the old hill-climbing search did not
  finish one attempt for `m = 10` in 10 minutes; the new script certifies `m = 10` in 1 s). Exact certificates:
  `m = 4, 5, 7, 8, 10, 11` with `eps = 1/100`, and `m = 13, 14, 16` (`eps = 1e-4, 1e-2, 1e-4`). How small `eps` must be
  (2026-12-15, after the merge): for `0 < eps < eps_0`, the smallest positive root of
  `Delta(eps) = Res_z(-4 S^3 - 27 T^2, 3 T'^2 + S S'^2)`, computed exactly by `check_m_curves.py` (`eps_0 = 1.4651,
  3.7264, 2868.6, 16672, 8.99e7, 8.53e8` for `m = 4, 5, 7, 8, 10, 11`; sharp for `m = 4, 5`). The `eps` used for
  `m = 13, 14, 16` were small only because of the floating-point pre-screen. The construction always gives `s_* < 0` for `m = 3n + 2`.
  Question 3 (`m = 3n + 2` with `s_* = 0`) was answered on 2026-12-16 by Proposition 10.6 (`prop:sstar`, new
  subsection at the end of Section 10, so no number changed): no, at most `3n` compact ovals. Question 3 now asks
  whether `3n` is attained (for `m = 5` only 2 were found, by an exact count and a random search).
  `checks/check_s_star_zero.py`. Literature not searched for this statement. Both PDFs were rebuilt with LaTeX on the Mac on
  2026-12-15, after the two branches were merged (`sh tools/build_pdf.sh` now builds every paper): no overfull
  boxes or undefined references.
- Baldwin, Eilbeck, Gibbons and Onishi: J. Geom. Phys. 58 (2008) 450-467 (confirmed 2026-12-16 from the journal PDF
  sent by Lotfi Hermi; (4.8), (4.14) and Proposition 7.1, which the draft cites, have the same numbers there).
- The earlier short note on the Wronskian formulas is in `Downloads\BC_Wronskian_note`, outside this repository.

## Second paper: spectral theory of H = i L_3 (`boussinesq_spectral_theory.tex`, checks in `spectral/checks/`)

- Answers of two other AIs (ChatGPT and Google AI Mode), pasted by RD on 2026-12-16, to the questions Claude wrote about the
  papers still not read. Used only where Claude checked them against a primary source:
  - Behncke and Hinton: Proc. London Math. Soc. (3) 97 (2008), no. 2, 425-449, doi:10.1112/plms/pdn002 (publisher's page;
    Google gave "96, 425-452", wrong). Abstract: odd order, half-line then line, smooth coefficients **that decay**; spectra of
    self-adjoint extensions; no singular continuous spectrum. So it does not contain Theorem I.4.5 (bounded, no decay). Now
    cited as `BH` in Part I. Full text not read.
  - Dubrovin 1981 (Russian Math. Surveys 36:2, 11-92) is free at people.sissa.it/~dubrovin/Papers/1981/dubrovin_1981_umn.pdf.
    Read pages 51-52: KP1 sufficient conditions (3.1.41)-(3.1.42'), stated without proof; Boussinesq is (3.1.39). Cited in Part II.
  - Gesztesy-Holden-Simon-Zhao: ChatGPT says it read it (via academia.edu) and that the main result is Theorem 5.4, with a
    heat-kernel (Abel) regularization `e^(-t lambda)`, `t -> 0`, Schroedinger only. **Not verified by Claude**; not used in
    the drafts. If confirmed, Part I's comparison with Theorem I.4.6 (tails subtracted) should mention the different regularization.
  - New lead: Charlier and Lenells, arXiv:2003.02777, the "good" Boussinesq equation (real coefficients, two reflection
    coefficients; not the self-adjoint H, which belongs to the "bad" equation). Abstract only; cited in Part II's introduction.
  - From a third AI answer (pasted 2026-12-16), checked by Claude in the arXiv versions:
    - Ostensson and Yafaev, arXiv:1104.5439 (Oper. Theory Adv. Appl. 218, 2012, 541-570), read: for any order N,
      Tr(R - R0) = -Delta'/Delta with Delta the normalized Wronskian (Theorems 4.3 compact support, 6.3 short range), and
      Delta = perturbation determinant when there is no term of order N - 1 (Theorem 6.4). So Proposition II.2.1(ii), (vi)
      (old 5.8) are known. Part II now says so after the proof of II.2.1.
    - Korotyaev, "Resonances of third order differential operators", J. Math. Anal. Appl. 478 (2019) 82-107,
      arXiv:1605.01842, read (first pages, theorems, references): the same H with compactly supported (p, q); the
      Fredholm determinant in k = lambda^(1/3), its continuation, asymptotics and a trace formula (Theorem 1.1), the
      S-matrix as D_-/D_+ (Theorem 1.2), resonances. **His Section 1.1 says H has purely a.c. spectrum and no
      eigenvalues** (citing Caudrey 1980, DTT 1982, Beals 1985, Beals-Deift-Tomei 1988). Proposition II.2.3 (old 5.13)
      contradicts this; `check_embedded.py` was rerun on 2026-12-16 and passes (exact, and D(lam_0) = 0 from the ODE).
      Part II says so politely after Proposition II.2.3. For RD: consider telling Korotyaev before anything is public.
      Web search on 2026-12-16 for papers citing Korotyaev (2019): nearly all of the hits are Korotyaev's own papers on
      resonances of other operators (fourth order arXiv:1703.01784, which does have finitely many simple eigenvalues for
      compact support; Jacobi; energy-dependent; Euler-Bernoulli arXiv:1704.00499). None of them is about eigenvalues of
      the third-order operator. Related and not read: Badanin and Korotyaev arXiv:1903.07411, 2408.01886 and 2409.10988
      (three-point problem, good Boussinesq). Full Google Scholar "cited by" list (20 results, pasted by RD on
      2026-12-16): none is about eigenvalues, scattering or the xi-function of the third-order operator on the line. They
      are Korotyaev's resonance papers (fourth order, Euler-Bernoulli, Dirac, Jacobi, energy-dependent, manifolds), and
      third-order problems on an interval: Bondarenko (Results Math. 2023, inverse problem, coefficients that are
      distributions), Ao and Li (2025, two papers, dissipative), Zhang, Li and Wang (JMAA 2023, regular approximation),
      Zhang, Hao and Wang (Open Math. 2023, self-adjoint domains of odd order), Niikuni (Bull. Iranian Math. Soc. 2026,
      periodic with a delta interaction). Closest in spirit, not read: Badanin and Korotyaev, "Asymptotics of determinants
      of 4-th order operators at zero" (Math. Nachr. 2020), the fourth-order counterpart of n(0) and of the jump of xi_K
      at 0 in Proposition II.2.2. ScienceDirect showed RD's browser only a security check. The journal PDF (from RD, `literature/Korotyaev2019.pdf`) has the same
      text as arXiv: "purely absolutely continuous" in Section 1.1, "H has not eigenvalues" in Section 1.2 (the draft now
      cites 1.2 for it), wave operators "exist and are unitary" in Section 1.3 (also false when there is an eigenvalue).
    - DTT (not read): reportedly six scattering functions (two transmission, two primary and two secondary reflection
      coefficients), Schwartz-class coefficients, transmission coefficients identically one. Their reflection data
      live on the rays where two exponents have equal real parts (non-real lambda), not at real lambda, where Part II
      proves no reflection for the bounded solution; this distinction is Claude's reading, not checked in DTT.
  - Proposition II.2.2(vi) (2026-12-16, RD: "follow your recommendation"): wave operators exist and are complete, S = T(H_0),
    proved from the eigenfunction expansion II.2.2(iv) (Riemann-Lebesgue plus non-stationary phase; all waves move right).
    Test: `check_wave_operators.py` (2 minutes; pseudospectral H on a circle, 6144 points; packets must start far from the
    support and must not wrap: the first versions failed for exactly these reasons). Closes the gap "T is the scattering matrix".
  - Not useful: Chattopadhyay-Sinha "Third order trace formula" (third order of perturbation, not of the operator).
  - Lotfi Hermi: RD sent a short email on 2026-12-16 asking only for the other 49 MathSciNet records (RD: "I do not want to
    burden Lotfi too much"), with the current drafts (Claude suggested the three `--no-status` PDFs; which were attached
    was not confirmed). Waiting for the reply.

- **Split on 2026-12-16** (RD: "perform all your suggestions", after a review of the structure) into Part I
  (`boussinesq_spectral_theory.tex`, 42 pages: Sections 1-4, 5 finite-gap and periodic, 6 Borg, 7 non-self-adjoint,
  8 odd order) and Part II (`boussinesq_spectral_theory_ii.tex`, 41 pages: 2 compact support, 3 one point, 4 double
  commutation and solitons). Cross references are `Theorem~I.\ref{I-thm:ac}` and `II.\ref{II-...}` through `xr-hyper`;
  the build compiles each part twice. **All the notes below use the numbers of the single paper**; the table "Renumbering"
  in README.md maps them (for example old Proposition 6.6 is Proposition II.3.3, old 5.9 is I.5.8).
- Dubrovin and Natanzon (Math. USSR-Izv. 32, 1989; Izv. 52, 1988) was read in full on 2026-12-16 (PDF from RD, in
  `literature/DubrovinNatanzon1988.pdf`). For KP1 (Lax operator self-adjoint after `x -> ix`: the setting of `H`) they
  show: the curve is of dividing type, `D + sigma D` is the zero divisor of a differential with a double pole at
  `P_inf`, positive on the real ovals oriented as the boundary of one half (Section 3, by averaging `psi psi^+ dlam`
  over a period, which gives `dp`), and the smooth real solutions are exactly one component of the real part of the
  Jacobian (by Fay). Sufficiency is Dubrovin 1981 (not read); necessity needs an extra assumption, which holds for
  periodic coefficients. So Proposition II.3.3 (old 6.6) (i)-(iii) are known in substance, and its open question
  (whole components) is answered by them. Part II now says this, after the remark that follows the proof. For KP2 (real `x`, `y`, `t`;
  the setting of paper 1, Section 10): g + 1 ovals and a phase purely imaginary in the oval basis. Normalizations
  checked on 2026-12-16 (`spectral/checks/check_dn_normalization.py`, exact; paragraph after the remark on
  Proposition II.3.3): with `k = lambda^(1/3)`, their `[L^3]_+` after `x -> ix` is `H`, `sigma = tau`, their (3.2) is
  `D* = tau D`, their y-flow is `P_2` in imaginary time; their `Omega` of (3.22) is `-theta` (jets in `-i d`), their
  `Gamma^+ = {Im p < 0}` is `K^+`, and their boundary orientation is opposite to Stokes' (forced by `p ~ k`, (3.8), and
  `Omega ~ dk`, (3.18)); the two signs cancel, so their positivity is exactly Proposition II.3.3(i); paper 1 already
  credited this (from memory), and the citations there are now precise.

- Started 2026-12-15. The first trace formula (Theorem 4.1 until the third session, now Theorem 4.4) and
  Proposition 5.1 (genus one) are tested; see README.
- Third session, 2026-12-15. Section 4 was renumbered. Added with proofs: Lemma 2.3 (Weyl solutions: for
  `Im lambda > 0` and bounded coefficients `dim N_-(lambda) = dim N_+(conj(lambda)) = 1` and
  `G_H = i psi_- conj(chi_+) / B(psi_-, chi_+)`); Lemma 4.1 (exponential Herglotz representation, citing Aronszajn
  and Donoghue 1956/57); Theorem 4.2 (for `|lambda| >= R` the solution space splits by a shifted exponential
  dichotomy with shift `(sqrt3/4)|lambda|^(1/3)`, `G_H(x, x, lambda) = -i [Pi^s]_13` extends continuously to the real
  axis, the expansion of Theorem 6.3 of the first paper holds uniformly on the closed upper half plane, and `a_k` is
  real for even `k`, imaginary for odd `k`); Corollary 4.3 (expansion of `xi` on the real axis; the odd part of
  `xi - xi_0` has only the even powers `|lambda|^(-j/3)`, the even part only the odd ones); Theorem 4.4 (trace
  formula proved, with the term `(2/9)(p'' + q_1 p) y^(-2/3)`, and as a principal value); Lemma 5.3 and
  Proposition 5.4 (`xi = 1/2` in any genus, through a symmetric commuting `Q = i^m P_m` and `B(Qu, v) = B(u, Qv)`).
  Checks: `check_boundary_xi.py`, `check_commuting.py`, `check_reality_flows.py`. Novelty of none of this was
  checked.
- Genus-4 self-adjoint test case, found by solving `[P_5, L_3] = 0` for `q_1 = -s wp`: `s = 24`, `q_0 = 0`,
  `P_5 = d^5 - 40 wp d^3 - 60 wp' d^2 + (40 wp^2 + 38 g2) d + 160 wp wp'`. For order 4 only `s = 3` occurs.
  The search is `spectral/checks/search_elliptic.py`. Whether this potential is in the literature was not checked.
- Fifth session, 2026-12-15 (RD: "do 2 now"): Theorem 4.5, the spectrum at high energy, proved and tested by
  `spectral/checks/check_center.py`. Assumption: only `q_1`, `q_1'`, `p` bounded. With
  `M = max(|q_1|_inf^(1/2), (|q_1'|_inf + |p|_inf)^(1/3))` and `C = 4.45` (explicit since 2026-12-16: the proof
  uses cones, a Lyapunov function, in place of the roughness theorem; `check_constant_c.py`; no zeros of `phi` for
  `|lambda| >= 23.3 M^3`; the best constant is in `[1.385, 4.45]`), for real `|lambda| >= C M^3`:
  - the solutions of `H u = lambda u` are three lines `K^u` (psi), `K^c` (phi), `K^ss` (chi), from two shifted
    exponential dichotomies (shifts `+mu` and `-mu`, `mu = (sqrt3/4)|lambda|^(1/3)`);
  - `B(psi,psi) = B(chi,chi) = B(phi,psi) = B(phi,chi) = 0`, `B(psi,chi) != 0`, `B(phi,phi) < 0`;
  - with `B(phi,phi) = -1`: `|phi(x)|^2 = (1/3)|lambda|^(-2/3) (1 + O(M^2 |lambda|^(-2/3)))` uniformly in `x`;
  - the whole Green's function extends continuously to the real axis: `i psi(x) conj(chi(x')) / B(psi,chi)` for
    `x <= x'`, and `i phi(x) conj(phi(x')) - i chi(x) conj(psi(x')) / B(chi,psi)` for `x >= x'`;
  - `(G(x,x') - conj(G(x',x))) / (2 pi i) = phi(x) conj(phi(x')) / (2 pi)`: a spectral density of rank one;
  - so the spectrum contains `|lambda| > C M^3` and is purely absolutely continuous and of multiplicity one there,
    with the unitary map `f -> f_hat(lambda) = int conj(phi(x, lambda)) f(x) dx` onto `L^2(dlambda / 2 pi)`.
  Novelty was not checked beyond Grebert, Guillot and Klopp (see the literature note below). The proof should work
  for every odd order at high energy (one exponent on the imaginary axis); this was not written.
- Done after the merge (RD: "2 to 4 can be done"): the explicit bound on `eps` in Proposition 10.2(ii) of the
  first paper (paragraph after its proof).
- Second session, 2026-12-15: Lemma 2.1 (self-adjoint on W^{3,2}(R), Kato-Rellich), Lemma 2.2 (Lagrange identity
  `(lam - conj(mu)) u conj(v) = i B(u, v)'`, with `B(u, v) = u'' conj(v) - u' conj(v') + u conj(v'') + q_1 u conj(v)`,
  signature (1, 2)), and Proposition 5.2 (periodic coefficients: Green's function from Floquet solutions and `B`;
  `xi = 1/2` wherever the three multipliers are distinct and of modulus one) were added with proofs and
  `spectral/checks/check_mult3.py`. Proposition 5.1(iv) and (v) are now proved. Novelty of Proposition 5.2 was not
  checked. Which flows keep `q_1` real and `q_0` imaginary (odd `r` in real time, even `r` in imaginary time) is
  checked exactly for `r <= 8` by `spectral/checks/check_reality_flows.py`; the argument for all `r` is in the status
  note of Section 2 and is not written as a proof.
- The fractional powers in the expansion of `log(G_H / G_0)(i y)` come from the non-integrable tails of
  `xi - xi_0`, not from `G_0`: an earlier status note said otherwise and was corrected.
- In the scripts, pick the growing Floquet solution by `argmax(abs(multiplier))`, never by `abs(multiplier) > 1`:
  near the real axis one multiplier is within rounding error of the unit circle.
- Merge, 2026-12-15 (Mac). The branch `update-2026-12-15` (one commit, from a separate session on the Mac) was merged
  into `main` after `update-2026-12-15-b`. Where both branches had a result, the version of `-b` was kept (it is
  more general: Theorem 4.2 and Corollary 4.3 cover all smooth bounded coefficients, Proposition 5.2(iii) has a full
  proof). Added to the second paper from `update-2026-12-15`, in the notation of `-b`, with the numbering of `-b`
  unchanged:
  - Theorem 4.4(iii): a trace formula for `q_1` with an odd kernel,
    `y^(2/3) int (xi - xi_0) (lam/(lam^2 + y^2) - lam/(lam^2 + 64 y^2)) dlam = q_1/4 - (5/96) q_1^2 y^(-2/3) + O(y^(-4/3))`;
    the remainder coefficient was added at the merge and checked in `check_xi_const.py`. So `xi(., x)` determines
    `q_1(x)` and `p(x)` (sentence after Theorem 4.4).
  - Proposition 5.5: for finite-gap coefficients the expansion of Corollary 4.3(iv) converges (Puiseux series).
  - Theorem 5.6 (now Theorem 4.6, for all smooth bounded coefficients; see the next item): trace formulas for all
    moments, for finite-gap coefficients:
    `lim [int_{-R}^{R} lam^j (xi - xi_0) dlam - D_j(R)] = -d_{3j+3}(x)`; `j = 0` is Theorem 4.4(ii), `j = 1` gives
    `-(108 p^2 + 16 q_1^3 + 60 q_1 q_1'' + 45 q_1'^2 + 12 q_1'''') / 324`. In the other branch's notation
    `log(G_H/G_0) = sum b_k z^(-k/3)` with `b_k = i^k d_k`; `check_resolvent_coeffs.py` (WKB) and the recursion of
    `-b` agree on `d_6`, `d_7`.
  - The example with constant coefficients after Proposition 5.2, the Lame reference (Magnus and Winkler) for
    Proposition 5.1(v), and the tests `check_xi_mult3.py`, `check_lame_bands.py`, `check_hill_benchmark.py`,
    `check_xi_boundary.py`, `check_xi_const.py`, `check_resolvent_coeffs.py`, `check_trace_higher.py`.
  Dropped as superseded by `-b`: the other branch's Theorem 4.3 (multiplicity three, now Proposition 5.2(iii)), its
  Theorem 5.1 for algebraic G (now Corollary 4.3 and Proposition 5.5), and its Corollary 4.2(ii) (now Theorem 6.3).
  In the first paper the other branch had certified the oval count of the old construction in ball arithmetic;
  `-b` replaced that construction, and its exact Sturm-sequence count was kept.
- After the merge, 2026-12-15 (Mac; RD: "2 to 4 can be done", with the novelty check left until Lotfi Hermi sends
  papers): Lemma 2.4 (`L_3^* = -L_3`, `P_r^* = (-1)^r P_r` for all `r`, by uniqueness of the monic cube root;
  which flows keep the reality conditions; when `Q = i^m sum c_r P_r` is symmetric); Lemma 2.3(i) with the
  interpolation inequality cited and (iv) (the jets of the Green's function are analytic in `lambda`); the
  continuity of `Pi^s` in Theorem 4.2 written out with the roughness theorem; Theorem 4.6 (higher trace formulas,
  moved from Section 5 and proved for all smooth bounded coefficients, with `j = 2` and `d_9`); new abstract and
  introduction; the status notes can be left out of a build. Numbers of earlier results did not change.
- Paper 2 cites Gesztesy, Holden, Simon and Zhao, Rev. Math. Phys. 7 (1995) 893-922 (higher order trace relations for
  Schroedinger operators) as the analogue of Theorem 4.6. The reference was confirmed on 2026-12-16 from the MathSciNet
  records sent by Lotfi Hermi (MR1348829); the paper itself was not read.
- Karl Unterkofler's elliptic examples (ExamplesL_3P_r.pdf) all have q0 = c wp', real on the real line, and
  rotating to a vertical line does not make i L_3 self-adjoint: they are test cases for the non-self-adjoint case.
- Literature, 2026-12-15: Gesztesy and Holden, Rev. Math. Phys. 6 (1994) 51-95 (read on 2026-12-16 by OCR of the scanned
  copy from Lotfi Hermi: sections on Schroedinger, KdV, NLS, sine-Gordon, Toda; no third-order operators; it has
  higher-order Levinson-type theorems for Schroedinger, now mentioned next to Proposition 5.12). Its
  abstract (via OpenAlex) lists KdV, NLS, sine-Gordon, infinite Toda and the AKNS-ZS class: no third-order
  operators. The Teschl-Unterkofler survey (arXiv:1207.5183) covers only Schroedinger. McKean (1981) and Badanin
  and Korotyaev have trace formulas for Dirichlet-type eigenvalues, not a xi-function. Read in full: Badanin and
  Korotyaev, arXiv:1112.4973 and arXiv:1112.4587 (Russian): spectrum = R, multiplicity 1 or 3, Lyapunov function;
  no Green's function, no xi. Veliev arXiv:2307.14037: Bloch eigenvalues only. From zbMATH summaries (paywalled):
  Gesztesy, Race, Unterkofler and Weikard (1994) and Gesztesy, Race and Weikard (JLMS 1993): Miura and Baecklund
  transformations, no trace formulas.
- Grebert, Guillot and Klopp, "On the spectrum of odd order self-adjoint ordinary differential operators on the real
  line with quasi-periodic coefficients" (J. Differential Equations 135 (1997) 41-65; the journal version is
  paywalled and was not read). Read in full on 2026-12-15 as the preprint mp_arc 97-9, 23 pages:
  https://web.ma.utexas.edu/mp_arc/c/97/97-9.ps.gz (gzipped PostScript; `python -I tools/ps_text.py <file> <out.txt>`
  extracts its text, with many spaces between words missing; do not commit the paper or the extracted text).
  The journal version (PDF from Lotfi Hermi, 2026-12-16) has the same Theorems 1.1 and 1.2.
  Content: operators `D^n + p_(n-2) D^(n-2) + ... + p_0`, `n` odd, `D = -i d/dt`, quasi-periodic coefficients
  analytic in a strip, Diophantine frequencies. Their Theorem 1.1: the spectrum contains `|lambda| >= f(|p|_r)`, `f`
  continuous, increasing, `f(0) = 0`, and is absolutely continuous and simple there. Their Theorem 1.2 (`n = 3`):
  the same where the operator with averaged coefficients has one simple real characteristic root, for small
  oscillating parts. Method: KAM iteration for Floquet solutions, then the Green's function (Dunford and Schwartz)
  and the Titchmarsh-Kodaira theorem; the density is the reciprocal of the Lagrange form of the one bounded
  solution, as in Theorem 4.5(v). They write that the proofs rely on quasi-periodicity and that for general
  potentials "nothing can be said about the perturbation of absolutely continuous spectrum" (an abstract remark on
  Schatten-class perturbations). Theorem 4.5 has their conclusion for `n = 3` at high energy for all bounded
  coefficients; it does not contain their Theorem 1.2.
- Found by a web search on 2026-12-15 and not read: Behncke and Hinton, "Eigenfunctions, deficiency indices and
  spectra of odd-order differential operators", Proc. London Math. Soc. (2008), doi:10.1112/plms/pdn002 as the
  search gave it, not verified (asymptotic integration; read it before any claim that Theorem 4.5 is new); Badanin
  and Korotyaev, "Third order operator with small periodic coefficients", arXiv:1105.3545.
- Other literature notes of 2026-12-15: Fritz's Baylor site (sites.baylor.edu/fritz_gesztesy) has no paper PDFs.
  The trace formulas of the 1999 Math. Nachr. paper (Lemmas 3.3 and 6.5) are algebraic: symmetric functions of the
  Dirichlet and Neumann points as differential polynomials in q0, q1. They are not spectral integrals.

- Session of 2026-12-16 (RD: "start working through them", the list of extensions proposed on 2026-12-15, in order).
  Done: Proposition 5.6 (`prop:res`, new subsection "The spectral resolution at all energies" at the end of Section 5;
  no number changed). Setting of Proposition 5.4 (symmetric `Q` commuting with `H`). Off the finite set `Lambda` of
  real roots of the discriminant of the curve: on `S_1^Q` (one real `eta`, eigenfunction `phi`) the pattern of `B` of
  Theorem 4.5(ii) holds, the Weyl solutions tend to the pair `psi`, `chi` (not to `phi`, because `B(psi_-, psi_-) > 0`),
  the Green's function is given by the formulas of Theorem 4.5(iv), and the density is
  `phi(x) conj(phi(x')) / (2 pi |B(phi, phi)|)`; on `S_3^Q` the density is
  `sum_k psi_k(x) conj(psi_k(x')) / (2 pi |B(psi_k, psi_k)|)`, of rank three. Eigenfunction expansion; spectrum `R`,
  purely a.c. off `Lambda`, multiplicity 1 or 3; eigenvalues only possibly in `Lambda` (none for periodic
  coefficients). A remark says the proof works for periodic coefficients without `Q` (monodromy in place of `J`);
  multiplicity 1 or 3 for periodic `H` is Badanin and Korotyaev's theorem, and the draft says so. Test:
  `spectral/checks/check_spectral_resolution.py` (`check_commuting.py` now has a `__main__` guard so it can be
  imported). The matrix test on a circle converges slowly for a narrow window in the short interval (20.61, 24.67) of
  the genus-4 example (5e-5 at 320 periods, not monotone in the length); the others reach 2e-7 to 1e-6.
  Then (RD: "keep doing as many planned steps as you can") Proposition 5.7 (`prop:avg`, subsection "Averages over a
  period and the Floquet exponent", after 5.6): for period-1 coefficients `<G_H(x, x, lam)> = -w'(lam)`, `w = log rho_-`;
  the averaged spectral measure from `Im w`; `Re w(lam + i0) = 0` exactly on the spectrum of multiplicity three; and
  `w = zeta_+ - sum_k <a_k> zeta_+^(3 - k) / (k - 3)`, written out through `zeta^-5`
  (`<a_8> = -(5/81)<q_1^3> - (5/9)<p^2> + (5/108)<q_1'^2>`). The constant is fixed by the diagonalization in the proof
  of Theorem 4.2. Test: `spectral/checks/check_floquet_average.py`. The Schroedinger counterpart is classical (Johnson
  and Moser, cited from memory); the literature for third order was not searched; the average of `xi` (as opposed to
  that of `G_H`) is not treated; the Lyapunov function of Badanin and Korotyaev was not compared with `w`.
  Item 4 (j = 2 with p not constant): `spectral/checks/check_trace_nonconstant.py`, genus-one example of Proposition
  5.4 with `xi` in closed form from the eigenvectors of `J`; j = 0, 1, 2 hold to 4e-11 (status note of Theorem 4.6).
  Item 3 (odd order): new Section 8 (`sec:odd`, after Section 7, before the final literature note), Lemma 8.1
  (`lem:odd`: self-adjointness, the Lagrange form `B = B_0 + E` with `B_0` antidiagonal `(-1)^b`, signature
  `(k+1, k)` for even `k` and `(k, k+1)` for odd `k`, Weyl spaces of dimensions `p_+`, `p_-` by the Green's
  functions of `delta^(m)`, the Green's function by projectors) and Theorem 8.2 (`thm:odd`: Theorem 4.5 for order
  `n = 2k + 1`, `mu = (1/2) sin(pi/n) |lambda|^(1/n)`, `sign B(phi, phi) = (-1)^k`, `|phi|^2 ~ |lambda|^(-(n-1)/n)/n`; for
  `k` even the bounded solution is a limit of `N_-`). Test: `spectral/checks/check_odd_order.py` (n = 3 and 5). The
  expansion of `G_H` and the trace formulas were not carried over to higher order.
- Session of 2026-12-16 on the Windows PC (RD: "Do 2 and 4" of the list Claude gave after the pull: run the incoming
  checks on Windows, and work on the mathematics still open; the literature check waits for Lotfi Hermi's reply).
  Nothing of this session was committed when this note was written.
  - All 18 check scripts that arrived or changed with the pull pass on Windows (16 in `spectral/checks`, and
    `checks/check_s_star_zero.py`, `checks/check_m_curves.py`). The two in `checks/` import `flint`: python-flint
    0.9.0 was installed in `C:\venvs\BaseVenv` for them (`uv pip install --python ... python-flint==0.9.0`).
    `check_trace_nonconstant.py` takes 16 minutes on this PC.
  - The HTML converter handles the second paper (no unknown commands, 0 MathJax errors). Both PDFs were
    rebuilt with LaTeX on the Mac on 2026-12-16 after the pull (`cbbdad5`): no problems reported.
  - Proposition 5.8 (`prop:scat`, subsection "Coefficients with compact support" at the end of Section 5; no number
    changed; Section 5 is now titled "Finite-gap, periodic and compactly supported coefficients"). `psi = e^(zeta x)`
    for `x <= -a`, and `D(lambda)` is the coefficient of `e^(zeta x)` in `psi` for `x >= a`. (i) `B(psi, chi) =
    3 zeta^2 D`, `D` analytic without zeros in the upper half plane. (ii) `int (G_H(x, x, lam) - G_0) dx = -D'/D`.
    (iii) At high energy the bounded solution is `e^(ikx)` on the left and `T e^(ikx)` on the right up to decaying
    terms, `T = conj(D)/D`, `|T| = 1` (proof: the Wronskian determinant of `psi`, `phi`, `chi` is constant).
    (iv) Time delay: `int (|phi|^2 - (1/3)|lam|^(-2/3)) dx = d(arg T)/d lam` for `B(phi, phi) = -1`.
    (v) `log D = -sum_{k>=4} A_k zeta_+^(3-k)/(k-3)`, `A_k = int a_k dx`. Test: `check_scattering.py`.
    The `A_k` are constants of motion and `-5 A_8` is a multiple of the Boussinesq Hamiltonian
    `int (q_0^2 + q_1'^2/12 - q_1^3/9)`. **Correction:** item 12 of the list below used to say that the trace
    formulas integrated over `x` should give the conserved quantities. That is false: `int d_6 dx` is not conserved
    (exact check, part D of the script); the conserved quantities are the coefficients of `log D`, that is, of the
    integral of `G_H`, not of `log G_H`. Not compared with Deift, Tomei and Trubowitz (not read). The names
    perturbation determinant, spectral shift function and Birman-Krein formula are used as analogies only.
  - Remark "Is there a reflectionless class?" (after Proposition 5.8): item 10 is settled in the negative as it was
    posed. `xi = 1/2` on a spectrum of multiplicity three made of finitely many bands holds for every smooth periodic
    pair (Proposition 5.2(iii); the set is bounded by Theorem 4.5 and its end points are zeros of the discriminant of
    the monodromy matrix), and algebro-geometric coefficients are real analytic. Open: whether convergence of the
    expansion of `xi` at infinity characterizes them among periodic coefficients.
  - After Theorem 4.5: `C >= 1 + 2/(3 sqrt 3) = 1.3849...` (from `q_1 = c > 0`, `p = c^(3/2)`, where the spectrum has
    multiplicity three for `|lam + p| < 2 (c/3)^(3/2)` and `M = c^(1/2)`; the first version had `p = 0` and `0.3849`).
    No upper bound.
  - New tests of results that were already in the draft: `check_trace_periodic.py` (Theorem 4.6, `j = 1`, for a
    periodic potential with no curve: relative difference 9e-5, limited by the tail; much weaker than the tests with
    `xi` in closed form); `check_periodic_resolution.py` (the remark after Proposition 5.6, periodic coefficients
    with no commuting operator, `q_1 = 40 cos 2 pi x + 10 sin 4 pi x`, `p = 10 sin 2 pi x + 1/2`: multiplicity
    three exactly on `[-3.90, 2.25]` on a grid of step 0.05, the matrix of `B` diagonal with signs `(+, -, -)`
    there, the densities of rank one and three to 5e-7, and `H` on a circle of 240 periods to 1e-8);
    `check_odd_order.py` now also tests order 7 (signature (3, 4), `B(phi, phi) < 0`, circle of 200 periods to
    1.4e-8), with a general constructor `symmetric_operator` that is checked against the hand-written order 5.
    Part B of `check_scattering.py` is the first test of Theorem 4.5(iii) with coefficients that are not periodic.
  - `ty check` on the whole repository reports about 70 diagnostics in scripts written before this session (sympy
    typing, `re.match(...).group`, attributes), and `ruff check .` 17. The scripts of this session and
    `check_odd_order.py` are clean. Not fixed: it is a cleanup of its own.
  - Later the same day (RD: "Continue with next item"): item 15. Proposition 5.9 (`prop:sheets`, subsection "The
    three sheets, and the zeros of the Green's function", before the remark on a reflectionless class; no number
    changed). Setting of Proposition 5.6. Notation: `F_Q(lambda, eta) = det(eta - J)`, `E` its monic discriminant in
    `eta` (written `\mathcal E` in the draft, because `E` is the spectral resolution there) with roots `beta_l`,
    `tau(lambda, eta) = (conj lambda, conj eta)`, `GG(P, x) = i [Pi_P(x)]_13 = i N / d_eta F_Q` with
    `N = [adj(eta - J)]_13` (`\mathcal G` in the draft; it is `i f` of the first paper).
    (i) `F_Q` is irreducible; `G_H = GG(P_-)`; the three values over a `lambda` add up to zero (first paper,
    Theorem 4.1); `GG(tau P) = -conj(GG(P))`; `GG(P) = i psi_P(x) conj(psi_tauP(x)) / B(psi_P, psi_tauP)`, so
    `D* = tau D` in the notation of the first paper.
    (ii) `GG^3 + e_2 GG - e_3 = 0`, irreducible; `e_3 = (i/27) M(lambda, x) / E(lambda)`, `M` monic and real of degree
    `deg E - 2`; `e_3 = (i/27) lambda^-2 exp(3 sum_n d_3n lambda^-n)`; `sum beta_l^n - sum mu_j(x)^n = 3 n d_3n(x)` for
    the roots `mu_j` of `M`. With Theorem 4.6: `sum_j mu_j(x) = sum_l beta_l + 2 p(x) = sum_l beta_l + 3 lim int (xi - xi_0)`.
    (iii) On `S_3` the values are `i |psi_k|^2 / B(psi_k, psi_k)`. On `S_1`, with `G = G_H(x, x, lambda + i0)`, they are
    `G`, `-conj(G)`, `-2i Im G`, and `s = sin^2(pi xi)` solves `4 s e_2^3 + (4 s - 1)^3 e_3^2 = 0`.
    (iv) At an end `e` of a band of `S_3` (simple root of `E`, `N != 0` there): `G_H = -/+ a |lambda - e|^(-1/2) + O(1)`
    on the side of `S_1`, so `xi -> 1` at the right end of a band and `xi -> 0` at the left end.
    (v) `xi(., x_0)` determines `e_2`, `e_3`, so the curve up to a birational map preserving `lambda`, and the divisor
    `D(x_0) + tau D(x_0)`.
    Test: `spectral/checks/check_sheets.py` (exact for the cubic and the power sums `n = 1, 2, 3` on both examples;
    (iv) also for the periodic potential with no curve). Not proved: uniqueness up to reflection in genus one (only
    expected in the draft); the periodic case of (i), (iii), (iv) is stated with "the proofs are the same". The
    Schroedinger formula `V = E_0 + sum (E_{2j-1} + E_{2j} - 2 mu_j)` as a case of the Gesztesy-Simon trace formula is
    quoted from memory. Novelty not checked; not compared with Lemma 6.5 of the 1999 Math. Nachr. paper.
  - A slip to avoid: a script that rewrites a `.tex` file with `Path.write_text(..., newline="\n")` turns its CRLF
    line endings into LF (the working copy is CRLF on Windows, `core.autocrlf = true`). Git shows no difference,
    but restore CRLF, or read and write bytes.
  - Later again the same day (RD: "can we prove more unproven statements"): four statements that the draft had
    stated without a written proof were proved. No earlier number changed (each is the last numbered item of its
    section, or a new part of a proposition). Nothing of this was committed when this note was written.
    - Lemma 2.5 (`lem:analytic`): `[P_r, L_3] = E_1 d + E_0`; the linear parts are `alpha_1 q_1^(m) + beta_1 q_0^(m-1)`
      and `alpha_2 q_1^(m+1) + beta_2 q_0^(m)` with determinant `3^(1-m)` (proof on plane waves: the linear part is the
      remainder of `u(xi)((xi + K)^m - xi^m)` modulo `(xi + K)^3 - xi^3`, `u = q1hat (xi + K/2) + q0hat`), the rest has
      lower order; so coefficients with `[P_m + sum c_r P_r, L_3] = 0`, `3` not dividing `m`, are real analytic.
      `check_stationary_analytic.py` (exact, `m <= 8`); `check_reality_flows.py` now has `cube_root()` and `main()`.
    - Proposition 5.10 (`prop:persheets`): Proposition 5.9(i), (iii), (iv) for every smooth periodic pair, with the
      monodromy matrix `M_x(lambda)` (written `\mathbf M_x`), the characteristic polynomial `\mathcal F_{\mathbf M}`,
      its discriminant `\mathcal E_{\mathbf M}` (entire, real on the real axis, negative exactly on the spectrum of
      multiplicity three, positive where one multiplier has modulus one), `tau(lambda, rho) = (conj lambda, 1/conj rho)`,
      and the product of the three values `i \mathcal N / \mathcal E_{\mathbf M}`,
      `\mathcal N = det(m_13 M + m_12 m_23 - m_13 m_22)` entire. `check_sheets.py`, part E. For an independent `G_H`
      use `green_dominant` only where the Floquet exponents are well separated (`Im lambda` not small at small
      `|lambda|`): at `lambda = -1 + 0.5i` it was wrong by 1.5e-5.
    - Proposition 6.5 (`prop:genusone`): the class `C_1` (symmetric commuting `Q` of order two with a nonsingular
      curve) is `q_1 = -3 wp(x - a + omega_3) + (3/4) gamma^2`, `p = -(gamma/2) q_1 + p_0`; within it `xi(., x_0)`
      determines the coefficients up to the reflection about `x_0`; with the constants `C_0`, `xi(., x_0) = xi_0` only
      for `q_1 = p = 0`. Proof through Proposition 5.9(v), Riemann-Roch (`eta -> alpha eta + beta`) and a comparison
      of coefficients. `check_genus_one_unique.py` (exact). Riemann-Roch is cited from Theorem A.12 of the 1999 Rev.
      Math. Phys. paper of Dickson, Gesztesy and Unterkofler (`r(-D) = deg(D) + i(D) - g + 1`; read on 2026-12-16 in
      the arXiv version solv-int/9809004, where Farkas and Kra is reference [19] and Appendix A names it as a
      source; new bibliography entry `DGU2`) and from Farkas and Kra, "Riemann Surfaces" (2nd ed., Springer 1992),
      Section III.4 (RD's suggestion, 2026-12-16; the section title was confirmed from the table of contents, the
      theorem number, III.4.11 from memory, was not, so the draft gives the section only; RD has the book at home).
      The arXiv PDF of that paper has readable text with `pypdf` (`python -I`, 48 pages); it is not in the repository. The bounded solutions of `w'^2 = 4 w^3 - g_2 w - g_3` are used as a standard fact without a reference.
    - Proposition 5.8(vi): `D(lambda) = det(1 + (H - H_0)(H_0 - lambda)^-1)` for compact support, with a direct proof
      that `(H - H_0)(H_0 - lambda)^-1` is of trace class and that the trace of the difference of the resolvents is
      `int (G_H - G_0) dx`. `check_scattering.py`, part E (Fredholm determinant by the trapezoidal rule, 4e-11). The
      draft cites Simon, "Trace Ideals and Their Applications" (2nd ed., AMS 2005) from memory, without theorem
      numbers, for the general properties of determinants: check the reference before the paper goes anywhere.
  - Not started in this session: item 18; the open parts of items 8, 11, 14 and 16; trace formulas for
    order >= 5; an upper bound for `C` (done later: 4.45); whether `3n` compact ovals occur (Question 3 of the first paper).
  - Still later the same day (RD: "Let's 1 by 1 address missing proofs and open math"). The two statements that were
    still made without a written proof are now propositions with proofs. Both are new last items of Section 5, placed
    before the remark on a reflectionless class, so no earlier number changed. Nothing of this was committed when
    this note was written.
    - Proposition 5.11 (`prop:perres`, subsection "The spectral resolution for periodic coefficients"): for every
      smooth periodic pair, the Green's function on the real axis off the finite set `Lambda`, the spectral densities
      of rank one and three, the eigenfunction expansion with the Floquet solutions normalized by `B`, no eigenvalues,
      `E(Lambda) = 0`, a unitary map onto `L^2(S_1, dlam/2pi) + L^2(S_3, dlam/2pi; C^3)`. It replaces the remark after
      Proposition 5.6 ("the proof applies with the monodromy matrix"). Test: `check_periodic_resolution.py` (written
      earlier for that remark). That the spectrum is `R` with multiplicity 1 or 3 is Badanin and Korotyaev's theorem.
    - Proposition 5.12 (`prop:cs`, subsection "Compact support: every real energy, eigenvalues, and the spectral
      shift function"). Notation: for real `lam != 0` the cube roots of `-i lam` are `zeta`, `ik`, `-conj(zeta)`; for
      `x >= a`, `psi = D e^(zeta x) + alpha e^(ikx) + beta e^(-conj(zeta) x)`; `n(zeta) = 3 zeta^2 D`.
      (i) `n` is entire in `zeta`, `n(0) = psi_0''(a)`; `k^2 |alpha|^2 = 2 Re(zeta^2 D conj(beta))`.
      (ii) `0` is not an eigenvalue; a real `lam != 0` is an eigenvalue iff `D(lam) = 0`; finitely many, simple, with
      `D'(lam_j) = -(i/(3 zeta^2)) int psi conj(chi) dx`.
      (iii) Where `D != 0`: one bounded solution, `T = conj(D)/D`, the pattern of `B` and the formulas of
      Theorem 4.5(iv), (v) and Proposition 5.8(ii) to (iv) at every real energy: no reflection at any energy.
      (iv) The spectral resolution: spectrum `R`, absolutely continuous of multiplicity one, plus `N` simple embedded
      eigenvalues, no singular continuous spectrum.
      (v) `xi_K = (1/pi) Im log D(. + i0)`: `log D(z) = int xi_K(t)/(t - z) dt`, Krein's trace formula for the
      resolvents, `T = exp(-2 pi i xi_K)`, jumps `-1` at eigenvalues and `(2 - m)/3` at `0` (`m` the order of the
      zero of `n` at `0`; generically `2/3`), and the Levinson-type formula: the total time delay is
      `2 pi ((2 - m)/3 - N)`.
      **Embedded eigenvalues** (proved for other coefficients by Proposition 5.13, below; this example certified on 2026-12-16 by `check_embedded_certified.py`, see below): for even coefficients `D = 0` is the two real conditions
      `Re psi'(0)/psi(0) = 0`, `Im psi''(0)/psi(0) = 0`, and for `q_1 = s bump(x/a)`, `p = 2 bump(x/a)`, `a = 3/2`, the
      script finds `lam = -19.5957892927`, `s = 36.0844744518`, with exactly one eigenvalue by the Levinson count.
      Certified (2026-12-16, RD: "next math"): ball arithmetic (python-flint), Krawczyk on `(r, w)`, box radius 1e-12 around
      `lam = -19.5957892927443`, `s = 36.0844744517989` (and for `p = 0`: `-17.7844363743995`, `35.6870660321345`). The ODE in canonical
      jets with derivatives in `lam`, `s`; Gronwall on `[-a, -a + 1/64]` (coefficients < 1e-19), then Taylor steps with Cauchy-majorant tails,
      using `|beta(t)| <= e` on the strip `|Re t| < 1`. Keep step lengths dyadic so that the last step ends exactly at 0. That `N = 1` is still numerical.
      For typical coefficients there is none (codimension two; a theorem since Theorem 5.16).
      A slip to avoid: solving `D = 0` over two real parameters by least squares on `(Re D, Im D)` is degenerate,
      because by (i) `Re(zeta^2 conj(beta) D) >= 0` near a zero; solve the two conditions above instead.
      Not done: wave operators (so "T is the scattering matrix" is not proved); Krein's general theory was not
      looked up (the definition of the spectral shift function is from memory); coefficients that decay without
      compact support. Test: `check_scattering.py`, parts F to H.
  - Then the first item of the open mathematics, same request: Proposition 6.6 (`prop:divisor`, new last subsection
    of Section 6, "One point: the divisor, and the divisors of bounded real coefficients"; no earlier number
    changed). It answers two questions: which divisors give real, smooth, bounded coefficients, and what `xi` at one
    point determines for genus greater than one. Nothing of this was committed when this note was written.
    - Notation. `C_m`, `m >= 4`, `3` not dividing `m`: real pairs, smooth and bounded with all derivatives, with a
      formally symmetric `Q = i^m P_m` commuting with `H`, curve `F_Q` nonsingular and in normal form (no `eta^2`, no
      `lambda^(m-1)`; the second is arranged by adding a constant to `p`). `K` the compact curve, genus `g = m - 1`,
      `K_R` its real points and `P_inf`. `V` the span of the monomials `lambda^a eta^b`, `b <= 1`, `3a + mb <= 2g - 2`
      (the holomorphic differentials are `v dlam / F_eta`). `N(x; .)` is in `nu + V` with a fixed leading monomial `nu`.
      `theta(x) = N dlam / F_eta = -i G dlam`, which is `i` times `Omega(x)` of the first paper. The new coefficients
      are written with a sharp in the draft (`q_1^sharp`), because a prime is a derivative there.
    - (i) `K \ K_R = K^+ + tau K^+` with `K^+ = X_- + A + tau Y`: `X_-` the sheet of the Weyl solution over the upper
      half plane, `Y` the other points over the upper half plane, `A` the non-real points over the spectrum of
      multiplicity one that are limits of `X_-`. So `int_{K_R} (holomorphic differential) = 0` with the boundary
      orientation (Stokes), the orientation is that of increasing `lambda` where `B(psi_R, psi_R) > 0` and of
      decreasing `lambda` where it is negative, and `theta(x) = |psi_R(x)|^2 dlam / B(psi_R, psi_R) >= 0` on `K_R`.
    - (ii) `P = {n in nu + V real, n dlam / F_eta >= 0 on K_R}` is convex and compact (a recession direction would be
      a nonnegative holomorphic differential with integral zero).
    - (iii) For `n` in `P` and `D'` with `D' + tau D'` = zeros of `n`: `D'` is nonspecial (if a holomorphic `w`
      vanished on `D'`, `h = w / theta_n` would give the nonnegative holomorphic differential `|h|^2 theta_n`); the
      coefficients of Theorem 8.2(i) of the first paper are real (uniqueness, applied to the formal adjoints, whose
      divisor is `tau` of the dual divisor), `Q' = Q'^*`, `N'(x; R) = n(R) |psi(x, R)|^2` on the real points, so
      `N'(x; .)` stays in `P`; compactness bounds `q_1'`, `p'`, so there are no real poles; all derivatives are
      bounded because the image of these divisors in the Jacobian is compact and avoids the zeros of sigma. Every
      pair in `C_m` with this curve arises so.
    - (iv), (v) For `n = N(x_0; .)`: the same Green's function at `(x_0, x_0)` and the same `xi(., x_0)` for every
      `D'`; different `D'` give different pairs; `D(x_0)` gives the pair, `tau D(x_0)` its reflection; `2^g` pairs if
      the `2g` zeros are distinct; and conversely a pair in any `C_m'` with the same `xi(., x_0)` is one of them (the
      birational map of Proposition 5.9(v) is the identity, by the normal form and the expansions at `P_inf`).
    - (vi) `q_1(x)` and `p(x)` are affine in the coefficients of `N(x; .)`, so their values over all pairs with a
      given curve fill a compact convex set (a linear program).
    - Remark after the proof: a real nonsingular curve in normal form is the curve of a pair in `C_m` if and only if
      its real points separate it and `P` is not empty. Nonsingular curves of genus two do not occur (`g = m - 1`).
    - `check_divisor.py`, on the genus-4 example at `x_0 = 0.37`: sign pattern of `N / F_eta` at 3900 real points;
      Stokes integrals `-1e-12` with the boundary orientation against `0.59` without (only `lambda^2` and `1` are a
      test: the other two vanish by the symmetry `(lambda, eta) -> (-lambda, -eta)` of this curve); all 16 divisors
      give real periodic coefficients without poles, the same Floquet discriminant (9e-9) and the same Green's
      function at `x_0` (2e-8); any two differ by at least 0.38; eight have `p` not constant (`|p| <= 27.8`);
      `-24.14 <= q_1 <= 72.81`, `|p| <= 30.92` over all coefficients with this curve.
    - How the script moves a divisor: Dubrovin-type equations for the four points, and where two points come closer
      than 0.05 a half circle of radius 0.005 in the complex `x`-plane (the coefficients are meromorphic in `x`; a
      collision of two points is a branch point for the points only, not a pole). Four of the 16 divisors have such
      collisions on the real axis, and a plain real integration stops there with a step-size error.
    - Not tested: (v); a curve with `m = 3n + 1`. Not proved: that the divisors of (iii) fill whole components of the
      real part of the Jacobian (expected from the same argument for the time flows). Literature: conditions of this
      kind (a real structure, and the sign of a differential on the real ovals) are due to Cherednik (about 1980),
      and Dubrovin and Natanzon (the reference is in the bibliography of both papers) treat KP; the self-adjoint
      flows of `H` are of KP-I type. All this is from memory and neither paper was read: read Dubrovin and Natanzon
      before saying anything about novelty of (i) to (iii). The draft claims nothing as new.
  - Then (RD: "Continue with the singular curve of order two", and "This seems to be a good paper in the making, so I
    want to close as many gaps as possible"). Nothing of this was committed when this note was written.
    - Proposition 6.7 (`prop:soliton`, new last subsection of Section 6; no earlier number changed). The bounded
      coefficients with a symmetric commuting operator of order two and a singular curve are the constants and
      `q_1 = c + 3 kappa^2 sech^2(kappa (x - a))`, `p = k_c q_1 + p_0`, `c = 3 k_c^2 - kappa^2` (`gamma = -2 k_c`,
      `kappa^2 = 3 e` in the notation of Proposition 6.5). With `p_inf = k_c c + p_0`, `Lambda(k) = k^3 - c k - p_inf`,
      `k_1 = k_c + i kappa`: `psi(x, k) = e^(ikx) (k - k_c + i kappa tanh)`;
      `G(k, x) = -(i / Lambda'(k)) (1 - kappa^2 sech^2 / ((k - k_c)^2 + kappa^2))`, at the root with `Im k < 0`; one
      simple embedded eigenvalue `lambda_b = Lambda(k_1)`, the singular point of the curve, with the eigenfunction
      `e^(i k_c x) sech(kappa (x - a))`; `xi -> 0` / `1` on its left / right; `D = (k - conj k_1) / (k - k_1)`;
      transmission factor `(k - k_c + i kappa) / (k - k_c - i kappa)`. Uniqueness from `xi(., x_0)` up to reflection
      in the union of constants, genus one and solitons: the birational map of the `k`-sphere is the identity, and the
      pole of `G` at `k_1` gives `k_c`, `kappa` and `|x_0 - a|`. `check_soliton.py`.
    - Proposition 5.13 (`prop:embedded`, last numbered item of Section 5). An eigenvalue at any prescribed real
      `lambda_0 != 0` for coefficients with support in `[-a, a]`: `nu = -lambda_0^(1/3) / 2`, `kappa = sqrt 3 |nu|`,
      smooth `s` from `kappa` to `-kappa`, smooth `t` equal to `nu` outside, `phi = exp(int (s + i t))`,
      `q_1 = 3 t^2 - s^2 - 2 s'`, `p = -lambda_0 - 2 s^2 t - 2 t^3 - 3 s t' - s' t - t''`. It comes from
      `B(phi, phi) = 0`. Conversely every pair of compact support with an eigenfunction without zeros is of this form.
      `check_embedded.py`. Two or more eigenvalues for compact support: Theorem 5.14, below.
  - Then (RD: "if there is a long running python job, it can be run on this PC while other steps are completed"): several
    solitons, which led to a general theorem. Everything before this item was committed and pushed as `20490f1`
    (2026-12-16); this item was committed and pushed as `dfdc257`. All 31 older check scripts of `spectral/checks`
    were rerun on that day and pass.
    - Theorem 6.8 (`thm:transform`), Propositions 6.9 (`prop:insert`) and 6.10 (`prop:nsolitons`), last three subsections of
      Section 6; `check_transform.py`. Statements: see the last item of the README's state list.
    - Why it works: for `H f = lambda_0 f`, `tau = -B(f, f) / (2 nu)` is positive and the factor `lambda_0 - conj(lambda_0)`
      takes the place of the constant that a real `lambda_0` needs. The operator identity is
      `H#(g - f Y / tau) = H g - (f / tau)(conj(lambda_0) Y - i B(g, f))` for every `g` and `Y' = -conj(f) g`.
    - It settles: the one-point question among all bounded coefficients (negative, for every pair), `xi(., x_0) = xi_0`
      (does not force zero), a Borg theorem from the spectrum alone (does not exist), several solitons (`2^N` choices).
    - The commuting operator of the new coefficients of genus zero: `U R(-i d) U^-1` with real `R`, `R(a) = R(b)`, is a
      differential operator, because an integral operator with a one-sided kernel is not symmetric.
    - A slip to avoid in the numerics: two solutions in `N_+(lambda_0)` with very different decay rates degenerate when
      they are integrated over a long interval; choose `lambda_0` with similar rates or a shorter interval.
    - Read: Gesztesy and Teschl, "On the double commutation method" (Proc. AMS 124, 1996, 1831-1840, authors' version,
      pages 1 to 4 in detail); Aktosun, Choque-Rivero, Toledo and Unlu, arXiv:2412.10971v2, Section 6 (same self-adjoint
      operator, decaying `N`-solitons by inverse scattering; it says that Deift, Tomei and Trubowitz assume transmission
      coefficients equal to one). Its sentence that real `q` needs the poles on one ray is about bound states; the decaying example of
      Theorem 6.8 has no bound state and is not of that kind. Not searched: binary Darboux transformations in the
      soliton literature, and periodic solutions of the Kaup-Kupershmidt equation (the example has `p = 0`).
    - Open now: all bounded coefficients with a commuting operator and a curve of genus zero; the set of all bounded
      coefficients with a given `xi(., x_0)`. Solitons on a background of positive genus: Theorem 6.11, below.
  - Then (RD: "continue with compact support"): Theorem 5.14 (`thm:control`, subsection "Any finite set of eigenvalues, on any
    interval", before the remark on a reflectionless class; no earlier number changed), `check_control.py`. Committed as
    `96def32`.
    - In the jets `v = (u, u', u'' + q_1 u / 2)` the equation is `v' = (E - lambda Y - (q_1/2) X - p Y) v` with constant
      matrices in su(1,2), so `q_1` and `p` are the controls of a system on `SU(1,2)^N`, one factor for each energy. Every
      position can be reached on any interval, with smooth controls of compact support.
    - The steps of the proof: limits of piecewise constant controls on intervals of length tending to zero form a closed
      semigroup; large controls give the directions `X`, `Y`, `H = diag(1, 0, -1)`, `E` in both senses and `-Lambda Y` in one
      sense; the average of `Ad(k) Y` over the maximal compact subgroup generates circles, so recurrence reverses it; the
      different `lambda_j` give all of `su(1,2)^N` (Vandermonde). Then a control at which the endpoint map is a submersion.
    - Exactly the prescribed eigenvalues and no others: Theorem 5.16, next item.
    - Related, only first pages read: Papanicolaou, arXiv:2110.00739 (fourth order, compact support). Not read: Jurdjevic and
      Sussmann (1972), Jurdjevic and Kupka (1981).
  - Then (RD: "continue with the next open math item"): Proposition 5.15 (`prop:onto`) and Theorem 5.16 (`thm:exact`), subsection
    "Independent energies, and exactly prescribed eigenvalues", before the remark on a reflectionless class; no earlier number
    changed. `check_exact.py` (needs python-flint). Committed on 2026-12-16.
    - The idea: a linear relation between the energies is `sum F_j = sum G_j = 0` for solutions `(F_j, G_j)` of the linear equations
      `E_1 = E_2 = 0` of the first paper at `z_j = -i lambda_j`. These are `K(F, G) = 3z (F_x, -G_x)` with `K` free of `z`, so
      `U(z) = sum_j prod_{l != j} (z - z_l) (F_j, G_j)` solves them for every `z`: it is a commuting operator. So the rank of the
      derivative is `8N - #{m <= 3N - 4, 3 not dividing m, some operator of order m commutes with L_3}`. Coefficients of compact support
      are not analytic, so by Lemma 2.5 no operator commutes and the rank is `8N`.
    - Then unwanted eigenvalues are removed one by one: the null lines form a 3-sphere, the curve `gamma(lambda)` in it meets the
      eigenvalue point transversally to a suitable change of the coefficients, and `n(0) != 0` keeps eigenvalues away from zero.
    - A slip to avoid: in the numerical removal, prescribe the coordinate `gamma`, not the value of `D`, which is badly scaled.
    - Open: formulas (as in Proposition 5.13) for more than one eigenvalue; the same theorem for other operators of odd order.
  - Then (RD: "continue with the solitons"): Theorem 6.11 (`thm:background`), new last subsection of Section 6, "Solitons on a background of
    positive genus"; no earlier number changed. `check_background.py`. Committed on 2026-12-16.
    - Statement: see the last item of the README's state list. It contains Propositions 6.6 (`N = 0`) and 6.10 (`g = 0`) as special cases in
      substance, and it covers genus one (`m = 2`), for which Step 1 of the proof shows Proposition 6.6(i) to (iii).
    - The idea: let `theta#` be the new differential at `x_0`, `D'` any splitting of its `2(g + N)` zeros. The function `v` with poles `D'`, zeros at
      the `tau P_j` and `v = 1` at infinity exists and is unique, because `v v^tau theta#` is nonnegative on the real points (Stokes). Its other
      zeros are the divisor of the new background, and `1/v` gives the constants. `c_j > 0` is equivalent to the sign of the residues:
      `Res theta# = i r_j`, `r_j > 0`, at `tau P_j`, the point of the pair that lies in `K^+`.
    - That the eigenfunction at `P_j` is square integrable near `+infinity` (no period is assumed) is proved with the subharmonic function
      `log int_0^L |psi_P|^2 dx` of `P`.
    - A slip to avoid: the background of the reflected pair is not the reflection of the background. They differ by the phase shift.
    - A slip to avoid in the numerics: build the potential from a table over one period (Chebyshev), not from theta functions at every step of the
      integration; and find decaying solutions over a long interval in segments, not from one transfer matrix.
    - Not covered: energies in the finite set `Lambda`; a quasi-periodic example; solitons with eigenfunctions that vanish at `x_0`.
  - Notation (RD, 2026-12-16: "switch both papers to the q_{1,x} notation", as in the 1999 papers). In both `.tex` files the
    x-derivatives of `q_0`, `q_1` and `p` are subscripts (`q_{1,x}`, `q_{1,xx}`, `p_x`; `q_{1,x}^\sharp`); `q_1^{(m)}` stays for a
    general order. Then (RD, the same day: "convert F', G' and psi' to subscripts too"): `F_x`, `G_{xx}`, `psi_x`, `psi^*_x` in both
    papers, and with them in the first paper `f_x`, `\hat f_{j,x}`, `a_{k,x}`, `S_x`, `T_x`, `g[m]_x`, `\Omega_{km,x}`. Keep this in
    new text. Primes remain for functions of one variable (`u'`, `s'`, `\wp'`, `D'(lambda)`, the fixed eigenfunction `varphi` of
    Proposition 5.13), vectors and matrices (`w'`, `J'`, `\Pi'`) and `B(u, v)'`. The scripts, the README and the older notes in
    this file still write `q_1'`, which means the same.
  - Statements of the second paper that are still made without a full written proof: none known, apart from what
    each status note marks (for example the count N = 1 of eigenvalues, numerical, in the discussion of
    Proposition 5.12). Open questions, as opposed to unproven statements: the zeros of `\mathcal N` in
    Proposition 5.10; the set of all bounded coefficients with a given `xi(., x_0)`; whether the regular divisors of Proposition 6.6 fill whole
    components of the real torus. Every "Novelty not checked" note waits for the literature (item 1).

- Review of all three papers, 2026-12-16 (RD: "Review all proofs are correct. Review all language for clarity. Across all 3
  papers. Check notation is self consistent"). Every proof was read step by step; no proof was found wrong. Not committed when
  this note was written. Changes:
  - Paper 1: the abstract and item 6 of the introduction no longer say "we prove a conjecture ... and show that it fails" (RD:
    "how can we prove it and show it fails?"): Conjecture 3 of Bernatska and Skrypnyk is proved for curves with g + 1 ovals in a
    suitable basis, reduced to zeros of sigma on a real torus in general, and false as stated (their first example, one oval).
    In "How small eps must be": the count of ovals is g + 1 (g compact ones and the one through P_infinity), not g.
  - Part I: Theorem 4.5(iii) and Theorem 8.2(iii) now state the estimate with explicit quantifiers (constants C_1 >= C, C_2;
    the old "1 + O(...)" hid that the error is small only for |lambda| >= C_1 M^3), and the proof of 4.5(iii) shows that phi is
    bounded; 4.5(vi) no longer normalizes phi(0, lambda) > 0 (phi can vanish at 0), it takes a continuous choice on each
    interval. Proposition 5.12 had det of the matrix of B equal to -1 (it is 1, Lemma 2.2). The introduction now lists
    Propositions 5.11, 5.12 and Theorem 8.3.
  - Part I notation: in the ergodic subsections the spectral parameter is lambda (was z), the expectation is `\mathbb E`, the
    density of states is nu, that of i d^3 is nu_0, the difference is nu_r (was k, k_0, nu); the matrix of B is `\mathbf B`
    everywhere; the Oseledets planes and lines are calligraphic V, L; the trace of the monodromy matrix in Proposition 5.10 is
    T_M; the diagonal series in Proposition 7.1 is ell(zeta), ell_k (was lambda(zeta), lambda_k).
  - Part II: in the proof of Proposition 2.8(iii) the diagonal matrix is Delta (D is the function D(lambda) there), as in
    Proposition 2.9; the status of 2.9 says plainly that the grid search found nothing better than 14.28 (its grid minimum is
    14.39); the introduction now lists Proposition 2.9.
  - Left as they are (told to RD): symbols with several local meanings. Paper 1: Omega, beta, gamma, omega, f, R, zeta, T.
    Part I: M (constant of Theorem 4.5, monodromy matrix, polynomial M(lambda, x)), Lambda, Sigma, s, e, and Omega, omega, P in
    the ergodic subsections (probability space) against diag(1, omega, omega^2). Part II: nu, kappa, tau, T, P, Lambda, sigma.
    Paper 1 writes G(z, x, x'), the spectral papers G_H(x, x', lambda) (Part I says so). The proofs of Part I index the
    components of v from 1 in Section 4 and from 0 in Section 8, and Part II follows whichever it cites. The bibliographies
    of the spectral papers are not in alphabetical order.
  - The remark after Theorem I.4.4 on the even tail b |lambda|^(-5/3) now says "taken on |lambda| >= 1" (the tail is not
    integrable at 0; on |lambda| >= 1 it gives 3b - (2 pi / sqrt 3) b y^(-2/3) + O(y^-2)).

## Next steps for the second paper (list of 2026-12-15, proposed by Claude, order not fixed by RD)

Notation: `q_0 = i p`, `xi_0` is the xi-function of the free operator `i d^3`, `B` is the Lagrange form of Lemma 2.2.
Claude recommended starting with items 6 and 2, which are short and follow from Theorem 4.2 and Corollary 4.3.
Items 6 and 2 are done. `check_boundary_xi.py` now has its tests in `main()`, so `check_borg.py` and
`check_center.py` can import its functions.

Gaps in what is written:

1. Literature check for every new statement of the second paper. Most likely overlaps: Behncke and Hinton (Proc.
   London Math. Soc. 2008, not read) for Theorem 4.5, Badanin and Korotyaev (arXiv:1112.4973, arXiv:1112.4587,
   arXiv:1105.3545), and the literature on elliptic finite-gap potentials for third-order operators (for
   `q_1 = -24 wp`). Grebert, Guillot and Klopp was read and compared (see the literature note above).
   For the trace formulas and Theorem 4.6: a MathSciNet search for papers citing Gesztesy and Simon, "The xi
   function", on odd-order operators (asked of Lotfi Hermi on 2026-12-15), and the reference of Gesztesy, Holden,
   Simon and Zhao (cited from memory).
2. Done on 2026-12-15 (fifth session): Theorem 4.5 of the draft, with `spectral/checks/check_center.py`: purely
   absolutely continuous spectrum of multiplicity one on `|lambda| > C M^3`, for all bounded `q_1`, `q_1'`, `p`,
   with the eigenfunction expansion. Since 2026-12-16: `C >= 1 + 2/(3 sqrt 3)`; part (iii) is tested for coefficients
   of compact support (`check_scattering.py`, part B); odd order is Section 8. Upper bound `C <= 4.45` since 2026-12-16
   (cones; `check_constant_c.py`). Left open: the best constant (between 1.385 and 4.45); a lower bound for `C_n`, `n >= 5`. Done on 2026-12-16 (RD: "keep going"):
   explicit `C_n` for odd order in Theorem I.8.2 (`T_n^(n/2)`, `T_n` the root of `sum_{m<n} T^-m = sin^2(pi/n) T/4`; `C_5 = 30.66`,
   `C_7 = 307.1`; `T_n = 2n/pi + O(1)`, numerically `+ 1/2`), and `Z_n` for no zeros of `phi` (`rho_0 = 1/(1 + 2 sqrt k)`; `Z_5 = 790`, `Z_7 = 50869`);
   `check_constant_cn.py`; a test with coefficients that are neither periodic nor of compact support.
3. Done after the merge: `P_r^* = (-1)^r P_r` for all `r` is Lemma 2.4, with a proof.
4. Done after the merge: the explicit bound `eps_0` in Proposition 10.2(ii) of the first paper. (The reference for the spectrum of the
   Lame operator in Proposition 5.1(v), Magnus and Winkler, was added at the merge.)
5. Done after the merge (Lemma 2.3(i) cites Adams and Fournier, Ch. 5; Lemma 2.3(iv) is new and proves the
   analyticity; Theorem 4.2 has the roughness argument written out). Were: the three steps of the new proofs that
   cite a standard fact in one line: the interpolation inequality in
   Lemma 2.3, continuity in `lambda` of the projector of the exponential dichotomy in Theorem 4.2, and analyticity
   in `lambda` of the jet of the Green's function in Proposition 5.4. Write them out or give exact references.

Extensions (item 6 follows from Corollary 4.3; the others are suggestions and nothing in them was checked):

6. Done on 2026-12-15 (fourth session; RD: "do the borg"): Section 6 of the draft, with
   `spectral/checks/check_borg.py`. Lemma 6.1 gives `d_6`, `d_7 = (2/27) q_1 (p'' + q_1 p)` and `d_8`.
   Theorem 6.2: `q_1 = 0` and `p` constant if and only if `xi(lambda, x) - xi_0(lambda) = o(lambda^(-5/3))` as
   `lambda -> +infinity` for every `x` (a constant `p` only shifts `lambda`). Theorem 6.3: `q_1` and `p` constant if
   and only if `xi(lambda, x) - xi(lambda, x') = o(lambda^(-8/3))` for all `x`, `x'`; the order is sharp, because for
   `q_1 = c > 0` and `p = k/c + A cos(sqrt(c) x + phi)` one has `d_8 = constant + (4/9) c A^2 cos^2(sqrt(c) x + phi)`
   while `d_2`, `d_4`, `d_5`, `d_7` are constant. Both questions left open there were answered on 2026-12-16 by Theorem 6.8: the
   one-point question (item 8), and a Borg theorem in terms of the spectrum alone for periodic coefficients, which does not
   exist (a nonconstant periodic pair has the spectrum and the Floquet multipliers of `i d^3`). The literature on Borg-type theorems was not read: Clark, Gesztesy, Holden and
   Levitan (matrix Schroedinger operators, by trace formulas) is the first paper to compare with, and its reference
   was not verified, so the draft names the authors in a status block without a bibliography entry.
7. Trace formulas of all orders. Done: Theorem 4.6, for all smooth bounded coefficients (the regularized `j`-th
   moment of `xi - xi_0` is `-d_{3j+3}`; the proof uses Theorem 4.2(iv) on the arc and a conjugate-Poisson bound near
   the real axis). `d_9` is computed two ways (WKB, `check_resolvent_coeffs.py 11`, and the recursion of paper 1,
   `check_borg.py`), and `j = 2` is tested for constant coefficients (`check_trace_higher.py`, to `1e-10`) and, since
   2026-12-16, for nonconstant `p` (`check_trace_nonconstant.py`, to `4e-11`). Coefficients that are not finite-gap:
   `check_trace_periodic.py` (2026-12-16), with `d_8`, `d_10`, `d_11` exact in the tail: `j = 1` to `3e-7`, `j = 2` to
   `1.4e-5` (was `j = 1` only, to `9e-5`). `d_10`, `d_11` are from `check_resolvent_coeffs.py 13` (86 s), and the numerical
   xi confirms `d_11` to `2e-4`. Double precision limits further gains.
8. Uniqueness from one point. Done on 2026-12-16, in part: Proposition 6.4 (`prop:onepoint`, end of Section 6):
   `xi(., x_0)` is unchanged by the reflection `(q_1, p)(x) -> (q_1, p)(2 x_0 - x)` (an antiunitary map), so it
   determines the coefficients at most up to this reflection, and every `d_j` is even in the derivatives
   (`check_one_point.py`). Since Proposition 5.9(v) (2026-12-16): for coefficients with a commuting operator,
   `xi(., x_0)` determines the curve and the divisor `D(x_0) + tau D(x_0)`, and the reflection exchanges `D(x_0)` and
   `tau D(x_0)`. Open: whether for genus >= 2 one of the other (up to `2^g`) choices of `g` points belongs to real
   bounded coefficients (this needs the reality and regularity condition on `D`, which is not in either paper);
   whether `xi(., x_0) = xi_0` forces `q_1 = p = 0` among all bounded coefficients. Done later on 2026-12-16:
   Proposition 6.5, uniqueness up to reflection in genus one (nonsingular curve), and `xi(., x_0) = xi_0` only for
   `q_1 = p = 0` among constant coefficients and those of genus one. Not covered there: order two with a singular
   curve (a soliton on a constant background, `w = e - 3e sech^2(sqrt(3e) x)`). Done still later on 2026-12-16:
   Proposition 6.6. For a commuting operator of order `m >= 4` and a nonsingular curve (genus `g = m - 1 >= 3`), every
   one of the up to `2^g` choices of `g` points belongs to real bounded coefficients, and these are all the
   coefficients of that kind with the same `xi(., x_0)`: uniqueness up to reflection fails, uniqueness up to `2^g`
   choices holds. No pair in these classes has `xi(., x_0) = xi_0`. Order two with a singular curve
   is Proposition 6.7 since 2026-12-16: uniqueness up to reflection. Finished on 2026-12-16: among all bounded
   coefficients `xi(., x_0)` never determines the pair, and `xi(., x_0) = xi_0` does not force `q_1 = p = 0` (Theorem 6.8);
   `N` solitons: `2^N` choices (Proposition 6.10).
9. Done on 2026-12-16: Proposition 5.6 (see the session note above). Left open: eigenvalues at the points of
   `Lambda` for quasi-periodic coefficients (for a soliton there is one, Proposition 6.7). The test for periodic coefficients without `Q` was added on 2026-12-16
   (`check_periodic_resolution.py`); it has no window that contains an end point of the spectrum of multiplicity three.
   The periodic case is Proposition 5.11 since 2026-12-16, with a proof.
10. A reflectionless class. Settled on 2026-12-16, in the negative as posed (remark "Is there a reflectionless
    class?" at the end of Section 5): `xi = 1/2` on a spectrum of multiplicity three with finitely many bands holds
    for every smooth periodic pair, so it does not force algebro-geometric coefficients. Open: whether convergence of
    the expansion of `xi` at infinity does, among periodic coefficients. The real analyticity that the remark uses is
    Lemma 2.5 since 2026-12-16.
11. Ergodic coefficients done on 2026-12-16 (RD accepted the plan, item 2): Proposition I.5.11 (`prop:ergodic`, new last subsection of
    Section 5, no number changed; `check_ergodic.py`). psi_- has no zeros for Im z > 0 (Im G > 0), m = psi_-'/psi_- bounded and stationary,
    w = E[m], Re w = growth rate, w' = -E[G] (pathwise: d_z m = -G + S' with S bounded stationary), the Thouless formula
    w = zeta_+ + int log(t - z) d(k - k_0) with nu = k - k_0 finite, mass 0, and Im w on the real axis = the relative IDS.
    A slip to avoid in the test: compare the orbit and the circle for the same frequency (577/408); sqrt 2 against 577/408 differs by 1e-5.
    Then Proposition I.5.12 (`prop:ip`, new subsection after 5.11, before Section 6; no number changed; RD: "next math"): at real lambda
    the exponents are gamma, 0, -gamma (B is preserved, so the singular values of Phi^-1 and Phi* match); a fixed lambda is a.s. not an
    eigenvalue; where gamma > 0 at most one subexponentially bounded solution (the planes V+, V- of Oseledets are the B-complements of the
    decaying lines; equal planes would give an eigenfunction); so a.c. multiplicity <= 1 on {gamma > 0} (Berezanskii generalized
    eigenfunctions, cited from Simon's survey BAMS 1982 from memory). Ishii-Pastur in its Schroedinger form is false for H: at high energy
    the a.c. spectrum has gamma > 0. Kotani's converse is open. `check_ergodic.py` part C (QR exponents: L |gamma_2| stays bounded, not
    gamma_2 < 1e-9; with q_1 + 12 a region gamma = 0 on |lam| <= 14). New bibliography entries KS88 (Kotani-Simon, strip) and Si82, from memory. Was: done for periodic coefficients
    (Proposition 5.7). Left open then: almost periodic coefficients
    (average of `psi_-'/psi_-`), the comparison with the Lyapunov function of Badanin and Korotyaev, and the average of
    `xi`.
12. Decaying coefficients. Done on 2026-12-16 for compact support: Proposition 5.8 (see the session note of the
    Windows PC above), with one function `D(lambda)`, no reflection at high energy, and the constants of motion as
    the coefficients of `log D`. The earlier guess here, that the trace formulas integrated over `x` give the
    conserved quantities, was wrong. Since part (vi) (2026-12-16) `D` is proved to be the perturbation determinant
    `det(1 + (H - H_0)(H_0 - lambda)^-1)`. Since Proposition 5.12 (2026-12-16): every real energy, the real zeros of `D`
    as the eigenvalues of `H`, the spectral shift function and a Levinson-type formula. Since Proposition 5.13
    (2026-12-16): coefficients of compact support with an eigenvalue at any prescribed nonzero energy. The decaying
    soliton (Proposition 6.7) is one explicit example without compact support; since Proposition 6.9 any finite set of
    nonzero eigenvalues occurs for exponentially decaying coefficients, and since Theorems 5.14 and 5.16 for compact support in any interval, exactly.
    Decaying coefficients: Proposition II.2.7 (`prop:decay`, 2026-12-16, end of Section 2, no number changed; `check_decay.py`).
    For `||q_1||_1 + ||p||_1 < infinity`: Jost solutions by Volterra equations in the jets of (eq:canonical), `D = B(psi, chi)/(3 zeta^2)`,
    `|D - 1| <= C(e^(2 eps) - 1)`; at every real `lambda != 0`: eigenvalue iff `D = 0`, otherwise one bounded solution, `T = conj(D)/D`;
    the zero set `Z` is countable (orthogonal eigenvectors), no singular continuous spectrum. For exponential decay: `D` analytic across
    the real axis, eigenvalues simple, accumulating only at 0, `D'` formula, wave operators (proof of II.2.2(vi) with `a = 0`).
    Levinson's theorem is used with its construction written out (Coddington-Levinson cited from memory). Left open (for
    integrable decay; exponential decay is II.2.8 below): whether `Z`
    can be infinite or 0 an eigenvalue; the expansion of `log D`, time delay, spectral shift function and wave operators under
    integrable decay alone; the trace formula II.2.1(ii) beyond what Ostensson-Yafaev give. Formerly left open here: general coefficients that
    decay without compact support (done as above); wave operators (done); a formula for `int (xi - xi_0) dx`; the comparison with the
    scattering data of Deift, Tomei and Trubowitz (Comm. Pure Appl. Math. 35, 1982), which was not read.
    How many eigenvalues: Proposition II.2.9 (`prop:count`, 2026-12-16, end of Section 2, no number changed; `check_eigen_count.py`;
    RD accepted the plan "item 7"): `N <= 2.796 + 14.28 a M` for support in `[-a, a]`, `M` of Theorem I.4.5, by Jensen's formula for the
    entire `n(zeta)` on the discs about `zeta = 1.85 M` (eigenvalues have `|zeta| <= 4.45^(1/3) M` by Theorem I.4.5). Far from sharp (87 against
    N = 2 at a M = 5.9). Open: whether N can grow linearly in `a M`; the best constants.
    Exponential decay: Proposition II.2.8 (`prop:expdecay`, 2026-12-16, after II.2.7, no number changed; `check_expdecay.py`, 73 s;
    RD: "keep the math moving"). (i) `n = 3 zeta^2 D` is analytic on `|zeta| < c/2` (Volterra with the free propagator, Schur
    bound), `n(0) = lim psi_0,xx` at `+infinity`; so `Z` is finite; 0 is not an eigenvalue (solutions of `Hu = 0` are polynomials plus
    exponentially small terms); `k^2 |alpha|^2 = 2 Re(zeta^2 D conj(beta))`. (ii) trace formula and time delay (Levinson solutions
    analytic in a neighborhood, threshold `-c/4` for the split). (iii) expansion of `log D` (cone lemma (d) of Part I keeps
    `v_1 != 0`; `int ell_j = -A_(j+3)/j` by smooth cut-offs from compact support, no Euler operator needed). (iv) all of II.2.3(v):
    `xi_K`, jumps, Levinson count. The decaying soliton has `m = 2` (as the free operator), total time delay `-2 pi`. Krein's trace
    formula through Ostensson-Yafaev Theorem 6.3. Still open: integrable decay alone (finiteness of `Z`, `m`, the expansion).
    A slip to avoid: for real `lambda`, `K = -i zeta_+` is `|lambda|^(1/3) e^(-2 pi i/3)` for `lambda > 0` and `e^(-i pi/3)` for
    `lambda < 0`; sympy does not evaluate `int sech^2` over R (substitute `t = tanh`).
13. Done on 2026-12-16 for odd order at high energy (Section 8); order 7 is tested since the same day. Also done on
    2026-12-16 (RD: "trace formula"): Theorem I.8.3 (`thm:oddtrace`, new subsection at the end of Section 8, no number changed),
    the expansion of `G_H` for every odd order (one series `r` for all roots by the cyclic symmetry `D(omega zeta) V = D(zeta) V Sigma`)
    and the trace formulas for all moments; for `n = 5`, `j = 0`: `-(4/5) e + (2/5) b_xx + ((1 + sqrt5)/25) a b`, after subtracting
    `((3 - sqrt5)/pi) sin(pi/5) b R^(2/5)`. `odd_resolvent.py`, `check_trace_odd.py` (Part C, periodic coefficients, 14 minutes:
    subtract the expansion only to m = 5 there; to m = 14 it is 1000 times worse). Left open: a test for n >= 7, and even order.
14. The non-self-adjoint case. Done in part on 2026-12-16: Proposition 7.1 (`prop:nsa`): spectrum in the strip
    `inf q_0 <= Im lam <= sup q_0` (numerical range), symmetric under `lam -> -conj(lam)`; for periodic coefficients
    `lam` is in the spectrum iff a multiplier has modulus one, and at high energy the spectrum is the curve
    `lam(s) = s^3 - <q_1> s + i <q_0> - (i/3) cov(q_0, q_1) s^-2 + c_3 s^-3 + O(s^-4)`
    (`check_nonselfadjoint.py`). The step that was missing from the proof (the three diagonal entries of the formal
    diagonalization of paper 1 are one series at the three roots) was proved on 2026-12-16 by the symmetry
    `Lambda(omega zeta) = P^-1 Lambda(zeta) P`, and `lambda_1..lambda_5` are now computed directly for complex `q_0`
    (part D of the script, exact). Open: the Green's
    function and a substitute for `xi`; the literature (Rofe-Beketov; Shkalikov; Djakov and Mityagin, from memory).
15. `xi` and the Dirichlet divisor. Done on 2026-12-16: Proposition 5.9 (see the session note of the Windows PC
    above). The relation is not an argument-principle formula but a product formula: the product of the diagonal
    Green's function over the three sheets is `(i/27) M / E`, the roots of `M` are the projections of `D + tau D`, and
    their power sums are the regularized moments of `xi`. The periodic case without a commuting operator is
    Proposition 5.10 (2026-12-16). The reality and regularity condition on `D` (which divisors give real, smooth,
    bounded `q_1`, `p`) is Proposition 6.6 since 2026-12-16: `D + tau D` is the divisor of zeros of a numerator `n`
    for which `n dlam / F_eta >= 0` on the real points, oriented as the boundary of a half of the curve. Left open:
    the items listed under 8; a quasi-periodic example; for periodic coefficients, the zeros of the entire function
    that replaces `M` and a product formula.
16. Examples of higher genus with `q_0` not constant (the genus-four example of Proposition 5.4 has `q_0 = 0`; the
    genus-one example there has `q_0` not constant). Karl Unterkofler's elliptic examples have `q_0` real, so they
    do not qualify. Searched on 2026-12-16 (`search_elliptic.py --extended`), with no example found: with one pole
    per period, `q_1 = -s wp + alpha gamma^2` and `q_0 = gamma (b wp + e gamma^2)`, `b != 0` occurs at orders 4 and 5
    only for `s = 3` (genus one); and `s = 8`, `15` commute with no operator of orders 7 to 14 (those tested). Not
    tried: two poles per period (Treibich-Verdier type), or a numerical stationary-flow construction from initial
    data, where real `q_1` and imaginary `q_0` might develop poles. Since Proposition 6.6 (2026-12-16) such examples
    exist, though not in closed form: of the 16 pairs with the curve of the genus-four example and the same
    `xi(., 0.37)`, eight have `p` not constant, and `check_divisor.py` computes them by moving the divisor. By the
    proposition every divisor that splits the zeros of a numerator in the set `P` gives one.
17. Done after the merge: the abstract and the introduction of the second paper state the results, with no claim of
    novelty, and `sh tools/build_pdf.sh --no-status boussinesq_spectral_theory` writes a copy without the status
    notes (`boussinesq_spectral_theory_no_status.pdf`, not committed). Revisit the introduction's paragraph "What is
    known, and what was not checked" when the literature search (item 1) is done.

18. A discrete analogue (RD asked on 2026-12-16: "as KdV is to Toda lattice, is there a discrete analog of
    Boussinesq"). Claude's answer, from memory and not checked: the counterpart of `L_3` is a difference operator
    with one diagonal above and two below, whose commuting operators have trigonal curves (van Moerbeke and Mumford,
    Acta Math. 1979); its flows are three-field lattices (Bogoyavlensky, Blaszak-Marciniak); the fully discrete
    lattice Boussinesq equation is due to Nijhoff, Papageorgiou, Capel and Quispel (about 1992), classified by
    Hietarinta (about 2011). A spectral theory of that difference operator with a xi-function would be the
    counterpart of paper 2. Nothing was read.

## Moving between computers

- Mac mini for parallel runs (2026-12-16): RD's iMac can send scripts to a Mac mini over SSH; the commands, host and
  environment are in `literature/mac-share.md` (ignored by git, so it exists only on the iMac). Tested: `check_constant_cn.py` and
  `odd_resolvent.py` give the same results there.

- Everything needed is in the repository except: the papers by other authors listed in `.gitignore` (copy them
  separately if wanted; nothing in the scripts or the build reads them), and Claude's memory
  folder (local to each computer; it was empty on the Windows PC on 2026-12-15, so nothing is lost).
- Checked on 2026-12-15 (RD: "copy files and md files to the repo as needed for portability"): the session's
  scratch folder on the Windows PC held nothing else that is needed. Its two reusable scripts are now
  `tools/page_shots.py` (screenshots of the HTML build with the MathJax error count, the only way to look at the
  rendering on Windows) and `tools/ps_text.py` (text of a PostScript preprint). Its exploratory scripts were
  superseded by `spectral/checks/check_borg.py` and `spectral/checks/search_elliptic.py`.
- On 2026-12-15 both branches, `update-2026-12-15` and `update-2026-12-15-b`, were merged into `main` on the Mac.
  On another computer: `git fetch`, then `git switch main` and `git pull`.
- Windows: the shared environment has python-flint 0.9.0 since 2026-12-16, so the certified checks of the first
  paper can run there too.
- Windows: Python is `C:\venvs\BaseVenv\Scripts\python.exe`, PDFs through `tools\build_pdf.ps1`, then
  `tools\page_shots.py <paper> <first> <last>` to look at the pages. Mac: the uv environment named under "Rules for
  working here", PDFs with LaTeX through `tools/build_pdf.sh`.
- Run the scripts in `spectral/checks/` from inside that folder (they import each other), and `ruff check` from
  the repository root (the import sorting differs when it is run from inside `spectral/checks`).
