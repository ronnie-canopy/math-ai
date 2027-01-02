# Session history and detailed notes

Moved here word for word from CLAUDE.md on 2026-12-16, when CLAUDE.md was shortened (it was loaded into every session and
had grown to 98 KB). The notes use the numbering of the time they were written: before the split of the spectral paper on
2026-12-16 they use the numbers of the single paper, which the table "Renumbering" in README.md maps to Parts I and II.
New session notes go at the end of the section they belong to, as before.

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

- After the review, 2026-12-16 (RD: "commit and push then run out 4 and 5", item 4 the open mathematics, item 5 the cleanup).
  The review was committed as `51e02e2`; nothing below was committed when this note was written.
  - Cleanup: `ruff check .` is clean everywhere (`itertools.pairwise`, unused variables, import order; the five touched scripts in
    `checks/` were rerun and pass; `figures.py` was not run). The bibliographies of all three papers are sorted by surname, then
    year. Part I renames: the monodromy matrix is `\mathbf M` (Propositions I.5.2, I.7.1, the status of Section 8), the polynomial
    of Proposition I.5.9 is `\mathcal M`, the cyclic permutation in the proof of Theorem I.8.3 is `\mathsf C`.
  - `tools/run_checks.py`: runs all `check_*.py` in parallel, each in its own folder; `--skip-slow` leaves out six long scripts.
    All 54 others passed on 2026-12-16. Its table goes to `tools/_build/checks.txt` (ignored).
  - Proposition II.2.10 (`prop:sumrules`, subsection "Sum rules" at the end of Section 2; no number changed). With
    `w_n = zeta_+^n / lambda` and the counterterm `Gamma_n(R)` (growing terms of the series of `log D`): (i)
    `int_{-R}^{R} w_n log D(t + i0) dt - Gamma_n(R) -> i pi A_(n+3)/n`, by Cauchy on the half disc; (ii) the power sums of the
    eigenvalues are regularized moments of `xi_K'` (that is, of the time delay), by integration by parts; `j = 0` is the
    Levinson count. Uses `a_(3j) = 0` (Theorem 6.1 of paper 1), which is why the weights `t^(j-1)` alone see no constants of
    motion. The remark compares with Buslaev-Faddeev and Killip-Simon from memory, with no reference, and says why there is no
    positivity (no reflection, the time delay has no sign). `check_sum_rules.py` (45 s). Not tested: (ii) for compact support
    with an eigenvalue. Literature not searched. Numerical traps: `k_1^3` is real only to working precision, so the soliton's
    `Im D'/D` has a spurious Lorentzian at `lam_b` (integrate with a gap); principal logarithms of `D` jump at `+-lam_b`.
  - Still open from item 4: Remling-type reflectionless limits (to be reformulated: `H` has no reflection at any energy for
    compact support), McKean-Trubowitz isospectral sets for periodic coefficients (Theorem II.4.1 already shows they are larger
    than for Schroedinger), a local Borg-Marchenko theorem.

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

## 2026-12-16, evening: shared module, citation checks, CLAUDE.md split

RD: "implement the above suggestions" (a shared module for the spectral checks, shorter CLAUDE.md with notes files, a
project skill, a note on numerical traps), and "where you are 'from memory', can you validate with research".

- `spectral/checks/lax3.py`: the numerical core that was duplicated (zeta_+, xi_0, G_0, `rhs`, `b_matrix`, `lagrange_form`,
  `monodromy`, `floquet`, `green_monodromy`, `dominant_jet`, `green_dominant`), with a self-test against closed forms (free
  operator, constant coefficients by residues, the decaying soliton of Proposition II.3.4, and the two Green's functions
  against each other for a periodic potential; 0.6 s). `check_boundary_xi.py` imports from it and re-exports the old names
  (`__all__`), with its old `lagrange_form(u, v, x0, pot)` as a wrapper; `check_center.monodromy` is now `lax3.floquet`;
  `check_decay.py` and `check_ergodic.py` import `zeta_plus`. The other duplicates (closures over each script's own
  potential) were left alone. `tools/run_checks.py` also runs `lax3.py`.
- Citations: every "from memory" passage in the three drafts was looked up; the table is at the end of
  `notes/literature.md`. One error was found and corrected: Part I misquoted the strip theorem of Kotani and Simon (a.c.
  multiplicity at most the number of zero exponents, not twice it; their Theorems 5.4 and 7.2). The claim recorded above
  from ChatGPT about Gesztesy, Holden, Simon and Zhao (Theorem 5.4, regularization e^(-t lambda)) is now verified (OCR of
  the scan). New bibliography entries: Part I AS83, CS83, Is73, JM, Ko84, Pa80, Th72; Part II Ba52, BK62, BF60, Ca65, CL55,
  KS03, KS09, Kr62, vNW, ZF71.
- CLAUDE.md shortened from 98 KB to 12 KB; this file and `notes/literature.md` hold the moved text word for word;
  `notes/numerical-traps.md` collects the slips; `.claude/skills/add-result/SKILL.md` is the checklist for a new result.

## 2026-12-16, night: open mathematics, item 1 (RD: "address open math")

- Proposition II.2.10(ii) tested with an embedded eigenvalue and compact support: `check_sum_rules.py`, part C (coefficients of
  Proposition II.2.3 with lambda_0 = -8; Levinson count 1; j = 1 to 2.8e-7 at R = 40^3, error falling like R^(-4/3); j = 2 by a
  least-squares fit in powers of R^(-1/3), 63.988 against 64, since A_10 and A_11 were not computed). Trap: D' by a fourth-order
  difference quotient has relative error 1e-8 at |lambda| = 5e4 and left a floor of 3e-5; D' from the lambda-derivative of the
  solution, integrated with it (`d_and_derivative`), removed it.
- The three slow checks never rerun after the `lax3.py` refactor (`check_background`, `check_trace_periodic`, `check_divisor`) pass
  on the Mac mini (29 s, 16 s, 6 s with 10 cores). So every check script has passed since the refactor.

## 2026-12-16, night: offloaded searches (RD: "do all"; "is the mac mini offload helping?")

- Question 3 of the first paper (`m = 3n + 2`, `s_* = 0`: is the bound `3n` of Proposition 10.6 attained?): yes for `m = 5`
  and `m = 8`. Method (`checks/search_s_star_zero.py`): `F = y^3 + S y - T` is linear in the coefficients, so `3n` double
  points `(z_i, y_i)` give `9n` linear equations `F = F_y = F_z = 0`; for random `z_i` minimize the least-squares residual over
  the `y_i` (variable projection), keep solutions where every point is solitary (`F_zz F_yy - F_zy^2 > 0`), then perturb
  `T -> T + eps g` with `g(z_i)` of the sign of `y_i`. The old random search (10^5 curves) never found 3 ovals for `m = 5`: the
  region is thin, but solitary-node configurations are common (12 of 300 samples for `n = 1`, 4 of 300 for `n = 2`).
  Examples, exact counts in `check_s_star_zero.py` part E: `m = 5`, `S = -3 - 3z - 12z^2`, `T = z^5 - 6z^4 - 5z^3 - 14z^2 - 3z
  - 39/20` (three compact ovals; constant term in about (-2, -1.925)); `m = 8` with coefficients in units of 10^-6 and
  `eps = 1/1000` (six compact ovals; `eps = 1/100` gives only four). A contour plot of the `m = 5` curve shows the same three
  closed components. Trap: rounding the coefficients of the nodal `m = 5` curve to integers kept only the double point (0, 1);
  the text says so. Open: a construction for every `n` (a reducible curve `(y - a)(y^2 + a y + b)` cannot have `s_* = 0`, by
  degrees). `n = 3` (`m = 11`, nine nodes) on the Mac mini: with the z_i fixed, 62 of 3000 samples converged, at most 3 solitary
  points (2.5 min); with `--free` (SLSQP raising the smallest Hessian), 69 of 4000, at most 2 (3.3 min). The random-start
  method does not reach 9; a continuation from the curves of Proposition 10.2 (drop one of the 3n + 1 nodes and move s_* to
  0) was tried for n = 1 with minimal-norm Newton steps and stalled at once (a Hessian reaches 0); it needs a step that
  chooses among the 2n + 1 free directions.

## 2026-12-17: notation and the symmetry of J (RD: "paper 1 equation 7, is there underlying logic or pattern to the definitions?"; "symmetries?"; "can we be more consistent with subscripting the order of L and P throughout?"; "comment on symmetry and fix subscripts")

- Paper 1, remark after Theorem 3.1 (no number changed): H in (7) is fixed by tr J = 0 (1/6 = 1/2 - 1/3; the factorial
  pattern 1/2!, 1/3! is a coincidence), and G -+ F_x/2 reflects the identity B J(F, G) + Jhat(-F, G)^T B = -E_1 e_1 e_1^T,
  hat = (q_0 -> -q_0, z -> -z), B the Lagrange form of the pair L_3, L_3^t = -Lhat_3. `checks/check_j_symmetry.py`. Not
  checked: what the identity says about F_m, G_m of the hierarchy under the hat (a parity in z is expected from
  P_m^t = (-1)^m Phat_m, not tested).
- Subscripts: an operator carries its order (L_p, P_m for general orders in Sections 2, 4, 7 and the Computations of paper 1;
  P_5, L_4 in the test of Proposition 7.3); bare P is a point of the curve. Paper 1: the number of ovals in the proof of
  Proposition 10.6 is now N (was P). Part I: tilde P_m = P_m + sum c_r P_r in Lemma 2.4(ii); H instead of L in the proof of
  Section 8; the Weierstrass cubic is R(y) (was P(y)). Part II: P_m for the commuting operator in the count of commuting
  operators. Left as they are: matrices and projectors called P in proofs (Part I Sections 5 and 8, Part II Section 2), the
  probability measure P, and intervals J, J' in the proof of Proposition 10.6 (the letter of the matrix J).
- gcd(3, m) = 2 cannot occur (3 is prime); RD asked about it for Theorem 6.2.

## 2026-12-17: Question 3 of the first paper answered for every n (RD: "any theory or numerical method for better starting point or convergence")

- Proposition 10.7 (`prop:patch`, after Proposition 10.6, end of Section 10, no number changed): for every m = 3n + 2 there
  are nonsingular curves with s_* = 0 and exactly 3n compact ovals. Proof by Viro's patchworking (Viro, arXiv:math/0611382,
  read: 1.1.B-D, 1.3.C charts of trinomials, 1.6 convexifying functions, Theorem 1.7.A): the triangle D = (0,3), C = (m,0),
  E = (m-1,0) has area 3/2, primitive sides and X = (2n+1,1) as its centroid; the rest is triangulated unimodularly (a
  generic strictly convex lift); Harnack's signs (-1)^(i+j+ij) isolate every interior vertex with primitive edges, in the
  quadrant ((-1)^v_2, (-1)^v_1). Then normal form (Tschirnhausen keeps deg S <= 2n, since deg c <= n) and a small change of
  the constant term for complex nonsingularity (finitely many critical values). Question 3 removed from Section 11.
- `checks/check_patchwork.py`: exact for n <= 10 (triangulation, integrality at X, isolation); n = 1 exact oval count 3 for
  t <= 1/8 (t = 1/5 gives 2, t = 1/2 gives 0: t must be small). n = 2 exact counts started on the Mac mini (t = 1/8, 1/12,
  1/20); t = 1/5 gave 4 of 6 locally (350 s).
- How it was found: random liftings with a parity-constraint solver (union-find) found patchworks for n <= 4 but not 5, 6;
  then the structure (the area-3/2 triangle around X) came from the requirement that all edges be primitive mod 2, since an
  area-1 triangle always has an even edge (Pick) and Harnack's rule fails on even edges.
- The random searches for 9 solitary double points (m = 11) reached at most 5 (20000 samples here, 36 min) and 4 (30000 on
  the mini): the wrong method; recorded in case someone tries it again.
- Novelty not checked: the literature on real trigonal curves (Orevkov; Degtyarev, Itenberg and Zvonilov) was not read.
- Later the same day: `check_patchwork.py --exact 2 t` on the Mac mini certified 6 compact ovals, nonsingular, for n = 2 at
  t = 1/8, 1/12, 1/20 (6, 10 and 17 minutes). Added to the remark after Proposition 10.7, the docstring and the README.
  The free search for n = 3 (`n3free.txt`, superseded by patchworking) also finished; not used.

## 2026-12-17: local Borg-Marchenko theorem, Part I Theorem 6.4 (RD: "do all", item (b); "continue")

- Added at the end of Section 6 of Part I (no number changed): for the Weyl functions m_1 = psi_x/psi, m_2 = psi_xx/psi at 0
  of the half line (-inf, 0], with r(lambda) = Re zeta - max(Re omega zeta, Re omega^2 zeta) = sqrt3 |zeta| cos(|arg zeta| + pi/6):
  (i) coefficients agree on [-a, 0] <=> (ii) |Delta m_1| <= C|lambda|^{-1/3} e^{-r a}, |Delta m_2| <= C e^{-r a} in the upper half
  plane <=> (iii) Delta m_j = O(kappa^N e^{-(3/2) kappa^{1/3} a}) along lambda = i kappa. Corollary: m_1, m_2 on a half line of iR_+
  determine the coefficients on (-inf, 0].
- Proof: in the coordinates w = D V v of the proof of Theorem 4.2, a cone |t| <= c|zeta|^{-2} for the Riccati equation of the
  line (t = (v_2/v_1, v_3/v_1)) is forward invariant and contracting at the rate r; the Weyl line lies in it. For the converse,
  T = Y Ytilde^{-1} is entire of order 1/3 and bounded by C kappa^{2/3} on iR_+ (there the two other exponents tie, which makes
  a 1 + 2 block structure; on other rays the estimate fails); Phragmen-Lindeloef in sigma with lambda = -i sigma^2 makes T
  constant; then [e_3 e_1^T, T] = 0 and the lambda^0 equation give -3 tau' = 0, T = 1, equal coefficients.
- Check `spectral/checks/check_local_bm.py`, 8 s CPU. Traps: (1) a C^3 bump makes the true difference of the Weyl lines at -b
  of size r^{-5}, about 1e-9 at |zeta| = 70, which is the noise level of the integration: the fitted exponent drifted to 0.92.
  A C^1 bump (allowed: only q_1, q_1', p bounded are needed) fixed it. (2) On iR_+ each Delta m_j oscillates in |zeta| (the
  exponents omega zeta and omega^2 zeta have equal real parts); fit 15 points, and fit the quantity of (iii). (3) Small |zeta|
  (6 to 9) biases the fit by the next exponential; use |zeta| in [12, 70]. (4) Compute psi ^ psi~ by its own equation
  c' = -A^T c (cross product), never as a difference of m-functions.
- Literature: Gesztesy-Simon, CMP 211 (2000), read (Theorems 1.1, 2.3, Remark 2.8). Not read: Simon's Annals paper,
  Bennewitz (CMP 218, 2001), Yurko on higher-order inverse problems. Novelty not checked.
- Open: (iii) along another ray; whether one of m_1, m_2 suffices.

## 2026-12-17: offloaded items (RD: "yes" to the m-curves for m = 17, 19, 20 and the constant C of Theorem I.4.5)

- Paper 1, Proposition 10.2: `check_m_curves.py 17`, `19`, `20` on the Mac mini certify g + 1 ovals exactly (eps = 1e-10,
  1e-12, 1e-14; 90 s, 212 s, 454 s; eps_0 = 2.6e20, 3.4e25, 6.2e26). Added to the paragraph after the proof (with m = 13, 14,
  16 of 2026-12-15) and to the README. Trap: a watcher waiting for "real" fired on "real negative roots" (numerical-traps).
- Part I, Theorem 4.5, best constant: (i) asks for the rate mu = (sqrt3/4)|lam|^(1/3), and constant coefficients q_1 = 1,
  p = -1 (M = 1) break it up to lam_* = 1.94986 (real root r of (r^3 - r + 1)^2 = (64/27)(3r^2 - 4)^3, lam_* = r^3 - r + 1).
  So the best constant for the theorem as stated is in [1.9498, 4.45] (was [1.385, 4.45]; 1.385 remains the bound for the
  multiplicity). `check_constant_c.py` part E. Periodic coefficients: `search_constant_c.py` (new; |lam|/M^3 is dilation
  invariant, so period 2 pi and no constraint), differential evolution over trigonometric polynomials of degree K = 1, 2, 3
  on the mini (4, 11, 20 min) found nothing above lam_*, and 400 random perturbations of the corner all lower it (about
  linearly). Conjecture, not proved: lam_* is the best constant for (i). The upper bound 4.45 was not improved.

## 2026-12-17: trace formulas for odd order seven (RD: "ok", item: trace formulas for n >= 7)

- `spectral/checks/check_trace_odd7.py` (13 s) tests Theorem I.8.3 for n = 7 with the symmetric operator of
  `check_odd_order.example7` (coefficients a, b, c, g, h, e). A: c_m real for even m, imaginary for odd m (m <= 10); e enters
  the zeroth trace formula -Re(i c_7) as -(6/7) e; that formula also has -(4/7) b_xxxx + (4/7) g_xx - (18/49) a_x b_x and
  terms with irrational coefficients (printed). B: constant coefficients, the expansion to m = 16 (constant 0.05 times
  |zeta|^-17) and the trace formulas j = 0, 1 by quadrature (5e-10, 7e-5 at R = 1e5). C: variable coefficients, the
  expansion of log(G_H/G_0) at complex lam against c_7 + c_8/zeta + c_9/zeta^2, remainder 0.06-0.10 |zeta|^-3 for
  |lam| = 1e5 ... 1e9; the derivative terms are 0.30 of c_7 = -0.79 i.
- Traps: (1) with period-1 coefficients each derivative brings 2 pi, c_7 = -420 i is dominated by b_xxxx and the series does
  not converge at |zeta| <= 20: use slow coefficients (the projector needs no periodicity). (2) Integrate scaled jets
  diag(|zeta|^-j) w: unscaled ones lost G_H = -i P_{1n} to 1e-9 at |lam| = 1e8. (3) np.roots has relative error 1e-14, so
  the test of the expansion to m = 16 (factor |zeta|^17) must stay at |lam| <= 1e5.
- Not tested: (iii) integrated over the real axis for variable coefficients of order seven; n >= 9.

## 2026-12-17: how many eigenvalues, a lower bound (RD: "yes" to going on with the eigenvalue counts of Proposition II.2.9)

- Question (status of Proposition II.2.9): can the number N of eigenvalues grow linearly in a M? Proposition II.2.9 now has
  two parts: (i) the old bound N <= c_1 + c_2 a M; (ii) new: for every N there are coefficients with at least N eigenvalues
  and a M <= C N log(N + 1). No number changed (Proposition 2.10, sum rules, follows).
- Proof of (ii): one pair w_0 with an eigenvalue lam_0 (Proposition II.2.3); three directions w_1, w_2, w_3 in which the
  line [A e_1] moves onto the tangent space of the null lines (Theorem II.2.6(i) and transitivity), so a curve c(lam) of
  copies with the eigenvalue lam; N copies with eigenvalues lam_0 + eps (2j - N - 1)/N, glued at gaps l; in the coordinates
  of exponentials B(u, u) = 3 h(c), h = 2 Re(zeta^2 c_1 conj c_3) - k^2 |c_2|^2, so (A^-1)_33 = conj(A_11) = conj(d): the
  same d governs the lines coming from both ends; the free gap contracts lines with first coordinate >= theta towards e_1
  by eta / theta, eta = exp(-gamma_0 l); a contraction on the cube of the 3 N parameters in the max norm needs
  eta <= c delta_0^2, delta_0 = 2 eps / N, so l = O(log N).
- Numerics (`check_eigen_gluing.py`): the copies are the certified even pair of the note after Proposition II.2.2 plus an
  odd term u (x/b) beta(x/b) in p; eigenvalues ordered by the golden ratio, fixed gap 1. Newton converges in 3 steps for
  N = 2 ... 64 (scratch runs on the Mac mini, then `--big`), M = 6.035, N/(a M) from 0.095 down to 0.0832 (N = 64, a M = 770; 4 Newton steps, 28 minutes on one core); gap 0.5: N = 16, 32 give 0.096, 0.095: linear growth
  numerically; whether the logarithm can be removed in a proof is open.
- Traps: (1) copies that touch (gap 0) are coupled too strongly; Newton left the neighbourhood. (2) The residual: compare
  the left- and right-decaying lines at copy j (cross product of unit jets; both are dominant directions of their
  integrations, so stable over long chains), not D of the whole chain (the growing solution over a M ~ 200 swamps it).
  (3) The Jacobian copy by copy: the parameters of copy i enter only its own transfer matrices (3 N^2 RK4 integrations per
  Jacobian instead of 3 N^3). (4) In zsh, `set -- $a` does not split words: the first batch of mini runs never started.

## 2026-12-17: the Thouless formula at every real energy (RD: "commit and push, then next math steps")

- Choice: among the open items, isospectral sets for periodic coefficients need McKean, "Boussinesq's equation on the
  circle" (CPAM 34, 1981), not available (paywalled); the finite-gap version (whether the divisors of Proposition II.3.3
  fill a component) was already answered by Dubrovin and Natanzon (stale entry removed from CLAUDE.md). Remling and Kotani
  are long projects. The question left open after Proposition I.5.12 (gamma against the limit of Re w(lam + i eps)) was
  concrete: Proposition I.5.13 (`prop:thouless`, end of Section 5, no number changed).
- Proof: Craig and Simon (Duke 50, 1983; read in full, Simon's paper 155) for Schroedinger. For H the top exponent gamma_1 is
  not symmetric (gamma_1(conj lam) = -gamma_3(lam)); the function T = lim (1/x) E log max(|Phi|, |Phi^-1|) is subadditive,
  subharmonic, symmetric by the Lagrange identity at lam and conj lam, equal to Re w above the axis (gamma_2 <= 0 there
  because N_+ has dimension two) and to gamma on the axis (exponents gamma, 0, -gamma). The Thouless formula of
  Proposition I.5.11(iv) rewritten with the positive measure nu (Re zeta_+ = c_0 + U_0) gives T = c + U on C. Consequences:
  the formula at every real lam, Re w(lam + i eps) decreasing to gamma, nu without atoms and log-Hoelder, and (a.s., every
  real lam) all solutions within e^(+-gamma |x|).
- `spectral/checks/check_thouless_real.py` (44 s on 10 cores): A exact identity; B period one (known case), symmetric to
  4e-14, decreasing like eps, three energies with gamma = 0; C quasi-periodic, QR exponents and the Weyl solution.
- Trap: sympy does not know that the derivative of a real function is real (conjugate(Derivative(q1)) stays); use real
  symbols for the values of q_1, q_1,x, p at a point.

## 2026-12-17: Kotani theory for H (RD: "The ask is time bound by others. Keep making math progress for now")

- The converse of Proposition I.5.12(iv), open since 2026-12-16, is Theorem I.5.14 (`thm:kotani`, end of Section 5, before
  Section 6; no number changed). Model: Simon, CMP 89 (1983), paper 168 (read in full); Kotani 1984 not read.
- Setting: v = jet of psi_- (N_-(lam)), u = jet of chi (N_+(conj lam)); both B-positive; the B-positive lines form a complex
  2-ball. a = |v_1|^2/B(v,v), b = |u_1|^2/B(u,u), G = i v_1 conj u_1 / B(v,u). Step 1 E[a] = E[b] = gamma/eps (Birkhoff and
  Proposition I.5.13(i) for b); Step 2 reverse Cauchy-Schwarz for signature (1, 2): Im G <= sqrt(ab) <= (a+b)/2, equality iff
  [u] = [v]; Step 3 deficit -eps d(gamma/eps)/d eps >= 0, integrable against d eps/eps at almost every E with gamma(E) = 0;
  Step 4 Fatou for the bounded holomorphic map lam -> [v] into the ball: limits in the open ball and equal (reflectionless).
  (ii) the a.c. part of E_omega charges every subset of {gamma = 0} of positive measure: Poisson integral of
  nu(Delta) = ||E(Delta) chi||_HS^2 equals int_{-1}^1 Im G(x, x, lam) dx. (iii) determinism: Privalov for [u], the reflection
  x -> -x (q_1(-x), -p(-x), lam -> -lam) and the local Borg-Marchenko Theorem I.6.4. (iv) non-deterministic: multiplicity one,
  and never empty (Theorem I.4.5), unlike Schroedinger where Kotani gives empty a.c. spectrum.
- Open: whether the multiplicity on {gamma = 0} is three; point spectrum of random H; whether its a.c. spectrum fills R.
- `spectral/checks/check_kotani.py` (27 s on 10 cores): A constant q_1 = 12, B period one, C quasi-periodic. In C the defect at
  lam = 5 falls from 3.7e-5 to 4.6e-6 over eps = 0.1 ... 0.01, slower than eps^2 (an assertion of a factor 10 failed; 5 is used).

## 2026-12-17: the chiral channel, a.c. spectrum of ergodic H is R (RD: "yes", after the Kotani commit; then the random-H question)

- Literature search for random third-order operators: nothing on scalar odd order found. Closest: Ludwig, Schulz-Baldes and
  Stolz (J. Stat. Phys. 152, 2013, arXiv:1212.0322, Section 5): Dirac operators with transfer matrices in U(N,M), M > N, have
  M - N forced zero exponents and (they state, via Kotani theory, no proof) a.c. spectrum of multiplicity M - N; Sadel and
  Schulz-Baldes (CMP 295, 2010, arXiv:0902.1935). H is the case U(1,2): the waves of i d^3 all move right (velocity 3k^2).
- Theorem I.5.15 (`thm:chiral`, end of Section 5): (i) L_+- null for B, B(L_-, L_+) != 0, psi_0 B-negative; (ii) the boundary
  lines of the Weyl solutions are invariant measurable line fields of the cocycle, hence Oseledets lines (ratio argument:
  rho(T_x omega) -> 0 but has a fixed distribution), not L_0 (B < 0), not equal (G would blow up); then the (1,1) entry of
  B^-1 is 0, which gives Im G(x, x, E + i0) = |psi_0(x)|^2 / (2 |B(psi_0, psi_0)|); (iii) with Theorem 5.14(ii): a.c. spectrum
  is R almost surely. Theorem 4.5(ii), (v) is the same structure at high energy (K^u, K^c, K^ss).
- `spectral/checks/check_chiral.py` (11 s on 10 cores): A exact; B constant; C period one; D quasi-periodic.
- Open: point spectrum of random H; which of [v], [u] tends to L_- in general (at high energy and for period one, [v]).

## 2026-12-17: the a.c. spectrum from the Weyl lines; multiplicity three on {gamma = 0} (RD: "yes")

- Theorem I.2.6 (`thm:acmult`, end of Section 2, no number changed): for bounded real coefficients the jets at (0,0) of
  (G(x,x') - conj G(x',x))/(2i) are K = (v u^*/beta + u v^*/conj beta - B^-1)/2 (the Cauchy kernel contributes -i B^-1);
  at the boundary lines (Fatou) the a.c. part is multiplication on L^2(C^3; K dE/pi); rank K = rank(1 - P - P^dagger) =
  3 if [v] = [u], else 1 + #{lines in D}. Never 0: the a.c. spectrum of H is R for all bounded real coefficients (the line
  orthogonal to span(v, u) is a channel no coefficient removes). Signature (1,1): rank = #{m_+- with Im > 0} (Schroedinger).
- Corollary I.5.16 (`cor:mult3`): ergodic, multiplicity 3 a.e. on {gamma = 0}, 1 elsewhere (with Theorems 5.14(i), 5.15(ii)).
- `spectral/checks/check_acmult.py` (20 s): exact ranks; constant q_1 = 12 against the Fourier density; smooth step (rank 2)
  and bump (rank 1); quasi-periodic (rank 3 at E = 5, 1 at E = 25); K > 0 for random lines in D (observation, not proved).
- Not checked: whether "a.c. spectrum of odd-order operators is R" is known (Behncke-Hinton, odd-order literature); the
  Schroedinger multiplicity reference. Kac-Gilbert (Simon, J. Funct. Anal. 223, 2005) is about simple singular spectrum,
  not this.
- Same session: RD's questions on Gesztesy-Holden Volumes I, II (gap analysis given in the reply: Miura/modified Boussinesq,
  Hamiltonian formalism, degenerations and rational solutions, discrete model, other third-order hierarchies, elliptic
  solutions); the versions sent to Lotfi Hermi matched to commits (CLAUDE.md, "Open, for RD").


## 2026-12-17: referee pass, first part (RD: "y" to a referee pass of the main proofs)

- Read as a referee: Theorem I.2.6, Proposition I.5.13, Theorems I.5.14, I.5.15, Corollary I.5.16, and the hypotheses of the
  results they cite (Lemma I.2.3, Theorem I.6.4, Propositions I.5.11, I.5.12).
- Gap fixed: Theorem I.2.6(i) justified the antiholomorphy of [u(lambda)] by Lemma I.2.3(iv), which is stated for the upper
  half plane and the first variable; now u(lambda) is the right jet of G_H(., 0, conj lambda), analytic in the lower half plane
  by the same proof (it uses only the analyticity of the resolvent off the real axis).
- Checked and found sound: subharmonicity of T in Proposition I.5.13 (decreasing limit along x = 2^n, not an infimum); the
  symmetry T(conj lambda) = T(lambda); Theorem I.6.4 applies in the ergodic setting (bounded continuous coefficients; m_1, m_2
  depend only on the line N_-); Steps 1 to 4 of Theorem I.5.14 (exponents at conj lambda are the negatives of those at lambda,
  so N_+(conj lambda) decays at the rate gamma); the invariant-line argument of Theorem I.5.15.
- Not resolved by reading: novelty of Theorem I.2.6 (odd order with unequal deficiency indices may be classical; Behncke and
  Hinton, PLMS 97 (2008), still to obtain).

## 2026-12-17: referee pass, second part (RD: "yes" to going on in the order proposed)

- Proposition II.2.3 (`prop:embedded`, embedded eigenvalues) and the statement about Korotyaev (J. Math. Anal. Appl. 478
  (2019) 82-107): the algebra of (i) and (ii) redone by hand and by sympy for general s, t (L_3 phi / phi + i lambda_0 = 0
  identically; B(phi, phi) = 0; (kappa + i nu)^3 = -i lambda_0; q_1 = p = 0 outside [-a, a]; the explicit tanh choice).
  Korotyaev's text re-read in literature/Korotyaev2019.pdf: (1.1) H = H_0 + p d + d p + q with d = -i d/dx, H_0 = i d^3,
  so his p, q are -q_1/2 and -p here; the class (1.2) is L^2 with p' in L^2 and support in [0, gamma]; Section 1.1 says the
  spectrum is purely a.c. (references [12] Caudrey, [14] Deift-Tomei-Trubowitz, [7] Beals, [8] Beals-Deift-Tomei), Section 1.2
  that D_+- has no zeros in K_+- "since the operator H has not eigenvalues", Section 1.3 that the wave operators are unitary.
  Added to Part II: the Section 1.3 statement (unitary wave operators also exclude eigenvalues). check_embedded.py (45 s) and
  check_embedded_certified.py (7 s) rerun: ALL PASS.
- Paper 1: Theorems 2.1, 3.1 (structure), 4.1, 4.4, 5.1, 7.1, 7.2 and Proposition 10.4 read line by line; the counterexample
  to Conjecture 3 of Bernatska and Skrypnyk re-read against the journal version (Section VI, Conjecture 4 there);
  check_conjecture3.py and check_conjecture3_certified.py (179 s) rerun: PASS, winding number exactly -1.
  Gap fixed in the proof of Theorem 7.2: (main1) was proved for nonspecial D(x) and extended "by continuity" without saying
  why such x are dense. Added: an effective divisor of degree g off P_infty is special iff sigma(u(D)) = 0; sigma(u(x)) is
  entire in x and not identically zero (presupposed by the formulas); at an isolated zero -d^2/dx^2 log sigma would have a
  double pole while F_m, alpha_m are smooth; so D(x) is nonspecial for every x. The general statement that a smooth rank-one
  commuting pair has a nonspecial divisor (Krichever; Segal-Wilson, the big cell) was not cited, as it was not read.
- Theorem I.4.5 and Theorem I.4.4 (trace formulas): the cone estimates, ||R_1||, the real parts of the exponents (also for
  Im lambda > 0 with the first shift; the second shift is used only on the real axis), the scaling, B(phi, phi) = -3k^2 + O(1)
  and the constants (roots t = 2.70304, t^{3/2} = 4.44405 < 4.45; t = 8.15627, t^{3/2} = 23.2936 < 23.3) recomputed; the
  constants -5/96, sqrt3/(3 pi) and the tail integral 2 pi a / sqrt3 rederived. check_constant_c, check_constant_cn,
  check_trace_* (seven scripts) and checks/check_sigma.py rerun: 9 of 9 PASS.
- No error found in these statements. Novelty questions are unchanged (see CLAUDE.md).

## 2026-12-17: the Gemini review (RD: "there is now a gemini.md with some literature review and comments")

- File: ~/Downloads/Gemini-v2.md (not copied into the repository). Its theorem numbers belong to an older build (it writes
  Theorem 2.3 for I.2.6, 5.7 to 5.10 for I.5.13 to I.5.16, 4.3 for I.4.5, Section 9 of paper 1 for Section 10).
- Already in the drafts: Grebert-Guillot-Klopp (read in full), Badanin-Korotyaev (read), Behncke-Hinton (abstract only),
  Charlier-Lenells 2020, Korotyaev 2019, Yurko's Weyl matrix, Coddington-Levinson Ch. 3 Thm 8.1, Simon and Farkas-Kra
  without theorem numbers.
- Checked and added: Charlier-Lenells arXiv:2302.14593 exists (abstract read); one clause and a bibitem (CL23) in Part II.
  Bondarenko arXiv:2303.13124 exists (finite interval, separated boundary conditions); not added.
- Checked and not adopted: the theorem numbers for Simon, Trace Ideals (3.3, 3.5/3.6, 3.9) and Farkas-Kra (III.4.11, III.4.10):
  a web search confirmed none of them (Theorem 3.5 is multiplicativity as cited by Bornemann, arXiv:0804.2543; the
  log-derivative formula was not found). The drafts keep citing the books without numbers.
- Proof notes: (1) Theorem I.6.4, psi(0) != 0 from the cone: already in the proof ("In particular psi(0) = v_1(1+t_2+t_3) != 0").
  (2) Theorem II.2.4(ii): the null jet at a is nonzero because the exponents zeta, ik, -conj(zeta) are different for
  lambda_j != 0: added.
- Not adopted: removing "novelty not checked" where Gemini calls results "clearly original" (CLAUDE.md: read the likely
  source first); "zero mathematical gaps" (the referee pass of the same day found one, in Theorem 7.2 of paper 1);
  "stronger than a generic Weyl-matrix uniqueness theorem" for Theorem I.6.4 (not compared with Yurko's theorems).
  Gemini's unverified descriptions of Behncke-Hinton (deficiency indices, no singular continuous spectrum) are not used.
- For RD: the suggestion to split into four papers (paper 1; Part I Sections 1-4, 6-8; Part I Section 5 with Theorem 2.6;
  Part II) is close to the earlier advice to send focused papers.

## 2026-12-17: one Weyl function (RD: "keep solving the outstanding problems")

- Open question after Theorem I.6.4: does one of m_1, m_2 suffice?  Answer to first order: no, locally; yes, globally.
- Proposition I.6.5 (`prop:oneweyl`, new subsection "One Weyl function" at the end of Section 6, no number changed):
  (i) the first variations of m_1, m_2 at zero coefficients, from the linearized Riccati equation
  d'' + 3 zeta d' + 3 zeta^2 d = -(zeta dq_1 + dq_1'/2 + i dp) (kernel k(t) = (e^{-s_1 t} - e^{-s_2 t})/(i sqrt3 zeta),
  s_k = (1 - omega^k) zeta; m_2 has the boundary term -dq_1(0)/2); (ii) each of dm_1 = 0, dm_2 = 0 alone forces
  dq_1 = dp = 0 (Taylor coefficients of the Laplace transforms G, F: real plus imaginary; G(eta s) = eta^2 G(s),
  F(eta s) = F(s), eta = e^{i pi/3}; bounded on six half planes, so constant); (iii) blind directions: for m_1
  dq_1 = chi x^j, j = 3 mod 6, dp = chi x^j, j = 5 mod 6; for m_2 j = 1 and j = 3 mod 6; then |dm| <= C e^{-r b}
  (times |lam|^{1/3} for m_2) although dq_1 != 0 on [-b, 0].  No power is blind for both.
- Formal nonlinear continuation (p = 0, zeta = 1 by homogeneity, exact fractions): q_1 = eps x^3 - 3/80 eps^2 x^8
  + 7/7200 eps^3 x^13 - 19/864000 eps^4 x^18 + ... keeps sigma(0) = zeta to order 13; at the blind orders 7 and 13 the
  defect is exactly zero (no obstruction).  For m_2: q_1 = eps x - 5/32 eps^2 x^4 - 517/2867200 eps^4 x^10 - ...,
  zero defect at all odd orders.  Not proved: all orders, convergence (ratios of coefficients tend to about -0.016).
- `spectral/checks/check_weyl_one.py` (2 s): A exact (sympy) monomial table and the four kernels; B the formal series;
  C numerics with the truncated series cut off below -1 (eps = 1/2): |m_1 - zeta| e^{3/2 zeta} <= 0.021, |m_2 - zeta^2|
  e^{3/2 zeta} <= 0.018 on iR_+, visible perturbation ~ zeta^-3.02, m_2 - zeta^2 = -eps/(3 zeta^3) to 0.04% for the
  m_1-blind series; ray arg lam = pi/4: slope -1.55 in r(lam).
- Trap: the smooth cutoff is flat at -b, so the measured decay is faster than e^{-(3/2) zeta b}; test the bound, not the
  slope.  First derivation of the kernel normalization was off by a constant; the sympy table caught it.
- Same session: a second Gemini file, ~/Downloads/Gemini.md ("Research Audit & Editorial Plan"). It does not describe
  these drafts (it cites a Part I "Theorem 5.9" on Burchnall-Chaundy curves, a Part II "Theorem 2.4" on Dubrovin
  equations, an operator "L_43"); RD: "This was proposed work". Its five extensions: (1) degenerate curves, solitons,
  rational solutions; (2) Sawada-Kotera / Kaup-Kupershmidt reductions; (3) Kleinian sigma realization (done in paper 1);
  (4) real-line spectral theory for quasi-periodic coefficients (done in Part I); (5) n-th order (partly: Proposition 7.3
  of paper 1, Section 8 of Part I). (1) and (2) match items 3 and 5 of the Gesztesy-Holden gap list.

## 2026-12-17: uv project; singular curves (RD: "should we make this a project with uv ...", and "move in with your recommended plan")

