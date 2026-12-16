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
  must report no overfull boxes or undefined references. On Windows `tools/build_pdf.ps1` builds it through HTML.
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
- Real bounded solutions from real curves with `g + 1` ovals; the answers to Conjectures 2 and 3 of Bernatska and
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

Bernatska and Skrypnyk was published in J. Math. Phys. 67 (2026), 053502, under a new title. That version could not
be read (paywall): check whether Conjecture 3 and its numbering survived before citing the journal version.

**Added on 2026-12-15 (not yet compared with the literature beyond what is said here):**

- Theorem 8.2: the algebro-geometric initial value problem for complex-valued data, the continuous counterpart of
  Gesztesy, Holden and Teschl (Toda, Rev. Mat. Iberoam. 24, 2008) and Gesztesy, Holden, Michor and Teschl
  (Ablowitz-Ladik, DCDS 26, 2010). Gesztesy and Holden's Camassa-Holm paper (2003) is local only. Their book
  (Vol. I, 2003) was not read: check it for a continuous full-measure statement before calling 7.5 new.
- Proposition 10.2: real curves with g + 1 ovals for m = 4, 5, 7, 8 (Question 3).
- Proposition 10.5: Conjecture 3 of Bernatska and Skrypnyk holds if and only if sigma has no zeros on the torus
  u[K] + R^g (the converse needs density of the plane and a transversal zero).

## Open, for RD

- Fritz Gesztesy was RD's PhD supervisor, so RD can write to him directly; no introduction is needed.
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
- Question 3 of the draft (formerly Question 5) (curves with `g + 1` ovals): answered for `m = 4, 5, 7, 8` by Proposition 10.2 and
  `checks/check_m_curves.py` (Harnack perturbation of rational curves with `g` solitary points; exact certificate).
  For `m = 5` the construction forces `s_* != 0`; Theorem 10.1 was restated so that it does not need `s_* = 0`.
  Open: all `m`, and `m = 3n + 2` with `s_* = 0`. Runs for `m = 10, 11` on 2026-12-15 were stopped after an hour, still in the
  random hill-climbing search for parameters (they never reached certification): a better search is needed there.
- The journal reference for Baldwin, Eilbeck, Gibbons and Onishi was not confirmed, so the draft cites the arXiv
  number only.
- The earlier short note on the Wronskian formulas is in `Downloads\BC_Wronskian_note`, outside this repository.

## Second paper: spectral theory of H = i L_3 (`boussinesq_spectral_theory.tex`, checks in `spectral/checks/`)

- Started 2026-12-15. Theorem 4.1 (trace formulas (i) for Im q0 and (ii) for q1; proof complete given Theorem 6.3
  of paper 1), Corollary 4.2 (xi for all x determines q0, q1; xi independent of x iff the coefficients are
  constant), the constant-coefficient example (exact test, `check_xi_const.py`), Theorem 4.3 (xi = 1/2 on the
  spectrum of multiplicity three, periodic coefficients, short proof from the projector formula; works for any
  order), Theorem 5.1 (expansion of xi at infinity on the real axis when G is algebraic, e.g. finite-gap; gives
  Proposition 5.2(iv) and the unregularized trace formula lim int_{-R}^{R} (xi - xi0) = (2/3) Im q0), Theorem 5.3
  (higher trace formulas: regularized moments of xi - xi0 = -Re(i^(j+1) b_{3j+3}); j = 1 explicit) and
  Proposition 5.2 (genus one) are tested; see README. Novelty not established: the
  remaining search is MathSciNet for papers citing Gesztesy-Simon "The xi function" on odd-order operators.
- What is still to do for paper 2, and possible avenues, are listed in README.md under "Paper 2: still to do" and
  "Paper 2: possible avenues". Keep that list current when a result is added.
- Paper 2 cites Gesztesy, Holden, Simon and Zhao, Rev. Math. Phys. 7 (1995) 893-922 (higher order trace relations for
  Schroedinger operators) as the analogue of Theorem 5.3, from memory: the reference has not been checked or read.
- Karl Unterkofler's elliptic examples (ExamplesL_3P_r.pdf) all have q0 = c wp', real on the real line, and
  rotating to a vertical line does not make i L_3 self-adjoint: they are test cases for the non-self-adjoint case.
- Literature, 2026-12-15: Gesztesy and Holden, Rev. Math. Phys. 6 (1994) 51-95, could not be read (paywall). Its
  abstract (via OpenAlex) lists KdV, NLS, sine-Gordon, infinite Toda and the AKNS-ZS class: no third-order
  operators. The Teschl-Unterkofler survey (arXiv:1207.5183) covers only Schroedinger. McKean (1981) and Badanin
  and Korotyaev have trace formulas for Dirichlet-type eigenvalues, not a xi-function. Read in full: Badanin and
  Korotyaev, arXiv:1112.4973 and arXiv:1112.4587 (Russian): spectrum = R, multiplicity 1 or 3, Lyapunov function;
  no Green's function, no xi. Veliev arXiv:2307.14037: Bloch eigenvalues only. From zbMATH summaries (paywalled):
  Grebert, Guillot and Klopp, JDE 135 (1997): simple a.c. spectrum, KAM method, no Green's function; Gesztesy,
  Race, Unterkofler and Weikard (1994) and Gesztesy, Race and Weikard (JLMS 1993): Miura and Baecklund
  transformations, no trace formulas. Fritz's Baylor site (sites.baylor.edu/fritz_gesztesy) has no paper PDFs.
  The trace formulas of the 1999 Math. Nachr. paper (Lemmas 3.3 and 6.5) are algebraic: symmetric functions of the
  Dirichlet and Neumann points as differential polynomials in q0, q1. They are not spectral integrals.
