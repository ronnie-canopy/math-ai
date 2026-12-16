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
- The journal reference for Baldwin, Eilbeck, Gibbons and Onishi was not confirmed, so the draft cites the arXiv
  number only.
- The earlier short note on the Wronskian formulas is in `Downloads\BC_Wronskian_note`, outside this repository.

## Second paper: spectral theory of H = i L_3 (`boussinesq_spectral_theory.tex`, checks in `spectral/checks/`)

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
  `M = max(|q_1|_inf^(1/2), (|q_1'|_inf + |p|_inf)^(1/3))` and an absolute constant `C` (by scaling; its value is not
  known), for real `|lambda| >= C M^3`:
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
  Schroedinger operators) as the analogue of Theorem 4.6, from memory: the reference has not been checked or read.
- Karl Unterkofler's elliptic examples (ExamplesL_3P_r.pdf) all have q0 = c wp', real on the real line, and
  rotating to a vertical line does not make i L_3 self-adjoint: they are test cases for the non-self-adjoint case.
- Literature, 2026-12-15: Gesztesy and Holden, Rev. Math. Phys. 6 (1994) 51-95, could not be read (paywall). Its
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
   with the eigenfunction expansion. Left open there: the value of `C`; a test with coefficients that are not
   periodic; the same theorem for odd order `n >= 5`.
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
   while `d_2`, `d_4`, `d_5`, `d_7` are constant. Left open there: the one-point question (item 8), and a Borg theorem
   in terms of the spectrum alone for periodic coefficients (absence of spectrum of multiplicity three is not
   enough: constant `q_1 < 0`). The literature on Borg-type theorems was not read: Clark, Gesztesy, Holden and
   Levitan (matrix Schroedinger operators, by trace formulas) is the first paper to compare with, and its reference
   was not verified, so the draft names the authors in a status block without a bibliography entry.
7. Trace formulas of all orders. Done: Theorem 4.6, for all smooth bounded coefficients (the regularized `j`-th
   moment of `xi - xi_0` is `-d_{3j+3}`; the proof uses Theorem 4.2(iv) on the arc and a conjugate-Poisson bound near
   the real axis). `d_9` is computed two ways (WKB, `check_resolvent_coeffs.py 11`, and the recursion of paper 1,
   `check_borg.py`), and `j = 2` is tested for constant coefficients (`check_trace_higher.py`, to `1e-10`) and, since
   2026-12-16, for nonconstant `p` (`check_trace_nonconstant.py`, to `4e-11`). Left open: any test with coefficients
   that are not finite-gap.
8. Uniqueness from one point. Done on 2026-12-16, in part: Proposition 6.4 (`prop:onepoint`, end of Section 6):
   `xi(., x_0)` is unchanged by the reflection `(q_1, p)(x) -> (q_1, p)(2 x_0 - x)` (an antiunitary map), so it
   determines the coefficients at most up to this reflection, and every `d_j` is even in the derivatives
   (`check_one_point.py`). Open: uniqueness up to the reflection (probably false for genus >= 2, as for finite-gap
   Schroedinger operators, where the sheets of the Dirichlet points are free); whether `xi(., x_0) = xi_0` forces
   `q_1 = p = 0`.
9. Done on 2026-12-16: Proposition 5.6 (see the session note above). Left open: eigenvalues at the points of
   `Lambda` for quasi-periodic coefficients; a test for periodic coefficients without `Q`.
10. A reflectionless class: `xi = 1/2` on the spectrum of multiplicity three is the counterpart of the
    reflectionless property of Schroedinger operators. Converse question: does this property, with finitely many
    bands, force algebro-geometric coefficients?
11. Done for periodic coefficients on 2026-12-16 (Proposition 5.7). Left open: almost periodic coefficients
    (average of `psi_-'/psi_-`), the comparison with the Lyapunov function of Badanin and Korotyaev, and the average of
    `xi`.
12. Decaying coefficients: relate `xi - xi_0` to the scattering data of Deift, Tomei and Trubowitz (Comm. Pure
    Appl. Math. 35, 1982); the trace formula integrated over `x` should give the conserved quantities.
13. Done on 2026-12-16 for odd order at high energy (Section 8). Left open: the expansion of `G_H` and the trace
    formulas for order >= 5, a test for n >= 7, and even order.
14. The non-self-adjoint case. Done in part on 2026-12-16: Proposition 7.1 (`prop:nsa`): spectrum in the strip
    `inf q_0 <= Im lam <= sup q_0` (numerical range), symmetric under `lam -> -conj(lam)`; for periodic coefficients
    `lam` is in the spectrum iff a multiplier has modulus one, and at high energy the spectrum is the curve
    `lam(s) = s^3 - <q_1> s + i <q_0> - (i/3) cov(q_0, q_1) s^-2 + c_3 s^-3 + O(s^-4)`
    (`check_nonselfadjoint.py`). The step that was missing from the proof (the three diagonal entries of the formal
    diagonalization of paper 1 are one series at the three roots) was proved on 2026-12-16 by the symmetry
    `Lambda(omega zeta) = P^-1 Lambda(zeta) P`, and `lambda_1..lambda_5` are now computed directly for complex `q_0`
    (part D of the script, exact). Open: the Green's
    function and a substitute for `xi`; the literature (Rofe-Beketov; Shkalikov; Djakov and Mityagin, from memory).
15. `xi` and the Dirichlet divisor: for finite-gap Schroedinger operators `xi` encodes the Dirichlet points. Here the
    zeros of `G` are the divisor `D + D*` of the first paper, off the real axis; an argument-principle formula could
    relate `xi` to them.
16. Examples of higher genus with `q_0` not constant (the genus-four example of Proposition 5.4 has `q_0 = 0`; the
    genus-one example there has `q_0` not constant). Karl Unterkofler's elliptic examples have `q_0` real, so they
    do not qualify. Searched on 2026-12-16 (`search_elliptic.py --extended`), with no example found: with one pole
    per period, `q_1 = -s wp + alpha gamma^2` and `q_0 = gamma (b wp + e gamma^2)`, `b != 0` occurs at orders 4 and 5
    only for `s = 3` (genus one); and `s = 8`, `15` commute with no operator of orders 7 to 14 (those tested). Not
    tried: two poles per period (Treibich-Verdier type), or a numerical stationary-flow construction from initial
    data, where real `q_1` and imaginary `q_0` might develop poles.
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
- Windows: Python is `C:\venvs\BaseVenv\Scripts\python.exe`, PDFs through `tools\build_pdf.ps1`, then
  `tools\page_shots.py <paper> <first> <last>` to look at the pages. Mac: the uv environment named under "Rules for
  working here", PDFs with LaTeX through `tools/build_pdf.sh`.
- Run the scripts in `spectral/checks/` from inside that folder (they import each other), and `ruff check` from
  the repository root (the import sorting differs when it is run from inside `spectral/checks`).