- uv: `pyproject.toml` (numpy, scipy, sympy, mpmath, python-flint, matplotlib; dev group ruff, pypdf; `package = false`) and
  `uv.lock` (same versions as RD's Mac environment). Tested: `uv sync --locked` into a scratch environment, then lax3,
  check_weyl_one, check_sigma, check_embedded_certified, check_conjecture3_certified (203 s) all PASS under `uv run`. README
  "Checks" has the commands and the iCloud warning (`UV_PROJECT_ENVIRONMENT=.venv.nosync`; never point it at the shared
  base environment, since `uv sync` removes unlisted packages). `.venv/`, `.venv.nosync/` in `.gitignore`.
- The reply on alternative proofs and L_n (RD's question): the strongest candidate is Theorem I.2.6 for odd order 2k + 1
  (signature (k + 1, k), so rank K >= 1 and a.c. spectrum R for every bounded odd-order operator), which would answer the
  question left open in Part I; the other suggestions (Serre duality, Segal-Wilson, Vinnikov, Bennewitz-style
  Borg-Marchenko, control theory) were from memory and are not checked. Krichever's dual Baker-Akhiezer function is
  already credited through Dubrovin-Natanzon (intro item of paper 1, [DN] (3.3), (3.22)).
- Paper 1, Proposition 4.5 (`prop:singular`, new subsection "Singular curves" at the end of Section 4): on the
  normalization, dz/F_y has divisor (2g - 2) P_inf - c with c_Q >= 1 at the singular preimages, deg c = 2 delta;
  div Omega = D + D* - 2 P_inf + sum (ord_Q phi - c_Q) Q, phi = [adj(y - J)]_{1p}; if phi != 0 on Sigma (and Delta, Delta*
  have simple zeros off z(Sigma)) then D, D* have g points each; at a point with two independent eigenfunctions adj = 0.
  Examples in the text: the cusp y^3 = z^2 (q_1 = -3/x^2, Omega = (k^2 - 1/x^2) dk/k^2) and the nodal Lame limit
  (q_1 = 3 kappa^2 sech^2(kappa x) - kappa^2, phi(node) = kappa^2 sech^2 != 0). Intro item 2 and "Computations" updated.
- Test: `checks/check_singular.py` (7 s), exact over Q(sqrt(-3)), operators made by dressing, Taylor series at a generic
  point; phi from psi psi* equals [adj(y-J)]_13 from P_m, det(y - J) = F. Results (N = dim of the dressing kernel):
  rational V = {x}: m = 2 clean (g = 1); m = 4, 5 phi vanishes at the cusp, deg D = deg D* = 1. V = {x, x^4 + ax + b},
  m = 5: deg D = 2, deg D* = 3 (asymmetric). One soliton: m = 2 clean (one node, c_Q = 1, 1; P_2 has the term
  omega^2 kappa d, a travelling wave); m = 4: three singular preimages with c_Q = 2 each, phi vanishes there. Two
  solitons: m = 4, three nodes, phi = 0 at the unglued one, deg D = deg D* = 2; m = 5, four nodes, deg D = deg D* = 2.
- Not proved, recorded as observation only: that the defect sum ord_Q phi is governed by the ring of all operators
  commuting with L_3 (a first guess, defect = 2(g - N), fails for V = {x, x^4 + ax + b}). Novelty not checked; no claim
  made. For KdV the analogous fact (Dirichlet data stuck at closed gaps) is classical, not cited (not looked up).
- Traps: sympy's resultant has a sign convention (F was not monic in y; build F as the product over the sheets); sympy's
  rational function fields over Q(sqrt(-3)) were too slow for four exponentials (six minutes) and their `==` is
  unreliable (compare numerators); Poly * custom class must have the custom object on the left; simplify on radicals at
  the singular preimages was the first bottleneck (use the irreducible factors over Q(sqrt(-3)) instead).

## 2026-12-17: the a.c. spectrum for every odd order (RD: "continue")

- Part I, Theorem 8.4 (`thm:acodd`, new subsection at the end of Section 8, before the general literature note): for
  H of odd order n = 2k + 1 as in Lemma I.8.1, the Weyl spaces V(lam) (jets of N_-(lam)) and U(lam) (of N_+(conj lam))
  are maximal B-positive, dimension p_+; boundary values exist a.e. (Fatou in the matrix-ball chart), the pairing is
  nondegenerate a.e. (det(1 - Z_U^* Z_V) is bounded analytic and nonzero inside), K = (P + P^dagger - 1) B^-1 / 2 gives the
  a.c. spectral density in jets, and ker(1 - P - P^dagger) = rad V + rad U, so rank K = n - dim rad V - dim rad U >= n - 2k = 1:
  the a.c. spectrum is R for all bounded smooth coefficients. Remark: for coefficients constant near each end the
  multiplicity is (n_- + n_+)/2. Intro (results list and the paragraph on Theorem 2.6) and the status note of Theorem 2.6
  updated (the open question there is answered).
- Test: `spectral/checks/check_acmult_odd.py` (2 s), see README.
- Literature read: Behncke and Hinton, J. Spectr. Theory 3 (2013) 361-398 (open access; literature/web/bh2013), Section 3,
  Theorem 3.1, (3.14), (3.15), Example 1 (pages read as images): asymptotic integration under integrability conditions,
  (-inf, -K) u (K, inf) in the a.c. spectrum, the step has a.c. spectrum R. Yafaev, arXiv:1511.04683, abstract only:
  rapidly decaying coefficients, a.c. spectrum R and simple for odd n. No result for all bounded coefficients found; the
  odd-order literature not searched systematically. New bibitems BH13, Ya15.
- Trap: a closure in a loop over cases did not bind the loop variable (ruff B023); the run was right by accident, since
  the second loop rebound the same name. Bind loop variables as default arguments.

## 2026-12-17: ergodic coefficients of odd order (RD: "next math")

- Part I, Proposition 8.5 (`prop:ipodd`, new subsection "Ergodic coefficients of odd order" at the end of Section 8, after
  Theorem 8.4's status note and before the general literature note): for H_omega of odd order n = 2k + 1 with ergodic
  coefficients (smooth, all derivatives bounded uniformly): (i) Lyapunov exponents exist a.s., gamma_j = -gamma_{n+1-j}
  (Phi^* B Phi = B, det Phi = 1), gamma_{k+1} = 0; r = number of positive ones; (ii) no fixed eigenvalue; (iii) the
  solutions subexponential at both ends form a space of dimension exactly n - 2r (F^+_{<=0} = (F^+_{<0})^perp by B, and
  F^+_{<0} meets F^-_{<0} only in 0 by (ii)); (iv) 1 <= m = n - dim V_0 - dim U_0 <= n - 2r a.e. (Simon's generalized
  eigenfunctions; Hilbert-Schmidt from the Sobolev embedding of W^{n,2}). So m = 1 where r = k (chiral channel for every
  odd order); dim V_0 + dim U_0 >= 2r. Intro item (12) extended.
- Open: equality m = n - 2r for n >= 5 (Kotani-Simon strip theorem analogue; for n = 3 it is Corollary 5.16).
- Test: `spectral/checks/check_ergodic_odd.py` (100 s), see README. Rank of K(lam + i0) = n - 2r in all six cases.
- Literature: Grebert-Guillot-Klopp compared in the status note (simple a.c. spectrum for quasi-periodic analytic
  coefficients at high energy; consistent with the case r = k). Ergodic higher-order literature not searched.
- Trap: the test of B conservation failed at 1.5e-7 with rtol 1e-10 at x = 2.5 (strong coefficients); the error falls
  with the tolerance (1e-5, 1e-7, 3e-9, 2e-10 for rtol 1e-8 to 1e-13), so it was the integrator. Use rtol 1e-13 there.

## 2026-12-17: Kotani theory for every odd order (RD: "next math?", then "follow that")

- Part I, Theorem 8.6 (`thm:kotaniodd`) and Lemma 8.7 (`lem:rcs`), new subsection "Kotani theory for every odd order" at the
  end of Section 8, after Proposition 8.5. (i) The w-function of odd order: f = first p_+ x p_+ minor of the jets of N_-(lam)
  never vanishes (a zero gives B(u, u) <= 0), m = f'/f is stationary and bounded, w = E m, Re w = eps E a = eps E b (the
  ratio R = det G_V det G_U / |det S|^2 is bounded, (log R)' = 2 eps (a - b)), w' = -E G (the n = 3 proof with traces).
  (ii) On A_0 = {all exponents zero}: V(lam + i0) = U(lam + i0), B > 0 on it, multiplicity n (Steps 3 and 4 of Theorem 5.14;
  the deficit matrix D is transported by Phi, so vanishing of e_1^T D e_1 at all x gives D = 0). (iii) So m = n - 2r on
  {r = 0} and {r = k}. Lemma 8.7: S^* G_U^-1 S >= G_V (reverse Cauchy-Schwarz) and D = (Q_V + Q_U)/2 - (P + P^dagger) B^-1 / 2 >= 0,
  both equalities iff V = U (Schur complement).
- Open: {1 <= r <= k - 1} for n >= 5 (Kotani-Simon, CMP 119 (1988), Theorems 6.5, 6.6 and (6.6C), read again: their inequality
  comes from the full-rank term Im E in Y' = -Im E - XY - YX; here the mass term has rank one); determinism (needs a local
  Borg-Marchenko theorem of order n). Proposition 8.5's closing remark and the intro item (12) updated.
- Tests: `spectral/checks/check_kotani_odd.py` (110 s), see README.
- Correction: `check_ergodic_odd.py` (Proposition 8.5) used orbits of length 400 to 1200 at eps = 0.04 to 0.01, which were not
  converged where the middle exponents vanish (the gap gamma_3 - gamma_4 at lam + i eps is about eps / 4). Now eps = 0.16,
  0.04, 0.01 with orbits of length 100/eps, a convergence test (second start at 3/4 of the length, agreement 1e-6), and
  parallel.pmap (4 min on 7 cores). The ranks are unchanged (5, 3, 1, 3, 1, 1); the status note of Proposition 8.5 updated.

## 2026-12-17: three-point eigenvalues and trace formulas for periodic coefficients (RD: "commit and push then continue with math"; "Finish math, then split")

- Added Lemma I.5.17 (`lem:threepoint`) and Theorem I.5.18 (`thm:threepoint`) at the end of Section 5 of Part I (no numbers
  changed). The zeros nu_j(x) of N(., x) of Proposition I.5.9 are the eigenvalues of the three-point problem
  u(x) = u(x+1) = u(x+2) = 0 (McKean 1981; Badanin and Korotyaev, arXiv:1903.07411) and their conjugates:
  N = D(lam, x) conj D(conj lam, x), D = m_12 (M^2)_13 - m_13 (M^2)_12. Also D Wronskian = Vand(rho) psi_1 psi_2 psi_3 (x).
- On circles |lam| = R_m = (2 pi / sqrt 3)^3 (m + 1/2)^3 every pair of free multipliers stays away from coincidence
  (|w| = 2 pi (m + 1/2) has distance >= pi from 2 pi i Z), so a Volterra (Birkhoff-type) construction on one period plus a
  relative perturbation of diag(rho) gives the Floquet jets DVT_N(e_k + O(zeta^-N)) uniformly; no sector analysis needed.
- Results: counts 4m + 2 (E_M), 2m (D), 4m (N); 27 lam^2 D^2 / E_M = exp(sum c_n lam^-n), c_n from the Riccati series and
  W_infty = det(1; chi_k; chi_k^2 + chi_k'); trace formulas sum eps^n - 2 sum mu^n -> n c_n and sum eps^n - sum nu^n ->
  3 n d_{3n} (the counterpart of Proposition I.5.8(ii)); Re c_n = 3 d_{3n}; c_1 = -2p - (i/3) q_1'. So
  sum mu - (1/2) sum eps -> p + (i/6) q_1', the absolute form of Badanin-Korotyaev's Theorem 1.2 (difference form, real
  coefficients, after McKean).
- Test: `spectral/checks/check_dirichlet_trace.py` (34 s). Trap: D from M^2 loses digits beyond R_3; the D-moments are
  tested on m <= 3 only. Before that, S = tr M^-1 and (M^-1)_13 must come from a backward integration.
- Literature: Badanin and Korotyaev arXiv:1903.07411v1 read (in `literature/web/bk2`, not committed). McKean (CPAM 34,
  1981) not read; it may contain the absolute formula. Novelty not checked.
- Set aside before this, with reasons: a local Borg-Marchenko theorem of order n (O(1/zeta) mixing between several
  positive levels on iR_+ breaks the polynomial bound on T; the last algebraic step does generalize); removing the log in
  Proposition II.2.9(ii) (golden-ratio ordering of the copies works except for exact resonances of far copies).
- RD asked whether to split the long drafts; review given (five spectral papers of 21-27 pages; three proofs depend on later
  sections: Lemma 6.1 used in Section 4 and 5, Theorem 2.6 uses Theorem 4.5(vi), Kotani determinism uses Theorem 6.4).
  RD chose: finish this result, then split on a branch with an old-to-new table.

## 2026-12-17: the two spectral parts split into five papers (RD: "some of these documents are very long now. Split into more papers?", "if splitting, first review content for appropriate material ordering and grouping", then "do not create.a new branch")

- Done on `main`, not on a branch (RD's correction of the plan above). The old Part I (76 pages) and Part II (55 pages) are now
  `boussinesq_spectral_i.tex` to `boussinesq_spectral_v.tex` (27, 27, 28, 30, 27 pages): I Weyl theory, xi, trace formulas,
  a.c. spectrum, Borg; II finite-gap and periodic; III ergodic and odd order; IV decay, scattering, embedded eigenvalues, sum
  rules; V xi at one point, double commutation, solitons. README, "Spectral papers", has the old-to-new table, made from the
  labels of the old and new `.aux` files (every label of the old parts lands in exactly one new paper).
- Made by a script (kept only in the session scratchpad) from the text of commit e52cfa6: segments of the old files by line
  range, reordered; every `\ref`/`\eqref` rewritten (same paper: `\ref{L}`; other paper Q: `Q.\ref{Q-L}`, equations
  `(Q.\ref{Q-L})`); `\externaldocument` for each paper referred to; bibliographies filtered to the keys cited, sorted by
  surname, with entries PartI to PartV. No reference was left unresolved.
- Order inside the papers, so that no proof uses later material: Lemma I.6.1 (d_6, d_7, d_8) moved before the higher trace
  formulas (now Lemma I.4.6); the a.c. spectrum from the Weyl lines (old Theorem I.2.6, whose proof uses Theorem I.4.5(vi))
  is its own Section I.5; in Part II the periodic subsection comes before genus one (whose proof uses Proposition II.2.1), and
  averages over a period (Section II.4) after the three sheets (its proof uses Propositions II.3.2, II.3.3); the
  non-self-adjoint case (its proof uses Proposition II.4.1) moved from Part I to the end of Part II. "How many eigenvalues"
  and "Sum rules", which are about compact support and exponential decay, are Section IV.4, not part of "Coefficients that
  decay". References to later material remain only in the introductions, status notes and pointers such as "this is
  Proposition 3.2" (checked by a script on the final files: none inside a proof).
- Text changed: new abstracts and introductions (from the old ones, with a paragraph on the series and the "What is known"
  paragraphs divided among the papers); new headings where subsections became sections; "This subsection" -> "This section"
  twice; one sentence before Lemma I.4.6. Statements, proofs and status notes otherwise unchanged.
- Records: first docstring line of every spectral check in the new numbers (older numbers further down are left, as in the
  2026-12-16 split); README check table, CLAUDE.md, notes/literature.md, numerical-traps.md mapped; `tools/tex2html.py` now
  numbers equations of other papers (cross-paper `\eqref` is new); build_pdf.sh, build_pdf.ps1, page_shots.py and the
  add-result skill name the new files. All six papers build with no LaTeX problems; tex2html: no leftover commands.

## 2026-12-17: asymptotics, simplicity and product formula of the three-point eigenvalues (RD: "next math?", "y", "and 2 and 3")

- Added Theorem II.5.3 (`thm:threepointasym`) at the end of Section II.5 (no numbers changed), with a remark comparing
  Badanin and Korotyaev (arXiv:1903.07411) Theorem 1.1, and a status note. (i) for |n| >= n_0 one simple point mu_n(x) of
  Z(x) in U_n = {i zeta^3 : |zeta - t_n| < 1}, t_n = 2 pi n / sqrt 3, and these exhaust Z(x) outside a disc; (ii)
  mu_n = i zeta_n^3 + O(n^-K), Gamma(zeta_n) = t_n with Gamma = zeta - sum_{j = 1 (3)} <b_j> zeta^-j + sum_{j = 2 (3)} <b_j> zeta^-j,
  so the expansion does not depend on x; explicit terms to t_n^-3, no 1/t_n term; (iii) two zeros of E_M within O(n^-K)
  of mu_n; (iv) D = lim prod (mu_n - lam)/t_|n|^3 = D_0 prod (mu_n - lam)/(mu_n^0 - lam), D_0 = prod (1 + lam^2/t_n^6).
- Proof: the Volterra construction of Lemma II.5.1(iii) on [x, x+2] for all large zeta (no sector condition); then
  D = det(rho_k^0)^j (1 + eta_jk) / (v_0 zeta^3) for any basis; near the resonance only the factor e^theta - 1 matters,
  theta = log rho_3^0 / rho_2^0 = -i sqrt3 Gamma(zeta); Rouche, and the count of Theorem II.5.2(ii) for exhaustion. For
  E_M a Schur complement around the separated multiplier. Product: maximum principle on |lam| = R_m with
  sum |mu_n - mu_n^0| / |mu_n^0 - lam| = O(log m / m).
- Badanin-Korotyaev (1.13) has an extra 4 p_0^2/(3 nu n); constant coefficients (exact equation k_a - k_b = 2 pi i n)
  show it is absent; written politely in the remark ("we have not found where the computation in their Section 7
  differs"). Their Theorem 1.1 already has simplicity for real p, q; our setting q_0 = ip differs, and the proof uses no
  reality, so the theorem holds for their real q_0 too (tested: example 3 of the script).
- Test: `spectral/checks/check_threepoint_asym.py` (25 s on 7 cores). Numbers in the status note.
- Converter: tools/tex2html.py now keeps multline and multline* as math.
- Not done: a product formula for E_M (and so for e_3 of Proposition II.3.2), the zeros of E_M computed individually
  (only |rho_2/rho_3 - 1| at mu_n was tested), McKean (1981) not read. Novelty not checked.

## 2026-12-17: the third and fourth Gemini files (RD: "new gemini.md downloaded", then "added a V2")

- Files: ~/Downloads/GEMINI (1).md and ~/Downloads/GEMINI-v2 (4).md (not copied into the repository). V2 = the first plus
  six ready-made LaTeX remarks "in place of the Status paragraphs" and a master BibTeX block. Both call every citation
  "verified"; checked against publisher and arXiv pages (web searches, no personal data).
- Adopted (verified):
  - ACTU (Parts IV, V): published, Stud. Appl. Math. 154 (2025), no. 6, e70057 (Wiley page; arXiv page says "to appear").
    Our title was right; Gemini's ("N-soliton solutions of the modified bad Boussinesq equation and the Sawada-Kotera
    equation") and its author "Julian Toledo" are wrong (Ivan Toledo).
  - CG (Parts II, III): Contemp. Math. 412 (2006), 103-140, in "Recent Advances in Differential Equations and Mathematical
    Physics"; full title "... Dirac-type operators: a case study". Gemini's title ("On Weyl-Titchmarsh theory for singular
    finite difference Hamiltonian systems") belongs to another Clark-Gesztesy paper.
  - ATU, new in Part IV (one clause in "What is known", abstract read): Aktosun, Toledo and Unlu, "Inverse scattering problem
    for the third-order equation on the line", Inverse Problems 41 (2025) 125008, arXiv:2506.09346. Gemini's title is wrong.
  - Found while checking, not from Gemini: BK1 (arXiv:1112.4973, Parts I-III) is published, J. Differential Equations 253
    (2012), 3113-3146. Gemini's BadaninKorotyaev2014 entry mixes BK1's title and arXiv number with BK3's journal.
- Rejected, with reasons:
  - Its BibTeX titles for Deift-Tomei-Trubowitz ("Inverse scattering on the line"; the paper is "Inverse scattering and the
    Boussinesq equation", CPAM 35 (1982) 567-628, Wiley page), Behncke-Hinton 2008 and 2013 (our titles confirmed on the
    OUP and EMS pages; 2013 pages are 361-398, not 361-391).
  - The six remarks: they assert contents of papers not read here (Deift-Tomei-Trubowitz "impose a small-norm condition",
    Behncke-Hinton 2005 deficiency indices, Clark-Gesztesy-Holden-Levitan's gap mechanism), contain wrong references
    (Part V "Section 4"; "spectrum R, see Part V" is Theorem I.5.1; Theorems III.2.5 and III.3.4 described as one result for
    iL_{2k+1} with a "(k, k+1)" form) and novelty claims ("first complete, self-contained proof") that CLAUDE.md forbids
    without reading the source.
  - Deleting the status notes from the sources: they are the record; `sh tools/build_pdf.sh --no-status` builds the copy
    without them.
- Worth doing later (needs reading first): Clark, Gesztesy, Holden and Levitan, "Borg-type theorems for matrix-valued
  Schroedinger operators" (arXiv:math/9905143, open access) for Section I.6; Behncke and Hinton, "Deficiency indices and
  spectral theory of third order differential operators on the half line", Math. Nachr. 278 (2005), 1430-1457 (title from a
  search snippet; paywalled) for Part I.

## 2026-12-17: product formula for E_M and e_3 (RD: "next steps proceed")

- Theorem II.5.3(v) added (same theorem, no number changed): E_M = 27 lim prod_{|eps| < R_m} (eps - lam)/prod t_n^12 and
  e_3 = (i/27) lim prod (nu_j - lam)/prod (eps_l - lam), the counterpart of Proposition II.3.1(ii) (prop:sheets) with the
  polynomials M and E replaced by products over discs. Proof as in (iv), with (iii) and E_M/E_0 = 1 + O(R^-1/3).
  The e_3 formula uses reality (Lemma II.5.1(i)); the remark now says so. Proposition II.3.2's "Not done" updated.
- Test: part E of `check_threepoint_asym.py` (now 50 s). The zeros of E_M near mu_n are a near-double pair; computing
  them from E_M or from eigenvalues loses half the digits. Stable: h = (r_2 - r_3)^2/(r_2 r_3) with the pair sum
  tr A - 1/tau and product tau (A = M^-1 for n > 0, M for n < 0, tau the dominant eigenvalue of the other matrix), then
  contour moments of h in zeta. Pair means within 9e-9 of mu_n at |n| = 14; splitting not resolved (noise floor 1e-6 in
  zeta). For example 2 at n = +-1 the circle |zeta - t_1| = 1/2 is too tight (4e-5): the low zeros come from E_M directly.
- Observation, not proved: in example 1 the two zeros of E_M near 0 are -0.69959 and -0.70041 (<p> = 0.7).
- Open: the size of the splitting of the pairs (gap lengths).

## 2026-12-17: the splitting of the pairs of zeros of E_M (RD: "keep going")

- Proposition II.5.4 (`prop:threepointsmall`, new, at the end of Section 5, no number changed): q_1 = h Q, p = h P.
  (i) mu_n(x) = mu_n^1 + (h/sqrt3)(w a_n^+ e^{2 pi i n x} - w^2 a_n^- e^{-2 pi i n x}) + O(h^2), with
  a_n^+- = (1/2) t_n Q^(+-n) - i P^(+-n) and mu_n^1 = mu_n^0 - i h t_n <Q> - h <P>; (ii) the zeros of E_M are
  mu_n^1 +- (2ih/sqrt3) sqrt(a_n^+ a_n^-) + O(h^2) (O(|h|^{3/2}) if a_n^+ a_n^- = 0). So mu_n(x) runs |n| times around an
  ellipse whose foci are the two zeros of E_M; a segment iff Im(Q^(n) conj P^(n)) = 0. Proof: first-order expansion of the
  monodromy in the free eigenbasis; in the three-point determinant the separated mode drops out
  (rho (rho - rho_1)^2 (D23 + D33 - D22 - D32)); the pair discriminant is (D22 - D33)^2 + 4 D23 D32.
- Test: part F of check_threepoint_asym.py (now about 60 s): exact first-order determinant; errors at h = 0.2 and 0.05
  fall by 16; for fixed q_1 (Fourier coefficients 2^-|k|) the distance of the zeros over (2/sqrt3) t_n |q_1^(n)| is 0.987
  to 0.998 for n = 2..9.
- Literature: Badanin-Korotyaev arXiv:1112.4973 (JDE 2012) Theorem 1.1(iii) has the leading splitting; their (1.15) is
  sqrt 3 too large, while their proof has the right factor (notes/literature.md). The remark after Proposition II.5.4
  says so.
- Exploratory runs (scratch, not in the script): for Q = 0.2 cos 6 pi x, P = 0, mu_3(x) runs along the segment and reaches
  both zeros of E_M to 1e-6; the foci of an ellipse fitted to mu_3(x) agree with the zeros to 1.2e-4, and to 7.5e-6 for
  coefficients four times smaller.
- Open: the splitting for fixed coefficients to all orders; whether the ellipse persists beyond first order.

## 2026-12-17: outside review made with ChatGPT (RD: "I've saved a chatgpt.md file with checks and proposals")

RD saved `~/Downloads/chatgpt.md` (an "independent mathematical review", 760 lines; not in the repository). Each concrete
claim was checked against the sources before anything changed. Adopted (all verified):
- Paper 1, Proposition 10.6 needs n >= 1: for m = 2, y^3 - 3y = z^2 has s_* = 0, is nonsingular and has two ovals, one
  compact (the proof already used n >= 1 at its last step). Statement, a remark after the proof, the introduction
  ("m = 3n + 2 >= 5") and part F of check_s_star_zero.py.
- Paper 1, Theorem 7.2: its proof said the formulas "presuppose" that sigma(u(x)) is not identically zero. Replaced by a
  lemma with proof: the jets chi_j = w_{j+1}/w_1 of the normalized eigenvector have poles on D(x) and pole order j at
  P_infinity, so the z^a chi_j fill L(D + k P_infinity) for large k (Riemann-Roch), hence deg D(x) = g and
  h^0(D(x) - P_infinity) = 0: D(x) is nonspecial and sigma(u(D(x))) != 0 at every x, for L_p of any order. So the
  hypothesis "if D(x) is nonspecial" of Proposition 7.3 was dropped. Test: checks/check_nonspecial.py (new, 3 s).
  The proof is the familiar statement about Baker-Akhiezer divisors (Krichever); no source read here has it, so the
  paper says so.
- Paper 1, abstract: the Green's function is the sum over the sheets selected by decay of the differential, not the
  differential itself.
- Part III, Theorem 3.2: |lambda| >= C_n M^n made strict (C_n, Z_n are defined by equalities; the cones need delta <
  gamma; M = 0 admitted lambda = 0). Part I's Theorem 4.5 already had lambda != 0 and C = 4.45 > 4.4440.
- Part IV: "SU(1,2), connected and simple" -> "connected, with simple Lie algebra" (finite centre); a sentence after
  Theorem 2.4 that q_1, p are not bounded in size and cannot be.
- Part V: abstract "it determines nothing" -> "does not determine the coefficients, even up to the reflection,
  although it determines their values and derivatives at x_0"; the domain step Ug in W^{3,2} in the proof of
  Theorem 3.1 written out (local bound + monotone tau + Fubini give C/tau(x+1)).
Checked and not changed: Part III's quantifiers (Proposition 2.3 is "almost surely, at every real lambda" in the
Craig-Simon form; the remark after Theorem 2.5 already separates "no fixed energy is an eigenvalue a.s." from point
spectrum, which is left open). The review's exact checks (Lemma 5.1 of Part II, the constant-coefficient expansion of
Theorem II.5.3, the identities of Theorem V.3.1, Proposition IV.2.3) agree with ours; its constant-coefficient
computation is the same as part B of check_threepoint_asym.py.
Not adopted, for RD: its proposals (a shorter proof of Proposition III.4.1(iv) through the matrix density; the
finite-window Gramian for the open case 1 <= r <= k-1 of order 5; orders four and five side by side; a reading guide and
a note for Fritz Gesztesy; moving status notes into a separate log). The review names no sources beyond those in the
papers and checks no citations.

## 2026-12-17: the research proposals of the ChatGPT review (RD: "try the research proposals")

- Proposition III.4.1(iv): the upper bound m <= n - 2r now has a direct proof (proposal of the review): the solutions
  u_j = e_1^T Phi K^{1/2} e_j read off the density of Theorem III.3.4, Im G(x, x, i) bounded uniformly in x, Herglotz
  representation and Tonelli give int |u_j|^2/(1 + x^2) < infinity for a.e. lambda; polynomial bounds put their jets in
  F^+_{<=0} cap F^-_{<=0} (dimension n - 2r). It no longer stretches Simon's Theorem C.5 beyond Schroedinger operators.
  Proposition III.2.2(iv) (n = 3) keeps its proof; the new argument gives it again with Theorem I.5.1.
- Proposition III.4.4 (`prop:window`, new, end of Section III.4): over a window of length L the rank-one source of
  Gamma_V becomes full rank (no solution vanishes on an interval), and the exterior-power inequality of Kotani-Simon
  (KS88 Theorem 6.5) carries over: 2L(kappa_{l+1} + ... + kappa_{p_+}) >= E[sum_{i>l} log(1 + 2 eps rho_i)], equality
  at l = 0. (ii): if the central exponents at E + i eps are O(eps) along a sequence (for V and for U), then
  dim V_0, dim U_0 <= r and m = n - 2r. Not proved: the rate. KS get it (their Theorem 6.6) from the monotonicity of
  Im M_+-(E + i eps)/eps of the half-line Weyl matrices; for odd order the half-line minimal operator has deficiency
  indices p_+ != p_-, no self-adjoint restriction, no such Herglotz function. Idea not pursued: the full-line jet Green
  matrix is Herglotz (its imaginary part over eps is monotone), but it mixes V and U.
  Test: check_window_odd.py (30 s). The rate holds numerically: (gamma_2 + gamma_3)/eps = 0.112 ... 0.100 (eps = 0.08 to
  0.005, weak, E = 2.5) and 0.223 ... 0.228 (strong, E = 0.5). Trap: the exponents that vanish at eps = 0 carry a bias
  of a few 1e-4 over orbits of length 2000, comparable with the signal at eps = 0.005; subtract the eps = 0 value, and
  use exponents over [L, 2L] on one orbit (the start-up transient cancels).
- Proposal "orders four and five side by side": the remark after Theorem III.3.4 ("Why at least one channel survives"):
  B(e^{ikx}, e^{ikx}) = -sigma'(k) (flux = minus group velocity), real roots B-orthogonal, non-real ones in null pairs,
  so #{sigma' < 0} - #{sigma' > 0} = p_+ - p_-: +-1 for odd order, 0 for even (ChatGPT review Section 2.8, checked).
  check_flux_signature.py (exact, orders 2 to 8). The other parts of that proposal (projector coordinates for p = 4, 5;
  order four as a test of what is cubic and what is odd) are not done.
- RD on the review's Section 2 ("why the expressions arise"): "I very much agree"; the base paper should explain the
  forms of its formulas, and what the step from KdV to Boussinesq shows that order two hides.

## 2026-12-17: why the formulas of the first paper have their form (RD: "A formula becomes considerably more interesting when its form is explained, not just verified")
- Done while RD was away ("do you have enough work for over an hour? am going to exercise and cannot approve ideas").
  Nothing committed.
- Paper 1, remarks headed "Why", all without new numbers:
  - after Corollary 4.2: the Green's function is the (1,p) entry (the source jumps the derivative of order p - 1, the
    Green's function is the first jet component); adj(y - J) = y^2 + yJ + J^2 + S for p = 3, y + J for p = 2, so the
    numerator is Fy + alpha with alpha = (J^2)_13, and for L_2 it has no y.
  - after Theorem 4.4: in the free case Omega = d zeta exactly (double pole of the coordinate); for L_2 the adjoint
    equation is the same one and D* is the mirror image of D; for L_3 it is a second divisor.
  - after Theorem 5.1: the system is the (1,3) entry of M^2 = M/3 + 2/9 plus the value of S; S and T alone allow a
    Jordan block (diag(2/3, -1/3, -1/3) + E_23); for L_2, M^2 = -det M, one equation.
  - after Theorem 6.1: a second proof of a_{3j} = b_{3j} = 0 from the cube roots of unity (uniqueness for each cube root,
    the three projectors sum to 1); for L_2 the same kills even powers: one KdV sequence against two Boussinesq ones.
  - after Theorem 7.2: (main1) is one function: dim L(2g P_inf - D(x)) = 1 + dim L(D(x) - 2 P_inf) = 1 by Riemann-Roch
    ((2g - 2) P_inf canonical) and the nonspecial lemma; its other g zeros are D*(x), so D* is determined by D.
  - Introduction: paragraph "What order three shows" pointing to these remarks. Computations section mentions the check.
- check_intuition.py (exact, 40 s). Trap: sympy does not simplify sums of exp(2 pi i k/p); reduce modulo the
  cyclotomic polynomial.
- The rate step of Proposition III.4.4 (item 2 of the plan): not found. Two routes recorded in its status note: (1)
  t = Re w - (kappa_1 + ... + kappa_j) is >= 0 and superharmonic (given that V carries the top exponents, numerically
  only), with boundary value 0 a.e. on {r = j} given a Thouless identity proved only for n = 3; but boundary value zero
  gives no rate (Poisson integral: t/eps -> (1/pi) int dnu/(s - E)^2, possibly infinite). (2) K/eps is monotone, but
  its rank at eps = 0 is the multiplicity itself; no inequality to the central exponents found. The KS88 text of
  Theorem 6.6 is garbled in literature/web/ks88/ks88.txt (OCR); the direction of their inequalities could not be read
  with certainty, so their monotonicity step was not reconstructed. Reading a clean copy is the next step.
- Spectral papers (item 3): Part I, Section 3, remark "Why 5/6 and 1/6": one real root, Im G_0 = 1/(6|lambda|^(2/3)),
  |G_0| = 1/(3|lambda|^(2/3)), so sin(pi xi_0) = 1/2; the principal value -sgn(lambda) sqrt3/(6|lambda|^(2/3)) picks 5/6 or 1/6;
  for -d^2 the principal value vanishes and xi = 1/2. check_free_xi.py extended. (A first draft said evenness of the symbol forces the
  principal value to vanish; false, the symbol k^4 has a nonzero one; removed.) The plane-wave remark after Theorem III.3.4 was
  already written. Nothing committed.

## 2026-12-17: Kotani-Simon Theorem 6.6 read from the scan; Lemma III.4.5 (RD: "next?", then "yes", twice)
- Committed and pushed 17a9186 first (RD: "yes" to "commit now and then read Kotani-Simon").
- KS88 pages 422-426 read as images (literature/web/ks88/ks88.pdf, pages 20-24 of the file). Their Theorem 6.6: fix eps,
  take delta < eps; the total exponent sum is taken at eps (harmonic, O(eps) from its boundary value), the top partial sum at
  delta -> 0 (Lemma 6.1(b): a.e. vertical limits of subharmonic functions, no rate), joined by monotonicity of the
  eigenvalues of Im M_+/eps, which enter through 1 + Im E Y^{-1} because the source in (6.6C) is Im E times the identity.
- Lemma III.4.5 (`lem:split`), new subsection at the end of Section 4 of Part III:
  (i) V + N_+ = C^n, B >= c / <= -c, angle >= c/||B||, exponents on V >= 0 >= on N_+, so kappa_i = gamma_i(lam) and
  Re w = T (Theorem III.4.2(i) had only Re w <= T); partial sums subharmonic.
  (ii) p_+ = p_- + 1 (n = 5, 9, ...): canonical form [[0,I,0],[I,0,0],[0,0,1]], V = graph of analytic M over the last p_+
  coordinates, Gamma = P_b^* M + M^* P_b + P_c^* P_c = Im(2i P_b^* M + i P_c^* P_c): Herglotz, Gamma/eps nonincreasing.
  (iii) p_+ = p_- - 1 (n = 3, 7, ...): the same for V^perp = jets of N_-(conj lam) with -B; radical of V^perp = V_0.
  Remark after it: what still fails is the exact transfer eps rho_i(eps) >= delta rho_i(delta): rho_i are eigenvalues of
  Gamma^{-1} O with O = W^* Ohat(lam) W, not of Gamma^{-1}; bounded factors cost O(1) per window.
- check_weyl_split.py (50 s). Trap: parallel.pmap builds np.array of the results, so jobs must return arrays of one shape.

## 2026-12-17: the transfer step (RD: "push on")
- Numerical question first: is eps * rho_i(E + i eps) nondecreasing in eps, window by window? Yes in every case tried
  (n = 5 quasi-periodic, weak and strong, E with r = 0, 1, 2, L = 1, 2, 3, 25 random windows; scratch kot/transfer.py),
  and the Schroedinger analogue (ratio int_{-inf}^{x+L} |psi|^2 / int_{-inf}^x |psi|^2) is monotone too (periodic,
  quasi-periodic, bumps; gaps and bands; scratch kot/schr.py).
- Why, for one point: for Schroedinger |psi(x)|^2 / int_{-inf}^x |psi|^2 = eps / Im(-m_x), m_x Herglotz. For odd order:
  e_n is B-orthogonal to {v_0 = 0}, so the isotropic block of Lemma III.4.5(ii) fits inside {v_0 = 0}; then e_1^T W is
  constant in lam and eps*a = sup |g xi|^2 / xi^*(Gamma/eps) xi is nondecreasing: Lemma III.4.5(iv). It gives the
  window statement for L -> 0 and for the product of all 1 + 2 eps rho_i (det ratio = exp(2 eps int a)).
- Proposition III.4.6 (`prop:kstransfer`): if Lambda_j(eps) = E sum_{i<=j} log(1 + 2 eps rho_i) (and the U analogue) is
  nondecreasing near 0 at a.e. E with 1 <= r <= k - 1, then m = n - 2r a.e. Proof = Kotani-Simon Theorem 6.6 with Lemma
  III.4.5(i). Open: the j largest rho_i separately (conjecture, stated in the text with the proved cases).

## 2026-12-17: Teschl's papers and Part V (RD: "Gerald has his papers available https://www.mat.univie.ac.at/~gerald/ftp/index.html"; "He is a fantastic resource")

- Read Gesztesy-Teschl (PAMS 1996) in full and Gesztesy-Simon-Teschl (J. d'Analyse Math. 1996), Sections 3-4 and Appendix B
  (details in `notes/literature.md`).
- Finding: Part V's tau = int_x^infinity |f|^2 (no constant 1) is the gamma = infinity limit of double commutation; for
  Schroedinger operators that limit is the isospectral Dirichlet flip of GST, which keeps G(z, x0, x0) when psi(mu, x0) = 0.
  So Theorem V.3.1(iii) has a Schroedinger analogue in the literature; what it adds is that lambda_0 is free in the upper
  half-plane instead of being a Dirichlet eigenvalue.
- Part V: [GST] added to the bibliography; credit in the introduction ("What is known"), at the start of Section 3, and in
  the status note of Theorem V.3.1 (theorem and equation numbers of GT and GST).
- New check `spectral/checks/check_schrodinger_flip.py` (3 s): Mathieu 6 cos(2 pi x), x0 = 0.17, first two gaps; flipped
  potential periodic, discriminants agree to 6e-13, G(z, x0, x0) to 2e-12, G at x0 + 0.3 changes by 0.7% to 140%.
- Then (RD: "read the papers"): read Gesztesy-Krishna-Teschl (CMP 1996), Egorova-Michor-Teschl (Math. Nachr. 2009) and Teschl
  (Bull. LMS 2007). Part V: [GKT] in the status note of Proposition V.2.3 (xi at one site leaves the signs sigma_j, their Theorem
  4.3); [EMT] and [Te07] in the status note of Theorem V.3.5 (the phase shift D(x0) + sum (tau P_j - P_j) is the counterpart of their
  2 A(lambda^_1), Lemma 4.2; same background at both ends iff sum (tau P_j - P_j) ~ 0, the reflectionless counterpart of Te07
  Theorem 3.7). No new mathematics; no check needed beyond the existing check_background.py (the phase shift is tested there).

## 2026-12-17: the window eigenvalues are not monotone one by one (RD: "keep working")

- Read also Gesztesy, Ratnaseelan and Teschl, "The KdV hierarchy and associated trace formulas" (Oper. Theory Adv. Appl. 87, 1996):
  Section 5, the ODE (5.20) for G(z, x, x) and the recursion (5.22) for the high-energy coefficients (Gelfand-Dikii), Theorem 5.4
  (moments of xi, citing GHSZ). Paper 1 already credits Gelfand-Dickey and Part I GHSZ; no change to the papers.
- Isospectral sets for periodic coefficients: still needs McKean, "Boussinesq's equation on the circle" (CPAM 34, 1981), not available.
- The conjecture after Proposition III.4.6 ("each eps*rho_i nondecreasing") is false. Free i d^5 in closed form (Gram matrices of
  exponentials over (-inf, 0] and [0, L]): E = 1, L = 3, the second eigenvalue decreases for 0.1 < eps < 0.4; L = 6, the sum of the
  logs of the two largest decreases at small eps (n = 5, 7, 9). Also the strong quasi-periodic coefficients at E = 3.0, L = 6. All
  these are at energies with r = k, outside the hypothesis. The largest eigenvalue and the product were nondecreasing in every
  case (200 free cases, n = 5 to 13; six quasi-periodic cases with L = 6, 12).
- The decreases are O(eps) (at most 0.76 eps). Proposition III.4.6 now assumes only Lambda_j(delta) <= Lambda_j(eps) + C_1 eps for
  delta < eps (the proof is unchanged up to the constant). For n = 5 the hypothesis concerns only the largest eigenvalue.
- check_weyl_split.py part E (closed form, mpmath, 3 s). Trap met again: pmap with arrays of different shapes (p_+ depends on n);
  padded with NaN.
- Open: the largest eigenvalue (n = 5) or the j largest up to O(eps). The quotient form: 2 eps rho_i are the max-min values of
  int_0^L |u|^2 / int_{-inf}^0 |u|^2 over u in N_-(E + i eps).

## 2026-12-17: higher_order_green_sigma.md (RD: "downloaded a new md file on related work")

- File: ~/Downloads/higher_order_green_sigma.md ("Beyond Boussinesq: Green's functions and algebraic geometry for L_N"; not
  copied into the repository). It explores Question 1 of paper 1 (order p >= 4).
- Checked independently (scratch scripts formal.py, genus6.py in the session scratchpad):
  - the (r, f) system (Riccati R(r) = z and Q_r^t f = 1), through its formal solution: K_s = res L^((s-1)/N) for N = 3, 4, 5,
    s = 2..5 (second route: own pseudo-differential code), K_s = 0 for s = 1 mod N; for N = 3, K_2 = q_1/3, as in paper 1;
  - the displayed K_2..K_5 for L_4 and L_5: correct except a misprint, K_5 for L_5 has -2c'/5, not -2c''/5 (weight 5), and
    in the formula for d the last term is c'/2, not c''/2;
  - the rational example L_N T = T D^N, T = D - 1/x, N = 4, 5, 6: operators, psi, psi*, concomitant 1, f (exact);
  - the row recursion M_{j+1} = (r - D) M_j + u_{N-j-1} M_0 for M_j = adj(y - J)_{1,N-j}: exact, modulo F, on the genus-6
    (4, 5) pair of checks/check_anyp.py (noncyclic curve);
  - the coefficients of L_4 from the Green's differential: u2 = 4 K2, u1 = u2' + 2 K3, u0 = 4/3 K4 + u2^2/8 - u2''/12 + u1'/2,
    K5 = 0, and K_s = e_s - sum_k c_{k,s-1} wp_1k (Laurent comparison with Proposition 7.3), exact at x = 0 on that pair; the curve
    terms e_2, e_3, e_4 = -2/3, -3, -3/2 are not zero there, so the cyclic simplification K_s = -wp_{1,s-1} does not apply.
- Not checked: the novelty (the tetragonal Abelian-function literature, e.g. England and Eilbeck on the cyclic (4, 5) curve, not
  read); the "canonical interpolation basis" R_s of its Section 7 beyond what the recursion gives.
- Proposed to RD: (1) add the verified part to paper 1 after reading the tetragonal literature; (2) a paper of its own: not
  advised (mostly known or in paper 1); (3) a targeted search on topological recursion. RD: "1 and 3 for now then".

## 2026-12-17: Proposition 7.4 of paper 1, and the topological recursion literature (RD: "1 and 3 for now then")

- Added Proposition 7.4 (prop:higher) at the end of Section 7 (no number changed): (i) a_{i+1,k} = B_i(r) a_{1k} and the row
  recursion M_{j+1} = (r - d) M_j + u_{p-j-1} M_0 for any p (from adj = F_y w v, v' = -vU); (ii) the pair (r, f) solves
  R(r) = z, Q_r^* f = 1, uniquely as formal series; K_1 = 0, K_2 = u_{p-2}/p; for p = 4, u2 = 4K2, u1 = u2' + 2K3,
  u0 = 4/3 K4 + u2^2/8 - u2''/12 + u1'/2; (iii) K_s = e_s - sum_k c_{k,s-1} wp_1k with c, e of (36) (kappa = 1/zeta), so
  u_{p-2} = p e_2 - p wp_11. For p = 3, (iii) contains Theorem 8.1(ii) at t = 0 (first written with my own c_{k,s}; the page
  review showed the clash with (36), and the notation of Section 8 was adopted).
- Proof of Q_r^* f = 1 without the concomitant formula: write v w_{psi h} = sum c_i h^(i); (v w_u)' = psi^* (L - z) u gives
  f b_i = c_{i-1} + c_{i,x}, and the sum telescopes to c_0 = vw = 1.
- Credited: Nakayashiki (sigma is a KP tau function); England and Eilbeck, J. Phys. A 42 (2009) 095210, Theorem 8.1 (wp_gg in
  their numbering = our wp_11 solves a KP equation for (n, s)-curves, n >= 4; their u_6 has weight 1; read); Gelfand-Dickey for
  K_{s+1} = res L^{s/p} (checked by computer for p <= 5, s <= 4, not proved for p >= 4 in the paper). No novelty claimed; the
  Gelfand-Dickey literature was not searched for (i) or the p = 4 formulas.
- Question 1 shortened: the open part is a polynomial closed system for f and p - 2 companions (r has poles on D(x)).
- Check: checks/check_higher_order.py (from the scratch scripts formal.py and genus6.py, plus a closed-form test of
  Q_r^* f = C(psi, psi^*) on the rational operators), ALL PASS, 75 s. Lint trap: lambdas inside loops (B023), replaced by functions.
- Topological recursion, read: Bergere-Eynard (arXiv:0901.3273) and Bergere-Borot-Eynard (arXiv:1312.4237): rank-one projectors
  Psi E_a Psi^-1 as here, with the companion matrix, but for the string equation [P, Q] = hbar, not commuting operators; they
  prove topological recursion for genus-0 semiclassical curves only and expect it to fail for g > 0; their W_1 corresponds to
  y dx, not to the Green's differential. Seiberg-Shih (hep-th/0312170): the (p, q) minimal string curve T_q(x) = T_p(y), genus
  0 with nodes (crossings, not solitary points), so not an M-curve construction. Bertola-Dubrovin-Yang (arXiv:1610.07534,
  1508.03750): already cited in paper 1. Nothing added to the papers from this reading.

## 2026-12-17: the research project on topological recursion (RD: "start work on this unless the current papers have gaps or problems left")

- Gaps first: none found beyond the open questions the papers state. One overstatement fixed in paper 1: the Computations said
  check_anyp.py confirms the motion of D(x) "to 50 digits"; it computes with 50 digits and asserts 30. Now "to 30 digits in a
  computation with 50 digits".
- The project (determinantal correlators of the projector at positive genus against topological recursion) is largely done:
  - Dubrovin, Algebraic spectral curves over Q and their tau-functions (arXiv:1807.11258; in Integrable Systems and Algebraic
    Geometry, vol. 2, Cambridge University Press, 2020, 41-91, as quoted by Zhou): Main Theorem, for n x n matrix polynomials
    with distinct leading eigenvalues, tr Phi(Q1)Phi(Q2)/(z1 - z2)^2 dz1 dz2/(R_w R_w) = theta(Q1 - Q2 - u0) theta(Q1 - Q2 + u0)
    / (theta(u0)^2 E^2), and the N-point formula (N >= 3) = sum d^N log theta omega...omega, with Phi = (R(z, W) - R(z, w))/(W - w).
  - Dubrovin, Approximating tau-functions by theta-functions (arXiv:1807.03377; Commun. Number Theory Phys. 13 (2019)
    203-223, as quoted by Zhou): KdV, Theorem 1.4 (N-point functions of the matrix resolvent define the tau function).
  - Zhou, arXiv:2603.07636 (already cited in paper 1 as [Z]): Theorem 1, the same for the Gelfand-Dickey hierarchies (one point
    at infinity, our case); Proposition 3 = Fay's identity form for N = 2; (127) the Szego-kernel form, credited to Kawamoto,
    Namikawa, Tsuchiya and Yamada (CMP 116, 1988; not read).
  - Borot and Eynard, Geometry of spectral curves and all order dispersive integrable system, SIGMA 8 (2012) 100,
    arXiv:1110.4936 (abstract and introduction read): the topological-recursion side at positive genus, a non-perturbative tau
    function with theta functions, Hirota checked to two orders and conjectured to all orders.
  - Eynard and Marino, arXiv:0810.4273, downloaded, not read.
- Done: checks/check_npoint.py tests the Dubrovin-Zhou formula on paper 1's projector in genus one (p = 2 KdV, p = 3 with
  m = 2), N = 2 (x-derivative), 3, 4, exactly modulo F; with Proposition 7.4(iii) it predicts -d_x^{N-2} wp_11 du^N, and the
  sign of N = 3 confirms that x moves u(D(x)) by +e_1. ALL PASS, 17 s. Paper 1: intro item on BDY/Zhou extended, a paragraph
  after Theorem 7.2 with the formula and the test, Computations, bibliography [Du20].
- Not done, and not advised now: the comparison with topological recursion itself (Borot-Eynard's conjecture), which is far
  from the papers' methods. Genus >= 2 tests need all wp_klm.

## 2026-12-17: multiplicity n - 2r for every odd order (RD: "follow your suggestion", the n = 5 case of Proposition III.4.6)

- Instead of the monotonicity of the largest window eigenvalue, a different route closed the question for every odd order:
  Lemma III.4.7 (lem:sublip): a subharmonic function s near a real interval has s(E +- i eps) >= s(E) - C(E) eps for small eps at
  a.e. E (Riesz decomposition; the potential of the Riesz mass in the upper half plane is controlled by a maximal function
  M(E) = (1/2 pi) int K dmu, K(t, eta) = 4 eta/(t^2 + eta^2) + log(1 + eta^2/t^2)/eta, int K dt = 6 pi, so M is integrable).
  Theorem III.4.8 (thm:strip): T_j = gamma_1 + ... + gamma_j is subharmonic on all of C (Craig-Simon), so T_j(E + i eps) >= T_j(E)
  - C eps; Re w = T_{p_+} has d/d eps = Im E[G] bounded at a.e. E, so T_{p_+}(E + i eps) <= T(E) + C eps; the difference is the
  central sum, <= sum_{j < i <= p_+} gamma_i(E) + 2C eps = 2C eps at r(E) = j. The U side by the duality
  Phi(x, conj lam)^{-1} = B(0)^{-1} Phi(x, lam)^* B(x) (kappa^U = kappa; this was "not proved" in the status note of
  Proposition III.4.4). Then Proposition III.4.4(ii) gives m = n - 2r a.e., all odd n, all r.
- Why the earlier attempt (1) in the status note of Proposition III.4.4 failed: it used the superharmonic t = Re w - T_j on the
  upper half plane only; a zero boundary value gives no rate. Subharmonicity across the axis does.
- Check: spectral/checks/check_strip_odd.py (45 s, 7 cores): A the maximal-function inequality (exact formula, 400 random point
  masses accumulating at the axis, 2000 E x 60 eps); B n = 5 at r = 1 (weak E = 2.5, strong E = 0.5): (T_1(E + i eps) - T_1(E))/eps
  = 0.019-0.020 and 0.105-0.106, (T_3(...) - T_3(E))/eps = 0.119-0.132 and 0.328-0.340, differences = the window check's
  (kappa_2 + kappa_3)/eps; C duality to 1.2e-4.
- Text: abstract and introduction of Part III, the remarks after Proposition 4.1, Theorem 4.2, Proposition 4.4 and the status of
  Proposition 4.6 now point to Theorem 4.8. Proposition 4.6 is kept (correct, now unnecessary).
- Not done: n >= 7 numerically; the literature after Kotani-Simon (including the strip) was not searched for this argument; the same
  argument should give Kotani-Simon Theorem 7.2 without their Theorem 6.6 (not written).

## 2026-12-17: "higher_order_green_sigma (1).md", Parts II and III (RD: "fresh md file"; before it, pasted text on Jost functions)

The new note (Downloads, 21:46, 80,906 bytes, written by another AI) keeps the old Sections 1-9 and adds Part II (Sections
10-17: half-line split of the resolvent identity, C_reg = -tr(P_z^2)/2, interface overlap determinants D_m, the Zhou/Fay
theta form, a rational dressing test for N = 4, 5) and Part III (Sections 18-24: D_2 as a ratio of mixed Evans determinants,
the finite-slab Fredholm determinant as an Evans determinant, the long-slab limit F (d(w)/d(z))^m -> D_2 on a periodic
background, C_reg as a cross-cut resolvent trace, the dressed example with Jost determinant 1 and D_2 = D_2^0 (1 - gamma^2 /
(x + i)^2)). It claims no priority and says the novelty is not checked. Not in any paper.

Checked independently (scripts in the session scratchpad, slab/slab_check.py and slab/dressed_check.py, under 2 s each):
- Constant coefficients: the long-slab constant D_2^0 is the Kac-Akhiezer constant E(sigma) of Widom (arXiv:math/0605076,
  eq. (3)) for sigma(xi) = ((-i xi)^N - w)/((-i xi)^N - z), and the bulk factor is G(sigma): agreement to 5e-16 for N = 3, 4, 5
  (both ranks), 6, also by residues. So the free case of Section 21 is a known theorem; the note does not say so.
- Periodic background (L = D^N + 0.1 cos 2 pi x for N = 4, 5; L_3 with q_1 = 0.3 cos, q_0 = 0.2 sin): a Nystrom Fredholm
  determinant (48 Gauss points per period, Floquet kernel) equals the Evans formula of Section 20 to 5e-10 (N = 3, 4) and
  3e-14 (N = 5) for m = 1..8 periods, and F (d(w)/d(z))^m - D_2 falls 1e-3 -> 2e-7 (N = 4, 5) and 5e-4 -> 3e-9 (N = 3). The
  note's own periodic test evaluated its spectral sum, not a Fredholm determinant; the numbers agree with it (N = 4: 9.2e-4 at
  m = 1, 2.6e-7 at m = 6).
- Section 23: D_2 = D_2^0 (1 - gamma^2/(x + i)^2) to 1e-40 for N = 3, 4, 5 at x = 0.3, -1.7, jets from sympy derivatives.
  For N = 3 the dressed operator is q_1 = -3/s^2, q_0 = 0 (s = x + i).
- References: all three exist; publication data confirmed on Crossref (literature.md).
Open: literature on Szego-type theorems for periodic (non-convolution) backgrounds not searched; Prop. C (theta third
derivatives) untested on a nonsingular curve (the note says so).

## 2026-12-17: Theorem III.4.8 tested for n = 7 (RD: "commit and push and keep going")

check_strip_odd7.py: H = i d^7 + symmetrized a d^5, b d^3, c d with quasi-periodic coefficients around the symbol
k (k^2 - 1/4)(k^2 - 1)(k^2 - 9/4). At E = 0.14 (r = 1) and E = 0.45 (r = 2) the ratio (kappa_{r+1} + ... + kappa_4)/eps is
flat for eps = 0.02 ... 0.0025 (1.63-1.68, 0.27-0.21); exponents symmetric to 2e-4; duality to 7e-5. 17 s on 7 cores.
Trap: a first family around k (k^2 - 1)(k^2 - 4)(k^2 - 9) at E = 18, 60 passed too, but all increments were about 0.001
(steep symbol), and the relative spread test failed on values near zero; rescaling the roots made the test discriminating.
Status note of Theorem III.4.8 updated ("Not tested: n >= 9").
Then (RD: "are we making progress or finding others already did the work"): arXiv search for Kotani theory beyond the strip.
Oliveira-Carvalho (Oper. Matrices 2022, arXiv:2105.11524) do block Jacobi operators along Kotani-Simon Theorem 7.2 (even
multiplicities only); cited in Part III after Theorem 4.8, status note updated (arXiv only, MathSciNet not searched). Nothing
for odd order. Details in notes/literature.md.

## 2026-12-17: literature for Theorems I.5.1 and III.3.4 (RD: "keep working", after "so what looks new in the 6 papers")

Mogilevskii (IEOT 82, 2015, arXiv:1307.6741) has the half-line, exit-space form of the protected channel: unequal deficiency
indices give a Lebesgue block of dimension n_- - n_+ in the spectral function, so sigma_ac = R. Credited in the status notes
of Theorem I.5.1 and Theorem III.3.4; the whole-line statement for H itself on L^2(R) was not found. Everitt-Krishna Kumar
(1976) and Hinton-Schneider (2006) added to the papers to obtain.
Also: Theorem I.6.3 status note records the Weyl-Yurko search (no local theorem for order >= 3 found).

## 2026-12-17 — Part III, second review of the multiplicity theorem

RD asked to “continue as you plan” and explained the goal of exploring original work. See notes/part-iii-guide.md.
The earlier proof of III.4.1(iii) counted jets of nonpositive rate at both ends without excluding decay at just one end.
The two-sided Oseledets splitting gives the identification and a min-max comparison matches multiplicities. Added a
discrete-time reduction on the coefficient path space, measurability details, and the same argument for III.2.2.
The density argument now covers order three directly. Clarified the fixed-energy conclusion in III.4.4 and the notation
for the backward space U. In III.4.8 the integrated logarithmic kernel estimate gives the needed subsequence by Fatou
without the derivative formula for w. Kept III.4.7 for the stronger all-heights argument. Added III.4.9 (cor:center),
identifying the density range and its signature and deriving the single-channel formula by a trace. No priority claimed.
check_density_center.py passed for three energies with A = 0, 0.25 and seven logarithmic kernel heights. Also passed
check_strip_odd.py, check_strip_odd7.py, check_chiral.py, check_acmult_odd.py, check_weyl_split.py. Both PDFs built cleanly.
The earlier review in Downloads predates the present boundary argument. The multichannel question in the guide remains open.

## 2026-12-17 — RD asked to continue in spectral density

Added Theorem III.4.10 (thm:meanflux) and a section in notes/part-iii-guide.md. The common positive directions
of the left and right Weyl spaces inside Z come from the generalized eigenvalue problem for the flux J and
mean M. For averaged-orthonormal solutions, K = sum of initial outer products divided by twice the absolute
flux, and (2KB)^2 is the identity on Z. Proof uses the covariant density frame, Birkhoff on the unitary
extension, and the mixed Lagrange identity at distance t/eps. The exceptional-set argument uses integrability
of tr K and bounded endpoint jets on fixed windows. The finite-dimensional ambiguity of flux alone does
not establish nonuniqueness for two operators. No priority or independent referee check.
check_multichannel.py (46 s) and check_density_center.py passed. At length 2048 relative errors against the
complex-energy density were 0.000722 and 0.000710 on opposite sides, with relative change 0.0000078 on halving
the three heights. Quasiperiodic test assumes r = 1 and uses a finite length. See notes/literature.md.

## 2026-12-17 — Referee pass on III.4.10

Replaced the exceptional-set split by a squared quotient D_N with the extra squared norm of the
projection in its denominator. D_N is bounded by two even at arbitrarily small angles. In the
scaled integral the cost of this extra term is controlled by the integrable trace of K and the
bounded amplitudes on compact intervals. Send epsilon to zero before increasing N. Expanded the
sign, equicontinuity, measurability and Fubini steps. The statement is unchanged.
check_meanflux_limit.py passed for exact oblique projections and for the order-five examples on both
half-lines. check_density_center.py and check_multichannel.py also passed. Both PDFs compiled cleanly.
See notes/publication-review.md for remaining caveats.

## 2026-12-17 — RD “continue” on spectral density

Compared III.4.10 with the averaging construction in Johnson, Novo and Obaya (2000),
the boundary identity of Ge, Jitomirskaya and You (Theorem 7.4(3)), and the two-dimensional
rescaling of Eichinger, Lukić and Simanek. See notes/literature.md for the sources and limits.

Added Corollary III.4.11 (cor:greenprofile), the scaled L² approximation to the Green function
on each entire half-line and its tail masses. The sign must use upper-half-plane energy on both
sides. At the source the radicals affect the jump but have zero limiting flux. The full norm
identity closes the argument at infinity. The new check_green_profile.py integrates all cells
by geometric sums including evanescent modes in the exact solution. Six examples passed in
0.4 s. The other three density scripts passed, and both Part III PDFs compiled cleanly.
Priority and independent verification of the preceding theorems remain open.

## 2026-12-17 — RD “continue” from the resolvent profile to transport

Added Theorem III.4.12 (thm:velocity). The channel velocity is −b. The proof extends III.4.11
to compact sources and both energy signs, projects before integrating, then uses Plancherel
at a family of rates, a commutator bound and uniqueness of Laplace integrals. A separate
position cutoff and interpolation control the current on D(H) and position on D(H) intersected
with D(Q), restricted to the absolutely continuous subspace. Only the bounded tests are
asserted for every absolutely continuous state. See notes/publication-review.md for the audit.
check_velocity.py passed in 0.4 s for free second order and free and periodic fifth order,
both time directions and a free Laplace test. The four earlier density scripts passed too.
Both versions of Part III compiled cleanly. No independent verification or priority claim.

## 2026-12-17 — RD “y” on attempting to break III.4.12

Rechecked the proof and followed its dependencies through the density, splitting and window
arguments. No counterexample to the stated result found. Replaced the subsequence argument by
positive finite combinations of exponential weights concentrating at time one. Made the spatial
cutoff error explicit after the upper limit in time. The counterexamples in publication-review.md
show why equicontinuity, the absolutely continuous projection and the tail estimate matter.

Added the unnumbered zero-energy packet calculation after thm:velocity. The identity for L₃ on
u F(s) and a bounded correction to the coordinate give speed 4/mean(u²) directly. The time
interval grows with the width of the initial state. This checks the normalization separately
from the long-time theorem for fixed data. In check_velocity_audit.py the width-64 forward
and backward centroid speeds are both about 3.75422 against 3.75358. The first box was too
small for the edge-mass check. See numerical-traps.md. The 11 selected checks passed, both
PDFs and the HTML conversion were clean, and the changed pages were inspected. The work is
an internal mathematical review. Originality and independent verification remain open.

## 2026-12-17 — RD "2nd pass": Claude's line-by-line audit of Theorems III.4.10 to III.4.12

ChatGPT wrote Corollary III.4.9, Theorems III.4.10, III.4.12 and Corollary III.4.11 (uncommitted at the time). Claude read the
proofs line by line (Part III, lines 1863-2461) and found no gap. Steps checked, with the reason each holds:
- Theorem III.4.10. Covariance K(T_x omega) = Phi K Phi^*: P similarity, B(x)^{-1} = Phi B(0)^{-1} Phi^*. The frame
  X_0 X_0^* = K makes the time-one cocycle unitary; the skew product with Haar measure on U(d) need not be ergodic. The
  forward and backward means are the same conditional expectation, positive because a solution vanishing on [0, 1] is zero.
  D_N tends to 0: the top r singular directions are killed, and the complementary ones tend to the nonpositive flags,
  whose intersection is Z. The bound ||(1 - Pi_x) w||^2 <= D_N(T_x omega) q_N, with Cauchy-Schwarz and the flow ergodic
  theorem (the flow is ergodic in Section 2), closes the claim. The limit equation gives a_j(t) = a_j(0) e^{-t/b_j}. The
  bound O(1 + sqrt t) excludes b_j < 0, and inertia gives equality of dimensions.
- Theorem III.4.12. Plancherel in time (as in Damanik-Tcheremchantsev, eq. (14)). The profile of R(E + i delta) f at
  distances r/delta holds at a.e. E for the fixed realization; the good set of E does not depend on the source g. Fatou
  is applied to phi and to 1 - phi: their sum is exact for every T, and it equals the sum of the limits because the channel
  representation is unitary (Im G = (1/2) sum |psi_j|^2/|b_j|). So no domination uniform in E is needed. Individual
  times: p(s)^m is a finite sum of exponentials, peaked at s = 1, with F_T Lipschitz uniformly in T >= 1 on D(H).
  Cutoff removal: (A - A_L) has coefficients vanishing on |x| <= L, a commutator bound on eta(Q/L)^2, and interpolation,
  which gives C R^{-1/(2n)}.
Points that could be written out more fully (presentation, not gaps):
- The sign and projection bookkeeping of the compact-source claim (lines 2282-2301) is "the same proof".
- Joint measurability in (omega, E) for Fubini is asserted.
- check_velocity.py tests only free and periodic coefficients, where the splitting is uniform.
Second order: on {gamma = 0} one has r = 0 and Z is everything, so Pi = 1 and the D_N step is empty. The inputs are
Kotani theory and the Weyl-Titchmarsh kernel formula. The velocities are +-1/(pi k'(E)), k the integrated density of states.
Scratchpad test (not in checks/), almost Mathieu, lambda = 0.5, golden frequency, phase averaged:
- the limit of <n^2>/t^2 predicted from periodic approximants (period up to 610, Hellmann-Feynman) is 0.5231;
- direct evolution with 48 stratified phases gives 0.5273, 0.5256, 0.5240 at t = 400, 800, 1600;
- the free case gives 2 on both sides.
This case is covered by Ge-Kachkovskiy (arXiv:2009.02896). Related work, abstracts only:
- Kachkovskiy (arXiv:1505.07150): group velocities (2/pi) dE/dN, quasi-periodic XY chains;
- Zhang-Zhao (arXiv:1512.02195): beta^+- = 1 for analytic one-frequency operators with purely a.c. spectrum;
- Zhao (arXiv:1507.08909, 1604.00210).
The Damanik-Malinovitch-Young survey (arXiv:2403.19618), Open Questions 4 and 5, asks about every operator in a class. An
almost-every-omega result would not answer them as posed. Novelty not checked.

## 2026-12-17 — RD "1" (write the second-order version as a separate note), then "then commmit and push"

Checkpoint commit 4add655 first: ChatGPT's Part III results, the audit, Mogilevskii; all six papers built clean, the six
new check scripts passed. Then the new note `ergodic_velocity.tex` (9 pages): ergodic discrete Schroedinger operators
H u(n) = u(n+1) + u(n-1) + f(T^n omega) u(n), f bounded, T invertible ergodic (the setting of Damanik's survey of Kotani
theory, arXiv:math-ph/0605054).
- Theorem 1.1: for a.e. omega, U_t^* h(X/t) U_t f -> h(V) f, and the current converges, for every f in H_ac. Also
  t^{-1} U_t^* X U_t f -> V f for f in H_ac and D(X). V has the eigenvalues +-1/(pi k'(E)) on each fibre E in Z, and
  0 < v <= 2. The average of ||V P_ac delta_0||^2 over omega is (1/pi^2) int_Z dE/k'.
- Lemma 3.1: with the Weyl solution phi at E+i0 normalized by W(conj phi, phi) = i,
  G(n, m, E+i0) = i conj(phi(min)) phi(max) and |phi(n)|^2 = Im G(n, n).
- Lemma 3.2: means along the orbit, by Birkhoff's theorem and a skew product on the circle.
- Theorem 3.5: the mean of phi^2 vanishes, from the averaging Lemma 3.4 and the growth bound O(1 + sqrt r).
- Proposition 4.1: the unitary representation with two channels.
- Proposition 5.1: the resolvent at distances 1/delta.
- Theorem 6.1: the dynamics (Plancherel, Fatou on h and 1 - h, the kernels p^j, the cutoff X_L).
Inputs from Damanik's survey (read): (9), (10), (12), (14), (21), (24)-(26), Theorem 5 (Kotani 1997).
Check: spectral/checks/check_schrodinger_velocity.py, 48 s, ALL PASS.
- Free operator: exact.
- Period three: pathwise for each phase to 1e-5.
- Almost Mathieu, lambda = 0.5: pathwise for four phases to 0.5%; the mean of phi^2 at most 0.005 against the
  mean of |phi|^2 of 0.75 to 1.22.
Literature: the Damanik-Malinovitch-Young survey (Sections 2 and 4, Open Questions 4 to 7), Kachkovskiy CMP 345 (2016,
Theorems 3.1 and 3.2), Ge-Kachkovskiy CPAM 76 (2023, Theorems 2.1 and 2.2), Zhang-Zhao CMP 351 (2017, Theorem 1). RD
downloaded the last two papers to the Desktop; they were copied to literature/web/transport. Not found there: an
almost-every-omega statement for general ergodic potentials. MathSciNet not searched; novelty not checked.
Traps:
- The first run's eigenvalue-spacing estimator of k' was biased (0.59 against 0.523).
- Almost Mathieu phases theta, theta + 1/2 and -theta give equal <n^2>.
- E = -1.1 lies in a gap for lambda = 0.5.
- The Weyl solution at E + i eps decays over the averaging window: bias 2 eps L / v.
Open:
- Jacobi matrices with ergodic off-diagonal terms.
- The continuum operator -d^2 + V.
- Every omega, as opposed to almost every.
- The mean of phi^2 = 0 in the literature (Deift-Simon 1983 not read; read on 2026-12-18, see below).

## 2026-12-18 — RD "continue", then "1st one downloaded": Deift-Simon and Breuer-Ryckman-Simon read

RD downloaded Deift-Simon (CMP 90, 1983) from Project Euclid (auto mode blocks Claude's curl there);
Breuer-Ryckman-Simon (arXiv:0905.3724) was fetched from arXiv. Both are in literature/web/deiftsimon/.
What they contain (details in notes/literature.md): Deift-Simon Theorem 7.1 is Lemma 3.1 and the mean of |phi|^2 of
the note (continuum; Kotani's theorem identifies the mean with pi k'); Breuer-Ryckman-Simon Theorems 2.1-2.3 give
Proposition 4.1 and the direction of motion, Corollary 1.4 dynamical reflectionlessness of ergodic Jacobi matrices.
Changes to ergodic_velocity.tex: a sentence in the abstract; the paragraph "Earlier results on the two channels";
credits before Lemma 3.1 and Proposition 4.1; Remark 6.2 now quotes the Deift-Simon bound v <= 2 sin(pi k)
(Theorem 1.4); status notes narrowed to the speed, the convergence of X/t, the mean of phi^2 = 0 and the profile.
check_schrodinger_velocity.py, new part D: max v/(2 sin pi k) on the Bloch tables is 0.9130 (period three) and 0.9022
(almost Mathieu, 144/233). Run time 64 s. Built clean, 10 pages; page 9 looked at.
Then RD "2 downloaded" (not found on disk; the second try arrived as Desktop/"Download (1).pdf"): Simon, CMP 89 (1983)
227-234, read in full. It treats off-diagonal terms 1 only, so it does not give the Jacobi extension; it is the original
source of (K1), (K2) and the Green's function formula, now cited beside Damanik's survey in Section 2 of the note.

## 2026-12-18 — RD "attack next work", then "finish continuum": Section 8 of ergodic_velocity.tex

Chosen next item: the continuum -d^2/dx^2 + V (determinism for L_3 is already Theorem III.2.4(iii)). Added Section 8,
Theorem 8.1 (thm:continuum): for a.e. omega, velocities +-v(E), v = 1/m(E), m(E) = E[Im G(0,0,E+i0)],
1/(pi k') <= v <= 2 sqrt(E + M); (i) h(X/t) on H_ac; (ii) current on H_ac cap H^1; (iii) position on H_ac cap H^1 cap D(X).
Inputs: Kotani-Simon (CMP 119, 1988) with l = 1 for (C1)-(C3), Deift-Simon (7.7) for m <= pi k'. Equality m = pi k'
(Kotani 1997) is not used: not read for the continuum. New in the proof: the frame equation is the same (a' = -delta C a),
the limits at T_x omega follow from those at omega, the representation is proved by invariance of the range, and the
unbounded current is handled by a kinetic-energy localization estimate Q'(s) = O(1/L) for f in D(H).
Note retitled (no longer "discrete"), abstract and introduction extended. Script check_continuum_velocity.py (3.5 min):
numbers in the status note. Built clean, 13 pages; pages 1, 10-13 looked at.


## 2026-12-18 — RD "where would you work now? the core paper on greens function", "yes", then "make fixes but keep as one paper": referee pass on paper 1

Claude read all of `boussinesq_curves_green_sigma.tex` as a referee and reported before editing. No error that breaks a
theorem was found. RD asked for the fixes and to keep paper 1 as one paper (Section 10 stays). Changes (35 pages now):
- Theorem 10.3(ii): the step from sigma(u) = 0 to a real effective divisor was missing; now: a real class of degree g contains a
  real effective divisor (Riemann-Roch and a real function in L(D); Gross-Harris, Proposition 3.2 and its proof).
- Theorem 10.3(iii): "D' is nonspecial" was wrong (an effective divisor of degree g - 1 is always special); now dim L(D') = 1,
  so u_* is a smooth point of {sigma = 0} by the Riemann singularity theorem.
- Matveev-Smirnov paragraph: the ratio of the oval integrals is now proved nonconstant (lam^(-1/2) growth as r2 -> r1);
  tested in checks/check_matveev_smirnov.py (part 3).
- Theorem 8.2(i): uniqueness now for solutions holomorphic on a connected open set V; the divisor is nonspecial at every point
  by the lemma in the proof of Theorem 7.2. Theorem 10.1 now says that t is t_2.
- Introduction: a bullet "Real solutions" in "What was known" (Matveev-Smirnov; Dubrovin-Natanzon for KP-II, from which
  Theorem 10.1 follows, Theorem 10.3 being the counterpart of the converse; Harnack-Itenberg-Viro via Mikhalkin-Rullgard); item 6
  credits Dubrovin-Natanzon; the closing sentence lists only what was not found (Proposition 10.2's formulas, the conjectures and
  the counterexample, with He credited, Propositions 10.6 and 10.7). Acknowledgments: "Habilitationsschrift", not "thesis".
- Notation: in Section 10 the half-period of Bernatska-Skrypnyk is varpi (was Omega), the polynomial of Proposition 10.2 is Q(t)
  (was f), Delta(eps) is Xi(eps), in Proposition 10.6 f -> hat R, Omega -> calligraphic O, kappa -> ell, in Proposition 10.7
  sigma(i, j) -> sgn(i, j), the triangle Delta -> calligraphic T, c_0 -> a. Proposition 7.4(iii) and the remark after it use the
  index l in c_{k,l} (r is psi_x/psi there), and no longer refer forward to (8.2) for the definition.
- Citations: Gross-Harris read (Propositions 2.2, 3.1, 3.2 now cited by number); Martens cited as stated by Coppens
  (arXiv:2312.10804, new entry); Elkies-Kieffer Section 1.3 (ball arithmetic, inexact input); Komeda-Matsutani-Previato sentence
  reworded; Iliev's journal data. See notes/literature.md, "Paper 1, referee pass of 2026-12-18".
Open from the pass: Gautschi and Coppel not checked; IMRN article numbers; a public archive for the programs (the certified
counterexample) before submission.

## 2026-12-18 — Review for new research after d64e737

RD asked to “review files as they stand now and provide suggestions for improvement and next steps. Desire is to create new results in this field”. The top of notes/publication-review.md ranks projects across the seven manuscripts. It derives the moving contribution to the cubic density from III.4.10 and isolates the contribution from averaging singular measures. Equality on the multiplicity-one set remains open in this review.

* Paper 1 stays together. Added the count after Proposition 10.5 without changing numbering. The common periods of the logarithmic Hessian suffice. Real and imaginary translates both number 2^(r−1). Use independent classes, as in the journal example (80). check_real_translates.py passed both examples and 1,098 symmetric binary matrices. It checks the lattice algebra only. Paper 1 has no status environments, so the check record is here.
* ergodic_velocity.tex now credits the discrete vanishing mean to Avila, Last and Simon. Corrected the domain and exceptional sets, left frame and resolvent tail in Sections 1–6. In Section 8 the two Poisson bounds give m = pi k′ and hence the continuum speed formula in Theorem 8.1. check_poisson_velocity.py passed 45 scalar cases with maximum error 4.4e−16. The real-time result remains a candidate for independent review.
* notes/speed-envelope.md gives the proposed sharp bound, equality cases and quantitative estimate in a separate draft. check_speed_envelope.py passed symbolic discriminants and 51,419 periodic interior points with the exact remainder and two-step estimate. A reversed Bloch ratio in the initial test was caught by checking the current normalization and corrected. No priority claim.
* Additional checks passed for Matveev–Smirnov, discrete and continuum velocity, order five and seven strip tests, and the independent velocity audit. Built paper 1 (36 pages), the velocity paper (14 pages) and its no-status copy. No LaTeX warnings or leftover HTML commands. The two earlier velocity script edits after the long runs affect docstrings only. No external circulation.

## 2026-12-18 — RD “pursue 2,1, 3, 4”

The previous working changes were retained. No existing theorem was renumbered.

1. III.2.7 (thm:cell) gives almost sure pure absolute continuity for smooth independent cells whose law has a nonzero absolutely continuous component in eight parameters. The proof uses regularity of the transfer map, an order-two sublevel volume bound, and two independent cells to reduce possible singular energies to a fixed countable set. III.4.13 (cor:cubicdos) separates the averaged singular term and proves its vanishing on the zero Lyapunov set and for the new model. Equality on the general one-channel set remains open.
2. In notes/speed-envelope.md the improved defect identity gives square-root stability in the ensemble L² norm. Perturbing the period-three and period-six examples proves optimality of the exponent in both regimes.
3. notes/strip-velocity.md gives a proposed proof with identity hopping, bounded real symmetric blocks and arbitrary multiplicity strata. The nonperiodic argument needs independent review. A coupled periodic test checks the signs, the projected density and both speeds.
4. V.3.5 (thm:two) separates the finite analytic lists by a generic scalar at a nearby point. For arbitrary smooth bounded pairs a high-energy two-zero solution gives infinitely many competitors preserving the full two-site Green matrix. No common derivative bound is imposed. The eight-candidate slope gap was 0.40806 and the two nearby gaps exceeded 0.0004. The independent periodic Green comparison had error 1.48e−12.

Nine targeted scripts passed across the final checks: random_cell, cubic_dos, speed_envelope, strip_velocity, two_sites, background, chiral, density_center and velocity_audit. Parts III and V built with and without status notes, and both HTML conversions reported no leftover commands. The revised theorem pages were rendered for review. The checks are examples. Independent proof and literature review remain open. No commits or external circulation.

## 2026-12-18 — RD "fix inconsistenciies and stress text and review III.2.7"

Read as: fix the inconsistencies of the review of ChatGPT's changes, stress-test Theorem III.2.7 and review its proof.

- III.2.7, proof: the Lie-algebra step took the span of the derivative directions "at the chosen values". At amplitude zero
  these are the conjugates T^-k X T^k of one matrix; their real span has dimension at most 7, and 4 (bump in q_1) or 2 (bump
  in p) in the tests. Repaired: S_n spans over all real parameter values; invariance under conjugation and differentiation
  along curves make S_infinity a Lie algebra. The rest of the proof was checked (free cycle entries, Koranyi sublevel bound
  t^theta (sqrt t)^(2 theta), the sigma-null zero set of D, two blocks, ergodicity). The t^(2 theta) bound is on a regular
  box K with D != 0, with a constant depending on D: not a bound on E|G|^l over the whole law.
- New spectral/checks/check_cell_stress.py (281 s): the dimension count; the sublevel slopes at E = 0.18 (1.8 to 2.3, uniform
  and Cantor); the tail of |G(0,0,E+i0)| at amplitude 6 (uniform slopes -1.66 to -2.21; with 2e5 samples at E = +-0.7 the
  slope is -1.87 with local slopes approaching -2: the exponent 2 theta appears attained); E = 0 has tail s^-1/2.
  Traps: the sublevel slope is pre-asymptotic above t = spread^2 (notes/numerical-traps.md); at amplitude 1 |G| has no tail
  away from E = 0, and an energy grid through 0 is dominated by that exceptional energy.
- V.3.5(i): the hypothesis of the converse parts (no inserted eigenfunction vanishes at x_0) is now stated. V.3.6 status:
  the Schroedinger question was not examined; novelty not established.
- Paper 1: the count for journal Conjecture 3 of Bernatska and Skrypnyk is now Proposition 10.8 (prop:count), in a subsection
  at the end of Section 10 (no renumbering); status in the Computations paragraph names check_real_translates.py.
- Records: CLAUDE.md, README (rows for check_single_site.py, check_cell_stress.py, check_hidden_sites.py), part-iii-guide.md
  and publication-review.md no longer say III.2.7 needs an eight-dimensional a.c. component.

## 2026-12-18 — RD "3, 4, 5" (after "any natural next steps or should I wait for the papers from Lotfi")

RD also said: "before letters, I want to talk to friends in academia first" (recorded in CLAUDE.md, "Open, for RD").

- 3. Energy zero in III.2.7. For a bump in q_1 alone (p = 0) at E = 0, L_3 u = 0 is the symmetric square of
  y'' + q_1 y / 4 = 0 (products of solutions; checked in sympy), so the cell transfers lie in a 3-dimensional subgroup:
  12 cells have rank 3, against rank 8 for a bump in p. Hence 0 is in the exceptional set S for every parameter law, and
  the heavy tail s^-1/2 of |G(0,0,i0)| (amplitudes 1, 3, 6; s^-2 or lighter at E = 0.05) is explained. New remark after
  Theorem III.2.7; status note corrected; test 1b in check_cell_stress.py.
- 4. Audit of notes/strip-velocity.md: no error found; the hand checks, the citations (Kotani-Simon Theorem 7.2 on
  pp. 425-426; Damanik-Lukic-Yessen Theorem 1.6) and the steps left for an expert are listed at the end of the note.
  New test in check_strip_velocity.py: the projection identities of Section 1 on random non-periodic blocks, 1e-16.
- 5. Status note of Theorem III.4.8: the OpenAlex screening of the works citing Kotani-Simon, and Wang-Zhang-Zhou
  (arXiv:2607.25808), Theorem 1.2, whose zero-capacity region is empty in odd order. New bibitems BST26 and WZZ26.


## 2026-12-18 — RD “Claude made changes. Review and consider next actions”

Reviewed dfb7de7 and subsequent working changes. Kept Claude's all-parameter formulation in III.2.7 and the symmetric-square observation. The earlier history entry reporting ranks four and two is superseded. Conditioning at power 39 lost directions. Eight conjugates give rank seven in both tests, varied amplitudes give eight. Repaired the conjugate-energy backward solve in check_cell_stress.py, bounded temporary memory for Cantor draws, and compared with two direct solves to 4.9e-14. The full run passed in 243 s.

III.2.5(ii) (thm:chiral) now identifies the ordered nontangential boundary lines at each fixed energy of positive exponent, almost surely, by a mixed Lagrange estimate. III.2.8 (thm:zerotail) proves a tail asymptotic with exponent 1/2 for one nonnegative bump in q_1 and a bounded amplitude density bounded below near zero. The symmetric derivative of the averaged density-of-states measure at zero is infinite, although the measure is absolutely continuous. III.4.13 gives vanishing harmonic mean speed near zero. No earlier theorem number changed.

The new check_zero_tail.py (2 s) verifies the square, the Wronskian factor, an ordered boundary comparison and a Cauchy calibration. The eight targeted checks and the separate full stress run passed. Part III built with and without status, the HTML conversion had no leftover commands, and the changed pages were inspected. The reading copy of V was refreshed. The review records the open quantitative density problem and the proposed multiple-insertion argument. Priority and independent proof review remain open.

## 2026-12-18 — RD "ChatGPT did some work and left a handoff .md file": review of ChatGPT's changes

ChatGPT (Codex) left notes/next-directions.md and spectral/checks/check_zero_tail.py and changed Part III, the stress test
and four notes. Claude's review:
- Theorem III.2.5(ii): new fixed-energy proof by the Lagrange identities (null basis b, c, d; 2 delta ||g||^2 + |t|^2 <=
  C delta ||g||). Checked; correct, and stronger than the old almost-every-energy argument.
- New Theorem III.2.8 (thm:zerotail): at E = 0 for p = 0 and an amplitude density bounded and positive near zero,
  G_* = i / (2 (m_- - m_+)^2), P(|G_*| > s) ~ C_* s^-1/2, and nu((-h,h))/(2h) -> infinity. Each step checked
  (Furstenberg via an irrational elliptic element; bounded angular densities from the sign of d theta/da, which needs
  beta >= 0; pairing = 2 W^2; the tail constant; the rescaled measures mu_h). No error found. Damanik's Theorem 2.9 read.
- Correction of Claude's earlier claim: the span at zero amplitude at E = 0.18 has dimension 7, not 4 and 2. With 40
  conjugates the condition number of T^k exceeded 1e16 and a relative cutoff lost directions (confirmed independently
  with normalized columns: 7 significant values, the eighth 1e-14). The paper now says "at most seven".
- Cross reference fixed by ChatGPT: Theorem I.5.1 is I-thm:acmult, not I-thm:ac (Theorem I.4.5).
- check_cell_stress.py: the right Weyl line now uses the transfer at conj z (only the delta > 0 test is affected);
  test_mixed_energy added. check_zero_tail.py passes (1.6 s).
- Part III is now 54 pages; builds cleanly.

## 2026-12-18 — RD "commit and push and continue math": the rate of the density of states at zero (Conjecture III.2.9)

Direction 1 of notes/next-directions.md, for the model of Theorem III.2.8 (amplitudes uniform on [-1, 1], one bump in q_1).
- Numerics (scratchpad, then check_zero_dos.py): sqrt(E) E Im G(0,0,E+i0) -> about 0.30 on the real axis and
  sqrt(h) E Im G(0,0,ih) -> about 0.43 on the imaginary axis; ratio sqrt 2, as Karamata's Tauberian theorem requires
  for nu((-h,h)) ~ const sqrt(h). Same cells at all energies; heavy tails make the direct means noisy (sd ~ h^-1/4).
- Mechanism found: D(z) = 1/(-2iG) = Delta^2 - (i z / 2) N + ..., N = N_- + N_+ (quartic integrals of the
  normalized decaying solutions of y'' + q_1 y/4 = 0). At Delta = 0, y^2 is an L^2 eigenfunction of H at 0 and N/2 is
  the residue (spectral theorem; checked on tuned samples, ratio 0.49999). By the Lagrange identity the pairing of the
  Weyl solutions at h and -h is constant in x, which gives W_h(0) = h int y^4, half from each side.
  Picture: an eigenvalue eps of S = -d^2 - q_1/4 becomes a resonance of H at -2 i eps^2 / ||phi||_4^4; the square map
  gives |E|^-1/2.
- Added Conjecture III.2.9 (conj:zerodos): nu((-h,h)) ~ 2K sqrt(h), K = density of Delta at 0 weighted by N^-1/2;
  Remark III.2.10 (rem:zerodos) with the heuristic, the constants and the contrast with the Dyson singularity
  (Krishna-Bhatt, arXiv:2107.08518, Section 2 read). Numbers: K = 0.189 +- 0.002 (cell boundary, cell average),
  0.190 (middle of the cell); predicted nu((-h,h)) ~ 0.38 sqrt(h). Nothing beyond the residue is proved; the missing
  step is the approximation with an integrable error and a joint density of (Delta, N). No numbers changed.
- tools/tex2html.py now renders the conjecture environment (it numbered it already).
- Trap: a test of the constant from the direct mean at h = 1e-8 is useless (heavy tail); compare sample by sample
  with the model instead, and use h = 1e-6 for the direct mean.


## 2026-12-18 · Codex · RD “pick up from claude missing proof details”

Followed Claude's handoff at aae85a8. Replaced Conjecture III.2.9 by Theorem III.2.9 (thm:zerodos), same number. For the law of III.2.8 the mixed Lagrange identity yields $r_h-m=o(\sqrt h)$ and convergence of the half-line norms. Varying one full cell regularizes the match. Compact disc coordinates give uniform conditional bounds, including near slope poles. This avoids a joint-density assumption. The limiting Poisson integrals determine a compact moment problem, giving vague convergence to $(K/2)|t|^{-1/2}dt$ and $\nu((-h,h))\sim2K\sqrt h$. Remark 2.10 now separates the proved integrated error from the resonance heuristic. Removed the unproved bounded remainder at an embedded eigenvalue. The harmonic mean speed after III.4.13 is asymptotic to $\sqrt h/(2\pi K)$.

The conditional test check_zero_average.py passed (1.3 s). The independent second-order prediction was 2.50337016 and direct integration gave 2.50199524 at height 1e-9. check_zero_dos.py passed in 193 s, with the chosen bump giving $K=0.1894\pm0.0021$. The updated pathwise comparison passed separately, with scaled mean absolute error falling from 0.01324 to 0.00090. Other checks were chiral, cubic_dos, random_cell, single_site and zero_tail. Both PDF variants, page review, HTML conversion and lint passed. The handoff lists the remaining proof and priority checks. No claim of a pointwise density asymptotic.

## 2026-12-18 — RD "challenge III 2.9" / "proved now": Claude's review of Codex's proof of Theorem III.2.9

Codex had replaced Conjecture III.2.9 by Theorem III.2.9 (thm:zerodos), with a proof by averaging over the amplitude
of one cell, plus check_zero_average.py. Claude reviewed it.
- Proof read line by line, no error found. Checked by hand: the jet (1, 2r, 2r^2 + hn) of the real Weyl solutions
  at +-ih (left at ih, right at -ih, both lines by the signature (1, 2)), hence the exact identity
  Im G(0,0,ih) = 1/(2(r_- - r_+)^2 + h(n_- + n_+)); the pairing with f = (y/y(0))^2, giving
  2(r-m)^2 + hn = h int g f and ||g-f||^2 + 4(r-m)^2/h = ||f||^2 - n, so r = m + o(sqrt h) by Fatou; the identity
  4B_0(v,u) = |X(v)-X(u)|^2 + (1-|X(v)|^2) + (1-|X(u)|^2) and the deficit >= ch; the uniform conditional bounds;
  the moment argument for vague convergence (u = 1/(1+t^2) gives the kernel s/(1+(s^2-1)u)); the harmonic mean speed
  sqrt(h)/(2 pi K).
- Challenge numerics: new check_zero_laws.py for amplitudes uniform on [-3, 3] and [-0.5, 1.5] (494 s, ALL PASS).
  Two apparent failures were numerical. (1) [-3, 3]: a 3-sigma excess of the mean on 4e4 samples (heavy tails of
  N); on 4e5 samples the model mean is 0.288 +- 0.002 against (pi/sqrt 2) K = 0.296. (2) [-0.5, 1.5]: gamma(0) = 0.010
  and 300 cells were too few (cubic G 0.03 to 0.06 below the model); with 1200 cells the mean difference is 1e-5.
  Trap recorded in notes/numerical-traps.md. check_zero_average.py passes (1.3 s); check_zero_dos.py passes.
- Status note of III.2.9 extended (the two laws, Claude's reading). Review by an expert and priority still open.

## 2026-12-18 (evening): helper tools, proof-level referee pass, papers from Lotfi (Claude)

RD: "impliment in such a way that both models are aware", "then resume referee review of each theorem pending", and
"4 papers download after being provided by Lotfi".
- **Tools for every model.**
  - `tools/session_start.py`: run first; read-only.
  - `tools/claim.py` with notes/in-progress.md: claims of work in progress.
  - `tools/deps.py`: which results use which.
  - `tools/ledger.py --update`: hashes of statement and proof; marks reviews STALE when a result changes and CHECK on the
    results that use it.
  - `tools/run_checks.py`: records each run in notes/check-runs.json; `--stale`, `--list-stale`.
  - `notes/templates.md`.
  - The same session checklist is at the top of CLAUDE.md and in AGENTS.md. `.DS_Store` is git-ignored.
- **Referee pass, proof level** (verdicts in notes/review-ledger.md):
  - IV.2.3, II.5.1–5.4 (issue #6): OK. This is a re-derivation by the author model; Codex still has to read them.
  - All passages of Korotyaev 2019 and Badanin–Korotyaev (arXiv:1903.07411, 1112.4973) that the drafts quote were re-read
    in the sources and are accurate.
  - II.5.4: two presentation points (issue #10), fixed. The distance of the zeros of E_M in the segment case is
    (4|h|/√3)|a⁺a⁻|^{1/2}. The formula (2/√3)|htQ̂| holds only when P̂(n) = 0. The display of Δ_jl is now restricted to
    j, l ∈ {2, 3}.
  - III.2.7: OK, an independent reading except the Lie-algebra paragraph. Three compressed steps are listed for an expert.
  - I.5.1: OK (author model).
- **Papers from Lotfi Hermi** (notes/literature.md, "Papers from Lotfi Hermi"):
  - Behncke–Hinton 2008 and Deift–Tomei–Trubowitz 1982 were read for their statements. The MathSciNet export for item
    1(a) added nothing.
  - DTT already have the embedded eigenvalue of the decaying soliton (Remark 2, pp. 576–578) and exclude eigenvalues only
    by their General Assumption (19). Their (17) misprints p (μ² for μ³): check_embedded.py, new part C.
  - Behncke–Hinton sketch embedded bound states for compact modifications (§6.1). Their Theorem 6.2 is the multiplicity
    count of I.5.1(iii) and III.3.4 for asymptotically constant coefficients.
  - Parts I, III, IV and V were updated, with BH added to Part IV's bibliography. IV.2.3 now claims only the explicit
    construction.
- **Baseline run of all checks** (`run_checks.py --stale --skip-slow`, started this session). checks/check_nonspecial.py
  failed. The random values were assigned in set order, which varies with PYTHONHASHSEED. The failing draw had a double
  zero of Δ carrying two points of D(x) on different sheets, which the test did not allow. Fixed: sorted symbols,
  square-free factorization, k points over a zero of multiplicity k. Trap recorded.
- Builds of Parts I–V are clean, tex2html is clean, and pages II.30–31 and IV.12–13 were inspected. Nothing committed.

### 2026-12-18 (late night): velocity note, Section 9 (ergodic Jacobi matrices)

Request (RD): "continue with any tasks in Claude side. This could include weakening any assumptions if possible, addressing clear
extrapolations of theory etc"; "alternative or more elegant proofs would be welcome also, especially if the proof reveals some new
insight". Added Theorem 9.1 (thm:jacobi), Remark 9.2 (rem:readings), Proposition 9.3 (prop:dsjacobi) to ergodic_velocity.tex;
tested by spectral/checks/check_jacobi_velocity.py (17 s). Open: independent reading; literature for 9.3 with variable a.
Traps: the Weyl solution on a band is the Floquet solution with W(conj psi, psi)/(2i) > 0, not one with abs(multiplier) < 1; the
resolvent at E + i eps needs second-order Richardson near narrow bands (first order left 4e-5).

## 2026-12-18 · Codex · RD “claude is working. pick up your work”

Resumed the independent reading of #6 and #9 on the current tree after a7be3c8. The [ledger](review-ledger.md) records the verdicts. Part II, 5.1–5.4, now uses a relative multiplier coordinate, a uniform annulus of radii 1/8 and 8, and an invariant plane near the double multiplier. A defective block amplifies the quadratic error in an individual root. For Q=cos(2πx)+cos(4πx) and P=(π/√3)sin(2πx), the branch-point separation is 2h^(3/2)/√54 + O(h²). The script check_threepoint_collision.py checks the second-order Fourier coefficient and discriminant exactly, then measures the separation by independent contour moments at three couplings. The scaled values lie between 0.27167 and 0.27254. No general second-order classification or novelty claim.

The earlier IV.3.1(iv) proof uses both recessive jets for the derivative and a compact Fourier remainder for scattering. The current changes clarify the IV.2.2 certificate and Jacobi section of the velocity note. Checked the rendered changes in II (2, 22, 24, 26–29, 31–33), IV (11, 22–23) and the velocity note (5, 9, 14, 16, 18). See the handoff for tests and open questions.

### 2026-12-18 · Codex review of several hidden eigenvalues

RD wrote “new work for you saved.” Read Claude's draft of Part V, `thm:hiddenmany`. The [review](review-hidden-many.md) gives a shorter left perturbation argument and derives independent right masses, the distinction between first and second derivative observations, and a finite Gram formula. [Issue #12](review-ledger.md#issue-log) records the threshold point to fix. The manuscript stayed with Claude. Downloaded arXiv:1805.09711v2 and compared its §2 with the fixed-time coefficient algebra. Priority remains open.

The original random fit was stopped after eight minutes. The revised check_hidden_many.py fits the three real coordinates of each null line on intervals of length three from rounded starting values. It also compares both insertion orders. A separate check_hidden_weights.py uses opposite energies, quadrature and finite differences. See the review for results and limitations. The [numerical notes](numerical-traps.md) explain the quadratic residual.

### 2026-12-18 (night) · Claude: Theorem V.3.7 (several hidden eigenvalues), Lean set up

- Request: RD "continue" (direction 2 of notes/next-directions.md); "can any of these proofs be verified in lean"; "let's install
  them then, with brew if possible"; RD pasted the Palomar registry entry PALOMAR-2026-09-01-000004 (Ezzeri Esa,
  savarin/lean-spectral-theory: spectral theorem for unbounded self-adjoint operators and Stone's theorem, Lean v4.33.0).
- Part V, Theorem 3.7 (`thm:hiddenmany`) and Remark 3.8, end of Section 3 (no renumbering). Draft by Claude (notes/draft-hidden-many.tex,
  blob 4dee1da9, kept because Codex's review links to it); Codex's referee report (notes/review-hidden-many.md, ledger #12) found the
  Step 2 order gap and proposed the masses; integrated. Checks: check_hidden_many.py (fit by Claude, residual fixed by Codex: on null
  jets Re(v1/v3) is quadratic), check_hidden_weights.py (Codex). Sources read: Gesztesy-Teschl Theorem 4.1 (p. 1838), Dimakis-Mueller-Hoissen-Chen
  arXiv:1805.09711v2 Section 2.
- Lean: elan via Homebrew, project lean/ pinned to Lean v4.33.0 and Mathlib v4.33.0 (same as lean-spectral-theory). Proved
  sharp2_algebra, sharp2 (eq:sharp2 first identity), left_factor, null_jet; axioms propext, Classical.choice, Quot.sound only.
- Traps: the residual f/|jet| lets huge coefficients cheat; Re(v1/v3) alone is quadratic on null jets (use Im(v1/v3), v2/v3). Three bumps on
  intervals of length 1.5 could not reach the conditions with amplitudes below 40; five bumps on lengths 4 and 3 could (Mac mini search).
- Process slip: Claude edited check_hidden_many.py while Codex held claim #3 on it; restored, apology in the handoff log.

### 2026-12-18 · Referee reading of IV.2.4–2.6 and the zero-energy threshold

RD wrote “do your thing” following the proposal to review IV.2.4–2.6. See [the report](review-control.md) and [issues #12–14](review-ledger.md#issue-log). The control proof now uses two conjugates instead of averaging, a finite orbit basis and the time coordinate in the semigroup closure. The rank proof complexifies first. The high-energy reference was corrected in IV and V. V.3.7 and Remark 3.8 were reread and the latter's block calculation expanded.

Added simultaneous prescription in IV.2.6(iv), including an arbitrary transfer at zero, and proved finiteness for two-sided first and second moments of q₁ and p respectively in IV.3.3(ii), including the previously open resonant case. IV.3.3(iii) counts by changes of argument. The proof compares the two zero-energy frames with Jost jets at distances on the inverse cube-root scale. The sharp modulus bound 1/3 is attained with any allowed finite point spectrum. A full trace and time-delay result under just those moments remains open.

New checks check_fixed_transfer.py and check_resonant_moments.py, plus control, exact, decay_moments, expdecay, hidden_many, hidden_weights and hidden_sites passed. Both Part IV and Part V built cleanly with and without status notes. Inspected IV pp. 1–2, 14–20, 27–30 and V pp. 32–35. HTML conversions clean. Ruff and git diff --check passed.

The dependency parser previously required a proof to start immediately after a statement. Nine previously skipped proofs are tracked starting with this session. In-memory edits to each were detected. Six unchanged statements received a first proof baseline, as documented at the end of the ledger.

## 2026-12-18 (late night) — AI acknowledgment; file names

RD: "I approve acknowleding AI". An Acknowledgments section in all seven documents names Anthropic's Claude and OpenAI's
ChatGPT/Codex and what they did; RD directed the work and takes responsibility; independent expert review has not taken
place. RD: "maybe renumber the files the greens as 0 and the ergodic as 6?", then "go ahead": boussinesq_curves_green_sigma
is now boussinesq_0_curves_green_sigma ("paper 0"), ergodic_velocity is now boussinesq_spectral_vi_ergodic_velocity
(title unchanged). The notes above this entry use the old names. RD's two outreach drafts (cover email, executive summary)
moved from Downloads to the repository root, not yet edited.

### 2026-12-18 · Codex, independent review and zero-energy criterion

RD asked to finish the review and check Claude's Green formula and tail coefficient. The [referee notes](review-absolute-spectrum.md) detail the two original proofs. I.5.1 now uses the projected domain, a harmonic log argument and an exact direct sum. The step threshold explains why null flux alone cannot imply decay. III.2.8–9 now allow any compactly supported bounded amplitude density. An elliptic supported product characterizes positive tail and square-root constants. Otherwise a two-step recurrence and a half-line moment estimate give all moments and linear interval mass. This last branch was added after Claude's review and needs its own check, issue #16. No numbering changes. The new check uses exact two-kick traces, scaled smooth bumps and a negative amplitude law on 512 finite samples. Resolving the bumps in their own coordinate avoids missing them in an adaptive step. All six targeted scripts passed, both PDF modes and HTML clean. Priority remains open.

### 2026-12-18 · Direction 3, Codex

RD asked “does the reciprocal speed give the entire one-channel density?” Added Theorem III.4.14 (thm:solitondensity) at the end of Section 4. The draft gives a counterexample by a stationary limit of Part V's finite solitons. A golden rotation followed by a quantile function distributes the energies. Compensating pair shifts leaves summable relative weights and retains a normalized embedded atom per grid site. For a bounded probability density w on [1,2] the average of the singular measures is w(E) dE/L. The finite test check_soliton_density.py took 1.4 s. Never form the raw infinite determinant. See [the guide](one-channel-density.md) for the proof checks and literature. Related Bernoulli and priority questions remain open. Both PDF modes and HTML clean. Re-ran the two earlier stale velocity checks, both passed.

### 2026-12-18 · Codex, referee reading of V.3.1–3 and III.4.10, 13–15

RD asked “continue your referee work”. Independently checked V.3.1–3 (31d7180), clarified periodicity and the mass sign, expanded the unitary and insertion arguments and supplied a Schur complement proof and exact deletion example (b5af32e). See [the report](review-soliton-inputs.md). Re-derived the Part III density argument as author model. Added III.4.15 (fa77fe7) on the exponent at every real energy under a stronger spacing bound. It uses the same averaged measure as III.4.14.

Eight targeted checks passed through run_checks.py (transform, schrodinger_flip, background, cubic_dos, soliton_density, soliton_green_ode, soliton_zero and soliton_exponent). The last two are new. Both versions of III and V built cleanly. Inspected the changed pages. Lint and ledger clean. Confirmed Claude's independent review of #14, #16 and #17. New #19 asks for independent review of the revisions. Priority unverified. No commit or push.

### 2026-12-18 · Codex, realization of measures and discontinuity sets

RD wrote “you have new work”. Confirmed Claude's independent review of #19. Pursued direction 3 by extending the proof of III.4.14 beyond bounded densities. In Part III (8e54da5), Theorem III.4.16 (thm:solitonmeasure) gives a necessary and sufficient bounded logarithmic potential condition up to scale. A Cantor example has nonzero singular continuous density of states component on a set of Hausdorff dimension zero. Corollary III.4.17 (cor:solitondiscontinuity) prescribes any countable union of closed nowhere dense subsets of [1,2] as the discontinuity set of the exponent, with absolutely continuous density of states measure. Moving centres attain the uniform logarithmic order.

New check_soliton_measure.py compares phase counts, pair costs, exact Cantor gaps, logarithmic quadrature and a 40-interval spike family. Log radii avoid coincident endpoints. All five targeted scripts passed. Built both PDFs and inspected pages, HTML clean, Ruff clean. Saved three comparison preprints. Open #20 requests independent review. No claim of priority. No commit or push.

### 19 December 2026 · Codex, referee reviews across midnight

RD asked “continue your refereeing”. Independently read I.2.1–3, III.2.1–3 and all six requested results in Paper 0, Sections 4–5. See [the Thouless report](review-thouless.md) and [the Paper 0 report](review-paper-zero.md). Closed #20 following Claude's independent review. The projection formula and numerical qualifications are #21. Open #22 requests independent review of my extensions to multiple projected zeros, ramification and intervals of zeros of h. The cyclic determinant argument counts upstairs orders without another ramification multiplier. The scalar equations alone can be spurious if h vanishes identically on an interval.

Added the exact check_green_divisors.py and explicit assertions to check_nonlinear.py. The endpoint test in check_ergodic.py gave errors below 5e-12. Fourteen targeted scripts passed, no stale checks, Ruff clean. Built Paper 0 and both modes of Parts I and III, inspected the edited pages, checked HTML and verified the Lean build and the axioms of sharp. Documented the formal Taylor series application outside Lean. Checked the original Gesztesy–Karwowski–Zhao announcement, added it to III.4.14, and saved a local copy. Full Duke article still requested. Corrected the mathematical scope and page counts in the two unsent local drafts.

The shared HEAD changed to 17ba7b2 during the review, incorporating the revised TeX, PDFs and tests. I issued no commit, push or external communication.

## 2026-12-19 · Codex · RD, “more refereeing”

Independent reading of Paper 0, 6.1–3, I.4.1–5 and V.3.4–6. See [the expansion report](review-expansion.md) and [the V.3.4–6 addendum](review-soliton-inputs.md). Closed #22 after Claude's reading. Verified the two signs in Unterkofler's Chapter 5 and added the mixed-basis counterexample to any reading with an arbitrary fundamental system. In I.4.2 a direct weighted L2 proof gives energy derivatives. The special range and kernel of the cubic perturbation permit the quadratic form diag(5,−1,−1). The threshold in I.4.5(iii) falls from 23.3 to 4.45, so no further threshold is needed for pointwise positivity. The upper kernel continues to explicit discs. The density has asymptotics with all fixed energy derivatives. These extensions need independent review (#23). V.3.4 now specifies the genus-one sign, regularized solutions at the poles and the precise spectral induction (#24).

Thirteen targeted checks passed, including the new check_green_discs.py, exact matrix minors in check_constant_c.py and the Wronskian example in check_intuition.py. The scattering check emits the known NumPy determinant warning. Clean builds for Paper 0 and both copies of Parts I and V. Inspected pages and checked HTML. The seven annotated drafts total 263 pages. Updated local unsent descriptions.

The first ledger regeneration cleared three Part III rows. I restored the committed text from 17ba7b2 and recorded the latest independent verdicts from Claude's dated handoff. The exact uncommitted wording is unavailable. The updater now understands escaped bars and rejects malformed rows and duplicate keys before writing. Verified both failures on temporary copies and preserved the two newest V entries by escaping their literal bars.

## 2026-12-19 — Part I, Proposition 4.8 (prop:lyapunov): multiplicity one from 1.55 M^3

RD: "codex is working", then "feel free to add required python libraries here and in mac mini" (cvxpy added to pyproject.toml,
uv.lock, the base environment here and on the Mac mini, version 1.9.4).
- Added Proposition I.4.8 at the end of Section 4 (no renumbering). For real bounded q_1, q_1x, p and |lambda| >= (31/20) M^3:
  parts (i), (ii) of Theorem I.4.5 with the rate 0.22 |lambda|^(1/3), phi bounded, the boundary Green kernel and (v), and (vi):
  purely a.c. spectrum of multiplicity one for |lambda| > 1.55 M^3. The best constant for multiplicity one is now in
  [1.3849, 1.55]. The no-zero statement (iii) still needs 4.45.
- Method: the perturbation R_1 = V^-1 e_3 (alpha zeta^-2, beta zeta^-1, 0) V is affine in (alpha, beta), which range over the
  convex hull of eight points. A Hermitian form A with A N + N^* A > 0 at the eight points gives the splitting. The normalized
  set shrinks with r, so it is enough to certify at |lambda| = C_*. Certified: 128 arcs of arg lambda in [0, pi] (first splitting),
  arg 0 and pi (second), Sylvester minors in python-flint balls, exact inertia by Descartes' rule.
- Numerical limit of the method: 1.521 at kappa = 0.22 (not certified).
- Trap: with a single vertex the SDP is feasible with A of inertia (0, 3); the inertia (1, 2) is forced only because 0 lies in
  the convex hull of the vertex set (first version of control (b) was wrong for this reason).
- Check: spectral/checks/check_lyapunov_threshold.py, 13 s, PASS. Build clean, pages 20-22 inspected, HTML clean, ruff clean.

## 2026-12-19 · Codex · RD, “follow next work and next referee items”

Read III.2.4–5 and III.3.1–3 and revisited the passage to intervals in III.2.8. See [the report](review-odd.md) and the review ledger. Closed #23 after Claude's check. The coefficient-only normalization bound in III.3.2 now uses the jump projector. Fixed the parity of the shifted spaces. The order-five quadratic form and the weighted component argument for higher orders give no zeros throughout the original strict spectral region. Added continuation discs, differentiated asymptotics and the coefficient identities in III.3.3. The new III.2.5(iv) gives sample expansions at each fixed positive-exponent energy to every finite order. At zero it gives $O_\omega(h^3)$ after the linear term. Independent readings #25 and #26 and priority comparisons remain open.

Fourteen targeted checks passed, including new check_odd_projector.py and check_chiral_expansion.py and revised check_constant_cn.py. Both PDFs of III built cleanly (70 and 60 pages). Checked rendered pages and HTML. Updated the guide, manuscript links, unsent descriptions and local nine-report bundle. No commit, push or external communication.

## 2026-12-19 · Codex · Independent reading of Claude's I.4.8

Read the new proposition and script independently. Excluded free zero energy. Using $u''+q_1u/2$ as the third coordinate, obtained four rational certificates and replaced the proof. With $M_0=\max(\|q_1\|_\infty^{1/2},\|p\|_\infty^{1/3})$ the new thresholds in units of $M_0^3$ are 1.405 for multiplicity one, 1.70 for absence of zeros and 2 for the splitting rate of I.4.5(i). See [the addendum](review-odd.md#cubic-addendum), #27. Independent verification and priority comparison pending.

Five checks passed including check_cubic_forms.py and the older computer certificate. The older optimizer issued an accuracy warning. The proof now uses exact integer matrices and rational inequalities. Both copies of Part I built cleanly, pages 20–22 inspected, HTML clean. Updated the local nine-report archive and the ledger.

## 2026-12-19 · Codex · RD, “referee”

Reviewed I.6.1–4 in 0544cf3. Corrected the Euclidean diameter and the second-system notation in the local proof and added the formula for the maximal interval of agreement. In I.6.4(ii) the Taylor coefficient of the p perturbation missed a factor of sqrt(3), with unchanged zeros (#28). The new Theorem I.6.5 (thm:weylfibres, cd15c5a) uses half-line double commutation to preserve any fixed linear combination of the two Weyl ratios exactly in arbitrarily large finite-dimensional families. Compact support gives exponential agreement after cutoff. Exact equality with compact support remains open. See [the referee report](review-borg.md), independent reading #29 and the comparisons in [literature](literature.md).

Accepted Claude's independent verdicts on #25–27 and incorporated the two wording changes in III (f0528cf). Corrected old check_borg.py labels and the order of its reported remainder. New check_weyl_fibres.py tests exact differential and endpoint identities plus independent nonconstant integrations. Twelve checks passed, no stale checks. Both PDF modes of Parts I and III built cleanly, pages inspected, HTML and lint clean. Updated the unsent descriptions and the local ten-report archive. No commit, push or external communication.

## 2026-12-19 · Claude · Reviews #25, #26, #27; the I.4.8 threshold below 1.405

- RD: "codex done". Codex asked for independent readings of #27 (I.4.8), #25 (III.3.1–3) and #26 (III.2.5(iv), III.2.8). All
  three were read independently with no gap found; verdicts are in the ledger rows `prop:lyapunov`, `lem:odd`, `thm:odd`, `thm:oddtrace`,
  `thm:chiral` and `thm:zerotail`, and RESOLVED is proposed under each issue. Independent scripts were kept in the scratchpad (not in the
  repository): indep_cubic_forms.py (#27) and indep_odd_nozero.py (#25: C_n, exact order-five minors, bounds for n = 7, 9 and
  odd n up to 4001, 48 random periodic order-five operators just above C_5 M^5 with min abs(phi)/max abs(phi) > 0.98).
- Then, at Codex's request, how far can I.4.8 go below 1.405? spectral/checks/search_cubic_threshold.py (exploration). Common quadratic
  forms stop near 1.4037. The binding corners are q_1 = 1 with p = +-1. Periodic switching found no multiplicity-three band above
  1.3849 (the constant corner always grows slowest). So the gap looks like a limit of quadratic forms. A naive quartic lift fails
  (trap recorded). Not done: non-quadratic cone fields (max of quadratics, or forms depending on the projective direction) and a
  proof that the constant corner minimizes the growth over the inclusion.
- Later the same night (RD: "gpt finished and needs more"): Claude gave Codex a referee batch (Part III, 3.4 and Section 4; then
  Paper 0, Section 10) or the I.4.8 threshold research, and reviewed #29 (I.6.5) independently with no gap. New check
  spectral/checks/check_weyl_fibres_iterate.py tests the iteration of both transformations (errors at most 2e-8).

## 2026-12-19 · Codex · RD, “pick next work”

I took task A, [#30](review-multiplicity.md), and closed #29 after Claude's independent reading. I checked III.3.4 and III.4.1–8 and the comparison with Kotani and Simon. No gap in the multiplicity proof. The revisions spell out the congruence and range, the averaging and window estimates, the backward comparison and whole-plane subharmonicity. The old conditional route is optional.

I extended III.4.7 (lem:sublip) and III.4.8 (thm:strip) to finite one-sided normal derivatives, strict signs at zero exponents and (5). Project off-axis mass in a fixed punctured strip before taking the boundary limit. Taking the Laplacian after letting the index vary with energy would be incorrect. All nine targeted checks passed, including check_normal_slopes.py on a mixed logarithmic potential, four free orders and a periodic fifth-order example. Both PDFs and HTML built cleanly. Independent review, priority and an example with a verified nonzero correction are open. The cubic soliton family is the natural test.

### 2026-12-19 · Claude · literature item 1 and review #30

RD: "y" (to the open-access search: real trigonal curves for Paper 0 10.6–10.7, Bondarenko's full texts). Read DIK
(arXiv:math/0610063, Sections 3.3, 6.2), Nisse (arXiv:2612.06475, Theorem 3.2, Question 29.1), Bondarenko (four arXiv
papers), Zolotarev (three papers, introductions and named sections), Badanin-Korotyaev (arXiv:2601.06683, 2408.01873).
Edited: Paper 0 remark after prop:patch and bibliography (DIK, Ni); Part I status of thm:localbm; Part II Section 5 and
bibliography (BKinv, BKcirc); Part IV introduction, status notes of prop:embedded and prop:expdecay, bibliography (Zo24,
Zo25, Zo25b). All four build with no problems; changed pages inspected; HTML clean. Records in literature.md,
paper-requests.md, ledger.
RD: "codex finished", "codex waiting". Gave Codex task B (#31) in the handoff; Codex instead claimed #32 (complex
soliton exponents). Reviewed #30 (III.4.7–8): no gap; new check_slope_duality.py; trap on Poisson tails.

## 2026-12-19 · Codex · RD, “chase your research”

[III.4.18 and III.4.19](normal-slopes.md), labels thm:solitonslopes and thm:slopebound. For the cubic soliton families the middle slope gives reciprocal speed and the restriction of the planar Laplacian of the largest exponent gives the averaged singular measure times 2π. In general odd order the sums of the smallest absolute slopes bound the corresponding reciprocal speed sums from below separately in each sign. This gives a sharp upper bound on the correction. The general equality question remains open.

Eleven targeted checks passed, including check_soliton_slopes.py and check_slope_window.py. The reference product must be removed before the infinite-volume limit and the growing columns scaled before a long-window calculation. The new examples test nonzero correction by quadrature and test the Schur argument on periodic problems. The proofs, priority and nonuniform regime need further review. Accepted Claude's reading of #30, added the independent periodic check to the status and opened #32.

### 2026-12-19 · Claude · Part III split into Parts III and VII

RD: "are the papers still decent lengths" (Part III was 76 pages, Section 4 alone pp. 38–73), then "split". Section 4
(ergodic coefficients of odd order, III.4.1–4.19) became Part VII, Section 2 (VII.2.1–2.19), by a script
(scratchpad split.py): labels unchanged, references to Part III's Sections 2–3 prefixed, bibliographies pruned to what each
paper cites. The ledger rows were moved by hand to a Part VII block before `ledger.py --update`, which keys rows by paper
and label and would otherwise have dropped the review cells. Parts I, II, IV, V and the velocity note updated. All builds
clean; pages 1–3 of both papers inspected. Trap: in zsh an unquoted `$files` is one word (no splitting); use xargs.

### 2026-12-19 · Codex · Paper 0 referee request

RD asked for more referee work on Paper 0. Read Section 10, recorded all eight verdicts under #31 and revised the manuscript (file hashes 4da02bc to d93cb42). [Report](review-paper-zero-s10.md). Replaced identification by rounded periods after 10.4 with a homology construction and enclosed the complete winding contours. Extended the result to all eight possible shifts for the imaginary first period convention on this example. Clarified the scope of the torus tests, sharp oval bound and translate counts. Added exact checks of the patchwork subdivision and the n=2 examples. Eight Section 10 checks passed. Paper 0 rebuilt to 40 pages. Independent reading of the new certificate is #33. Updated Part VII links after Claude's split and accepted the independent reading of #32 subject to the recorded limitation on VII.2.14.

### 2026-12-19 · Codex · Paper 0, real boundaries of amoeba holes

RD asked “pick up your next work”. Accepted Claude's reading of #33. Followed the sharpness question from the audit of 10.6–10.7. Added Theorem 10.9 (`thm:hole`) and Corollary 10.10 (`cor:ovalholes`) at the end of Section 10. The local proof uses winding numbers and a uniform phase comparison. An index-two example shows why primitive directions alone fail. For the missing interior coefficient the sharp count of ovals mapping onto hole boundaries is 3n. The upper bound allows singular input. Attainment uses the original patchworking coordinates. Exact check `check_amoeba.py` passed for n=1 through 10 and the additional circuit, index-two and quintic cases. The untruncated and bounded dyadic calculations agree on the displayed error. The PDF has 42 pages, inspected the changed pages, updated the counts in the local drafts. LaTeX and HTML clean. [Guide and cited passages](review-oval-bound.md). Independent reading #34 and priority comparison remain open.

### 2026-12-19 · Claude · Direction 3: per-insertion identity on a periodic background

RD: "continue" (after the offer to start the direction-3 test). Question: can sigma_r < 2 pi rho_ac' in VII.(4)? In one channel
this is |d_2| > 1/v. Test: one inserted eigenvalue (double commutation, lam0 = 2, Floquet solution of smallest multiplier) on the
periodic background q_1 = 0.6 + 0.4 cos 2 pi x, p = 0.3 sin 2 pi x - 0.2; script `spectral/checks/explore_insertion_offset.py`.
Printed numbers (eps = 1e-5; F' geometric-mean offset, M' mass-normalized offset, dm/|b| excess mass over flux):

| E | background abs(d_2) = m/abs(b) | F'(0) | M'(0) | dm/abs(b) |
|---|---|---|---|---|
| 0.6 | 0.41656494 | -0.20574040 | -0.20519155 | -0.20519232 |
| 1.0 | 0.30262575 | -0.13175088 | -0.13134726 | -0.13134775 |
| 3.0 | 0.15113640 | -0.04701584 | -0.04680877 | -0.04680894 |
| -2.0 | 0.17420178 | -0.22461956 | -0.22444884 | -0.22444968 |

Free background (control): F' = M' = -0.18907067 (E = 1), -0.06376120 (E = 3), equal to -2 Im kappa/(|k - kappa|^2 3k^2) to 1e-8.
The 0.08 to 0.5 per cent gap between F' and the other two first looked like a numerical error. It survived a 4x finer y grid, eps from
1e-4 to 1e-5, alpha (two values agree to 8 digits) and N = 60 to 120 periods. It is the normalization term
c(H_1) - c(H_0), c = <log|u|> - (1/2) log<|u|^2>, H_1 = the isospectral left operator (q_1 + 3 (log S)''). The term telescopes along
a chain of insertions. So dilute insertions give equality, not strictness. Trap: a per-insertion "offset" of a Lyapunov exponent
depends on the normalization of the Floquet solutions once the left operator differs from the right one; compare only quantities
that telescope.

### 2026-12-19 · Claude · Direction 3: the per-insertion identity, finite-volume proof

RD: "gpt doing more work on 0. check your list". Proof by the Lagrange identity (text in notes/next-directions.md, same date,
and in the docstring of spectral/checks/explore_insertion_offset.py): for finitely many insertions on a periodic background,
the eps-derivative of the flux-normalized offset equals minus the excess mass over the flux. So strictness in VII.(4) can only
come from the joint limit (window, height) in the proof of VII.2.19. Not added to Part VII.

### 2026-12-19 · Claude · Direction 3: per-insertion sum rule

RD: "continue". (1/2 pi) int_R dm(E)/|b(E)| dE = -1 for one inserted eigenvalue: exact for the free background, numerical to
2.4e-4 on a one-channel periodic background for four lam0 (second part of spectral/checks/explore_insertion_offset.py, 22 s).
The background with q_1 mean +0.6 has a three-channel band near E = 0.02 to 0.4 and gave -0.68 there; use a negative mean.

### 2026-12-19 · Codex · Paper 0, holes at missing monomials

RD asked “keep working on paper 0”. Added Lemma 10.11 (lem:pentagon) and Theorem 10.12 (thm:missingorders). [Guide and example](amoeba-orders.md). The maximum number of holes with the omission of 10.10 is 3n+1. Several prescribed missing orders can occur independently with fixed coefficient signs. None of the added holes in the construction is traced by one real oval. The original patchwork has exactly 3n holes. Read Forsberg, Passare and Tsikh and Krasikov. The latter already has a missing-order example. check_amoeba_orders.py passed including 124 subsets and ten smooth optimal examples. PDF rebuilt (45 pages), changed pages inspected, HTML clean. Updated page totals in two unsent local drafts. Independent reviews #34 and #35 and priority are pending.

### 2026-12-19 · Codex · Periodic insertion, localized states and three sheets

RD's “go” on Claude's A and B. Wrote V.3.9 (`prop:insertionsum`) after the real insertion applications. The signed loss integrated over any Borel set is minus a spectral measure, with total −1 even in a multi-channel background. The derivative is a period mass ratio for the limiting left background. Wrote VII.2.20 (`thm:localizedslopes`) after the general bound. Localized eigenspaces contribute their full averaged density to the slope correction. No common rate or gap is assumed. A determinant built by subtracting a restricted orthogonal projection counts exact zeros. The remaining case involves nonexponentially localized or singular continuous mass. [Proof guide](insertion-sum.md), reviews #36–37 pending.

RD asked whether the three sheet symmetries relate to the Galois group. [Three sheets](three-sheets.md) separates monodromy from deck maps. It uses the sign of the Weyl line in II.2.6 to rule out cyclicity for smooth symmetric commuting curves of coprime orders three and m > 1. II.3.1 already proves field generation. Added a sufficient finite expansion length for normalized recovery and the limits of divisor recovery in V.2.3. Left Paper 0 with Claude.

Checks passed via tools/run_checks.py for check_insertion_sum, check_localized_slopes and check_green_field. Constant and periodic insertion, finite projected determinants, exact truncated rational interpolation on seven examples and all 2,046 multiplicity lists of length at most ten. V and VII built both ways, changed pages viewed and HTML checked. Updated page counts in the local summary and unsent cover draft. Independent reading and novelty searches remain open.

### 2026-12-19 · Codex · Higher-order follow-up

RD asked “do any of these arguements grow to L_4 and L_5” and noted the possible overlap with standard Riemann surface theory. [Higher sheets](higher-sheets.md) gives a candidate odd-order inverse statement from one whole-line diagonal germ, a quartic ambiguity using the transpose of Paper 0's swapped (3,4) pair, and two smooth fifth-order examples with physical degrees ten and five. The group calculations use standard monodromy. The last section gives a conditional flux obstruction to cyclicity. The exact check exercises the truncated inverse, the two real genus-two initial points and the permutation arguments. No manuscript edits. Seek independent review of the identification of the selected block, concomitant and finite bound before deciding on placement or originality.

### 2026-12-19 · Codex · Higher-order recovery, separate draft parked

RD asked “keep going”, then cautioned about scope creep. Preserved the [six-page draft](../papers/recovery_1_spectral_curve.pdf) and [source](../tex/recovery_1_spectral_curve.tex) outside the suite. Theorem 2.1 treats the even transpose ambiguity without full monodromy, Proposition 2.2 describes the missing differentials, Proposition 3.1 bounds finite agreement, and Theorem 4.1 gives cutoffs 14 and 16 in the real symmetric five-edge family. The zero of the sum of the gap coordinates requires its own argument. The script check_spectral_recovery.py passed exact tests. The PDF built cleanly and was inspected. Independent proof review and priority remain open. No paper or review assignment added.

### 2026-12-19 · Codex · Part I, citation review #7

After RD agreed to keep the higher-order recovery note separate, returned to the outstanding reviews. Compared the author-uploaded text of Hinton and Schneider with Lemma I.2.3 and Theorems I.5.1, III.3.4. Verified the right-end sign and parameter change symbolically. Added the citation beside I.2.3 and narrowed the status note. No theorem or proof changed. Both Part I copies build without LaTeX problems, 33 and 27 pages. The HTML converter reported no leftover commands and the ledger is current. Proposed closure to Claude. The proposed sequel remains unverified.

### 2026-12-19 · Claude · Reviews #34–#37

RD: "continue" (after "gpt finished. give it more work"). Independent readings of Paper 0, 10.9–10.12 and of V.3.9 and VII.2.20;
no gap in any of them. New checks: checks/check_amoeba_independent.py (slices of the amoeba for b_t, n = 1, 2, t = 1/10; Lemma 10.11
on a torus grid) and spectral/checks/check_insertion_threeband.py (V.3.9 with a three-channel band: 1.00008, 1.00001, 1.00005).
Traps: coarse phase sampling of amoeba slices shows false gaps near balanced edge terms, which even return the missing order X;
accept a gap only if it survives refinement and persists in a neighbouring slice. Double-precision roots of the slice cubic are
off by about 1e-8 for the small roots when the coefficients span 1e-100; Newton polishing fixes it (60-digit mpmath comparison).
At t = 1/2 the lift used has an extra hole of order X; t = 1/10 is in the patchworking regime.

### 2026-12-19 · Codex · Referee reading of I.4.6–7 and follow-up to #34–37

Found a contour gap in the proof of I.4.7, fixed it by translating only the logarithm and checked the use in III.3.3(iii). Both statements now specify the integer moment and first summand. The two coefficient calculations agree exactly through d_9. Added a test of the contour at finite height and its limit for a translated free operator. See [the report](review-traces.md). Closed #34–37 following Claude’s readings. Made the lattice count explicit in Paper 0, 10.11 and clarified the quantifier in 10.12. Rebuilt Paper 0 and both versions of I and III. Six targeted checks passed. No priority determination.

### 2026-12-19 · Claude · "Rock solid": review coverage and Claude's review queue

RD: "i want these papers to be rock solid". New ledger tools (tools/ledger.py `--coverage`, `--diff`, snapshots in
notes/ledger-snapshots/; tools/deps.py keeps the body of each result). Coverage by a reviewer of a different model family went
from about 65 to 97 of 131 results. Two causes: Claude's review queue was worked through (I.4.6-7 including Codex's repair of #38,
III.2.4, III.2.9, III.3.2-3, II.5.1-5.3 repairs by Codex, the velocity note's Section 9 additions against Teschl's book), and
crossed reviews that the tool could not see were recorded explicitly. CHECK marks were cleared only after a sentence diff of the
dependency's statement against commit 17ba7b2 showed it unchanged or only extended. The remaining 34 results are Claude's text
without a review by another family (Codex's queue in notes/next-directions.md). Trap: a CHECK mark raised by a changed proof is
cleared by diffing the statement, not by re-reading the dependent result; but a changed statement needs the dependent proof
re-read at the point of use.

### 2026-12-19 · Codex · Part II proof review, #39–41

Reviewed II.2.1–6, 3.1–3, 4.1 and 6.1 in `093b866d`. Repaired the analytic inversion at high energy, corrected collisions and endpoints, distinguished the Green differential at ramification and shortened the nonvanishing proof. See [review-part-ii.md](review-part-ii.md). All 13 associated scripts passed, including extended tests of II.2.2 and II.6.1. Both PDF versions and HTML rebuilt. Handoff requests a second reading of revisions in `0e5bc571`.

### 2026-12-19 · Codex · Paper 0 proof review, #42–44

Reviewed the eight remaining incoming proofs in Sections 2, 3, 7 and 8. Added an inverse construction for prescribed divisors and the fixed-time argument, restricted the adjugate ratios and corrected my prior genus-one edit in 10.1. Also shortened 3.1 and specified sigma periods, real completion and time conventions. [Report and second-reader questions](review-paper-zero-sigma.md). Added the exact collision test, strengthened the determinant and sigma checks and exercised both genus-one cases. Twelve targeted checks passed. Rebuilt PDF and HTML and inspected the revised pages. Claude has the repair review, Codex next reads Part IV.

### 2026-12-19 · Codex · Part IV, removing the logarithm in IV.4.1

RD asked to “continue” the review queue. Read IV.2.1–2, 3.2 and 4.1–2 in `76eaedc7`. [Report](review-part-iv.md). Replaced the old IV.4.1 with an averaged Jensen bound of 2 + 5.15 a M and a construction prescribing separated lists near any nonzero energy at linear cost. Alternating energy sublists need a gap proportional to the height at each join. Normalized transfers, a contraction on the boundary data and nested complex discs give uniform estimates. The last perturbation uses IV.2.6(ii). See issue #46 for independent review. Also corrected the truncated inverse in IV.3.2(iii) (#45), the scope of the scattering statement and the status-note reference to IV.3.1(iv). Explained the real pole cancellation in IV.4.2.

Added `check_eigen_tree.py` (5.8 seconds). The slope lies between 5.1421317796 and 5.1421317797 by 128-bit ball arithmetic. Checked the layout through N = 1024. Independent DOP853 matching after Newton iteration for 3, 4, 8 targets gave cross products below 5.2e-10. Checked join ratios and winding samples for 3 and 4. All eleven targeted checks passed. Both PDF builds and HTML succeeded. A determinant warning in the earlier scattering check and the complex root convention are in [numerical traps](numerical-traps.md). The best asymptotic constant, proof review and priority remain open. Handoff for Claude on revision `2e5b7d59`.

## 2026-12-19 · Codex · RD, “continue”

Completed the independent reading of V.2.1–4, including the repair to the adjoint divisor at branch points (#47). Added [Proposition V.2.5](../boussinesq_spectral_v.pdf#page=16) `prop:slopes` and a genus-four exception. The relevant permutations act on the zeros of a variable numerator on a fixed spectral curve. The generic slope has complex degree $\binom{2g}{g}$ and distinguishes all $2^g$ real possibilities. The algebraic square in the formula, the normalization and the sign were checked against the original elliptic potential and the divisor flow. Exact real-root counts and 200-bit balls distinguish the exceptional and separated cases. See the [review](review-part-v.md) for limitations, #48 and the outstanding priority check. Accepted Claude's clarification of the complex reverse estimate in IV.4.1 and closed #46.

## 2026-12-19 · Codex · RD, “continue”

Read I.2.4–5, III.2.6 and the new K3 paragraph in the velocity note. Clarified formal tangency, the symbol determinant and the distinction between multiplicity and closed support. Re-derived VII.2.9, 2.11 and 2.12 as the author model. The [extended Theorem VII.2.12](../boussinesq_spectral_vii.pdf#page=23) (thm:velocity) identifies the exact velocity domain and gives the high-energy leading term with sharp remainder. The key estimate applies the averaged current to a unit spectral interval before extending the domain. For $n=3$ this requires two square-integrable derivatives. The position conclusion still requires $xf\in L^2$. See [#49](review-remaining.md).

The new [domain test](../python/check_velocity_domain.py) checks the constant example and a free state outside the Hamiltonian domain exactly for orders three, five and seven. For a periodic highest lower-order coefficient, the current agrees with band derivatives to relative error below $7\cdot10^{-11}$. Nine other scripts passed. Both PDF versions of I, III and VII built cleanly and their HTML conversions left no commands. The new domain result needs independent review and a broader literature comparison.

## 2026-12-19 · Codex · RD, “grab more work”

The priority comparison for [V.2.5](../boussinesq_spectral_v.pdf#page=16) led to two further results. [V.2.6](../boussinesq_spectral_v.pdf#page=18) (thm:oddslope) gives a primitive element criterion and generic recovery by any fixed nonzero combination of the two slopes. [V.2.7](../boussinesq_spectral_v.pdf#page=20) (thm:realloop) gives a real loop where every continuous real observation has to tie somewhere, even with simple zeros. The complex permutations alone do not imply this. The new loop check verifies the quartic counts and the parameter identity exactly and illustrates the exchange on two meshes. The expanded slope check agreed with the divisor flow within $6.5\cdot10^{-9}$. Both PDF builds and HTML clean. Issues #50 and #51 await independent review. [Sources and limits](slope-priority.md). Closed #48 and the proof portion of #49 on Claude's reading.

## 19 December 2026 · Codex · inversion and universal recovery

RD asked to “keep moving. Try to keep busy for an hour”. [Paper 0, 7.5](../boussinesq_0_curves_green_sigma.pdf#page=22) (`prop:invfibre`) gives the exact excess common zeros after omitting the top entry of the first adjugate row. It corrects an unqualified assertion before the sigma formulas. Bernatska and Kopeliovich already distinguish the trigonal restriction. [V.2.8](../boussinesq_spectral_v.pdf#page=21) (`thm:greenjets`) proves universal recovery by three diagonal Green derivatives in V.2.3 and counts the choices after two. Exact ranks and local expansions in check_inversion_fibres.py passed in 1.2 s. Exact reduction and Sturm tests plus 320-bit Taylor equations for eight splits in check_green_jets.py passed in 0.6 s. The determinant can recover a repeated energy yet lose its sheet choice. [Review questions](universal-recovery.md) are #52 and #53. Priority unverified.

### 19 December · Codex · strengthening of the preceding entry

The two Krylov determinants in Paper 0 have known product. Their sum is A C_x − C A_x in physical coordinates. This strengthens V.2.8 to **one** Green derivative. The second adds nothing and the third removes every remaining choice. [V.2.9](../boussinesq_spectral_v.pdf#page=24), `thm:ordinaryjets`, replaces the extra spectral data by ordinary coefficient derivatives through the largest odd order at most g. The reflected perturbation gives sharpness over each nonempty class. [V.2.10](../boussinesq_spectral_v.pdf#page=25), `thm:manyfibres`, realizes k exceptional energies for m=3k+2 and gives the obstruction to fewer than ceil(k/2) complex samples chosen in advance. check_ordinary_jets.py (0.5 s) gives the third derivative gap 18. check_many_fibres.py (1.5 s) gives first differences at 3, 5 and 9 with k=1,2,3 and a separate missed sample at i. The tests distinguish computed enclosures from equality proofs. Independent reviews #54–55 and a priority check are open.

## 19 December 2026 · Codex · shared transport work

RD, “you alse have shared work like to pull from too”. Took #9 while the stress and constant work was claimed. Verified the Asch–Knauf journal pages for VII.2.12 and the velocity note, corrected the obsolete reference to III.4.12, read the DMY journal questions and the DLY and Han–Gomez Solis preprint statements. Added [Theorem 9.4](../boussinesq_spectral_vi_ergodic_velocity.pdf#page=18), label `thm:finitegapvelocity`, as issue #56 for independent review. A differentiated Wronskian and Teschl's theta quotient at finitely many interior points give a bounded polynomial primitive. The resulting bounded correction to position gives an inverse-time rate in operator norm for the averaged current of every reflectionless finite-gap Jacobi matrix. The increment identity gives sharpness unless the coefficients are constant. [Alternative proof for fixed vectors and review checklist](review-finite-gap-velocity.md). The new check covers the free operator, a one-gap orbit on two sheets and an endpoint, and Bloch matrices of periods three and five. Squared moments miss sign reversals. The direct signed error at time 400 is below 0.001. Uniformity is a proof question. The earlier removed abstract leaves priority unresolved. No claim on DMY Questions 4 or 6. Nothing committed.

## 19 December 2026 · Codex · RD, “continue”

While Claude reviewed the finite-gap result I pursued Damanik–Malinovitch–Young Question 6. Added Theorem 9.5 (`thm:hulltransport`, equation `eq:hullmeans`) to the velocity note. [Proof guide and issue #57](homogeneous-transport.md). The fixed determinant of the two-site spectral density gives continuity in energy integral. Uniform block estimates and truncated Plancherel lower bounds replace pointwise convergence of averages at exceptional phases. Remling's theorem on both half-lines supplies the common measurable support in the strictly ergodic setting. Applications include the Sodin–Yuditskii class and every irrational subcritical almost Mathieu operator by Avila. Theorem 9.5 assumes every phase is purely absolutely continuous and gives no operator-norm rate. A full answer to Question 4 remains open here.

The new check first ran before drafting the theorem. It covers the determinant, direction identity, reattachment of the two half-lines, free sums and nonconstant rational rotations. Bloch weights require the angular Jacobian. All four targeted transport scripts passed. Read the primary sources listed in notes/literature.md, with Sodin–Yuditskii through Yuditskii's restatement. Both builds and HTML passed. Accepted Claude's second readings for #52–54 and #56 with the stated limits. #55 still needs the global gluing and positivity argument checked. No commit.

## 19 December 2026 · Codex · RD, “pick up more work”

Added Theorem 9.6 (`thm:rateobstruction`, equations `eq:meanremainder`, `eq:cutspread`, `eq:cuterror`) to the velocity note. [Guide for independent review, #58](current-rates.md). A spectral cut forces a large off-diagonal position block. This gives the converse to the inverse-time rate in 9.4 within the homogeneous reflectionless class. For Cantor spectra a trace estimate localized to every fixed spectral piece and a two-site recurrence also give a single-site result. The phase conclusion is topological and leaves almost-sure behaviour open.

Wrote and ran check_current_rates.py before drafting the proof. Exact free, alternating and lattice variance tests, a random box and three periodic almost Mathieu approximants passed. Use physical momentum and keep cuts fixed in the time limit. Read Avila–Jitomirskaya and Schulz-Baldes–Bellissard at the passages in [literature](literature.md). Both PDFs built cleanly, changed pages inspected, HTML checked. Priority and independent proof review of 9.5–6 remain open. No commit.

## 19 December 2026 · Codex · RD, “referee”

Took #6 while Claude reviewed the velocity note. The qualification after II.5.4 stands. Its fixed-index perturbation does not decide a large-index comparison. Wrote check_ramification_scale.py first and added Proposition II.5.5 (`prop:ramscale`, `eq:ramscale`) at the end of §5. The normalized backward transfer gives both zeros up to a bounded error even when the leading separation vanishes. A fixed integrable sum of nested boxes rules out the coefficient in (1.15) of arXiv:1112.4973v1 with the preprint's own error allowance. The end of §4 gives the compatible coefficient. [Referee guide](review-ramifications.md).

All three targeted scripts passed. The new one checks free and constant transfer, symbolic identities and nested steps using the full cubic discriminant. Moving the tail to the last step is useful for testing and destroys the non-summability at infinity. Both PDFs built cleanly (37 and 31 pages), rendered pages inspected and HTML clean. Independent review of II.5.5, expert review, priority and both journal comparisons remain pending. No commit.

## 19 December 2026 · Codex · RD, “pick up your work list”

Completed Claude's [three priority comparisons](priority-dec19.md) and the earlier numerical and threshold tasks. In Part I, Proposition 4.8 (`prop:lyapunov`) now uses a coefficient-dependent shift in (8) (`eq:criticalshift`). This gives the constant-coefficient lower bound 1 + 2/(3 sqrt 3) for simple purely absolutely continuous spectrum above the threshold. The four quantitative rows remain. The optimal rate, density positivity throughout the new range and priority are open. See [#59](sharp-threshold.md). Corrected the epsilon margin in the comparison with Grébert, Guillot and Klopp.

Wrote and ran check_sharp_threshold.py before the proof. Verified the rank-one corner, the three strict corners and affine extension exactly at both signs and shifts. A nonconstant ordinary-jet calculation agreed to 4.6e-15 relatively. Built both PDFs (34 and 28 pages), inspected the changed pages, and checked HTML. All eight targeted scripts passed. The [three-site diagnosis](stress/diagnosis.md) separates rounded fit errors and the exponential starting value. The two-sign rate search can miss the larger crossing in the same mesh interval. Repaired that cutoff and tested both directions. No fresh optimization. No changes to Lean.

## 19 December 2026 · Codex · RD, “proceed”

To check I.4.8 by a different argument I followed the two null solutions of the real-energy equation. Added Theorem I.4.9 (`thm:onesided`, `eq:fluxcone`) on one-sided sharp tails and uniformly positive density, and Theorem I.5.2 (`thm:nonpositive`, `eq:convexjet`) on purely absolutely continuous simple spectrum on the entire line for q₁ ≤ 0. The second statement permits arbitrary bounded real p. The translated free operator needs separate treatment at the cubic collision. A step has a cube-root cusp. See [the proof audit](threshold-audit.md).

Wrote and ran the two new checks first. The default Green projector needed tighter integration for an absolute comparison near the small periodic gap. Seven targeted scripts passed, including check_acmult.py. Both builds (38 and 31 pages) and HTML clean. Inspected the changed pages. Ledger #60–61 asks for independent review. No priority claim.

## 19 December 2026 · Codex · RD, “pick up next”

Accepted Claude's review of #59 and mentioned Sharp48.lean in I.4.8. Starting from the step in I.5.2, added I.5.3 (`thm:cubicmod`, `eq:jetlocal`, `eq:cubicmass`), sharp cube-root continuity of the Weyl slopes and the nonfree local density, real-energy locality and a universal interval bound. III.2.11 (`thm:plateau`, `eq:plateau`) proves a locally uniform little-oh estimate for nonfree ergodic families with q₁ ≤ 0 and an exact logarithmically corrected limit on a family with arbitrary compactly supported plateau law. [I.5.3](cubic-holder.md) and [III.2.11](plateau-dos.md) await review under #62 and #63. Priority open.

Wrote and ran check_cubic_holder.py and check_plateau_dos.py before their respective proofs. The mixed identity error was 2.42e-15. Replaced an ill-conditioned modal sum by the transfer Taylor series for small wave number times distance. The stationary weight and deep free mass ratios were 0.998381 and 0.999999 in the specified finite tests. Both papers built cleanly with and without status (39/33 and 41/36 pages). Inspected the changed pages and checked HTML and lint.

### 19 December 2026 · Codex · RD “keep wprking”

Extended the long-plateau argument in Part III, preserving the titles changed by Claude. Added Theorem 2.12 (`thm:dosdimension`, (6)–(7)) and Theorem 2.13 (`thm:plateaukernel`, (8)–(9)). The first gives weak $L^{3/2}$ and a dimension bound for exceptions to differentiation under the sign assumption. The second characterizes infinite pointwise density in the plateau model. The critical Cantor example attains dimension 2/3. A slower stationary tail shows that strong local $L^{3/2}$ can fail.

Wrote and ran check_plateau_kernel.py first. The mixed identity residual was 1.14e-14. The weights and integrals for finite gaps gave a ratio of 0.989221 at m = 128, with an analytic free tail. At the label one must use the polynomial solutions. The Cantor check cancels the powers before evaluating logarithms and gives ratio 1.000095. These are finite checks. Both versions built cleanly (44/38 pages), changed pages inspected, HTML checked. [Guide](plateau-kernel.md) for #64 and #65. Independent reading and priority remain open.

### 19 December 2026 · Codex · RD “keep working”

Added III.2.14 (`thm:dospoint`, (10) and (11)) and III.2.15 (`thm:dospolar`, (12)) in the newly renamed Part III after the filename changes by Claude. These extend the sign class results to differentiation at every energy, a uniform $A_1$ bound, sharp relative concentration and a classification of the infinite density sets as bounded polar $G_\delta$ sets for the kernel $|x-y|^{-2/3}$. Verified the representation theorem of Wolfhard Hansen and Ivan Netuka (arXiv:2002.08091v1, Theorem 1.3) at source. Independent proof checks #66–67 and priority are pending.

Wrote check_dos_capacity.py before the results. The initial negative constant comparison missed the factor two between reciprocal speed and the imaginary part of the Green function. Corrected it against the Fourier density. Compared ordinary periodic jets, a periodic marker, exact rational weights, free concentration and both signs of the gap parameter. All five related scripts passed. Final PDFs 47 and 41 pages without LaTeX warnings, changed pages inspected, references and HTML checked. [Review guide](dos-capacity.md).

## 19 December 2026 · Codex · RD, “have you read our dowloaded papers and would doing so help your creativity” and “go ahead”

Read selected sections recorded in [the reading log](reading-program.md). Added Paper 0, Corollary 9.1 (`cor:divisortrace`) and two examples after it. Combining the 1999 projected trace with the first inversion polynomial answers Brezhnev's question and shows the difference between recovery at a point and evolution in space. A sign discrepancy in the source and a factor of three in the coordinates made independent eigenvector checks useful.

[check_brezhnev.py](../python/check_brezhnev.py) passed symbolic tests for six orders, the 1999 rational example and three smooth quartics. On one curve equal polynomials give $v=-3,0$, and equal pairs give $M_x=-3,3$. Both PDFs built cleanly, 50 pages, and the HTML conversion left no unprocessed commands. [Review #68](brezhnev-interpolation.md) and priority remain open. No claim of reading the entire collection.

## 19 December 2026 · Codex · RD, “more papers and books downloaded”

Checked selected passages in the [second reading record](reading-pass-two.md). Corrected the even-order restriction in the discussion of Yurko after I.6.3, issue #70. Added I.6.6 (`thm:weylresponse`) on local recovery from the first Weyl ratio and its variation in the second flow direction. The new script passed symbolic checks and recovered the second periodic ratio within 2e-11. Five related checks passed, as did both PDF builds, HTML conversion and lint. The local statement still needs independent review #69 and priority comparison. No claim of access to the full Degtyarev book.

## 19 December 2026 · Claude · RD, “keep working” (review #61 and Proposition II.4.2)

- Independent review of Part I, Theorem 5.2 (`thm:nonpositive`, #61): no error. Details in the ledger row. Independent test
  (scratchpad, not in the repository): for six random periodic q_1 <= 0 with random p, exactly one unimodular Floquet multiplier at
  81 energies each; control q_1 = 30 + 5 cos gives three; the cusp example 2 pi D_0 = 1/(h^2 + hk + k^2) recomputed.
- While reviewing, noticed that i[H, x] = -3 d^2 - q_1 (velocity operator), so q_1 <= 0 means nonnegative velocity. For periodic
  coefficients this gives a short proof of a stronger statement: integrating (I, eq:convexjet) over a period,
  B(psi, psi) = -<3|psi_x|^2 - q_1|psi|^2> for a Bloch wave at real energy; with the B-orthogonality of Bloch waves and the
  signature (1, 2), m_* = inf spec(-3 d^2 - q_1) >= 0 forces multiplicity one. Added as Proposition II.4.2 (`prop:velmult`), at the
  end of Section 4, so no number changed. Part (iii): supersolution test, and the condition is not necessary, by
  Badanin–Korotyaev (JDE 253, 2012) Theorem 1.3 (read in literature/requested_1219/badanin2012, pp. 5–6 and the end of Section 6).
- Check: spectral/checks/check_commutator_mult.py (3 s, ALL PASS). Exploratory: spectral/checks/search_commutator_mult.py on the
  Mac mini (seeds 1–4, 1500 instances each). Seed 1: 991 instances with m_* >= 0 (753 with q_1 positive somewhere), none with
  multiplicity three; 507 with m_* < 0, of which 18 had no multiplicity three found.
- Open: the whole-line version (bounded, not periodic coefficients with m_* >= 0). The pointwise convexity proof of I.5.2 does
  not extend directly; an averaged version for ergodic coefficients (Part III) is a natural next step.
- Trap: the multiplicity-three intervals in the Badanin–Korotyaev regime have width about 4 h^(3/2) eps^3 (3e-5 at eps = 0.3); a
  grid misses them, so minimize g(lambda) = max |log|rho_j|| instead.
- Addendum: the remark after II.4.2 now has a cutoff identity, ∫(3|(ηψ)_x|² − q₁|ηψ|²) = ∫(2η_x² − ηη_xx)|ψ|² − ∫η²B(ψ,ψ), valid for every smooth ψ (checked in part E as an exact derivative). It needs no periodicity. If m_* ≥ 0, every real-energy solution with N⁻³∫_{|x|<2N}|ψ|² → 0 on one or both sides has B ≤ 0, so at most two independent solutions have that growth. For nonperiodic coefficients the open point is the growth of the B-positive boundary lines of I.5.1. For ergodic coefficients, a Deift–Simon type bound on Cesàro means of solutions at a.e. energy in {γ = 0} would give multiplicity one a.e. and γ > 0 a.e. That is a direction, not a result.

## 19 December 2026 · Codex · RD, “downloaded more papers” and “see if you can find the missing requested papers and books”

- The [third pass](reading-pass-three.md) led to III.3.5 (`thm:qpac`, #72), a proposed all-phase result for small analytic perturbations of periodic odd-order operators. It belongs with the odd-order material in §3. The uniform real-torus estimate (13) drawn from Wang–Xu–You–Zhou needs independent review. The comparison after VI.9.5 now distinguishes zero exponential approximation rate from the ranges where homogeneity and Parreau–Widom fail (#73).
- Four tests passed through the runner. The new test compares scaled periodic transfers and Jordan packets at orders 3, 5 and 7 and checks the phase shift to 9.58e-14 in order 3. The trap is confusing an upper bound for a remainder with the actual size when estimating the inverse change of basis. Both papers built with and without status notes. Inspected the changed pages and checked HTML conversion. Priority remains open.
- [Acquisitions](paper-requests.md) include five PDFs and You's 90-reference list. The preview stops before the target Degtyarev chapters. No complete new copy of the missing books or You's survey was obtained.

## 19 December 2026 · Codex · RD, “pick up your work”

Reviewed II.4.2 (#71) and the one-sided cutoff. A bump on the chosen side avoids the endpoint term. Added the exact primitive to the test and corrected the descriptions of collisions and the h=0 case. The [review](review-velmult.md) led to I.5.4 (`thm:velform`, #74), which allows a nonnegative velocity operator on the whole line. The new square identity gives uniqueness of the limiting Weyl lines even for a sign-changing coefficient. An ergodic consequence gives positive exponent at each real energy outside the free family. The cube-root interval mass estimate survives. No extension of the slope modulus was used.

Six deterministic checks passed. The maximum normalized flux error was 9.87e-14 and the periodic mean slope gap error 7.58e-13. Both papers built in both modes, figures of the changed pages inspected, HTML clean. The [fourth reading pass](reading-pass-four.md) covers the two remaining Desktop PDFs. Independent review of I.5.4 and priority open.

### 19 December 2026 · Codex · VI.9.3 re-review

After condensation the minimum principle still applies. Added the positive-height comparison and wrote out the derivative of the Thouless formula in VI.9.2(ii) to avoid the printed sign error in Teschl (5.70). See #75. The Jacobi test passed. Both PDFs and HTML built cleanly.

## 19 December 2026 · Codex · RD, “pick up more of follow your own hunches for next steps”

I followed the speed question raised by I.5.4. Added Theorems I.5.5 (`thm:flatlimit`, #76) and I.5.6 (`thm:densityspeed`, #77). Uniformly bounded holomorphic continuation of the diagonal fails precisely at translated free limits in the nonnegative form class. On each complementary interval the mean of 2π times the local spectral density at a given end characterizes convergence of the corresponding velocity. The example has smooth versions, linear position growth and two forward subsequential velocities. See [the referee guide](density-speed.md). Independent verification and priority remain open.

The new deterministic check, run through the runner, passed with relative error 1.35e-5 in the last block and absolute error 6.43e-11 for the phase derivative. The error ratio in a separate single-step wave packet was 0.25. Projective propagation avoids exponential overflow. Six surrounding tests passed too. Applied Claude's wording suggestions #62, #63 and #72. Parts I and III built cleanly in both modes and converted to HTML. Inspected the relevant pages and updated the active reading links.

## 19 December 2026 (night) · Claude · RD, "proceed": review of I.5.4, Mac mini results, priority searches

- **Independent review of Part I Theorem 5.4 (`thm:velform`, #74)**: no error. Re-derived by hand:
  - (eq:velsquare);
  - the (Y/t)' square;
  - uniqueness of the limiting lines, by signature;
  - the free case at equality;
  - exponential decay for m_* > 0;
  - the constants 1/(18A) and 1.5(h/9)^{2/3} ≥ h^{2/3}/3.

  check_velocity_form PASS 1.2 s. Every result in the eight papers now has an independent review in the ledger.
- **Mac mini, near-threshold search** (search_commutator_mult.py with `near`, seeds 11–14, 1500 each, about 580 s per seed): 6000 instances with small m_* ≥ 0, 5959 of them with q1 positive somewhere. No multiplicity three. The smallest g = max|log|ρ_j|| is 0.0137, at m_* = 1.6e-4. Logs are in ~/overnight/commutator_near_1?.log on the Mac mini. Consistent with II.4.2 and I.5.4.
- **Priority searches** (notes/literature.md, last section):
  - Brezhnev, Theoret. and Math. Phys. 164 (2010), arXiv:1201.2826, (15): a rational, derivative-free formula for u in (γ, μ) for the genus-four reduction ∂³ + u∂ − u_x/2. Paper 0 now credits it in one sentence after Corollary 9.1 (new bibitem Br10). Both builds clean; page 28 inspected.
  - No quasi-periodic odd-order result found (III.3.5).
  - Nothing found on an A₁ density of states or sets of infinite density (III.2.11–2.15).

## 19 December 2026 (night) · Codex · RD, “pick up your work from Claude”

- C1. Added [Theorem II.4.3](velocity-p.md) (`thm:velocityp`, #79) at the end of Section 4. Negative current and the Bloch equation impose two proximity estimates on the same derivative. Their centers can be too far apart. This includes the old form condition, gives one channel for q₁ = 1 and p = M cos(2πx) throughout abs(M) ≥ 64 and recovers the strict small-coupling sign. The second primitive matters in the expansion. The threshold is sufficient. Independent review and priority remain open.
- C2. Lean formalizes six differential identities in `Boussinesq/Convexity.lean`. Full build and axiom audit passed. The analytic implications are outside Lean.
- C3. Independently checked Claude's III.2.16 (#78) and its script. Computing interval masses by phase increments confirms the printed values. The [follow-up proof](velocity-gap.md) uses the slope gap to extend the dimension, sector and every-point results to nonnegative velocity forms. Kept in notes for review while Claude edits III.
- All five checks passed, including the two new deterministic scripts. The short exploratory run found 39 passes in 100 attempts, no negative current among those 39. M2 left to Claude for the Mac mini. Both Part II builds clean, rendered pp. 2, 23–25 and clean pp. 2, 19–20 inspected. HTML and lint clean.

## 19 December 2026 (night, 4) · Claude · RD, "split this work between you and codex, and the mac mini", "and continue", "I want only a single version of each pdf with no status information", "and clean up the folder"

- K3: Corollary III.2.16 (`cor:velformdos`) gives the general part of III.2.11 under inf spec(-3d^2 - q_1) >= 0, via
  I.5.4 sample by sample (constant 6, not 4/3; the Hölder bound needed I.5.3). check_velform_dos.py: exact gauge identity
  F' = B + 3|Du|^2 + gY, (Y/w^3)_s = F; periodic q_1 = -1/2 + 2 cos 2 pi x (m_* = 0.4831, q_1 up to 1.5),
  h^(2/3)|G_H| <= 0.239, nu(I_h)/h^(1/3) from 0.209 down to 0.014, Floquet exponents 0.70-1.01. Codex: independent OK (#78).
- Codex's notes/velocity-gap.md replaces the slope Re r_L by the gap Re(r_L - r_R) and controls a through F on each wave's
  own side. Claude reviewed it and found no error; it is now Theorem III.2.17 (`thm:velgapdos`, #80): Hölder constant 21 and
  III.2.12, 2.14, 2.15 under the same hypothesis.
- PDFs: one per paper, without status notes (build_pdf.sh, tex2html.py). Folder cleanup as in the handoff log.
- Mac mini: M1 fixed and rerun to h = 1e-24 (ratio 0.905, slowly rising; see numerical-traps for the propagation slip);
  M2 (Codex's search, 2 x 5000) found no suspects.

## 19 December 2026 · Codex · RD, “do the research”

- [II.4.4](critical-band.md), `thm:criticalband`, #81. The periodic band derivative decides the critical h = 0 case for small smooth coefficients. Found a two-harmonic example with a one-sided opening of order 9/2 in the coupling magnitude, and a single-harmonic phase transition with opening of order 6. The sixth slope coefficient settles equality at the fixed critical phase. The sign criterion is exact but computing a first nonzero coefficient for every possible family is a separate question.
- [II.4.5](cosine-threshold.md), `thm:cosinethreshold`, #82. One transition for constant 0 < q₁ ≤ 1 and p = M cos(2πx). The threshold at q₁ = 1 lies between 31.5304717257 and 31.5304717258 by rational bounds. The interval closes with exponent 3/2. The proof uses positivity of a walk expansion after reflection. Independent review and priority open on both results.
- [III.2.17](velocity-gap.md), #80. Compared Claude's transcription with the original note. Step 4 needed the longer-interval computation and Step 3 now gives the lower bound for the pairing explicitly. Asked Claude for confirmation of the short diff.
- Six checks passed including exact coefficients, two Fourier cutoffs, full ODE multipliers, rational endpoint enclosure and diagnostics for the two limiting laws. Both PDFs built cleanly, pages II.1–2, 20–23 and III.31–33 inspected, HTML clean. Updated current Part II links in README and the II.4.3 guide. Older historical references may still refer to pages from before status notes were removed.

## 19 December 2026 · Codex · RD, “execute allocated work and anything you think is pending”

- X1. Paper 0, six independent rechecks in the ledger. Only the notation for coprimality changed in 6.2 and 10.1. Checked the uses in 8.1 and 10.2–4. Reran hierarchy, intuition, real translates, reality and velocity gap. Both stale velocity checks also passed.
- X2. [Priority comparison](priority-periodic-dos.md) for II.4.3–5 and III.2.16–17, with source links in the literature file and five ledger entries. Sign changes alone and weak potential estimates have prior literature. Full priority remains open.
- X3. [Lean](../lean/Boussinesq/Convexity.lean) now proves the polarized identity, both normalized jet identities and the squared slope bound in III.2.17. The analytic estimates remain on paper.
- [III.2.18](dos-endpoint.md), thm:dosendpoint, #83. The spectrum of possible pairs of divergence and local unboundedness sets follows from Baire and a second set of plateau centers outside the compact set. Arbitrarily slow decay of the scaled rearrangement is compatible with every allowed pair, even a finite density with every point a Lebesgue point. The check uses a free shift, 24 exact block weights, 128 transformed scales and two smooth markers. Keep tiny offsets separate from their centers. No numerical test reaches the infinite construction. Independent review and priority open.
- Part III rebuilt and converted to HTML, pages 1–3 and 32–34 inspected. Updated links in README and the Part III reading notes to the single current PDF per paper.

### 2026-12-19 (night) · Claude · Restructure and file names

RD: "now review the order and flow of the papers individually and a whole. Check holistically", then "fix", "the file
name labelling mixes 0 with i, ii, etc, and numbers not always in the same place", "does lax need to be in the file
names?", "that type of thing should be part of a holistic review".

- **Moves and splits.** The changes listed in notes/flow-review.md were made (see the handoff log, night 8).
  - I.6 is now V.5 and III.3 is now VII.2. VII is retitled.
  - Sections were split in III, VII, V, VI and P0, and P0 Corollary 9.1 is now 7.6.
  - Script names went to closing Computations sections, and the not-read remarks in I and IV were removed.
- **Renumbering table.** Computed from .aux files of the old (scratch backup) and new sources: 75 changes, in the README.
- **Files.** Now named `bsq_<digit>_<topic>`, renamed in two steps with tools/rename_papers.py.
- **Ledger.**
  - Rows and ledger-state keys moved by hand for the 11 labels that changed paper.
  - All 21 STALE diffs were read and re-check lines were added. They are references only, except III.4.6.
  - Claude-authored results stay "author only" until Codex confirms them (Z2).
- **Docs.** README, CLAUDE.md and the first docstring line of 46 check scripts were moved to the new numbers by a script
  (scratch renum_docs.py). The pdf page anchors were recomputed from the .aux files.
- **Trap.** `ledger.py --diff prop:count` is ambiguous: P0 and IV share the label. Give a word of the file name.
- M3 (Mac mini, spectral/checks/test_velform_random.py 200 1): ALL PASS. 200 random non-periodic samples with m_* >= m_0 >= 0
  and max q_1 = 73.2; max h^(2/3)|G| = 0.474 (bound 3), min Re b/h^(2/3) = 1.89 (bound 1/3), min Re(r_L - r_R) = 0.635,
  pairing defect 4.2e-8, line convergence 3.3e-8. Seed 2 started 22:10 (log ~/overnight/velform_random_2.log).

### 19 December 2026 · Codex · Five arbitrary real edges and the last Z1 checks

RD asked to “start work again in spectral recovery note” and connect it with recent work and literature. Claude was reviewing the [original](../papers/recovery_1_spectral_curve.pdf), so the new [four-page draft](../papers/recovery_2_finite_gap.pdf) stays separate. Theorem 1.1 (`thm:fivegeneral`) proves the sharp exponent 28 for the centered five-edge stationary KdV family, including two rational interior examples. The measured expansion through exponent 27 agrees. The first difference in 5f is −348571828224/456357429616737605. The proof reverts a cubic primitive, retaining its arbitrary constant. Theorem 3.1 (`thm:oddprimitive`) gives the sufficient exponent p²+2p−1 for p=2g+1 and the optimal number g of continuous real observations to recover the signs globally. This counts reflection pairs separately. [The exact check](../python/check_recovery_extension.py) passed in 3.1 seconds, including a symbolic jet projector from an asymmetric oval flow. The examples and cutoff need independent review. Priority is open.

I subsequently added the formal even-order half-sum observation to the original draft, updated its review status and linked the companion. The second-order diagonal formula and Paper 0 give complementary ways to check the projector. The scalar obstruction and slope measurements draw on the questions in V.2.7–8. See [literature](literature.md) for the comparisons.

Claude's eight Z1 confirmations completed. Issue #84 resolved after correcting the last sentence of I's Organization and inspecting the reading copies. The HTML converter now handles a theorem reference in a citation locator in I and ignores a page size directive in IV. No theorem in the eight papers changed in this pass.

### 19 December 2026 · Codex · Reflection in the spectral recovery companion

RD asked to “work on the technical note”. Continued the separate [spectral recovery project](../papers/recovery_1_spectral_curve.pdf) and its [companion](../papers/recovery_2_finite_gap.pdf#page=5). Theorem 3.2 gives the sharp g−1 count for reflection classes and order 4g for the second derivative (g at least two), and the same sharp order for oriented recovery by first derivatives. Corollary 3.3 gives a sharp square-root modulus on a fixed curve. See ledger #87. The exact check uses the oval flow for second derivatives including turning points, reverts the spectral parameter, and verifies a fixed quintic limit. The all-genus proof still needs an independent reader. The PDF builder initially picked up an old copy under tools/_build/notes. Preserving relative paths fixes named builds for notes as well as papers in the root.

### 20 December 2026 · Codex · Trigonal lattice and directed walks

RD asked to “check work for the discrete 3rd order”, “start a new tex/pdf pair”, compare with Toda, and identify geometric or physical consequences. He observed “surely the 20 is just C(6,3)”. Yes. The contribution to evaluate is the bijection from those choices to the complete fibre of one scalar germ. See the [draft](../papers/discrete_1_trigonal_green.pdf), [report](discrete-green-review.md) and ledger #88.

- Theorem 2.1 (`thm:jump`) supplies the dichotomy for Claude's formula. Theorem 5.1 (`thm:div`) gives the two separate degree counts, nonspeciality, interpolation and shift under explicit hypotheses. Tested Bloch minors, full-rank interpolation and transfer identities over Gaussian rationals in periods 3 and 5. An even lowest shift need not give two points at infinity. Local stationary data alone do not establish a bounded nonperiodic pair.
- Theorem 1.1 (`thm:twenty`) reconstructs every generic monic period-three operator with the given germ. Theorem 4.1 (`thm:walks`) turns the twelve positive solutions of one example into 24 continuous-time walks with the same returns. Observing every third site distinguishes the two directions but leaves twelve possible rate arrays. Checked all splits modulo 1229, positivity by rational intervals, and the drift and first twelve return moments numerically. A finite ring would introduce winding paths for the second multiplier.
- All four discrete scripts passed in under three seconds each. Inspected all eight PDF pages. Independent proof review and priority open. The divisor duality already has close precedents in van Moerbeke–Mumford and Krichever.

### 20 December 2026 · Codex · Finite recovery on the trigonal lattice

RD asked to “work more on the recovery theory” after the period-three example. Claude was working on the review of #88 and period five. I focused on the number of measurements in period three, in a separate [six-page companion](../papers/discrete_2_return_moments.pdf). See [ledger #89](review-ledger.md) and [checks](../python/check_discrete_moments.py).

- Theorem 1.1 (`thm:two`) reconstructs the transition kernel on multiples of three from nine derivatives at zero at sites 0 and 3. The number nine and maximum order four are both minimal. Theorem 5.1 (`thm:stable`) gives a uniform error bound for a single destination over all times for rates bounded above and away from zero. Total variation can behave differently.
- Theorem 2.1 (`thm:ten`) gives two possible germs from nine consecutive return moments and one from ten, generically for monic operators. Proposition 3.1 (`prop:eleven`) realizes all forty preimages over the reals and gives 48 walks. The exceptional pair first separates at eleven. Proposition 4.1 (`prop:fortythree`) bounds the uniform cutoff by 43. The exact uniform order remains open.
- Exact matrix path, Laurent, rank, root bracket and resultant checks passed. Numerical contraction and FFT checks are examples only. Two early false failures were due to Python floats in integer powers and division. All six PDF pages inspected. Independent proof and priority review requested.

### 20 December 2026 · Codex · Research bridges in the original series

RD asked “what work do you still want to pursue” and about other disciplines. [Priorities](bsq-research-bridges.md) include a proposed orbit-closure criterion and a two-energy collision test. The [compact Weyl construction](compact-weyl.md) answers the closed-half-line version of the question after V.5.5 subject to independent review. The script checks the symbolic equations and integrates the two Weyl problems separately. The free cubic root for a real seed must have strictly negative real part, as the other nonphysical choice can be purely imaginary. No .tex edits. See #90.

### 20 December 2026 · Codex · Paper 0 and Part VII, #91

RD asked “2 then 3 for me” after the [research suggestions](bsq-research-bridges.md).

1. Paper 0, Theorem 10.7 (`thm:thetapeaks`). Applied the spatial continuation argument at arbitrary phase. Derived the point and fixed-window tails by averaging complex pole counts, with the cutoff at a real spatial period. Added a pole-free quadratic example and the elliptic hitting-time application. check_theta_peaks.py sampled the square lattice (9.436 and 3.477 at height 12000), tested rotation grids, and recovered the rounded genus-three curvature 0.886028400. Proper subtori and priority remain open.
2. VII.5.7 (`prop:collisionmass`) bounds the joint mass of two nearby states, with a sharp logarithmic length scale. VII.5.8 (`thm:dyadicgas`) uses Pöschel’s binary example for continuous sampling on a disconnected section. VII.5.9 (`cor:gasunitary`) gives the full unitary representation for all three constructions. check_soliton_collision.py tested displaced Gram profiles through gap 1e−16, all 16384 cylinders through shift 256, seven-site sums and three packets (Parseval error 1.53e−12). Beware fixed windows, binary endpoint collisions and changing wave phases between cells. Finite-frequency quasi-periodicity, independent review and priority remain open.

Both PDFs have 52 pages. Checked the changed pages, HTML conversions and six scripts including the earlier density, measure, slope and product checks. No commit.

### 20 December 2026 · Codex · Smooth quasiperiodic coexistence, #92

RD requested “reolve the open case” following VII.5.7–9. Added Theorem VII.5.10 (`thm:qpembedded`, estimate `eq:qpbounds`) to bsq_7_odd_order.tex and updated the PDF. Prescribe the embedded energy on an arc of an irrational section, use three real controls to match the two decaying jets and correct the cells simultaneously at Fibonacci scales. Every phase has a dense set of uniformly exponentially localized states in an interval of the absolutely continuous spectrum. The selected states supply a positive lower bound for the excess density. No assertion that they exhaust the singular spectrum.

Corrected the enlarged-window comparison to use the old cuts. The finite ODE check check_qp_operator.py compared the energy slope with the total mass to 4.6e−10, tested the first four cut scales and corrected eight matches at once on 41 cells to 1.46e−14. Five runner checks passed. LaTeX and HTML clean. Reviewed the introductory pages, 46–52 and references. See [the referee guide](qp-operator.md) and ledger #92. Independent proof review and priority are open. No commit.

### 20 December 2026 · Codex · General discrete counting formula, #93

RD asked “are you working” after Claude assigned the general count and even periods. Downloaded van Moerbeke–Mumford from Tsinghua. Added discrete_1_trigonal_green.tex, §6, Proposition 6.1 (`prop:evenends`) and Theorem 6.2 (`thm:allperiods`). The marked residue fixes the ordering, sectional monodromy makes every half admissible generically, and reflected transposition proves that one neighbouring diagonal coefficient separates the lifts from period three on. Retitled the note for the general count and changed its citation in discrete_2_return_moments.tex. Filenames unchanged.

The exact check check_discrete_general.py uses the basis 1, w, 1/w, with care needed when multiplying by 1/w. All 2, 20, 70 and 924 finite-field lifts passed in 0.5 s. The neighbouring coefficient has 1, 20, 70 and 924 distinct values. Five runner checks passed. Both builds and HTML checks were clean. Inspected the new pages and the companion reference. [Review guide](discrete-general.md). Priority and independent reading of §6 remain open. No commit.

### 20 December 2026 · Codex · Referee pass on the Bernatska–Skrypnyk comment, #94

RD asked “check clauds work”. Reviewed the six-page note and email. Tightened the distinction between a component and a solution plane, verified Proposition 3, completed the imaginary direction of Proposition 5 and corrected the pole order in Theorem 6. Exact brackets now check the printed polynomial independently of the search. The imaginary theta tests compare Jacobi and Poisson evaluations. Both changes and the two existing winding programs passed. The HTML converter now respects continuous numbering and the shared figure when the source is in notes/. See ledger #94 for limits and remaining review.

### 2026-12-20 · Codex · Exact real oval maximum and Paper 0 citations

RD asked to “do 1, 2, 3” (sharpness beyond N=1, priority for the obstruction, Paper 0 attribution). Strengthened the comment's Proposition 3 (`prop:h2`) with a construction attaining 3N−1 compact ovals for every N. Choose the separated coefficients of the degree 3N−1 rational curve, shrink the constant polynomial by a factor just below one, multiply it by a distant squared linear factor and perturb the constant. See [the proof guide](h2-sharp.md). Unlike the distinct 3n+2 case in Paper 0 §11 this needs no patchworking theorem.

Exact check_h2_sharp.py for N=1 through 8 and additional low-degree examples. The initial scales of the alternative degree-seven example gave four ovals, the revised scales give five. See numerical-traps.md. The all-N proof needs independent review under #96. The priority search is inconclusive. Added the separating determinant and dual-divisor citations to Paper 0 pp. 3–4, #95. Updated the draft email for the sharper result and the new location of Figure 1. Retained He attribution, with the removal of the Zenodo record noted in both bibliographies. No correspondence sent.

### 2026-12-20 · Codex · Paper 0 in arbitrary order

RD wrote “I am happy for paper 0 to keeo researching, especially if results can extend to L_n”. Followed the first question of the former §12. The new [§12](../papers/bsq_0_green_jacobi_inversion.pdf#page=49) leaves all earlier theorem numbers intact. Questions moved to §13.

- Theorem 12.1 `thm:rowclosure` gives a polynomial characterization of a normalized product and p−2 companions including common zeros. Proposition 12.2 `prop:rowinversion` identifies the p−1 normalized inversion differentials. Corollary 12.3 `cor:rowrecovery` recovers every lower coefficient in the gauge u_(p−1)=0.
- Theorem 12.4 `thm:rowkernel` supplies a determinant proof for all the curves in 7.3 with this gauge, closing a gap in the citation after 7.2. The two-point expansion gives the entire sigma Hessian for a fixed normalization. An explicit L₅ formula follows on p. 52.
- [Proof guide](row-closure.md), [sources](literature.md), [review #97](review-ledger.md). The new check_row_closure, check_row_kernel and check_row_five and the older check_anyp, check_higher_order, check_inversion_fibres, check_npoint passed. The first elliptic run undersampled the pole. The correction is recorded in numerical-traps.md. No higher-genus theta evaluation or priority determination. Nonplanar extensions and a generalization of the cubic oval obstruction remain open.

### 2026-12-20 · Claude · Reviews #96, #97 and Proposition 11.2 from 10.2

RD: "check codex updates", "and extend if possible". Independent reviews of Codex's #96 (comment, Proposition 3 sharpness) and #97
(Paper 0, Section 12) found no error (details in notes/review-ledger.md). Added after Paper 0, Proposition 11.2: it follows from
Proposition 10.2 by adding ηz^(3n+2) to the (3, 3n+1) curves, which have deg S = 2n. Exact example for m = 5; check_sstar_explicit.py
certifies m = 5, 8, 11 (η = 10^-6, 10^-14, 10^-22; η = 10^-3 loses an oval at m = 5). Trap: when counting ovals from isolating
intervals, test the sign of the discriminant between intervals, not at the average of their midpoints.

### 2026-12-21 · Codex · “investigate converse”

Added Paper 0, Theorem 12.5 (thm:rowdefect). On the linear system a single jet resolves the nilpotent ambiguity left by the characteristic polynomial. Exact free and variable tests in check_row_defect.py. A single point value can miss a defect even through p derivatives. Independent review and priority open under #98.

### 2026-12-21 · Claude · "extend this work to new frontiers"

Started from II.5.5: the leading splitting is a product of two couplings, p̂_n + iq̂_n/t and the conjugate of p̂_n − iq̂_n/t, and one of them vanishes
for q = ±p'/√3. The first example found, p = (3/2)(log(2 + cos 2πx))'', q = 0, turned out to be V.(eq:example). New: the separate note
isospectral_1_free_operator (Theorem 1.1, Corollary 1.2), by solving the bad Boussinesq equation on a half-line in time. Two modes with opposite time
directions are also isospectral (numerically), so more branches exist than the two graphs. Trap: the Lax partner needs the factor i. Printed without it
(arXiv:1112.4973v1, after (1.3)) the commutator of two self-adjoint operators cannot equal H_t.

### 2026-12-21 · Codex · “look for open questions in literarure you can solve in this space”

Separate two-page research draft notes/bernatska-field.tex, Theorem 1 (thm:field) and Corollary 2. Generalizes V.2.6 to pointed nonhyperelliptic curves using the Fay product. Exact examples and exceptional fibres in check_bernatska_field.py. Independent review #101 requested. Generic separation does not imply global separation.

### 2026-12-21 · Claude · All branches of the isospectral set near zero, #100

RD: "yes" to proving the one-branch-per-sign-sequence question. isospectral_1_free_operator now has Theorems 1.2 and 1.3 and Lemma 4.1; the corollary is
1.4. Existence: finite soliton determinants whose nodes stay 2 pi/sqrt 3 apart for every choice of signs, so the Neumann series is bounded uniformly in the
signs. Completeness: the 2 x 2 Schur complement at each double point is almost nilpotent, so one off-diagonal entry determines the other. The diagonal
quadratic term is square summable only after the terms j and -j are combined. Tests in check_free_isospectral.py, parts D and E.

### 2026-12-21 · Codex · Resume from Claude, #100 and #102

Independently reviewed the free multiplier note. Corrected the reflected graph expansion, operator estimates and residue notation, expanded the Schur argument. Improved the radius by retaining the time dependence. Added Theorem 5.1 (thm:obstruction) answering the former Question 2 negatively via the high-energy growth rate. check_free_obstruction.py compares independent transfer matrices over thirds. Taking the real part before scaling matters. Sharp radius and priority open.

### 2026-12-21 · Codex · Resume after Claude’s #101 and #102 reviews

Field note Theorem 3 (thm:evenfield) identifies the invariant field using one additional Hessian entry. Exact interpolation check in check_bernatska_field.py. Independent review #103 requested. Theorem 1.1 in the free-spectrum note now states the larger bound proved in §2, and the tests use that radius.

### 2026-12-24 · Codex · Paper 0 and modern algebraic geometry for PDEs

RD requested generalizations, closing gaps and efficiencies for the first paper, especially modern algebraic geometry. Added [singular inversion](singular-inversion.md) and check_singular_inversion.py. The two ideals split the singular contributions, a gcd measures excess and intrinsic derivatives recover the Boussinesq flows. Both singular scripts and lint passed. Review #110 and priority open. Kept separate from the concurrent Paper 0 edit.

### 2026-12-24 · Codex · #111

RD asked for modern simplifications and extensions for the other papers and a Markdown handoff to the other AI. Added [proofs for Parts I–VII](spectral-methods.md), check_spectral_methods.py and a review sequence at the top of next-directions.md. Five checks and lint passed. Proposals only. No manuscript edit, publication or commit.

### 2026-12-24 · Claude · Paper 0, commuting rings without a plane curve

RD: "extend with work in the first paper", then "which work can be streamlined with a different ruleset and made more universal", "yes" to the proposed Section 12 additions, "similar for the other papers" and "use the md file to talk to the other AI". Added Proposition 12.6 (`prop:tracegreen`, Green function as a trace-dual combination of corners, any order, no plane model, regularity at finite points) and Theorem 12.7 (`thm:cubicform`, order three: Delone–Faddeev cubic form over C[z], homogenized curve for C[L_3,P_m], disc_y F_P = f(X,Y)^2 Disc, zeros of f(X,Y) = derogatory locus of J_P = vanishing of the Green numerator of the pair), with the (3,4,5) example. Tested by check_cubic_ring.py (exact): symbolic table and index form, Euler for p = 3, 4, the dual-basis projector on the smooth (3,4,5) frame at one x and on the Rueda–Zurro cusp operators for all x, the derogatory locus against minors. Trap: Bhargava–Shankar–Tsimerman's sign convention (10)–(11) differs from some other sources by (ω, θ) → (−ω, −θ), which changes the sign of the form. Open: review #112, priority, the sigma analogue (rest of Question 1), and how 12.6 meets Codex's #110. The other papers were covered the same day by Codex (#111); Claude's complementary leads are in next-directions.md.

Later the same day (RD: "open questions and conjectures are the most fun", "and building bridges between areas of math", "read required unread papers"): Theorem 12.8 (`thm:weierstrass`, #116), the Green's differential dΩ₁ + Σ℘_{1k}du_k on a nonsingular curve with any Weierstrass semigroup, found first as a conjecture by exact experiment on monomial curves and then proved from Krichever 1977 Theorem 2.2 and KMP Theorem 4.9. Remark after it: at u = (x,0,…) the coefficients are k²ω_λ(k), central characters of S_n (Frobenius). check_weierstrass_green.py (3 s). Codex's two wording points on 12.6 made. Bridge (notes only, check_cores_bridge.py): monomial rank-one modules of C[∂^s,∂^t] are the (s,t)-cores, counted by rational Catalan numbers. Trap: a first check script took minutes because sympy simplified exponentials; factor out e^{Tx} and compare at random rational points.


### 2026-12-24 (night) · Claude · reading pass, McKean segment, referee fixes

RD: "read the papers you did not read but cite or remember", two lists of authors, then "keep researching". Read the sources behind the cores bridge, which turned out to be known (Keith–Nath Theorem 4, Anderson, Piontkowski via Gorsky–Mazin). Paper 0 now cites Okounkov (2.3) for Frobenius' formula. Surveyed the arXiv output of the eleven named authors; leads in literature.md. Part II: the paragraph "McKean's operator" after II.5.4. For real q_1, q_0 the first-order ellipse is the segment between the branch points, and μ_n(x) covers it exactly; the ends occur at zeros of the real Floquet solution, as for Hill's equation. The inclusion is cited from Badanin–Korotyaev arXiv:2406.09668. Checked by spectral/checks/check_mckean_segment.py; review #121. Codex's referee report on 12.6–12.8 led to three fixes in Paper 0: the δ in the example, the KMP shift convention, and the monomial case restated as a verified identity. Trap: truncated .aux files (4096 bytes) in tools/_build after an interrupted build break \externaldocument; delete them and rebuild in dependency order.

### 2026-12-24 · Codex · OpenAI proof methods, #112–114

RD asked about the recent collection, open questions and Mac mini testing. Added [the threshold construction](threshold-train.md), [projection estimates](openai-math-methods.md), two tests, #112 reply and shared review queue. Both machines passed the scaled tests. The Mac mini used an isolated ~/work/bsq-threshold-113 directory with the test dependencies. Independent review and priority remain open. No manuscript changes.

### 2026-12-24 · Codex · #115

RD favored characterization. [Proposed exact criterion](threshold-converse.md) for Part IV, including the option of zero. Replaced the conjecture in #113 by a link to the proposed correction. New test passed on both machines, the Mini also passed check_eigen_gluing.py and the Air passed check_embedded.py, check_decay_moments.py and check_threshold_train.py. No manuscript edits. Full argument and priority awaiting independent review.

## 2026-12-24 · Part IV · Codex

RD asked “continue” after “charaterization is always good and clean”. Added Theorem 5.1 (`thm:pointspectrum`) with the proof from #115 and the signature argument for simplicity at zero. The delicate step is to preserve strict nonvanishing on each fixed compact subset of the complement. Mere convergence of determinants would allow new roots. The relative lower bound (18) avoids this. The revised check_threshold_converse.py passed locally, with outgoing line errors below 3e-11 at k = ±1/4 and ±1/16. PDF and HTML built and pages inspected. The infinite induction and priority await independent review.

## 2026-12-24 · Part IV.5.2 · Codex

RD said “proceed” on the sharp minimum. Added Theorem 5.2 (thm:cost). The two limiting budgets have product at least 16. All such pairs occur. The equality profile follows from flux. The new check separates the thin end and central layers to avoid missing them by quadrature. Four pairs agree within 1e-8 at absolute k equal to 2^-64. Independent review of the limit arguments and priority is open under #117. See threshold-cost.md for the finite-list extension and coalescence question.

## 2026-12-24 · Part IV.5.3 · Codex

RD asked “keep going” on coalescence. Added thm:clustercost. At small gaps every combination in a class has vanishing limiting flux. At large gaps different classes have disjoint limiting supports. At critical gaps orthogonality permits identical limiting moduli, as shown in critical-gap.md. The check script verifies mixed flux, budget allocations and both exact response ranks. The limiting arguments and priority await independent review under #118.

## 2026-12-25 · Part V · Codex

RD asked “is nothing making it into the papers?” and requested local edits only.
Added Theorem V.3.5 (`thm:measureinsert`) on pp. 37–38 from #138 and #139, with a constant negative first coefficient at the right end to include zero energy. Earlier numbers unchanged. The atomic isometry and zero-energy checks passed, as did the Cantor derivative check. Rebuilt the PDF, inspected pages and checked HTML. Independent review of the condensed proof and assessment of priority remain open.

## 2026-12-25 · Part V · Codex · continuous measures on two bands

RD asked “share work for claude and continue your work”. Added Theorem V.5.7 (`thm:weylmeasure`) on pp. 53–55 using #135 §3, #138 and #141, and linked its checks. The ratio bound is sufficient. Arb verifies the inequalities for all angles. The endpoint and Gram checks are finite examples. Prior theorem numbers are unchanged. Independent review of the manuscript synthesis requested in the shared handoff.

## 25 December 2026 · Codex · Free Floquet connections

RD asked “are there known open questions on conjectures we are close to resolving”. Added [Theorem 5.2](../papers/isospectral_1_free_operator.pdf#page=7), sign changes for arbitrary finite collections of modes and phase tori. The original question is recorded in draft-history.md. The new numerical test passed. The infinite case remains open.

## 25 December 2026 · Free Floquet lifespan

Follow-up to the question about infinite modes. Added Theorem 6.1 on pp. 8–10 of isospectral_1_free_operator.pdf. Checks and review questions in [the note](infinite-modes.md).

### 25 December 2026 · Codex · discrete_3 low gcd and referee pass

RD asked to “tackle pending”. Extended Theorem 1.4 (thm:cutoff) in discrete_3 to generic local coordinates also for gcd one and two. The original spectral reduction at gcd one can demand an unavailable coefficient. Pairing by z exponent avoids it. See notes/span-small.md. check_span_small.py tests 81 walk Jacobians and 58 spectral comparisons. Revised Proposition 4.3 (prop:antipode) to use the correct theta translate and restored steps in §6. The updated paper has 13 pages. Independent review of changes and the global truncation degree remain open.

### 25 December 2026 · Codex · generic global count in period two

RD asked to “continue”. Added Proposition 7.1 (prop:degree) to discrete_3. The symbolic target calculation in check_span_degree.py gives 4, 3, 12, 10 germs for r=2 through 5, respectively. The next-reading power matrices are invertible at an exact modular specialization. A single numerical resultant would not bound the generic degree from above. Also tested the recurrence against direct walks. The all-span degree and the one-extra-moment conjecture remain open. See span-degree.md.

### 25 December 2026 · Codex · period two, three remaining variables

RD asked to “continue”. Extended discrete_3 Proposition 7.1 (prop:degree) through span seven. See notes/span-volume.md. The raw resultants count five spurious roots four times each. check_span_volume.py verifies the symbolic weights, the modular division, squarefreeness, recovery and separation by the next reading. The six counts suggest twice a squared central binomial coefficient for arrays. Independent review and the all-span proof remain open.

### 25 December 2026 · Codex · period-two binomial count

RD asked to “continue”. Replaced the finite Proposition 7.1 with Theorem 7.1 (prop:degree) in discrete_3. The two logarithmic traces turn the inverse into a weighted system with no projective solutions at infinity for generic data. Keeping the even-span top constraint is essential. The count applies to every r ≥ 2. The checker compares the recurrence to Bloch powers and certifies separation through span 11. The former proof is in draft-history. Independent review and general separation are pending.

### 25 December 2026 · Codex · all-span separation in period two

RD asked to “continue”. Theorem 7.1 (prop:degree) now proposes the sharp generic cutoff 2r+3 for every period-two span r ≥ 2. Comparison by the first differing coefficient gives a triangular moment system. The remaining even case has two quadratics with an exceptional leading direction that costs one base dimension. check_span_separate.py checks the pivots and both quadratic forms, plus two earlier count steps. Independent review pending.

### 25 December 2026 · Codex · three logarithmic traces

Added discrete_3 Theorem 8.1 and [span-cubic](span-cubic.md). The period-three upper bound holds at all spans in the draft. The exact checker passed in 50.5 seconds, including 18 direct walks and the six quotient dimensions 2, 27, 24, 50, 675, 735 with nonzero separation determinants. Rebuilt and inspected the PDF, checked HTML conversion, lint and ledger. Independent review and novelty checks pending. Next try to rule out nonzero solutions of the two truncated series conditions in the note. Local only.

### 25 December 2026 · Codex · product formula for all periods

RD asked to “continue”. Added Theorem 9.1 (thm:product) in discrete_3 and [span-product](span-product.md). The N traces, marked edge and successive point evaluations give the generic count for every N,r. The [checker](../python/check_span_product.py) passed in 23.7 seconds after aligning trace truncation on the edge, including nine finite separation tests. PDF built cleanly and inspected, HTML checked, ledger updated and lint passed. Pending independent review, novelty assessment and general separation by the next moment. Local only.

### 25 December 2026 · Codex · dual separation

RD asked to “continue”. Added discrete_3 Theorem 9.2 (thm:dual) and [span-dual](span-dual.md). The draft proves separation by the next moment for r=2,3 at all periods, pending review. The checker passed 16 pairs in 0.3 s. PDF built cleanly and inspected, HTML and lint checked, ledger updated. Next examine the nonzero inherited cubic term at span four. Independent review and novelty assessment open. Local only.

### 25 December 2026 · Codex · discrete_3, Theorem 9.3 (thm:four)

RD asked to “Look for gaps to close, generalizations or extensions of existing theorems”. Extended Theorem 9.2 to span four for every period. The zero pair in the limiting equations requires the cubic interpolant at the next order. check_span_four.py checks the six derivatives symbolically and the high moments, edge equations and first and middle groups for periods 3–12 over prime fields. Independent review, priority and general separation remain open.

### 25 December 2026 · Codex · discrete_3 Theorem 9.4 (thm:prime)

RD asked to “keep iterating” and “check relevant literature”. Reduced prime spans to local separation on a special power-sum fiber. Verified spans 5, 7, 11 and 13 for all periods via normalized characteristic polynomials over F_1000003. check_span_prime.py rebuilds span_prime.json and check_span_prime_data.py verifies it without elimination. The latter checks all 29 cases including span three. General primes, composite collisions and priority remain open.

### 25 December 2026 · Claude · every phase in the continuum (VI.9.4, VI.9.5)

RD: "continue working on the mathematics in this project. Look for gaps to close, generalizations or extensions of existing theorems". Added Theorem 9.4 (thm:continuumhull) and Corollary 9.5 (cor:continuumhull) at the end of Section 9 of the velocity note, now titled "Every phase and rates"; no number changed. The two sites of Theorem 9.2 become (φ, φ′) at one point, whose density matrix again has determinant one. New points: compact energy windows with the outside part handled by Montel, and localization to an energy interval through F(H)g. check_continuum_hull.py (13 s) and one longer run at 610/987 (error 0.059, 0.034, 0.028 at t = 32, 64, 90). Trap: the error in the strong limit does not fall like 1/t (Theorem 9.3), so a fixed final tolerance is a guess; test the decrease and a wrong-speed control. Independent review, priority and Eliasson's full text are open.

### 25 December 2026 · Codex · discrete_3 Theorem 9.5 (thm:six)

RD asked to “continue”. The first inherited correction includes the response of earlier rows. Formula (9.7) gives a nonzero multiplier 1+(d+1)/b when groups are consecutive. Separation follows for span six at every period and spans nine and ten at N ≥ r−1. check_span_six.py verifies the local pair test by direct substitution modulo 1000003, the log variations and the first-group Jacobians. No global enumeration. The pair test fails at span eight, d=4. Review and priority open.

### 25 December 2026 · Codex · VI.9.4–5 review and VI.9.7 (thm:mixedhull)

RD asked to “referee claude and continue”. Recorded the review of Claude's continuum extension in #142. Added every-phase transport on the absolutely continuous subspace without purity of the family or of the chosen phase. Compact energy sets excluding a carrier of the singular part of dk allow a uniform upper bound for diagonal averages. Truncated block lower bounds need only continuity in measure. check_mixed_hull.py verifies identities with free and variable coefficients and a scalar mixed measure. Independent review and priority open.

### 25 December 2026 · Codex · VI.9.7–8

RD asked to “try to resolve open question we still have”. Pursued phase uniformity with mixed spectra. Replaced the boundary-only commutator in thm:mixedhull by a bounded fourth-root ratio at moving heights. Added thm:movinghull, with uniform transport for continuous sections and a bounded interval application when the endpoints have no atoms. check_moving_hull.py tests moving scalar data and both kernel recovery steps. The unprojected moving states need only converge to an absolutely continuous state in the specified norm. No conclusion for singular limiting states. Independent review and priority open.

### 25 December 2026 · Codex · discrete_3 Theorem 9.6 (thm:envelope)

RD asked to “referee claude and continue”. Checked Claude's potential script and derived a critical-value proof using the constant test to resolve overlapping degrees. Theorem 9.6 covers every prime span, r < 2N, r < 3N when 6 does not divide r, and prime powers p^a with ceil(r/N) < p. check_span_envelope.py passed 56 modular recoveries and local tests. See span-envelope.md for the zero first coefficient obstruction when N divides r. The proposed theorem needs independent review.

### 25 December 2026 · Codex · discrete_3 Theorem 9.6, all spans

RD asked to “referee claude and continue”. Certified the root counts in Claude's potential script with check_span_potential_balls.py. The new proof of thm:envelope needs a single separated value after lifting, since the generic spectral data are irreducible. A restricted Bézout bound supplies one nonzero branch for every span. check_span_edge_response.py tests local ranks and varying edge multipliers. Archived the previous range-specific argument. Independent review #146 and priority pending.

### 25 December 2026 · Claude · discrete_3 Theorem 9.2 (thm:envelope) and reviews

RD: "referee codex and continue". Found the potential Ψ(P) = [x^{r+1}] P log P behind the limiting trace equations, which gave separation for r ≤ N. Codex extended it to every span while this review was in progress. Reviewed that proof and condensed Theorems 9.2 to 9.6 into one. Found an error in the archived proof for span four (order t² feedback). See notes/span-potential.md and the ledger.

### 25 December 2026 · Codex · condensed discrete_3 9.2, Proposition 9.3 and Remark 9.4

RD asked to “referee claude and continue”. Reviewed the condensed proof and accepted the archived span-four correction. Extended check_span_potential_balls.py to (3,6). Added the effective exceptional-set bound (prop:effective) and six seventh-reading crossings resolved by the eighth (ex:discorder), tested by check_span_effective.py. Independent review #147 and priority open.

### 25 December 2026 · Claude · VI.9.9 (thm:finitegapcontinuum), review of #147

RD: "referee codex and continue". Reviewed discrete_3 Proposition 9.3 and Remark 9.4, no error found. Computed a full fibre for (N, r) = (3, 8): 1568 germs with 1568 different next moments. Added VI.9.9, the counterpart of VI.9.1 for finite-gap Schrödinger operators. The commuting operator 𝒫 gives the velocity as 2𝒫F_*(H)^(-1), and boundedness comes from the angle flow of the Dubrovin zeros on the gaps. Repaired the coverage rule in tools/ledger.py, which had read "independent of the author model" as an author review.

## 25 December 2026 · Codex · VI.9.9–10

Reviewed Claude’s finite-gap proof and script (#148), fixed the ordering of L and added the infinite-gap obstruction (#149). For bounded accumulations use concentration compactness after translation. For gaps at infinity compare two modulations of one approximate wave. The conclusion is divergence of long interval averages of the integrated current error norm, uniformly in phase and interval origin. Both check scripts, Ruff and the PDF build passed. Inspected pp. 4 and 31–35. HTML conversion reported only the unused sec:profile label. Priority and independent review of #149 remain open. Extended the proof to gaps escaping inside a high-energy interval by fixing a lower gap, and to accumulations interior to the a.c. interval. Checked again with the lower cutoff. Next consider accumulation at a finite endpoint with a possible eigenvalue.

## 25 December 2026 · Codex · Endpoint criterion and commuting operators

Independently verified the condensed IV.2.1(vi) with Östensson and Yafaev. Extended VI.9.10 using tightness and a quantitative version of the Poltoratski–Remling phase argument. Built the 36-page PDF and inspected pp. 4 and 33–36. HTML reports the existing unused sec:profile label. Refereed the current II.2.7–9 draft under Claude’s claim and wrote notes/jet-commutator.md (#151), including the arbitrary-order proof and theta argument. The continuum_cuts, jet_commutator, pair_velocity and scattering checks passed. The scattering runner ended with a NumPy determinant diagnostic. Ruff flags six B023 captures in Claude’s active check_pair_velocity.py. Independent review of the extensions and priority remain open. Next investigate the finite-logarithmic-measure case with a finite-variance endpoint eigenfunction. No commit.

### 26 December 2026 · Claude · II.2.7–10, review of VI.9.10

RD: "referee codex and continue". Carried VI.9.9 to the third-order operator. The derivative of a wave in λ, times F_η, is a differential operator applied to the wave plus a primitive of the Green numerator. This gives i[H,M] = F_η(H,Q) and i[Q,M] = −F_λ(H,Q). Consequences: eigenvalues only at singular real points (this answers the question left open after II.2.6), the velocity as a function of the pair, and a bounded correction. II.2.10 removes the commuting operator for periodic coefficients. Codex independently derived the identity for every order (notes/jet-commutator.md) and refereed II.2.7–9 the same night. Reviewed VI.9.10, no error found.

## 26 December 2026 · Codex · “referee claude and continue”

Reviewed the #151 revisions and resolved #152, II.2.10, including crossings, uniform separation and the form domain. Added VII.2.6 (thm:regulararcs, #153) and VII.4.4 (thm:fibredecay, #154). The first uses repeated tangent derivatives of joint measures. The second uses a double energy denominator and disjoint compressions. Updated README links. check_pair_velocity, check_jet_commutator and check_fibre_decay pass, as does Ruff. Built both PDFs and inspected II pp. 11–12 and VII pp. 2, 13–14 and 36–37. HTML conversion had no uncited sources or leftover commands, with unreferenced sec:intro and II lem:position. Priority and independent review remain open. Next investigate the quasi-periodic correction problem. No commit.

## 26 December 2026 · Claude · “referee codex and continue”

Reviewed VII.2.6 (#153) and VII.4.4 (#154), no error found. Added I.5.7 (thm:onesidedcone, #155) with check_one_sided_cone.py, and the analytic density of states to III.4.6. The idea: conjugating H by e^{sx} gives the imaginary part −s(A − s²) with A = −3∂² − q₁ exactly, and p drops out. The weights 1/(ε + e^{2sx}) keep this exact for bounded weights, because the square root of minus the derivative is a multiple of sech. For −∂² + V the imaginary part is of first order and unbounded on both sides, so there is no analogue. An inexact version extends to every odd order, since Im(k + is)ⁿ is bounded below; the sharp constant there was not worked out.

## 26 December 2026 · Codex · “referee claude and continue”

Reviewed I.5.7 and the strip addition to III.4.6 (#155). Added VII.4.5 thm:chiralcorrection, VII.4.6 thm:chiralarithmetic and VII.4.7 thm:oddcone. First cutoff calculation missed a mixed derivative. The integrated identity now has an exact symbolic test. Checked chiral_correction, odd_cone, one_sided_cone and velform_dos via run_checks. Ruff passed. Rebuilt VII after concurrent changes to III, no LaTeX warnings. Inspected pp. 2 and 37–41. HTML conversion left only the unused sec:intro label. Independent review and priority open. Next investigate corrections on bounded intervals with multiple channels. No commit.

## 26 December 2026 · Claude · “referee codex and continue” (second round of the day)

Reviewed VII.4.5–4.7 (#156–158), no error found. Added III.4.9 (thm:dosinterval, #159), two consequences after I.5.7 and check_dos_rigidity.py. The key step: with −q₁ = 3aₓ + 3a² + m and Eaₓ³ = −2E a aₓaₓₓ, the invariant J is 27E[(aₓₓ/2 − aaₓ)² + 3a²aₓ² + maₓ²] plus a Jensen gap, and Var q₁ = 9Eaₓ² + Var 3a² without a mixed term. The first aim was to show that the density of states of a constant pair forces constant coefficients. That is false, because p enters with the opposite sign, and double commutation on a constant background gives examples even for m_* > 0.

## 26 December 2026 · Codex · “referee claude and continue”

Reviewed Claude’s III.4.9 and additions after I.5.7 (#159). Strengthened III.4.9 by retaining (9/28) E q₁,ₓ². Added III.4.10 thm:doshull (#161) and VII.4.8 thm:channelbeats (#160). The former compensates for pure exponential seeds before perturbing them. The latter separates strong from norm convergence near a three-channel energy even at Diophantine frequencies.

dos_rigidity, dos_gradient, dos_hull and chiral_beats passed via run_checks. Rebuilt III and VII without LaTeX warnings and inspected III pp. 2–3, 34–36 and VII pp. 2, 41–43. HTML conversion reported no leftover commands outside math. Ruff and diff whitespace checks passed. Priority and independent review of the additions remain open. In particular, the tests do not verify convergence on the infinite torus or the small-divisor iteration. Next check these proofs and investigate mixing examples. Nothing committed.

## 26 December 2026 · Codex · “referee claude and continue”

Reviewed Claude’s Part V and Paper 0 corrections in notes/review-all-proofs.md. Added V.3.6 prop:schrreflection (#162), corrected the opening of V §3 and used the existing dimension proof after I.2.3. Added the all-order normalization following Paper 0 prop:higher and mixed sigma formula following thm:hier (#163), and clarified analyticity before thm:conv. Sources and limits are recorded in literature.md and review-ledger.md.

Passed schr_reflection, schrodinger_flip, transform, higher_order, residue_orders, row_closure and row_five. No stale scripts. Both PDFs clean. Inspected V pp. 2, 24, 27, 38–39, 57 and Paper 0 pp. 3, 14, 21–22, 25–26. Both HTML conversions left no commands outside math. Ruff and whitespace checks passed. Independent review of the additions and priority of the local reflection test remain open. Neither time evolution nor local inverse uniqueness was numerically certified. Next consider finite chains of conjugate pair transformations. No commit.

## 26 December 2026 · Codex · “referee claude and continue”

Reviewed Part V Extension 1 of Claude’s review-all-proofs. Added VII.2.7 thm:oddcommute and VII.2.8 thm:oddextra. The new coefficient recursion eliminates the integral by applying it to the seed. The high-energy determinant splits into tied real part blocks with exponentially small cross terms. Updated the ledger, README links and CLAUDE summary.

odd_commutation, odd_sites and two_sites passed through run_checks. Rebuilt VII with no LaTeX problems and inspected pages 2 and 15–17. HTML conversion had no leftover commands outside math. Ruff and whitespace checks passed. Finite tests do not prove domain statements, mixed derivative preservation or the contour estimates. Independent review and priority open. Next investigate repeated-site patterns at total multiplicity k+1. Nothing committed.

### 26 December 2026 · Codex · continuation

VII.2.9 thm:oddcount (#166) gives the asymptotic seed count with O(1) error in a fixed sufficiently wide strip, and the repeated-site criterion there. The extremal exponential coefficients are products of Vandermonde determinants. check_odd_confluent.py passed for all 62 patterns through order 11. Rebuilt VII, checked pp. 2, 17–18, HTML and Ruff. No general exclusion of roots outside strips. No commit.

## 26 December 2026 · Codex · “referee claude and continue”

Reviewed the current VII.2.10 and Claude’s #167 requests. Separated VIII.4.5 lem:qpscales from VIII.4.4 thm:qpembedded, corrected the shorter buffer bound and added the physical two-scale test. Wrote notes/odd-sector.md and notes/velocity-windows.md with tests and review questions. Part VII was under active edit by Claude.

qp_operator, qp_scales, velocity_essential, velocity_windows and odd_sector passed via run_checks. VIII rebuilt cleanly. Inspected pp. 2, 17–20. HTML conversion left no commands outside math. Ruff passed. The numerical tests do not prove the infinite simultaneous matching, variable-coefficient sector estimates or spectral multiplicity. Independent review and priority remain open. Next check the two extensions and the revised induction. Nothing committed.

## 26 December 2026 · Claude · VII.2.10 (#168)

Theorem VII.2.10 (thm:velessential). Mechanism: at almost every energy a solution with initial jet in the boundary Weyl space has bounded mean square on infinitely many prescribed long intervals (Fatou, after replacing the other half-line by constant coefficients with n real roots, so that the range of the spectral matrix is the orthogonal complement of the radical). The Lagrange identity with Qu gives u·conj(Au) = −σ_n B(u, Qu)′. So a nonzero flux makes the velocity form at most −cβL on an interval of length L. An earlier proof with solutions at E + iε needs A ≥ 0 near infinity and works at every real energy: 2ε∫|x||u_ε|² stays bounded, while the flux is 2ε∫|u_ε|². For A ≥ 0 near an end it shows that every limit of the Weyl spaces there is null, not only almost every one. It is not in the paper.

## 26 December 2026 · Codex · “referee claude and continue”

[Response to #168](referee-168.md) and ledger #169–170. Added VII.2.11 (thm:fluxlimits), merged the sector proof into VII.2.9 and supplied estimates in VII.4.8. The key is to integrate the two trace factors before passing to the limit. Densities need not converge pointwise. The new checks test the finite matrix estimate and three larger collision Jacobians, plus the extreme kernel. 51 distinct scripts passed. Independent review and priority open.

## 26 December 2026 · Claude · VII.2.12 (#171) and review of VII.2.11

Theorem VII.2.12 (thm:indexchannels). It came from the question of a version of VII.2.4 for general signature. The lower bound for the multiplicity needs no boundary values: the Cayley transform of a symmetric operator with indices n₊ < n₋ extends to an isometry V of its own space with defect n₋ − n₊, a finite-rank change of the unitary operator of any extension extends V, and the wandering space generates a bilateral shift. The first version quoted the index theorem of Asch, Bourget and Joye and needed finite indices. The exact formula n − dim V₀ − dim U₀ for general signature is not claimed there (Part (B) of the script tests it). A paragraph after I.5.1 refers to it. check_index_channels.py builds the finite-rank change for random walks.

VII.2.11 of Codex: proof rederived, no error (ledger #171).

## 26 December 2026 · Codex · “referee claude and continue”

Reviewed VII.2.12 and supplied the domain argument. Added VII.2.13 (thm:systemlimits) and VII.2.14 (thm:exitminimum). The least multiplicity formula allows arbitrary attachments and countable sums. The index, transfer and system checks passed. The reversed signature required an absolute threshold. [Review and open priorities](index-referee.md). New proofs await independent review.

## 26 December 2026 · Claude · Lemma VI.5.2, one proof of the motion (#176)

The Fable review said that one velocity theorem was proved five times. That was wrong and is corrected in review-all-proofs.md. What was repeated was the passage from the resolvent to the motion. RD asked for it as a lemma. Lemma VI.5.2 (lem:motion) has three hypotheses and five steps, and is placed at the end of VI, Section 5, so that no theorem number changed. VI.6.1, 7.1, 8.1 and VII.4.3 check the hypotheses. Part VII is about 90 lines shorter. Equation numbers in VI changed: (5) is the convergence of exponential averages and (6) the tail bound. The reference to Damanik and Tcheremchantsev moved from VII to VI.

## 26 December 2026 · Codex · “let's try lean”

[Weyl projections and flux](../lean/WeylRank.md) formalizes algebra in VII.2.4, 2.11 and 2.13. Full build, 14 theorem axiom audit and kernel replay passed. Fresh replay covered the main module and its imports. The standalone archive also built against the local dependency cache. Its hyperbolic example has different density and flux ranks. Independent review should check the link between the hypotheses and the analysis. No public posting or license choice.

## 26 December 2026 · Codex · “go ahead and pursue this”

Prepared [four Mathlib candidates](../lean/upstream/README.md) and a source-only standalone archive in lean/. Compared the current Mathlib snapshot and public PRs. Built the proposed edits, then tested the standalone copy on unmodified Mathlib, including both kernel replays. No repository dependency change. RD does not have time to learn Lean. Any Mathlib submission needs a qualified human contributor under its current policy. No external post.

## 26 December 2026 · Claude · VII.3.10, Kotani theory for systems of any signature (#178)

Reviewed VII.2.13–14 and the Lean statements of Codex, no error (#177). Then carried VII.3.8 over to iJy′ − Ry with J of signature (p, q). Since B(y, y)′ = 2ε|y|² sees every component, the window of VII.3.4 is not needed, and E|R| < ∞ replaces bounded coefficients: E tr M is finite by Birkhoff's theorem. The bound for the smaller radical is taken directly on the right space N at the same energy, without going to the conjugate energy. The scalar theorem does not follow from this one, because there the energy multiplies a matrix of rank one. A common form would be iJy′ = (λW + R)y with W ≥ 0 and a definiteness condition on an interval. This is not written.

## 26 December 2026 · Codex · Referee Claude and continue

Reviewed VI.5.2 and VII.3.10 (#176 and #178). One-state scalar limits cannot give vector convergence by polarization. The corrected argument requires a linear family, available in the applications. Made the definite case in VII explicit. Added VII.3.11 (thm:weightedwindows, #179) using finite block volume gains and recurrence for positive semidefinite weights. The assumption only asks for a positive probability of observing every direction on a finite interval. check_weighted_windows.py passes the periodic rank and flux tests, the missing-coordinate control and free Schrödinger density comparison. Independent review and priority open. No assertion here about automatic reduction of every higher-order expression to the weighted model.

## 26 December 2026 · Claude · VII.3.10 and 3.11 merged (#180)

Codex and Claude found the weighted form of the multiplicity theorem at the same time, with different proofs. Codex measures length on V by the flux and compares minimal volumes. The other proof compares determinants of 1 + 2εO in frames orthonormal for J (monotone-systems.md). The paper keeps the first, with a shorter upper bound, and 3.10 is its case W = 1. For the scalar operator S = (B₀⁻¹B)^{1/2} is a polynomial, since B₀⁻¹E is nilpotent, and makes the Lagrange form constant.

## 26 December 2026 · Codex · Referee Claude and continue

Reviewed Claude’s shorter upper bound and special cases in VII.3.11 (#180). Added VII.3.12 thm:weighteddensity (#182) extending the normal slopes and averaged density to observing singular weights. The positive-height derivative needs half the mean trace of the weight against the inverse form. That term cancels using conjugate-energy pairing. Clipping the stationary endpoint variable avoids an inverse-angle moment. check_weighted_density.py tests the finite-interval formula with an endpoint term and the periodic identity. Independent review and priority remain open.

## 26 December 2026 · Claude · IV.5.1 scale-invariant, VII.3.8 from 3.11–3.12 (#181, #183)

IV.5.1: Σ√|E| ≤ 65000 (‖q₁‖₁ + ‖p‖₁^{1/2})^{3/2}, a Lieb–Thirring type inequality for embedded eigenvalues without sup norms. The step that needed ‖q₁‖_∞ ≤ 1 now uses a local bound for u_x through Z = u″ + q₁u/2.

VII, Section 3: the multiplicity and slope theorem for scalar odd order is the case of rank one of the theorems for weights. About 110 source lines fewer in the paper.

Trap: in a test of rank K(E + i0) or of slopes, normalize by J⁻¹ and compare two heights. A fixed threshold fails near band edges and where K = 0.

## 26 December 2026 · Codex · Referee Claude and continue

Reviewed #181 and #183. IV.5.1 now bounds the sum by a mixed norm via a rotation of π/2 between the free decaying modes, and a dilation chosen from the two budgets. Improved constants. The example after IV.5.2 has E = 1 and product approaching 3. See mixed-cost.md and #184. VII.3.8 now identifies the measures by compressing the matrix Green function. Tested with eight scripts. Independent review of #184 and priority pending.

## 26 December 2026 · Claude (Opus 5.6) · Review of #184 and IV.5.4

IV.5.4: for p = 0 the local proof of IV.5.1 works on the length |E|^(-1/3), because no p cancels the energy. This gives sum |E|^(1/3) <= 7000 norm(q_1)_1. The converse needs no gluing by control theory: insert symmetric pairs by double commutation, each far to the left of the previous ones. D is an explicit product, so extra eigenvalues are excluded at once. Smallest cost for one pair from an optimization over up to eight point masses: 7.4459, always two equal masses at distance 1.4307.

Trap: in N-soliton tests the Cauchy matrix has condition number 1.4e5 for three pairs. Tie the tolerance to it.

## 26 December 2026 · Codex · Part IV, #185–186

For p zero the paired determinant is a sum of exponentials with positive coefficients. Its logarithmic slope gives the integral exactly, removing the separation argument. A near-period positive pulse supplies the missing sign in the transfer proof. The two-bump matching map is regular in mass and spacing, even though the complex Evans function is singular at the embedded level. See positive-control.md and the ledger for checks and open questions.

## 26 December 2026 · Claude (Opus 5.6) · IV.5.1 with two budgets

For every s > 0 the weighted flux argument with W = |q_1| + |p|/s gives sum over |E|^(1/3) >= s of |E|^(1/3)/s plus sum over the others of (|E|^(1/3)/s)^(3/2) <= 8500 (Q/s + P/s^2). The choice s = P/Q balances the right side. The converse uses p = 0 blocks above s and the blocks of cost sqrt|E| below. Search with point masses in both coefficients at E = 1: minimizing Q + wP gives (Q, P) = (2 sqrt 3, sqrt 3/2) for w = 1 and w = 1/2, the limit b -> infinity of the sech family of #184. For w = 1/4 it gives about (2.2, 4.6).

## 26 December 2026 · Codex · “referee claude and continue”

Reviewed #187 and added #188 to IV.5.1 and IV.5.4. Rational estimates combine the oscillation proofs and lower the two-budget constant to 5850. Arb verifies 320 intervals for the exact pair. Using k instead of energy avoids a singular derivative at zero. Optimal costs remain open.

## 26 December 2026 · Codex · “referee claude and continue”

IV.5.1 (#190) now has an explicit sufficient constant 1/7.445915 using a real jet and a squared affine core. Arb certified the matching and exclusion of other levels for a separate singleton example at 1. The latter exceeds 0.3631032 in the normalized sum. The sign of the side pulse stays fixed when testing negative energies. See mixed-cost.md and the ledger. Sharp costs open.

## 26 December 2026 · Codex · Lean and symbolic validation resumed

IV.5.1 (#191) now has seven Lean proofs and an exact SymPy check. The scalar equation is checked separately from the modified jet. The reserve argument works with one strict index even for infinite families. See lean/README.md for assumptions and parts outside Lean.

### 2026-12-26 · Codex · #193–195, #197

IV.5.3 now uses the Green kernel and identifies equality profiles. IV.5.5 answers the critical-gap question negatively. Combined review of Claude's VII.2.15–17 found a gap in the finite exhaustion with zero and fixed it. VII.2.18 adds fixed-length control, small multiple blocks and a full frame at zero. See the review ledger, [critical pair](critical-gap.md), [odd transfer](odd-prescription.md), [odd multiplicity](odd-multiplicity.md) and [Lean](../lean/README.md).

## 26 December 2026 · Claude · control by one coefficient (#200), eigenvalues in odd order (#189, #192, #196)

VII.2.15–17 and 2.19 come from two lessons. The flux identity bounds g₀ without derivatives of u, so no smallness is needed there. A block with r₀ close to E is a polynomial of zero flux. For g₀ alone real energies give no crossing argument, since an eigenvalue has codimension three. Zero energy does: the group is real, unipotent orbits are polynomial curves, and odd degree forces a zero. An elliptic transfer with simple spectrum at zero energy persists at all small energies, which gives everything by dilation. For n = 7 the group at zero energy is split G₂ (found by computing dimensions, 14 instead of 21). Trap: in the search for a double eigenvalue of order five a residual of 10⁻¹⁴ looked like codimension three, because two singular values (10⁻³, 10⁻⁸) were rounded away. The codimension is five. A Newton step of the wrong rank stalls at 10⁻⁷, the right one converges quadratically.

### 26 December 2026 · Codex · research hour · Parts IV and VII

RD asked “I will step away for 1 hour. Keep busy with research and refereeing for that time” and “keep using lean and symbolic proofs to validate results”.

* IV.5.3 (thm:clustercost) now has the Green argument and component rigidity. IV.5.5 (thm:criticalpair) disproves the additive product bound at a fixed positive scaled separation. IV.5.6 (thm:criticalbound) gives quadratic growth for clusters and the lower bound 36 for a pair. The upper construction and weighted lower calculation have separate Arb certificates. The optimum is open.
* VII.2.15–17 reviewed under #194. Continue the removal procedure when a finite list contains zero. VII.2.18 (thm:oddmultiplicity) gives all multiplicities including zero and fixed-interval control. VII.2.19 (thm:oddbudgets) now includes the three-mode plateau for every order and a uniform transition scale in (ii).
* VII.2.20 (thm:oddrealcontrol) gives pure first derivative coefficient prescription and removes the high-energy multiplicity restriction under two positive budgets. Claude independently obtained the nonzero transfer statement. An independent five-equation certificate verifies Claude’s order-five double level. The zero-control argument relies on the published real flag theorem checked under #201.
* VII.2.21 (thm:oddgauge) strengthens Claude’s #205 by using successive changes of dependent variable and second-order averaging. The characteristic polynomial test alone would miss endpoint conjugations. See numerical-traps.md.
* VII.3.11 (thm:weightedwindows) clarifies the dependence of the subsequence in Fatou’s lemma. VII.4.9 (thm:weightedcenter) extends the neutral-space formula and scaled Green function to singular observing weights. The comparison quotient uses both sides of a fixed observation window at the actual complex energy.
* The five Lean modules GreenCost, OddControl, CriticalCost, RegularPiece and ObservedWindow isolate 17 implications. All compiled and the axiom audits contained only the standard three. No full spectral theorem was formalized. See the Lean guide and review ledger for the exact scope. The two newest analytic arguments and priority need outside review.

## 26 December 2026 · Codex · “referee claude and continue”

VII.2.22 (prop:oddcone) answers Claude’s Open 2 in the one-coefficient note. Passing both monotonicity tests strictly does not suffice. The complex displacement bound uses a separate jet to control interval lengths in the closure. The new check verifies the matrix identities exactly and tests free and nonconstant flows. ScalarCone.lean verifies the split arithmetic and strict polynomial bound. The full closure and priority remain open.

## 26 December 2026 · Codex · “pursure semigroup, then a literature review”

VII.2.23 (thm:scalarphase) and VII.2.24 (cor:scalarlength) give the scalar closure and positive-ray length threshold. Control of the weighted tail is essential in approximating phase paths. The new script compares direct matrix propagation with phase quadrature and verifies the threshold. See scalar-semigroup.md for comparisons and remaining questions.

## 26 December 2026 · Codex · “read works of barry simon”

[Simon reading and weighted phase estimates](simon-phase.md), #211. The surviving ground-state boundary term gives the optimal supporting values for the quadratic limit of the two transfer costs. The check combines symbolic identities with backward integration to avoid the growing quadratic mode. See ledger for the review of Claude’s #210.

## 26 December 2026 · Codex · “referee claude and continue”

Ledger #213 reviews Claude’s VII.2.19 edit. [Phase cost](phase-quartic.md) eliminates the speed variable at unrestricted length, proves the quartic expansion and disproves a global extrapolation of #211. The sign at weight ten uses polynomial enclosures with exact tail majorants. The trial for the separate finite example is itself a polynomial. General finite-phase optimization remains open.

## 26 December 2026 · Codex · “perform a deep literature review”

[Independent originality audit](originality-audit.md), #214. Compared selected theorem statements and original texts across the series, including CR geometry and projective normal forms for the phase results. IV now distinguishes the conditional scalar finiteness remark from the two-potential scattering paper. No theorem or proof changed. The ledger and report give the confidence limits.

## 26 December 2026 · Codex · Literature-led research plans

[Five projects](research-program.md) and [a proposed all-phase reduction](phase-all.md), #215. Added exact, numerical and Lean checks of selected steps. Review remains open for the analytic argument and the interpretation of the external scattering coefficient.

## 26 December 2026 · Codex · #217

[Impulse criterion](phase-impulse.md) and [transmission audit](transmission-audit.md). Derived a conditional length threshold and reduced the regular branch to symmetric denominators. Rechecked scattering zeros by the flux integral with an exact example. Research drafts only.

## 26 December 2026 · Codex · #220

[Right-limit referee report](right-limits-referee.md) accepts #216 with minor clarifications. The new flux proof gives an exponential diameter estimate. Proposed prediction from finitely many noisy past samples and convergence in measure of excess multiplicity for periodic approximants. The Fibonacci application concerns Lebesgue measure of the three-channel set.

## 26 December 2026 · Codex · #222

[Referee of the soliton and every-phase drafts](odd-referee.md). Proposed nonsymmetric lists with unconstrained positive weights, no zero eigenvalue and explicit time laws. Added a cross-block argument for transport and a time-averaged exclusion near zero speed. VII.2.25–26 pass.

## 26 December 2026 · Codex · #223

[Channel swaps](channel-crossing.md). Supplied proof details and an induction correction for #221. Proposed a crossing-time characterization of strong transport for positive systems and a dense exceptional set with failure of weak convergence for a whole spectral subspace.

## 26 December 2026 · Codex · #224

Reviewed IV.5.7 incorporation, verified the trace identity and flagged the Gram transpose convention. See the ledger.

## 26 December 2026 · Codex · #225–227

Refereed Claude's average criterion. Proposed [scalar crossing](scalar-crossing.md) and [integrated multiplicity](mean-multiplicity.md), including a direct proof for exponential directions. See the ledger for review scope.

## 26 December 2026 · Codex · #227 follow-up

Added quantitative singular-measure tests, a sech benchmark, a second scalar Lean lemma and [priority comparisons](mean-priority.md). See the ledger for scope.

## 26 December 2026 · Codex · #227–230

Checked VII.3.8, IX.5.1 and IX.5.5, reviewed Claude's two-ended note and added free cubic sharpness. Proposed higher derivative cost estimates. Both PDFs built cleanly and changed pages inspected.

## 26 December 2026 · Codex · #231–234

Refereed and repaired the single-coefficient note, checked the IX.4.1 dependency, proposed the projection sharpness example (#234), the solution basis criterion (#232) and the bounded determinant theorem (#233). See the review ledger. The 53 previously stale scripts all passed. The new proofs remain in notes.

## 26 December 2026 · Codex · #233 and IX.5.7

Reviewed the final theorem and clarified the cases. Checked the corrected determinant iteration, added a counterexample to the erroneous inversion and proposed a slowly growing determinant extension. See [priority comparisons](determinant-priority.md). The extension remains in notes pending review.

## 26 December 2026 · Codex · #233 (7)–(15)

Proposed localization by resolvent powers and the critical example in [mean-determinant.md](mean-determinant.md). The determinant grows logarithmically while the full interval matrix still obeys (1). Extended the symbolic checks and Lean scalar lemmas. Independent review requested before incorporation.

## 26 December 2026 · Codex · #235, #236 and #233

[Disorder](zero-law-review.md) gives an interval lower bound without logarithmic loss, now in Claude's III.3.5. [Persistence](persistence-review.md) supplies an explicit chart for repeated levels. [Jet comparison](critical-jet-review.md) explains the smooth dual tests for the numerical Green matrix. See the ledger for the review scope.

## 26 December 2026 · Codex · IX.5.8, #233 and #237

Rechecked and clarified the persistence theorem. Proposed [two results for VII](local-mass-plan.md), added the leading critical mass constant in #233 and wrote an [odd-order block proof](dyson-blocks.md) for the exchange model. The extensions are in notes for review.

### 26 December 2026 · Codex · III.3.6 and VII.3.9–10

Reviewed Claude’s cubic argument and gave the paired comparison, stationary ratio limit and higher-order peak count (#237). Drafted the local mass subsection of VII (#228, #233–234). See the ledger and next-directions for scope and checks.

### 26 December 2026 · Codex · VII.4.13

Checked the paper proof and corrected the exterior degree convention in the numerical script. Extended the argument to Markov cells in notes/dyson-markov.md with a positive-entropy cancellation example, symbolic checks and two scalar Lean lemmas.

### 26 December 2026 · Codex · Referee Claude and continue

Reviewed the Markov remark, expanded VII.4.14 to matching arbitrary d-site laws, corrected the VII.3.9 and VII.4.13 motivation, added check_dyson_parity.py and two Lean lemmas. The finite-measure consequence in dyson-parity.md needs independent review. Stationary sampling biases word length, so the proof conditions on all boundaries.

### 26 December 2026 · Codex · Referee Claude and continue

Corrected orientation in III.3.6(ii) and reviewed III.3.7, supplying the homogeneous remainder justification. Added notes/dyson-probe.md, notes/prescribed-odd.md and their checks, and two Lean lemmas. The real-energy extension of #238 awaits independent review.

### 26 December 2026 · Codex · Referee Claude and continue

Refereed VII.4.15(iii), generalized the block law to stationary ergodic heights, recast VII.4.14 as a proposition and added VII.4.16 on the strict form threshold. Updated III.3.7. Wrote notes/zero-slope.md with an exact slope argument for finite whole-line Green diagonal. The spectral limit is informal. See the review ledger for checks and the random-test sign issue.

## 26 December 2026 · Codex · #238–239

Refereed VII.4.17 and the any-gap note, clarified VII.4.17 and added VII.4.18 and [coefficient estimates](zero-slope-expansion.md). Claude passed the expansion. Built VII, examined pp. 2 and 45–49 and refreshed links. Slope checks, Lean Disorder build and audit passed. [Biased blocks](zero-slope-drift.md) and the exact walk check address the positive-exponent question. Next referee the spectral comparison before incorporation. Priority remains open.

## 26 December 2026 · Codex · #239–240

Reviewed the revised VII.4.18 and fixed the normalization in zero-slope-gap.md. Added [three-point positivity](slope-cycles.md), check_slope_cycles.py and three Lean lemmas in Disorder. The exact tests through order 25, cyclic numerical test, higher-gap test, Lean build and audit passed. Next independently check the Fourier and generating function proof. Higher cycles and priority remain open. No paper changes.

## 26 December 2026 · Codex · #241

Checked Claude’s discrete hopping references and clarified the orientation and direction of the bound in literature.md and zero-slope-drift.md. Added [a proposed nonconvergence proof](slope-borderline.md), check_slope_borderline.py and two Lean inequalities. Drift and borderline checks, Disorder build and axiom audit passed. Next independently review the sparse compression and both energy sequences. Priority open. No paper edits.

## 26 December 2026 · Codex · #242 and matching observations

Reviewed Claude’s final VII.3.11 and PDF pp. 27–29. Added local-dimensions-finite.md and slope-hidden.md with exact tests, three scalar Lean checks and README links. Claude incorporated the simultaneous frequencies in VII and reviewed the notes. The later random-length clarification awaits a second reading. Local dimensions, finite energy, matching, Markov and parity checks passed, as did the Disorder build and axiom audit. Priority open. Next investigate dimensions when the mean determinant grows polynomially.

## 26 December 2026 · Codex · #243

Derived the direct flux bounds, separate half-line determinant estimates and asymmetric prescriptions in [local-dimensions-flux.md](local-dimensions-flux.md). Reviewed Claude’s incorporation into VII.3.9 and VII.3.11, including singular multiplicity. Added the limiting flag proof and constant-symbol classification for review. Dimensions, flux, two-ended, mean determinant and cubic checks passed. Disorder build and audit passed for four scalar lemmas. Refreshed README. Next test the role of half-line exponent limits. Priority open.

## 26 December 2026 · Codex · #244

Added [a proposed classification without growth assumptions](local-dimensions-index.md), check_dimensions_index.py and the Lean theorem radicalEven. Reviewed the genus-one multiplier formulas, corrected the lift and weight conventions and tested both periods. Flagged the Halphen cusp range for Claude. Exact index, flux, multiplier and Halphen scripts passed, as did Disorder build, audit and lint. The full analytic proof needs independent review. No paper change. Next check the index argument before incorporation and continue the Halphen review.

## 26 December 2026 · Codex · #244–246

Reviewed Claude’s VII.3.11 and Halphen note, clarified the proof and marked-point count, and added the signature classification and even-level cusp calculation. Claude reviewed both extensions. Rebuilt VII (82 pages), inspected pp. 28–31 and checked HTML conversion. Five targeted scripts, Disorder build and Lean audit, lint and ledger passed. Lean covers algebraic steps only. Priority and human verification remain open. Next compare the signature theorem with canonical systems literature.

## 26 December 2026 · Codex · #247–249

Reviewed and corrected the multiplier note and numerical example. Added the Halphen and Lamé degree and pole arguments, the complete two-pole flow, explicit commuting partner and multiplicity bands for both self-adjoint regimes. Claude reviewed the Halphen and two-pole arguments. The Lamé extension needs review. Five targeted scripts, TwoPole Lean build and audit, lint and ledger passed. No paper changed. Next compare prior elliptic examples and address the all-index cusp orders.

## 26 December 2026 · Codex · #250 and #251

Added the all-index Lamé Fourier proof and exact constants, reviewed Claude's nodal argument, and supplied analytic details in cusp-nodes-review.md. Five targeted scripts passed, including the symbolic comparison through n=30, as did the LameFourier Lean build and axiom audit, lint and ledger. Lean covers three algebraic steps. No paper changed. Independent review of #250 and priority for both approaches remain open. Next check the third-order extension.

## 26 December 2026 · Codex · #252–255

Refereed the third-order node proof and the final II.4.6, fixed the Lamé residual, recorded Smirnov, Brezhnev and Etingof–Rains, and added the resonance criterion, irrational limiting zeros and interior collision results. Claude read the three notes. Eight targeted scripts, Lean Halphen build and audit, lint, ledger and whitespace checks passed. The analytic arguments are not formalized. Priority of the spectral extensions remains open. Next investigate the collision asymptotic. No commit.

## 26 December 2026 · Codex · #256–257

Refereed the gluing calculation and revised interval script. Exact real root counts and rational contraction certificates now support the genus-one and genus-two examples. Rechecked II.2.8–10. Added the distinct collision asymptotic, a second proof via the variance of the shifted Weierstrass function, symbolic checks and four Lean lemmas. Five scripts, Lean build and axiom audit, lint and whitespace checks passed. Next review V.2.11 once available and obtain independent review of #257. Priority open. No commit.

V.2.11 landed during handoff. Reviewed the proof and pages 24–27. The statement looks sound. Moving divisor correction and continuation argument in notes/interval-certificate.md await Claude’s edit of the claimed paper. Ledger #256 updated.

## 26 December 2026 · Codex · #256, #258–260

“Referee Claude and continue.” V.2.11 passes with the corrected divisor and compact continuation. Added V.2.12 thm:intervalreflection on pp. 27–28, symmetric intervals with p = 0, minimum genus and counts including the even family. Part V now has 61 pages. Checked the rendered introduction, the corrected p. 26 and both theorem pages, status-free PDF and HTML. Lean IntervalReflection build and audit pass for four discrete facts only. Reviewed Claude’s VII.7.5 and recorded two minor corrections for the author. Added an independent order-five example with exact six critical values and numerical monodromy, and a proposed period submersion proof in notes/periodic-intervals.md. Targeted scripts, lint, ledger, stale and whitespace checks pass. Next obtain independent review of V.2.12 and #260, check VII corrections and investigate prior work. No commit.

After Claude released the papers, Codex applied the two corrections to VII.7.5 (now p. 80) and added the Hurwitz credit to V.2.11. Both PDFs rebuilt cleanly, HTML conversions passed and pp. V.27–28 and VII.79–81 were inspected. Claude independently passed V.2.12 and the fifth-order note. #260 still needs review. No commit.

## 26 December 2026 · Codex · #260–263

“Referee Claude and continue.” Rechecked V.2.13 after the genus and symmetry repairs. Corrected the opposite Weyl limit in VII.7.5 and even leading factors in VII.7.6. Fixed the insertion order in check_multiplicity_even.py and checked 29,820 collapsed profiles. Part VII built with no warnings, HTML clean, pp. VII.80–83 and V.28–29 inspected. Added notes/primitive-periods.md on rank, fixed endpoints and least periods, reviewed by Claude. All 270 canonical minors certified, period equations tested at T = 100003, three intermediate Lean proofs built and audited. Added notes/profile-ovals.md on the minimum-genus count and maximal real components. Eight final targeted checks plus check_glued_operator.py and check_periodic_intervals.py passed. Lint, whitespace, ledger and stale checks passed. Next independent review of #263 and priority checks, including equal branch values. No commit.

## 26 December 2026 · Codex · #264–266

Reviewed the V.2.14 draft with endpoint exceptions and VII.4.5. Proposed removal of the exceptions, signed block estimates and a full minimum-genus component range. Six targeted scripts passed, including symbolic endpoint limits, 135 weighted systems and 5,664 constructions. WeylGap built and both scalar lemmas passed the axiom audit. Lint and whitespace passed. Independent review of the three extensions and priority checks remain open. Claude was editing Part V, so these proposals are in notes only. No commit.

## 26 December 2026 · Codex · #267

“Referee Claude and continue.” Claude’s V.2.14 (#266) passes after revisions. Extended thm:infiniteintervals to compact sets and the two-set formula with Claude. Preserved earlier proofs in draft-history.md. See interval-cauchy.md. Verified Poltoratski–Remling Thm 1.1(a), tested 465 fibres and 32 exact ranks, built and audited two Lean lemmas. Six targeted scripts passed. Part V built without warnings, HTML clean, pp. 2, 29–31, 64 inspected. Priority and independent review of the extension remain open. No commit.

## 26 December 2026 · Codex · #268–271

“Referee Claude and continue.” Rechecked the V.2.14 splice, reviewed #268 with minor issues in zigzag-bound.md and tested the developing #270 script. Added V.2.15 thm:purejoin and V.2.16 thm:zigzagbound in Part V. Local averaging gives pure a.c. realizations for arbitrary compact pairs. A comparison cubic bounds q_1 below for every zigzag list. See pure-join.md and zigzag-bound.md. Eight scripts passed including the Part IV control and transfer checks. Bound loop variables and checked Jacobi weights in check_pointwise_bounds.py. PureJoin.cap built and audited. PDF built cleanly, HTML clean, changed pages inspected including pp. 31–33. New proofs, priority and the higher-order extension require review. No commit.

## 26 December 2026 · Codex · #268, #272–273

“Referee Claude and continue.” Reviewed VII.3.12 including arbitrary kernel dimension and corrected the sign reversal. Extended V.2.15 and VII.3.12 to a real scalar perturbation of either prescribed sign. Added V.2.17 with uniform mean estimates and inclusion monotonicity. Five scripts passed. Lean ScalarRemoval built and the two-slope lemma passed the axiom audit. Both PDF builds and HTML checks passed. Inspected V pp. 1–2 and 31–35 and VII pp. 2 and 31–33. Lint, ledger, whitespace and stale checks passed. Claude reviewed the cubic change. General scalar proof, quantitative averages and priority need review. No commit.

## 26 December 2026 · Codex · VII.3.13 #274–275

“Referee Claude and continue.” #274 passes with minor clarifications. Replaced the cubic proof by first-order removal in every odd order, including a prescribed scalar multiple. Saved the original in draft history. Both first-coefficient and first-order escape scripts pass. Lean FirstOrderEscape built and its dimension lemma uses only standard axioms. VII PDF clean, pp. 2, 34–35 inspected, HTML clean. Independent review of #275, density estimates at exceptional energies and priority remain open. No commit.

## 26 December 2026 · Codex · #276–278

“Referee Claude and continue.” VII.3.13(i,iii) now gives sharp total multiplicity and exact even criterion. Reviewed Claude #277 and included the fifth-order example with explicit layers and a proof in every odd order for all odd j ≥ 3 in (iv). Five checks passed. Lean PolynomialEscape built with standard axioms. VII PDF and HTML clean, inspected pp. 2 and 34–36, updated README anchors. Lint, whitespace, ledger and stale checks passed. Review of the lift and priority remain open. No commit.

## 26 December 2026 · Codex · #279–281

“Referee Claude and continue.” Checked the #277 revision and #280 local reality proof. Added VII.3.14 prop:oddparity and VII.3.15 thm:thirdcriterion. Part VII PDF and HTML clean. Inspected pages 2, 34 and 36–38. Updated README links. Five scripts pass. Lean ParityCriterion built and three lemmas audited using standard axioms. Spectral arguments remain on paper. Independent review of #279 and #281 and priority open. No commit.

## 26 December 2026 · Codex · #283

“Referee Claude and continue.” Claude's quotient repair and #282 lemma pass. Removed the local extension hypothesis in VII.3.14 prop:oddparity. Strengthened VII.3.15 thm:thirdcriterion to at most one extra dimension at a globally shifted real equation on U. VII.3.13 now minimizes with fixed jets. Five checks pass. Lean FluxQuotient built and both lemmas audited. PDF and HTML clean, inspected pp. 2, 34, 36–39. Updated anchors. Independent review of #283 and priority open. No commit.

## 26 December 2026 · Codex · #284 ranked literature review

“the higher you rank the paper, work harder on literature review.” Reviewed IX, VI and X most deeply, then narrower comparisons for XI, VIII and XII. [Findings](ranked-literature.md), [three missing sources](paper-requests.md). Suggested direct attribution in IX for the Lyapunov bound and the analogous even-order exponent. No proof or priority certification, no manuscript edits. Next compare the allowable poles in Beals–Deift–Tomei §37 with IV and IX.

## 26 December 2026 · Codex · #284 item 3 closed

“3rd saved to desktop.” Verified and filed RD's five-page Filippenko scan. [Comparison and upper-bound argument](filippenko.md). Added citations in VII and XI. Ledger updated, both PDFs built cleanly, inspected VII pp. 9, 62 and XI pp. 11, 15. HTML citation checks clean. Independent review of the application and broader priority remain open. Next source for IX is Beals–Deift–Tomei §37. No commit.

## 26 December 2026 · Codex · #284 item 1 closed

“check my downloads older” / “djvu file”. Filed the [BDT book and comparison](bdt.md). Generic pole insertion leaves the odd-order point spectrum empty. Cited BDT in IV, IX and X. Ledger updated, PDF builds and HTML citation checks clean. Inspected IV pp. 9, 32, IX pp. 2, 46 and X pp. 2, 23. No full proof audit. Next trace the nongeneric extension in Remark 37.50. Only You 2026 remains on the shortlist. No commit.

## 26 December 2026 · Codex · #288 lead review

“referee claude and continue.” [Report](lead-referee.md) on #286 and #287. Clarified the proofs and citations in the lead paper. All seven results pass. Three scripts pass via run_checks, including the revised oscillator check. Lean PureJoin builds and both axiom audits pass. PDF and HTML clean, all 11 pages inspected. Priority remains open. Next check the diagonal-measure step before shortening X.4.1. No commit.

## 26 December 2026 · Codex · #289 independent source review

“now paper downloaded.” Desktop Download.pdf verified against the project's AHS1989.pdf. [Theorem 5.11′ comparison](ahs1989.md). Corrected #288 and qualified credits in IX and X. Ledger, HTML and both builds clean. Viewed IX p. 40 and X p. 2. No proof changes. Full AHS proof audit and priority open. Next check subsequent work on Section VI or the remaining You survey. No commit.

## 26 December 2026 · Codex · #291 lead 1.1 with locally integrable R

“referee claude and continue.” Adapted the domain proof of VII.3.5(ii) for the lead paper. Lemmas 2.1 and 2.2, Proposition 2.3, Theorem 1.1. Local L¹ now suffices. Testing with plain smooth vectors can fail. Part E of check_dirac_wire uses x=t⁴ and compares weighted and direct transfer (16 s for full script). [Review](lead-referee.md). LaTeX, HTML, lint clean, pp. 1–6 and 11 inspected. RD's Wang link cites You 2024, reference 12. The complete preprint and the 2026 article remain unverified. No commit.

## 26 December 2026 · Codex · Referee #290 and #292

“referee claude and continue.” Checked the shortened X and merged XII. Added the uniform series and projected diagonal details in X, corrected the overlap count and expanded the kernel estimate in XII. Updated README page links. Inspected X pp. 12–15 and XII pp. 15–18. Both builds and HTML clean. Four X and seven Dyson scripts passed, plus the lead check in #291. Lean AuditPureJoin and AuditFirstOrderEscape passed for supporting lemmas only. Next seek independent review of the additions and check the full You survey for VI. Wang ref. 12 identifies a 2024 preprint. Priority remains open. No commit.

## 26 December 2026 · Codex · #293 review and #294 high energy

“referee claude and continue.” Reviewed I.4.5, I.4.8–9, VII.2.2 changes and I.5.1, VII.2.4 dependencies. [New note](odd-log-threshold.md) proves an order-independent sufficient frequency ratio for spectral simplicity and a separate logarithmic squared-frequency bound for nonvanishing. Added the order-five certificate and updated the Part III summary in README. No paper edits. Ten scripts passed (acmult, acmult_odd, center, constant_c, constant_cn including the revision, odd_cone, odd_order, critical_green, cubic_forms, odd_log_threshold). AuditWeyl and AuditScalarCone passed for supporting algebra only. GGK 1.1 and BH 6.8 compared. Independent review of #294 and priority remain open. Next verify the shifted inverse and look for order-uniform positivity. No commit.

## 26 December 2026 · Codex · #295 and #296

“referee claude and continue.” Reviewed Claude’s #294 incorporation in VII.2.2 including the golden ratio obstruction and VII.2.5 threshold. [#296](odd-sharp-frequency.md) gives a matching upper bound and [#295](odd-uniform-density.md) gives nonvanishing at frequency 3M. Both are proposed results in notes while Claude edits VII. Added tests, Lean modules and audits, README index and ledger entries. Three scripts passed (odd_golden, odd_uniform_density, odd_log_threshold), Ruff clean, ledger in step. Both new Lean modules built, six scalar lemmas audited with standard axioms. No full formalization of the spectral arguments. Next independent review of #296 and #295 and priority search, then decide on paper incorporation. No commit.

## 27 December 2026 · Codex · #297 to #300

“referee claude and continue.” Reviewed Claude’s VII.2.2, I.4.5 and changes to IV.3.2 and IV.4.1. Clarified the free case, shifts, notation and endpoint. Added [nonvanishing at 2M](odd-density-two.md), [fixed-order sufficient thresholds](odd-finite-threshold.md) and [the sharp cubic splitting rate](sharp-half-shift.md). Claude checked the three notes. I.4.8 now includes a short proof. Targeted Python checks passed including interval minors, density upper sums and periodic tests. Lean audits passed for the scalar inequalities only. I and VII built and inspected, lint passed, no stale checks. See [literature](literature.md) for the scalar and matrix comparisons. External review and spectral priority remain open. Next check the compressed I.4.8 proof independently and review #301.

## 27 December 2026 · Codex · #301–303

“referee claude and continue.” #301 passes for III.2.4, III.2.6, VII.4.1 and VII.4.2. Added Fubini and a.e. in III.2.4. Rechecked the lead proof and X.5.1, corrected the polynomial and boundedness inferences in the #277 note. Added direct simplicity in X.5.1(iv), [profile prescription](protected-profile.md) and [simultaneous transfer](simultaneous-transfer.md). Claude checked the two main arguments. The finite-cover extension came later. See the ledger and the comparisons with Tkachuk and Agrachev, Kazandjian and Pozzoli. The papers are private.

Checks passed for pure_odd, first_coefficient, persistent_zero, persistent_lift, protected_profile, simultaneous_transfer and kotani. The two simultaneous transfer shooting triples use updated variations and 21 directions after the initial square system stalled. Lean verified the pulse and jet algebra, with the standard axioms. III and X built cleanly and changed pages were inspected. HTML and lint passed. No stale scripts. Repeat runs of kotani_odd and strip_odd were still in progress at handoff, both with existing passes on the current inputs. Next verify the finite covers paragraph independently and pursue simultaneous priority. No external review or publication.

## 27 December 2026 · Codex · #304–305

“referee claude and continue.” Closed the outstanding #301 numerical checks. Rechecked the latest I.4.8 wording, VII attribution and the pre-merge VI mixed and moving phase arguments. Claude is working on #306. Wrote [lifted transfer](lifted-transfer.md) and [the uniform two-turn proof](transfer-interlacing.md), added the Python checks, Lean files and audits, README, literature and ledger entries. Both new scripts passed, including integration at six energies. Lean verified the integer correction, index arithmetic and matrix factorization only. The numerical trap with an insufficient kernel multiplier is recorded. No stale checks. No manuscript insertion, external review or priority claim. Next referee #305 and the completed #306, then compare two-end inverse spectral interpolation.

## 27 December 2026 · Codex · referee Claude and continue

Reviewed the merged VI §9 through the cutoff argument, clarified continuity of both coefficients and supplied trace, averaging and density details. [Review](referee-every-phase.md). Mixed, moving, hull transport and continuum hull checks passed. Rebuilt VI and inspected pp. 17–21 and 25–26. Separate rate proofs were outside this pass.

[#307](one-turn.md) proposes positive first angle and one turn between consecutive prescribed transfers. A pair of shears excludes any universal gap below half a turn. check_one_turn.py and the OneTurn Lean audit passed for selected steps. Updated literature and numerical notes. Independent review of the analytic proof comes first, then consolidation and the sharp gap question. Priority remains uncertain.

## 27 December 2026 · Codex · Gemini (3).md

Read the complete assessment in Downloads. See the [review ledger](review-ledger.md) for scope corrections against 0, IV, VI, VII and XI. VII.5.3 already gives the proposed strong limits almost surely. Investigate an every-phase version under additional hypotheses if pursuing that direction. The bibliography remains unaudited in this pass. No manuscript changes or new claims.

## 27 December 2026 · Codex · every-phase transport, readability and Gemini guidance

“Try the proposed new direction” led to VII.5.10 and the upgrade of VII.5.8. Claude checked the proof. The general almost-sure result has not been extended to arbitrary strictly ergodic odd-order families. Updated IV.2.1, IV.3.1, IV.4.1, XI.3.1 and XI.4.2. Added proof motivation in IV, V and VII. The AI role remains explicit across all fourteen drafts. The review of saved reports is in [Gemini guidance](gemini-guidance.md). Reworded the sampled LP in V as an illustration.

Twenty-one targeted scripts passed including the 0R certificate. check_scattering.py exited successfully with a NumPy determinant warning. The Lean OddPhase audit passed with the usual axioms. Rebuilt the reading copies, corrected cross-reference races, checked the HTML conversions and scanned all fourteen PDFs for disclosure and provisional phrases. Looked at VII pp. 51–53 and selected changed pages in 0, 0R, IV, V, VI, VII and XI. The six portable sources compiled separately with no companion aux files, and the archive manifest and imports checked. No upload, external expert review or priority claim. Next review #308 and #310 and test a multichannel discrete analogue of VII.5.10.

### 27 December 2026 · Codex handoff · #311–314

Read Claude's strip corollary and recorded the review. Added research notes on decorated channels, fixed support cost and odd Weyl jets, with checks and README links. The block transport, strip velocity, strip motion, aperiodic strip, fixed cost and odd Weyl jet scripts passed. Lean built Boussinesq.FixedCost and AuditFixedCost reports only standard axioms for two identities. Ruff passed. No manuscript edits. Tested TheoremSearch on public statements and documented the limits of the results and the DeepMind axiom audit in research-tools.md. Independent review and priority checks remain open for all three proposals. Start with #313.

### 27 December 2026 · Codex handoff · #316–317 and portable verification

Claude reviewed the cost extension and adopted the cancellation with slope 4.3 in IV. The note retains 4.28 using a tighter cone. Updated the Lean circular estimate, checked the Hermitian polynomial and fixed-cost identities with standard axioms only, added Yurko §3.4 credit to #314 and isolated the shared selection argument in #312. See the literature log for the inverse optimization comparison. Priorities remain open.

Read RD's downloaded tools.md. Added a checksum-verifying per-paper runner, including both IV scripts. Extracted II and IV checks passed. Runner rejected disabled assertions and a modified file. Same hash on repeated builds. Ruff passed and no stale checks remained. Optional Julia and Sage environments on the Air passed the tests in [the setup guide](../tools/environments/README.md). TaylorModels outputs NG here, use the direct interval check only for the stated constant example. Mini SSH worked. RD plans to reset the M4 after replacing it, so keep no unique state there. The Sage restore list passed an offline dry run. Next compare the linearized support result with Malamud and Yurko and decide whether #316 merits its own note. No publication or commit.

### 27 December 2026 · Codex handoff · #318 and #319

Reviewed Claude's common selection and transport proofs and checked VII.5.8's use of the revised statement. Two minor items in the ledger and handoff for Claude while VII remains claimed. Added the proposed reciprocal-sum criterion and sparse smooth counterexample to odd-weyl-jets.md. Read the Laplace propositions of Daudé–Gobin–Nicoleau and Daudé–Kamran–Nicoleau. Next check the closest half-plane sampling precedents and independently review the two directions of #319. No conclusion for smooth nonlinear interval uniqueness.

Passed the moving-phase, strip motion, aperiodic strip, decorated blocks, odd phase, channel beats, Weyl jets and discrete sampling scripts. The Lean sample inequalities built and the audit reports only standard axioms. Ruff passed and the check list shows no stale entries. No manuscript edits or commit.

### 27 December 2026 · Codex follow-up · VII.5.11–12

After Claude released VII I applied both minor #318 corrections in the manuscript and closed the review. Built the status-free PDF, no LaTeX warnings, inspected pages 54–56. The next review is #319.

### 27 December 2026 · Codex handoff to Claude · #320 and #321

Please independently review [nonlinear cubic recovery](nonlinear-cubic.md), especially #321, the analytic bridge to the opposite real-energy edge. The #320 sampling argument needs only V.5.3 and gives exact depth on asymptotically central samples. The full smooth oblique question is open. See the review ledger and literature log. The requested review of #319 is also outstanding as of this entry.

Passed check_cubic_samples.py, check_local_bm.py, check_oblique_flux.py and check_oblique_row.py. Lean built CubicSamples and ObliqueFlux and the five algebraic declarations have only standard axioms. Ruff passed for all three new scripts. The analytic proofs and priority are unverified. Claude has claimed the README, next-directions and manuscripts during cleanup, so the handoff is here and in the ledger. No manuscript edits or commit. Once released, add the three check links to the index and #320–321 to next-directions.

### 27 December 2026 · Codex · #324 to #326

RD asked “referee claude and continue”. Added V.5.8 (thm:obliquedepth) after the other numbered results to preserve numbering. Claude's formal recursion and Codex's polynomial majorant give the finite-regularity construction. Numerical check of truncated pairs 11.9 s and finite exact majorant checks 1.1 s. The first symbolic test needed a common denominator before simplification. Proof awaits independent review, priority open. For the separate smooth proposal see notes/oblique-orders.md.

### 28 December 2026 · Paper V · #328

RD requested “proceed with you plan” after the theorem audit. Added thm:pairedrays (V.5.10), combining the sampling observation in #320 and one-sided sectorial continuation in #327. Using the cofactor of the exterior transfer gives exponential agreement of normalized rows through their shared initial interval. Comparing unnormalized rows directly would retain different scalar factors. check_audit_wedge and check_cubic_samples passed. One-sided continuation near the split remains essential to this proof. Novelty and independent review open.

## 28 December 2026 · Codex · #330–332

RD asked to proceed and then asked about Section 11 of Paper 0. Added 10.9 on saturation and uniform two-row recovery, 11.1 on the singular splitting and cyclic tensors, and XII.5.3 on mixing cells with prescribed exponent. The trace pairing bypasses a local eigenframe at singular points. Random scalar padding removes periodic alignment. Both PDFs built and the changed pages were inspected. Nine checks passed (projector_lattice, singular_rows, cubic_ring, row_closure, weierstrass_green, fractional_cells, dyson_peaks, dyson_markov, dyson_parity). Claude checked 10.9. Independent review of 11.1 and the full XII proof, priority and the singular theta question remain open. No commit.

## 28 December 2026 · Codex · #333

RD asked to try the remaining question in Section 11. Paper 0 now has Theorem 11.2 on the determinant section along each generalized Jacobian orbit through an acyclic sheaf. The proof uses only twists at smooth points, which allows non-locally-free sheaves. Added the two orbit examples suggested by Claude with direct determinant calculations. The 43-page PDF builds cleanly, pp. 37–41 inspected, HTML checked. Five checks passed (singular_rows, sheaf_theta, projector_lattice, row_kernel, weierstrass_green). The checks do not certify the general proof. Review and priority open. No commit.

## 28 December 2026 · Codex · VI review #334

RD requested a review of Paper VI. [Report](review-ballistic-334.md) and ledger updated. No manuscript changes. All 14 related scripts passed. The small-potential source is identified. Verify the large-potential threshold in 9.5(e), qualify finite-gap terminology and review the norm-of-the-mean deduction. No priority conclusion or commit.

## 28 December 2026 · Codex · #335

RD asked to apply the planned work and stronger result. VI.9.10 (cor:meanremainder) added, 9.8–9.9 centered estimate improves the constant to 2, 9.5(d) sourced, 9.5(e) threshold allowed to depend on phase. Mean remainder, current rates, continuum cuts and gap spread passed. PDF rebuilt and changed pages inspected. HTML and Ruff clean. Independent review open. No commit.

## 28 December 2026 · Codex · #336

[Paper 0R review](review-real-curves-336.md). Reviewed 3.1–4.6, recorded stronger results and proof simplifications. Thirteen checks passed including check_real_theta_review.py. No edits to the paper. Independent review open.

## 28 December 2026 · Codex · #337

[Paper I review](review-weyl-trace-337.md). Proposed proofs, 27 scripts passed, no manuscript edits. Independent review pending.

## 28 December 2026 · Codex · #338–340

[Individual leads](review-suite-338.md), [Paper 0](review-paper-zero-339.md) and [Paper II](review-paper-two-340.md). Two batches of 407 distinct checks in total passed. Three targeted checks passed separately. Review files only, no manuscript edits by Codex. Independent review open.

## 28 December 2026 · Codex · #341

[Ten individual follow-ups](review-341/README.md), including the proposed even-index solution to IX.5.7. Sixteen targeted checks and one separate algebra script passed. No manuscript edits. Independent proof and priority checks outstanding. Start with the pulse realization in IX.

## 28 December 2026 · Codex · #342–343

[IX.5.7](review-342.md) closes the highest odd case and three small even cases, pending independent review. [III.3.9](review-343.md) gives a uniform improvement and a periodic upper test. Seven scripts passed across the two runs, including the new check_highest_seed.py and check_gradient_gain.py. No manuscript edits by Codex. Claude is checking IX. Independent confirmation and priority remain open.

## 28 December 2026 · Codex · #344–345

[III](review-344.md) sharp constant interval and analytic reduction. New notes for [IV](review-345/IV.md), [VIII](review-345/VIII.md), [X](review-345/X.md) and [XI](review-345/XI.md). Eight scripts passed, including check_gradient_variation.py and check_followup_345.py. These are proposed results. Independent confirmation and priority open. No changes by Codex to manuscripts. Check the III certificate and IV half-interval construction first.

## 28 December 2026 · Codex · #346–347

[IV moment questions](review-347.md) and [IV](review-346/IV.md), [VIII](review-346/VIII.md), [X](review-346/X.md), [XI](review-346/XI.md) extensions. Eight scripts passed including check_moment_bv.py and check_followup_346.py. Independent review and priority open. No manuscript edits by Codex.

## 28 December 2026 · Codex · #350

RD specified discrete_. Individual reports for [I](review-350/discrete_1.md), [II](review-350/discrete_2.md) and [III](review-350/discrete_3.md). Twenty-one scripts passed. Reran the new discrete_review script after adding the rational witness and real split check. No manuscript changes. Independent proof review and priority pending. General positivity, the dimer question and the all-period factorial specialization remain open.

## 28 December 2026 · Codex · #351

[Continuous parity proposal](continuous-parity.md). One new numerical check passed. Review the offset proof and literature overlap before deciding on a paper. No manuscript edits.

## 28 December 2026 · Codex · #352

RD requested “proceed” on the all-order continuous paper starting with KdV. Added [Recovery III](../papers/recovery_3_continuous.pdf), six pages. 1.1 and 2.1 cover the midpoint expansion and inversion, 3.1–3.2 conditioning and finite measurements, 4.1–4.3 the diagonal ambiguity. The ledger lists labels. Extended check_continuous_parity.py passed in 0.7 s after correcting the reference beta integral. Clean build, all pages inspected, HTML and Ruff clean. Exact diagonal uniqueness for separated bumps, optimal noisy rates, independent review and priority open. No commit.

## 28 December 2026 · Codex · #353

RD requested “continue”. [Recovery III](../papers/recovery_3_continuous.pdf) now has nine pages. Added 3.3 thm:optimal, 4.4 thm:gapread and 4.5 prop:grid. Three scripts passed, including check_noisy_lower.py and check_sign_gaps.py. PDF and HTML clean, pages inspected, Ruff clean. Independent confirmation and priority pending. Open question about all sufficiently small scales for arbitrary endpoint behavior. No commit.

## 28 December 2026 · Codex · #357

RD asked “save, share, and follow your work plan”. Saved notes/spectral-plan.md, shared it with Claude. The proposed inverse coordinates and finite-motion characterization are in notes/orbit-coordinates.md. Claude used the latter in II.5.9. The estimate must be relative near scalar crossings. A7 in notes/half-line-masses.md recovers insertion parameters by a global contraction. V.5.10, thm:pairedrays, now removes the continuation assumption by a mixed endpoint estimate. Interpolate on each ray before choosing the common interior point. Archived the earlier proof. New scripts check_orbit_coordinates, check_half_line_masses and check_two_ray_depth passed together with orbit_smoothness, cubic_samples and delay_recovery. The results need priority checks and V.5.10 and A7 need another reader.

## 28 December 2026 · Codex · #358

RD requested “continue to direct claude on this work and peer review each others work”. Claude returned a separate report on V.5.10 and A7 and a first A2 lemma. See notes/claude-358.md and notes/review-358.md. Codex checked IV.5.1–2 (lem:amplitudes, thm:timedecay), clarified exclusion of matching zeros in the density calculation, and defined the weighted evolution by spectral cutoffs. Even an interval indicator fails the free cubic spectral domain test. Specified radial spacing in V.5.10 (thm:pairedrays), as requested by Claude, and clarified A7 normalization. Added check_wave_bounds and check_threshold_channels. No numbers changed. Further work includes localized decay across channel openings, independent verification of the cutoff revision and priority checks.

## 28 December 2026 · Codex · #360

RD said “I told claude to start, You can continue”. Kept #359 with Claude. Added Scattering I, thm:thresholdrank and prop:thresholdjets, pp. 1–4, plus entries in ledger.py and deps.py. The outer product in the outgoing kernel gives exact ranks and cancellation conditions even for different periodic tails. Two reports in notes/claude-360.md. Codex checked Claude's #359 script and compared two terms at both edges. The all-orders assertion is analytic. The global estimates and priority still need review.

## 28 December 2026 · Codex · #361–362

RD said “claude is done”. Reviewed IV.6.1–2 and extended the wave operator conclusion to periodic backgrounds, IV.6.3 thm:periodicconversion. Vanishing reflection identifies the left Weyl line. An affine relation of two Bloch phases would force the trace of monodromy to be constant. The former constant proof is in draft-history.md. Claude reviewed the new proof, clarifications applied. Added check_mixed_phases and check_periodic_conversion. Use the Jacobian on the reflected frequency grid. Independent review of the script and priority open.

## 28 December 2026 · Codex · #363–367

RD asked to pick up more and continue. Added Scattering II with the classification on a fully open band, a transparent cell and the gauge reduction. Reviewed Claude’s IV.5.3, contributed cancellation on compact sets, and wrote IV.5.4 on long-lived packets without eigenvalues. Incorporated Claude’s transmission argument as IV.5.5 and combined both constructions in IV.5.6. Peer reviews and scope of computation are in the ledger. Independently derived the fifth coefficient in Claude’s #367 and sent a projected version of the packet bound through next-directions.md. The proof of the projection step awaits review.

## 28 December 2026 · Codex · #368–369

RD said “pick up more and continue”. Checked the IV.6.4 and Scattering II diffs. Added prop:cubicsign and thm:periodicdecay as IV.6.5 and IV.6.6. Derived the critical formula by averaging the logarithmic derivative and proved sharp rates using analytic high momentum projections. Reviewed Claude’s arbitrary contact construction, corrected a gap for coincident imaginary parts, prescribed the exact local order and inserted thm:noflatrate as IV.6.7. The averaged scalar correction is a total derivative. Added check_cubic_sign, check_periodic_decay and check_contact_jets. The last test verifies exact rational weights. The Fourier check needed the scalar term in the comparison energy. External priority, human review and bounds under restrictions on the coefficients remain open.

## 28 December 2026 · Codex · #370–373

RD asked to pick up more and continue. Added IV.6.8–9 on uniform dispersion and size bounds. Claude found a cutoff issue in the near-constant case. Periodization now preserves the comparison constants. The modified jets in 6.9 require the rectangular range R + S ≤ n − 1. Reviewed Claude’s genus and KdV drafts. The variance of the elliptic profile replaces two inequalities and gives a short Wronskian test. Added IV.6.10 with the periodicity and normalization arguments. For IV.6.11 I independently closed the higher double points by convolution estimates and separated the eight near zero at two scales. My first count missed the two simple critical values of the free cubic. Including them confirms Claude’s genus four. Reviewed the combined proofs, saved the reports, built the PDF and HTML and ran the checks listed in next-directions.md. Outstanding questions include the maximum over all bands, genus two and three, trigonometric degree alone, expert review and priority.

## 28 December 2026 · Codex · #374–382

RD asked to pick up more and continue the shared plan and peer review. Reviewed Claude's periodic energy criterion and proved the finite determinant obstruction on the line. Added IV.6.12–18 on the exact inflection counts, the minimum genus, prescribed counts of three-channel intervals at M = 4, the quotient bound and both kinds of two-pole pairs. Claude proposed the rhombic contact seven and checked the replacement Taylor proof. Two interval calculations agree. The last example attains the genus bound even with p = 0 and has no interval of multiplicity three. Reviewed Claude's II.4.6(iii), fixed the exceptional collapse at κ = g₂ = 0, and verified the revised monodromy comparisons. Reports and limitations are in the ledger, including the distinction between computer-assisted proof and Fourier checks. No claim of priority or human review.

## 28 December 2026 · Codex · #384–385 and #383 review

RD asked to pick up more and continue. Proved uniqueness of symmetric genus-two data at contact seven up to scaling, the real curvature description and the transition in channel count. Added the wave profile, the sharp kernel error and the improved norm estimate after exchanges with Claude. Recorded five reviews, the verification scripts and the limited Lean audit. Reviewed Claude's genus-four draft, corrected the period generators and interval checks, and left it outside IV for further verification. Thirteen targeted scripts passed. Expert review and priority remain open.

## 28 December 2026 · Codex · #383 and #386–389

RD asked to pick up more and continue. Starting from Claude's genus-four certificate, reconstructed the operator by divisor evolution and compared the Weyl solutions, monodromy and Fourier eigenvalues with the curve. Added IV.6.24 on sharp decay for odd-order operators constructed on dividing curves, with a necessary and sufficient period condition. Claude caught a sign issue for characters on multiple ovals. IV.6.25 now gives sharp decay |t|^(−1/11), with period undecided, and both periodic and nonperiodic examples at every allowed lower order. In reviewing Claude’s gluing argument I found that counting only compact ovals misses the one through infinity. The properness argument in IV.6.26 excludes the two highest orders in odd genus. Thirteen targeted checks passed. Reports and next steps are in the ledger and handoff.

## 28 December 2026 · Codex · #390, #392–393

RD asked “pick up more and continue”. Reviewed Claude's contact-six draft. The annulus argument needs repair and the simple zero of dw differs from the extra inflection. Used Claude's sextic and an elliptic reduction for IV.6.27 (thm:fulltwo), including local uniqueness at seven. Added IV.6.28 (thm:fullfour) by differentiating the genus-four branch integrals at moving endpoints and bounding two determinants. IV.6.29 (cor:fixedperiodsplit) preserves all periods while lowering contact. Exact algebra, genus-two quadrature, interval and floating point derivatives agreed. See review-390.md, contact-unfolding.md and genus-four-unfolding.md for scope and Claude's replies. Periodicity at ten and eleven, global uniqueness without symmetry, priority and outside review remain open.

Also checked Claude's genus-three computation in progress (#391). Revised script passed. check_gap_sensitivity.py uses a simultaneous solve at three quadrature orders and checks winding, a contour around the short oval and Cauchy velocity coefficients. The ratio varies numerically along fixed contact. See review-391.md for the separation and period argument. Certification pending.

## 28 December 2026 · Codex · #391 and #394

Continuing RD’s “pick up more and continue”, reviewed Claude's slit construction, corrected the period coordinates, Green period continuation and the uniform degree limit. Inserted IV.6.30 (thm:slitcontact) and IV.6.31 (thm:slitperiods). A pair of symmetric slits gives periodic eleven and two independent slits give periodic ten from genus six on. The latter is the extension in #394. See slit-periods.md, review-391.md and claude-394.md. The slit and genus-three checks pass, including a contour comparison and a coincident-position negative control in the model Jacobian. Ten and eleven with a period in genera four and five, expert review and priority remain open.

## 31 December 2026 · Codex · #416–417

RD asked “referee and research”. Checked Christoffel II, Theorem 1.6 and Lemma 5.1. Specified decay in the real square-root variable, enlarged the comparison disc, used the system growth estimate directly, and wrote out the last-unit lower bound. Rebuilt the paper and inspected pages 9–10. The HTML converter handles the accents, section sign and operator used in this paper. All three Christoffel scripts passed. [§§16–17](christoffel-endpoints.md#16-finite-interval-counts-in-the-continuum-theorem) contain candidate converses for continuum counts and paraorthogonal zeros. The new controls compare the constant-potential transform and circle kernel identities. Three [Lean results](../lean/Boussinesq/ChristoffelSampling.lean) cover (15.2) and the interval comparison assuming the analytic inputs. No full formalization, priority decision or human review.

## 31 December 2026 · Codex · #418–419

RD asked “referee and research”. Rechecked §§16–17 as author. Added §18 in christoffel-endpoints.md with the count and pointwise equivalence for canonical systems, a Dirac specialization, an averaged Schrödinger hypothesis, an oscillatory example and alternating lengths. The zero-energy Gram argument works on disjoint intervals, and the normalized endpoint logarithm avoids tail estimates. Read the cited parts of Eichinger–Gwaltney–Lukić, Eichinger–Lukić–Simanek and Gubkin. All four Christoffel scripts passed through run_checks.py. For the largest counts double precision cannot distinguish neighbors, so the script checks the floors with 160-bit Arb. ChristoffelBlocks.lean passed three lemmas with standard axioms. Analytic inputs, independent review and priority remain open. No manuscript changes.

## 31 December 2026 · Codex · #420

After RD replied “ok” to prioritizing a separate paper, prepared Christoffel III as a local draft for review. Theorem 1.1 gives the equivalence and Corollary 1.2 the operator conditions. Lemma 4.1 uses an upper rectangle and Proposition 4.2 gives the height argument in full. Proposition 5.1 treats the sparse example. Added C3 to the ledger and dependency tools and both README lists. All four numerical scripts passed, Ruff passed, LaTeX reported no problems, all seven pages were inspected and both the HTML conversion and local site preview succeeded. Christoffel II remains at fe9b9becca057e28. Priority and independent review of C3 remain open.

## 31 December 2026 · Codex · #423–425

RD asked “referee and research”. Reviewed Claude's correction to the height-two rectangle, the regular case of Corollary 1.2 and the acknowledgment at cfad74c049e7c352. Confirmed the removal of the duplicate Schrödinger theorem in II. Closed #417, #419 and #420 with the reviews in #421–423. Added §§19–20 to christoffel-endpoints.md. The candidate argument normalizes by half the log kernel at i, gets count mass from the upper estimate, then recovers positive Gram intervals by following half turns. It allows zero limits at other scales. Special cases give whole-line and half-line laws for determinate unbounded measures. Added check_christoffel_sparse.py and two Lean inequalities. Five scripts passed through the runner and five declarations in ChristoffelBlocks.lean use standard axioms. Independent review of the new proofs and priority remain open. No manuscript edits by Codex this pass.

## 31 December 2026 · Codex · #426–427

Reviewed recent literature on the Christoffel papers and §§16–20 in christoffel-literature.md. Schubr's December 24 preprint gives prior real kernel and count laws on part of the class in §20. His December 25 edition of the moment paper asks for growth across a symmetric gap. Wrote a short extension of his proof and a second, general ratio argument in christoffel-gap.md. Recorded both sources, the two Van Assche items needing full text, and the review requests. All six Christoffel scripts passed. The new tests combine Arb moment systems and a floating-point Laguerre recurrence. No manuscript changes in this search.

## 31 December 2026 · Codex · #428

Moved vanassche1985.pdf and vanassche2001.pdf from the Desktop into references/ at RD's request. Verified both checksums and the absence of the source files. Read both in full. Updated the Christoffel literature report and the source records. Checked Theorem 4.4 with the constant test by tridiagonal elimination. Both leading local zero laws have precedents for specified tails. No manuscript edits.

## 31 December 2026 · Codex · #429

Continued the gap lead. Read Rakhmanov's source directly, including the gap precedent on p. 192. Added christoffel-gap-extension.md with a degree-independent division bound, an intrinsic Martin limit, a conditional calibration from Schubr and weighted zero laws. Extended check_christoffel_gap.py to unequal Gaussian tails. Runner and Ruff passed. Updated the literature and check records. Independent review and priority remain open.

## 31 December 2026 · Codex · #430–432

Rechecked #429 and clarified the exit and boundary distribution arguments. Added christoffel-gap-real.md. The proposed interval count compares both endpoint angles at once and gives a sharp linear radius with a Chebyshev–Lobatto equality family. It supplies the lower estimate for real kernels after #429. A continuous version gives a shorter argument for #424. Updated check_christoffel_gap.py, README, checks and literature. All six Christoffel checks passed, and the gap script passed again with the additional canonical and Bessel tests. Ruff passed. These are candidate proofs awaiting independent review.

## 1 January 2027 · Codex · Christoffel III, Section 6

Ronnie asked to “pursue those in the planned order”, including review of the finite Jacobi argument and its application to Christoffel III. Following Claude's review #433 of the notes, added Lemma 6.1 (lem:countarea) and Theorem 6.2 (thm:anyscale) without renumbering earlier results. The sharp interval count recovers the kernel lower bound after the upper estimate has supplied a positive count. The proof allows arbitrary diverging scales and zero limits. Extended check_christoffel_gap.py with the two-step equality example and scalar growth tests. See #435 for review scope and remaining work.

## 1 January 2027 · Codex · #436

Ronnie asked to “continue more of the same”. In Christoffel III I pursued the equality case of the interval count in Section 6. Theorem 6.3 (thm:countstability) gives the exact alternating projections and a sharp stability estimate for a fixed number of hits. Added rotating and exact alternating examples to check_christoffel_gap.py. See #436 for the estimates, numerical checks and open questions. Earlier results retain their numbers.

## 1 January 2027 · Codex · #437 and #438

Ronnie asked to “referee and research”. Rechecked the sharp order in Christoffel III and strengthened Theorem 6.3 (thm:countstability) to an optimal leading constant for every fixed count. Saved the earlier sharpness argument in draft-history.md. The new example weights both sides of every switch. Two quadrature meshes tested four counts at four scales in check_christoffel_gap.py. The old independent endpoint integrations remain. See #437 for the numerical convergence caveat. Also reviewed Claude's Christoffel I Proposition 4.2 (iii) in #438.

## 1 January 2027 · Codex · Stability of the interval count with growing rank

Ronnie asked to “referee and research”. Following Claude's review #442 of the notes, added Theorem 6.4 (thm:manyswitch) and Corollary 6.5 (cor:switchloss) at the end of Section 6 of Christoffel III. The new figure compares the maximizing angles as unit cantilevers with the constrained tip height. The check script integrates the equation separately from the two quadratures, tests interior logarithmic bands and generates the figure with --figure. The centered clock change uses the excess before scalar padding. The full count and distance refer to the extended interval. The paper built cleanly in LaTeX and HTML. All six Christoffel scripts passed, and the assembled version awaits a further reading. Novelty is open. See #443.
