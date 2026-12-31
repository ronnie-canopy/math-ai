# CLAUDE.md: Boussinesq curves, Green's functions and sigma functions

Read README.md first. It says what each file is and how to run things. The [shared rules](../CLAUDE.md) for all projects in math-ai also apply.

## Session checklist for every AI model (RD, 2026-12-18; the same list is in AGENTS.md)

RD works with several AI models in turn (Claude, ChatGPT/Codex and others). These files and tools connect them:

- **Start.** Run `python tools/session_start.py`. It shows git state and unpushed commits, the work in progress claimed by
  another model, the last handoff entry, the ledger report (new, renumbered or changed results; open issues), and stale
  checks. Then read [notes/next-directions.md](notes/next-directions.md) (directions at the top, log at the end) and
  review the last model's uncommitted work (`git diff`) before building on it.
- **During.** Before a long piece of work, claim it: `python tools/claim.py start <Model> "<work>" --files <files>`
  ([notes/in-progress.md](notes/in-progress.md)). Run checks through `python tools/run_checks.py <words>` (or `--stale`),
  so that each run is recorded in `notes/check-runs.json`. After editing a paper, run `python tools/ledger.py --update`.
  It marks reviews of changed results STALE and the results that use them CHECK. `python tools/deps.py <label>` shows
  what a result uses and what uses it.
  `python tools/ledger.py --coverage` (`-v` for the list) shows which results lack a current independent review;
  `python tools/ledger.py --diff <label>` shows what changed since a STALE review (snapshots from 2026-12-19 on), so a
  re-review can start from the diff.
- **Reviews.** Record every review in [notes/review-ledger.md](notes/review-ledger.md), as a referee would: a verdict for
  the proof, statement, check, citations or numerics; numbered issues; originality and value with a confidence; and the
  literature still needed. Rows are keyed by LaTeX label, so they survive renumbering. Never rewrite another model's entries.
- **New results.** Follow `.claude/skills/add-result/SKILL.md`. Templates for check scripts, status notes, ledger entries
  and handoff entries are in [notes/templates.md](notes/templates.md).
- **End.** Release claims (`python tools/claim.py done <Model>`). Add a dated entry to the handoff log: who worked, what
  changed (files, labels and numbers), what was checked and how, what is unverified, the next step. Keep the directions at
  its top current. Do not overwrite another model's entry. Commit or push only when RD asks.

## What this is

- A draft mathematics paper by Ronnie Dickson (RD), written with Claude in December 2026. It follows up RD's two
  1999 papers with Fritz Gesztesy and Karl Unterkofler on the Boussinesq hierarchy (Math. Nachr. 198, 51-108, and
  Rev. Math. Phys. 11, 823-879, arXiv:solv-int/9809004).
- It is personal work. It has nothing to do with RD's employer or its data. Keep its files out of any work folder.
- The repository is private: https://github.com/ronnie-canopy/math-ai (folder boussinesq). Nothing has been posted publicly. On 2026-12-15 RD
  emailed the two PDFs to Lotfi Hermi, now a professor, for a first opinion. They were graduate students together:
  Mark Ashbaugh was Lotfi's PhD supervisor and Fritz Gesztesy was RD's. Lotfi works mostly with Mark Ashbaugh on
  eigenvalue problems for Laplacians, and also with Fritz, so he is not an expert on the novelty question for paper 2
  himself; he has library access to MathSciNet and to paywalled papers. On 2026-12-17 Lotfi told RD that he had sent a draft
  to Fritz Gesztesy (which version is not recorded here; the 2026-12-15 PDFs had none of Theorems III.2.3 to III.2.5). Fritz
  had always planned a third volume of Gesztesy-Holden, "Soliton Equations and Their Algebro-Geometric Solutions", on
  Boussinesq-type hierarchies. RD decides when anything else is shared.

## Rules for working here

- **Concise papers** (RD, 2026-12-19: "the papers should not be verbose for the sake of it"). Cut known arguments to a
  citation plus the changes they need. Move long literature comparisons to status notes or notes/. Keep "not read" remarks out of
  the main text (notes/unread-sources.md). Archive removed passages in notes/draft-history.md.
- **Write self-contained text** (RD: "who is their? These comments are not self contained"). Name people and papers
  in full, in the paper, in commit messages and in replies. Not "their conjecture" but "Conjecture 3 of Bernatska and
  Skrypnyk (arXiv:2507.19179)".
- **Do not overstate what is new.** RD asked three times whether the paper is new work or a survey. The list under
  "What is new, and what is known" below is the current answer. Before adding a claim of novelty, read the paper
  that is most likely to contain it. If it cannot be read, word the claim cautiously and record the source in
  [notes/unread-sources.md](notes/unread-sources.md): RD (2026-12-19) wants no "not read" remarks in the main text of the papers.
- **Validate against known results in the literature** (RD, 2026-12-15: "that adds confidence to output"). Where a
  method or formula has a special case that is already published (second-order operators, Lame, free or constant
  coefficients, the examples of other papers), test the code on that case too, and say so in the status note.
- **Every formula in the paper is backed by a script** in `checks/`, or the README says it is not. A new formula
  gets a check before it goes in. Prefer exact rational arithmetic to floating point.
- **The `.tex` file is the source of truth.** On the Mac the PDF is built with LaTeX by `sh tools/build_pdf.sh`, which
  must report no overfull boxes or undefined references (RD, 2026-12-19: one PDF per paper and no status notes in it;
  they stay in the `.tex` source for `tools/ledger.py`, and the review state is in notes/). On Windows `tools/build_pdf.ps1` builds it through HTML.
  After a build, look at the pages that changed.
- RD's Mac has LaTeX (TeX Live 2026); the `.tex` compiles cleanly with `latexmk` (first done 2026-12-15). Keep the
  HTML converter in `tools/` working too: it understands only the commands the paper uses, and prints any command it
  did not understand.
- **Shared tools (2026-12-27).** Theorem search, a Lean checker, Sage, Julia and the guidance for them are in
  `~/Documents/GitHub/math-ai/research-kit`. Read its `SKILL.md`. [notes/shared-tools.md](notes/shared-tools.md) lists what moved.
- Python: on Windows `C:\venvs\BaseVenv\Scripts\python.exe`; on RD's Mac the environment shared by math-ai
  `~/Documents/GitHub/math-ai/.venv.nosync/bin/python` (it has python-flint for the certified checks). Lint with
  `ruff check --fix`. Never run `ruff format`. For others, `pyproject.toml` and `uv.lock` one folder up fix the versions:
  `uv sync`, then `uv run python ...` (README, "Checks"). A new third-party import goes into `pyproject.toml`, then `uv lock`.
- Papers by other authors that RD saves in this folder are listed in `.gitignore` and are not committed (publishers'
  copyright). Add a new one to `.gitignore` before the next commit.
- Text copied from a PDF can be unreadable when the fonts are encoded oddly. The Russian original of Buchstaber,
  Enolskii and Leykin (2000) was like this: split it into one-page PDFs and read the pages as images.

- **Check citations; do not cite from memory.** A reference, theorem number or statement of another paper goes into a
  draft only after it was read in the paper, or in a paper that quotes it (then say so). If neither is possible, the status
  note says what was not checked, and notes/unread-sources.md lists it; the main text does not. The record is in `notes/literature.md`.
- **Adding a result** follows the project skill `add-result` (`.claude/skills/add-result/SKILL.md`): statement and proof,
  check script, status note, introduction, README, notes, build, pages looked at, lint.
- Checks: `python tools/run_checks.py` runs all of them in parallel (`--skip-slow`, or words to select scripts). The shared
  numerical core of the spectral checks is `spectral/checks/lax3.py` (zeta_+, xi_0, G_0, the equation in jets, monodromy,
  Floquet solutions, B, G_H by two methods); `python lax3.py` tests it against closed forms. Use it in new scripts. Read
  `notes/numerical-traps.md` before writing a check.
- Commit or push only when RD asks.

## Notation of the paper

- `L_3 = d^3 + q_1 d + (1/2) q_1' + q_0`. `P_m` commutes with it, `m = 3n + 1` or `3n + 2`. An operator carries its order
  as a subscript (`L_p`, `P_m` for general orders, `L_3`, `P_m`, `P_r`); a bare `P` is a point of the curve (2026-12-17).
- Curve: `F(z, y) = y^3 + S_m(z) y - T_m(z) = 0`. Genus `g = m - 1`. Weights: `z` has 3, `y` has `m`.
- `J` is the matrix of `P_m` on the jets `(psi, psi', psi'')` of solutions of `L_3 psi = z psi`. `F(z, y) = det(y - J)`.
- The gaps are the positive integers that are not of the form `3a + mb`. For a gap `k`, `phi_k` is the monomial of
  weight `2g - 1 - k`, and `du_k = -phi_k dz / F_y`.
- The Green's function on the diagonal is `(F_m y + alpha_m) / F_y`, and `F_m y + alpha_m` is the (1,3) entry of
  `adj(y - J)`.
- `D(x)` is the divisor of zeros of the Baker-Akhiezer function, `D*(x)` that of the adjoint equation.

- Spectral papers: `H = i L_3` with `q_0 = i p`, `q_1`, `p` real; `z = -i lambda`; `zeta_+` the cube root of `-i lambda` with
  `|arg| <= pi/6`; `xi_0` the xi-function of `i d^3` (5/6 for `lambda > 0`, 1/6 for `lambda < 0`); `B` the Lagrange form of
  Lemma I.2.2, signature (1, 2); `D(lambda)` the perturbation determinant of Part IV. In the `.tex` files x-derivatives are
  subscripts (`q_{1,x}`, `p_x`, `psi_x`); primes are kept for functions of one variable, vectors, matrices and `B(u, v)'`.
  IV.2.7 and IX.3.2 (#186) propose exact finite symmetric spectra with p zero and nonnegative q_1, and the order under separate budgets. No positive universal product bound survives the certified example after IV.2.2.
  Scripts and older notes write `q_1'`.

## Where the detail is

- `notes/history.md`: every session note up to 2026-12-16, word for word (what was proved when, how it was tested, the
  literature read for each result, the old list of next steps). Search it before redoing anything.
- `notes/literature.md`: what is new and what is known for the first paper; the citations checked on 2026-12-16 and those
  still unchecked.
- `notes/numerical-traps.md`: slips that cost time before.
- `README.md`: files, how to build and run, the tables of checks. `notes/renumbering.md`: old and new numbers of every split.
- `literature/` (git-ignored, Mac only): papers by other authors; `literature/web/` holds open-access copies fetched by
  Claude; `literature/mac-share.md` describes the Mac mini.

## The papers (2026-12-17)

- **Reading order** (RD, 26 December: "reorder and split the papers"; README, "Spectral papers"): 0, 0R; I to V (order three); VII, then X, XI, XII, VIII, IX (every odd order); VI stands alone. New papers X, XI, XII come from III Section 3, V.2.11–17 and
  VII.3.8–15, 4.13–18, 7.5–6, and III.4.k is now III.3.k. Existing papers keep their numbers because notes, reviews and the copies already sent refer to them. All old-to-new tables are in [notes/renumbering.md](notes/renumbering.md).
  This file, the README, the check scripts and the ledger tables use the new numbers. Notes, ledger issues and handoff entries keep the numbers of their time: match by label.
- **Scattering II** [conversion in even order](scattering_2_fourth_order.tex), #363. Polynomial dispersions with all roots real on a band, classification via a commuting operator of order two, endpoint conditions and the gauge term.
- **Scattering I** [local decay at a threshold](scattering_1_threshold_rank.tex), #360. Two periodic tails with a common threshold. Exact coefficient ranks, moment conditions, genus one and explicit smooth resonant transitions.
- **Recovery III** [continuous interval data](recovery_3_continuous.tex), #352. Diagonal in odd order, one shrinking offset in even order. Issue #353 adds sharp noisy rates and the distinction between exact grid samples and all asymptotic coefficients. Fourth-order analytic skew part recovered up to transpose from the diagonal. 3.3 sharp noise exponents, 4.4–4.6 signs of separated bumps from the exact diagonal. Reviewed by Claude, except 4.6 (Claude, #354), which awaits Codex.
- **Lead paper** `lead_1_unequal_channels.tex` (12 pages, Claude, 26 December, #286): self-contained, for experts and a journal. Theorem 1.1: iJ∂ + R, R locally L¹, p ≠ q: a small local change removes all singular spectrum, densities in L^s, s < 1 + |p − q|. Theorem 1.2: odd order, real potential alone. X.4.1 quotes it. check_dirac_wire.py. Keep it free of references to the other papers. Earlier proof reviewed in #288. Locally integrable case (Codex, #291) read by Claude, no error. Priority open.
- **Paper 0** (called paper 1 until 2026-12-18), `bsq_0_green_jacobi_inversion.tex`, checks in `checks/`: Burchnall-Chaundy curves, Green's functions and
  sigma functions for the Boussinesq hierarchy; Section 10 on real curves and Conjectures 2 and 3 of Bernatska and Skrypnyk
  (arXiv:2507.19179; J. Math. Phys. 67 (2026) 053502). Proposition 4.5 (2026-12-17): Theorem 4.4 on singular curves
  (solitons, rational solutions), checks/check_singular.py. Paper 0, 4.4–5 and 5.1 (19 December) now allow multiple
  determinant zeros and zeros of the companion function. See notes/review-paper-zero.md and checks/check_green_divisors.py.
  Proposition 7.5 (2026-12-19) counts the excess common zeros of the first p−1 inversion polynomials. A nonspecial divisor can contain two points in the same trigonal fibre. See notes/universal-recovery.md and checks/check_inversion_fibres.py.
  Corollary 7.6 (2026-12-19) recovers v from the first inversion polynomial and the projected sum, including repeated projections. See notes/brezhnev-interpolation.md, notes/reading-program.md and checks/check_brezhnev.py. Review #68 and priority open.
  Proposition 7.4 (2026-12-17): for L_p of any order, the row
  recursion of adj(y - J), the pair (psi_x/psi, psi psi^*) and the coefficients of L_4 from the Green's differential
  (u_{p-2} = p e_2 - p wp_11); no novelty claimed; checks/check_higher_order.py. The remarks after 7.4 and 8.1 give the residue and flow formulas in every order (#163, checks/check_residue_orders.py).
  Section 12 (20 December 2026, Codex, #97) answers the two arbitrary-order questions. A single normalized product has a polynomial system through zeros, and on smooth coprime curves the adjugate gives the inversion differentials, triangular coefficient recovery and the full sigma Hessian. See [the guide](notes/row-closure.md) and checks/check_row_*.py. Questions moved to Section 13. Independent review and priority open.
  Section 12 also has 12.6–12.7 (24 December 2026, Claude, #112): the Green's function of a rank-one commutative ring of operators as a trace-dual combination of corners, with no plane model, and for order three the Delone–Faddeev cubic form of the ring (the homogenized curve for C[L_3,P_m]; its zeros give the singular points of the curve of each pair). checks/check_cubic_ring.py. Codex reviewed it (proof OK); the two wording changes it asked for are made. New (#339, Codex, reviewed by Claude; current numbers): 10.5 for any rank bound, 10.10 (p-1 rows of the joint projector suffice on singular curves, sharp), 10.11 (p-1 equations for one sheet), 10.12 (Wronskian formula). Theorem 12.8 (Claude, #116): on a nonsingular curve with any Weierstrass semigroup the Green's differential is dΩ₁ + Σ℘_{1k}du_k (KMP sigma); the remark after it gives the coefficients at a monomial point as central characters of S_n. checks/check_weierstrass_green.py. Review and priority open.
- **Spectral papers**, `bsq_1_weyl_trace.tex` to `bsq_12_cells_zero_energy.tex`. Parts I to V share the title "The Boussinesq Lax operator"; the others have their own titles, and older text calls VII "the odd-order paper". The numbers below are current:
  - **I** Weyl theory, xi-function, trace formulas: self-adjointness, Weyl solutions (2); free operator (3); xi, trace formulas of
    all orders, high-energy spectrum Theorem 4.5 from 2 sqrt(2) M^3, M = max(norm(q_1)^(1/2), norm(p)^(1/3)), by one Fourier estimate (#298; the cones and 4.45 are in draft-history), analytic continuation
    of the upper kernel on explicit discs and all energy derivatives of the diagonal (4.2, 4.5), Lemma 4.6 (d_6, d_7, d_8), Remark 4.8 (constants for the splitting),
    Theorem 4.9 (one-sided endpoints, sharp multiplicity threshold (1 + 2/(3 sqrt 3)) M_0^3, no zeros throughout both tails; the only proof of these since #293). 4.10–11 (#337, Codex, reviewed by Claude): criterion for crossing the endpoints of 4.9; first trace formulas for bounded p, (a+b)/3 at a jump (check_rough_trace.py). A.c. spectrum from the Weyl lines,
    Theorem 5.1 (multiplicity = rank of a 3x3 matrix, never 0, a.c. spectrum R for all bounded coefficients), Theorem 5.2 (q_1 <= 0 gives pure simple a.c.
    spectrum R for arbitrary bounded real p, [review guide](notes/threshold-audit.md)), Theorem 5.3 (sharp cube-root
    regularity, locality and mass bounds for q_1 <= 0). Theorem 5.4 extends pure simple a.c. spectrum and the cube-root
    mass bound to -3d^2 - q_1 >= 0, with sign changes allowed ([review guide](notes/review-velmult.md)).
    Theorem 5.7 (Claude, 26 December, #155): with m_* = inf spec(-3d^2 - q_1) of either sign, norm(e^{-sx} e^{-itH} f) <= e^{-s(m_* - s^2)t} norm(e^{-sx} f)
    for every bounded p; if m_* > 0, G_H continues to Im z > -2(m_*/3)^{3/2}, and the density of states is analytic (III.3.6). check_one_sided_cone.py. Reviewed by Codex, priority open.
    Theorems 5.5–6 give uniform Green bounds away from translated free limits and characterize velocity by one-sided density means.
    See [the alternating-block example](notes/density-speed.md) for linear growth without a forward velocity. (The Borg-type
    theorems, formerly Section 6, are now V.5.)
  - **II** finite-gap and periodic: periodic, genus one, commuting operator, convergence, spectral resolution (2). II.2.7–10 (Claude, 26 December, #151, #152): i[H,M] = F_eta(H,Q), i[Q,M] = -F_lambda(H,Q) for an explicit M whose growing part is a primitive of the Green numerator; eigenvalues of H only at singular real points of the curve; the velocity is F_eta(H,Q) g_*(H,Q)^(-1) with a bounded position correction; for periodic coefficients that correction always exists (for Schrödinger only with finitely many gaps, VI.9.9–10); check_pair_velocity.py. II.4.6 (#253): two poles, genus two, p nonzero (operator of Smirnov 1999, Section 5, and Brezhnev); the energies of multiplicity three form at most three intervals, up to finitely many points; check_two_pole_bands.py. Case (c) (#382, Claude): rhombic lattices, and p = 0 allowed; check_rhombic_bands.py. The three
    sheets (3); averages over a period, Proposition 4.1, and Proposition 4.2 (2026-12-19): multiplicity one when -3d^2 - q_1 >= 0, the velocity operator i[H,x], q_1 may be positive on intervals; not necessary, by Badanin-Korotyaev Theorem 1.3 (#71).
    Theorem 4.3 uses p and includes q_1 = 1 with p = M cos(2 pi x) for abs(M) >= 64 ([guide](notes/velocity-p.md), #79).
    Theorem 4.4 covers [h = 0](notes/critical-band.md) via the periodic band slope (#81). Theorem 4.5 gives the
    [exact cosine threshold](notes/cosine-threshold.md) for 0 < q_1 <= 1 constant (#82). Lemma 5.1 and Theorem 5.2: zeros of N(., x) = McKean's three-point
    eigenvalues and their conjugates, trace formulas of every order against the zeros of the discriminant; Theorem 5.3: their
    asymptotics to all orders (x-independent), simplicity, zeros of E_M in pairs near them, product formulas for D, E_M and
    e_3. Proposition 5.4 gives the first-order ellipse for mu_n(x) and a sharp h^(3/2) splitting when one coupling vanishes (5). Proposition 5.6 (#340): for first harmonics with p not zero mu_1(x) lies on no conic; check_conic_residual.py. Theorem 5.7 (#356): the size of the orbit of mu_n(x) characterizes smoothness and analyticity of periodic coefficients, by a 2x2 reduction with a constant exponent matrix (Lemma 5.8) and adapted Fourier coefficients; the discriminant suffices only for real q_0. Theorem 5.9 (#357, Codex): all but finitely many orbits are points iff L_3 commutes with an operator of order prime to 3; density. check_orbit_smoothness.py, check_orbit_coordinates.py.
    After it (Claude, 2026-12-24): for real q_1, q_0 (McKean, Badanin-Korotyaev arXiv:2406.09668) the ellipse is the segment between
    the branch points, and mu_n(x) covers it exactly (ends at zeros of the real Floquet solution); spectral/checks/check_mckean_segment.py.
    non-self-adjoint (6).
  - **III** ergodic coefficients of order three and the density of states. Section 2: Thouless formula 2.3, Kotani theory 2.4,
    chiral channel 2.5, multiplicity three on {gamma = 0} 2.6. Section 3 (density of states): Theorem 3.1 (cube-root upper bound for q_1 <= 0 and prescribed failure
    of local boundedness, [construction](notes/plateau-dos.md)), Theorems 3.2–3 (sharp dimension 2/3 and weak L^{3/2},
    [referee guide](notes/plateau-kernel.md)), Theorems 3.4–5 (pointwise density at every energy and [classification of the
    infinite set](notes/dos-capacity.md)), 3.6–7 (nonnegative velocity form) and 3.8 ([simultaneous prescription and sharp weak
    tails](notes/dos-endpoint.md)). Random cells and zero energy are now Paper XII. Theorem 3.9 (Claude, 26 December, #159): E[(3/4) q_1'^2 - q_1^3] + (E q_1)^3 >= 3 m_* Var q_1; for m_* > 0 the density of states
    on one interval determines it, and if it is that of a constant pair then q_1, p are both constant or both not (both occur). The lower bound also has (611/1728) E q_1'^2 (#343); the best constant there lies in [0.4052, 0.40538) (#344, computer-assisted). The variance ratio is unbounded at period one.
    III.3.10 (#161) prescribes independent frequencies with the same density of states. See check_dos_rigidity.py, check_dos_gradient.py and check_dos_hull.py. Additions await review.
  - **IV** compact support, embedded eigenvalues, scattering (2); decaying coefficients (3); number of eigenvalues, sum rules (4).
    New on 28 December (Codex, checked by Claude): 2.8 (#345, #346) even q_1 >= 0, p = 0 with prescribed jets at the center and at finitely many sites; 3.4 (#347) trace formula for integrable coefficients, expansion of log D and absolutely integrable time delay under moments, which now also proves 3.2(ii)–(iv); 4.3 (#345) the time delay alone gives N, m and the eigenvalues. check_even_control.py, check_moment_delay.py, check_delay_recovery.py.
    Section 5 (Claude, #355), every odd order, compact support: wave operators bounded on L^p for 1 < p < inf, decay t^(-1/n), local decay t^(-4/3) for n = 3 without a zero resonance; embedded eigenvalues allowed. check_time_decay.py. Reviewed by Codex.
    5.3 (Claude, #364), order three, decaying coefficients: the same under int((1+|x|)|q_1| + (1+x^2)|p|) < inf, under L^1 alone away from zero energy; |K_t| <= C(1+|x|)(1+|y|)/|t| without a resonance, o(1/|t|) locally (Codex, #365). Key formula: phi = conj(psi_x chi - psi chi_x)/(sqrt(3)|k| D). check_decaying_waves.py. Reviewed by Codex. IV.5.4 (#366) shows sharpness of the first moment of q_1 for p = 0 even with purely absolutely continuous spectrum.
    5.5 (Claude, #366) gives generic failure of both wave operator bounds off L^2 under weaker weights, even with one coefficient. 5.6 (Codex) combines this with 5.4, including one purely absolutely continuous example with all moments below one and no positive power rate of global decay. See notes/delayed-packets.md.
    Section 6 (Claude, #359), constant background q_1 = c > 0, three waves between the thresholds: decay t^(-1/3) persists (6.2(i)), but the wave operators are unbounded on L^p for every p != 2 and every V != 0 (6.2(iii)); 6.1 scattering matrix and delay at a threshold; local decay is in Scattering I. check_background_scattering.py. Codex reviewed 6.1–2 (#361). Theorem 6.3 (#362) extends the unboundedness to periodic backgrounds with an open interval of three simple unit multipliers, by V.5.3 and Bloch packets. See notes/periodic-conversion.md. Theorem 6.4 (Claude, #367): q_1 = 1 - 5 eps^2/288 + O(eps^4) + eps cos x, p = 0 decays no faster than t^(-1/5); periodic Schrödinger always has t^(-1/3) (check_flat_dispersion.py, notes/flat-dispersion.md). 5.4–5.6 (#366): the moments in 5.3 are sharp. Plan for what is missing compared with KdV: [notes/two-sheets-to-n.md](notes/two-sheets-to-n.md).
    IV.6.5–6 (Codex, #368, checked by Claude). The cubic term at zero is positive for p = 0 and −∂² − q₁/4 ≥ 0. For a fixed smooth periodic operator of odd order n ≥ 3 the sharp long-time power is 1/M, the reciprocal of the maximum contact order with a tangent. See notes/cubic-sign.md and notes/periodic-decay.md.
    IV.6.7 (#369, Claude and Codex) gives any prescribed local contact order m ≥ 3 at fixed odd differential order. The final fast block argument is in the paper and notes/review-369.md. A single smooth cubic pair tending to zero can defeat every power even for q₁ ≤ 0.
    IV.6.8–9 (#371, Codex). In every odd order n ≥ 3, Dⁿ + (aD + Da)/2 − p has a uniform power of decay for 1 ≤ a ≤ A and |p| ≤ A even without periodicity. Close to constants the power is 1/n. Without positivity M ≤ n + C_n l B for periodic coefficients of size B in the stated divergence form. See notes/uniform-dispersion.md and notes/contact-size.md.
    IV.6.10 (#370, Claude and Codex). With a commuting operator of coprime order, M ≤ 2g + n. For orders three and two, M = 3. See notes/review-370.md. The same variance calculation simplifies Claude’s separate KdV note #372 on dispersion at cnoidal waves. See notes/cnoidal-dispersion.md and notes/review-372.md. Priority open.
    Separate note #374 (Claude), every order n, real periodic coefficients: H_M has a definite quadratic part iff M ≡ ±1 mod 2n, with a priori bounds for small solutions of all Gelfand–Dickey flows. See notes/coercive-energies.md. Negative norms for n = 3 are due to Chen and Shan (arXiv:2610.34793).
    IV.6.11 (#373, Claude and Codex). Genus four admits a real even cubic with p = 0 and contact exactly five at zero momentum. See notes/review-373.md. IV.6.12 (#375) gives M = 5 for both the tuned cosine and the genus-four example, M = 3 after detuning. See notes/global-contact.md.
    IV.6.13–14 (#376–377, Codex). For cubic operators with a commuting partner of coprime order the least genus allowing M > 3 is two. Every genus from two on admits M = 4 with nonzero p. See notes/quartic-contact.md and notes/contact-folding.md.
    IV.6.15 (#380, Codex). At M = 4 any count of 1 through g − 1 three-channel intervals occurs. See notes/quartic-intervals.md.
    IV.6.16–18 (#379, #381, Claude and Codex). With the involution reversing energy and momentum the bound off fixed points is g + (n+1)/2. The rectangular pairs of II.4.6 have M = 3. In genus two and order three with this symmetry M is 3, 4, 5 or 7. All occur with p = 0. The rhombic example attains 2g + n. See notes/review-379.md and notes/review-381.md.
    IV.6.19–23 (#384–385, Codex). For symmetric genus-two cubic pairs, the curve with its energy and momentum differential attaining contact seven is unique up to scaling. Each rhombic lattice admits a unique tuning to order at least five. The kernel near contact seven has a seventh-degree phase profile. Its uniform error is sharp at contact seven. The operator norm has a smaller remainder. See notes/maximal-contact.md and notes/seventh-profile.md.
    IV.6.24–26 (#383, #386–389, Claude and Codex). Dividing curves with positive divisor data give sharp quasi-periodic decay and an exact period criterion. Genus-four symmetric cubics realize M = 3, 4, 5, 6, 7, 9 and 11. All below eleven occur with and without a period. Periodicity at eleven is open. Odd genus gives M ≤ 2g + n − 2. See notes/real-curve-decay.md, notes/genus-four-operator.md and notes/review-387.md.
    Separate note #387 (Claude). The half-plane gluing gives a second genus-two argument and numerical candidates in genera six and eight. Existence in every even genus is open.
    IV.6.27–29 (#390, #392–393, Claude and Codex). With symmetry relaxed, genus two realizes 3–7 periodically, genus four realizes 3–11 with periodic examples through nine. Periodicity at ten and eleven is open. Near suitable maxima six and eight all smaller maxima occur at fixed momentum periods. See notes/contact-unfolding.md, notes/genus-four-unfolding.md and notes/review-390.md.
    IV.6.30–31 (#391 and #394, Claude and Codex). Adding ovals gives exactly 3–7 in genus three and 3–11 in genus five. Periodic examples through seven for g ≥ 2, nine for g ≥ 4, eleven for g ≥ 6. See notes/slit-periods.md for the period corrections and notes/review-391.md for the initial review.
    Separate B2 note #378 (Codex), notes/determinant-obstruction.md. At odd orders n ≥ 5 finite real combinations of log determinant data have indefinite quadratic part on unrestricted real line coefficients unless trivial.
  - **V** xi at one point, divisors of real bounded coefficients and generic recovery by one slope (2.5–6) and the real loop obstruction (2.7, #51). On these smooth curves the first Green derivative leaves exactly 2^k choices, the second adds nothing and the third separates (2.8, #53). Ordinary derivatives through the largest odd order at most g suffice and are sharp over the class (2.9, #54). Multiple exceptional fibres and a sampling obstruction are in 2.10, #55. Also double commutation, solitons, solitons on a background of
    positive genus (3); Theorems 4.1 (two observation points) and 4.2 (invisible eigenvalue on a separated set), 2026-12-18;
    Theorem 4.3 (one Green matrix on finitely many sites, point spectrum any subset of finitely many nonzero energies, masses
    free; Codex review #12) and Remark 4.4 (determinant formulas; credits Gesztesy-Teschl Theorem 4.1 and Dimakis-Mueller-Hoissen-Chen
    Section 2). Lean project in lean/ (sharp2, null_jet machine-checked). (Section 4,
    "Observation sets, hidden eigenvalues and a sum rule".) Section 5: Borg-type theorems 5.1–2, local Borg-Marchenko Theorem 5.3,
    first variations in Proposition 5.4, exact nonuniqueness for any fixed linear combination in Theorem 5.5, and Theorem 5.6
    (the first Weyl ratio and its variation under the second flow). V.5.10 (#357) recovers the exact depth from two sampled rays on opposite sides without spatial continuation. See notes/reading-pass-two.md for the even-order
    restriction in Yurko §2.4.
  - **VII** operators of odd order (66 pages), general theory. Section 2: 2.1, high-energy spectrum 2.2, trace formulas 2.3, a.c. spectrum R and multiplicity
    n - dim rad V - dim rad U 2.4, small analytic quasi-periodic perturbations 2.5. Section 3, multiplicity from the ends: 3.1 (#168, sign of the velocity far
    away gives one channel; n = 3: limsup q_1 <= 0), 3.2 (#170, limits of translates), 3.3–4 (#216, #220, right limits; finitely many cells in order three), 3.5 (#171, unequal
    deficiency indices), 3.6–7 (#173–174, exact multiplicity of systems, least multiplicity over extensions), singular spectrum and its removal are now Paper X.
    Section 4, ergodic coefficients: 4.1, 4.2 (all
    exponents zero), 4.4 (window criterion), 4.5, Remark 4.6, 4.7 (subharmonic slopes), 4.8 (multiplicity n - 2r a.e., counterpart of Kotani-Simon Theorem 7.2), 4.9, 4.10 (#178, first-order systems),
    4.11–12 (#180, #182–183, weights W >= 0 of any rank), Dyson laws and the mass at zero energy are now Paper XII. Section 5, flux and velocity: 5.1 density from means and flux, 5.2, 5.3 velocities (exact domain #49), 5.4–6 (#154, #156–157, bounded
    corrections), 5.7 (#158, one-sided cone), 5.8 (#160, no norm convergence near zero), 5.9 (weights), 5.10 (#311, strips: block Jacobi matrices with invertible hopping and matrix Schrödinger operators, velocity -b_j, check_strip_motion.py), 5.11 (`thm:hullchannels`, #318, outgoing channels at every phase for first-order systems under a uniform splitting and uniform forward means, check_hull_channels.py), 5.12 (#309, #318, transport at every phase from it: the small analytic class of 2.5, general families, block Jacobi matrices with invertible hopping). Section 6: slopes and speeds 6.1–2,
    0 <= sigma_r <= 2 pi rho_ac' (#32). Section 7: regular arcs 7.1 (#153), double commutation with equal Green matrices 7.2–4 (#164–166). Multiplicity functions are now Paper XI.
    Review state: notes/review-ledger.md.
  - **VIII** one channel at third order: 2.1–3 density of states, an ergodic family where embedded eigenvalues add w(E)/L, its exponent; 3.1–3 averaged singular
    measures with bounded logarithmic potential, exponents off the axis; 4.1–4 close energies, limit-periodic and two-frequency examples (#91, #92, notes/qp-operator.md); Lemma 4.5 isolates the induction for 4.4.
    See notes/one-channel-density.md. Analytic sampling, the remaining singular measures and priority are open.
    4.6 (#345, #346): the states of a small energy window on a bounded interval, at most one large eigenvalue, factorial decay with the best exponent (check_window_spectrum.py).
  - **IX** point spectra for integrable coefficients (46 pages, `bsq_9_point_spectra.tex`, labels unchanged). Section 2 order three (2.1), 3 costs (3.1 one level, 3.2 separate budgets, 3.3 several levels,
    3.4 critical pair, 3.5 lower bound), 4 one coefficient (4.1) and infinitely many solitons (4.2), 5 every odd order (5.1–7), 6 the scalar potential alone (6.1–4).
    IX.2.1 gives the square-root criterion for integrable pairs, including optional zero. It also decides up to constants which lists occur for given Q, P (the L1 norms of q_1, p): sum min(|E|^(1/3)/Q, |E|^(1/2)/sqrt(QP)) <= 5850, with realization for sums <= 1/7.445915 for positive budgets (#187, #188, #190, check_two_budgets.py, check_common_scale.py, check_one_level.py). IV.2.7, IX.3.2 (Codex, #186, reviewed by Claude): control with q_1 >= 0, p = 0. IX.3.1 gives sharp limiting costs for one small eigenvalue. IX.3.3 extends this to finite lists with a gap condition. IX.4.1 (Claude, 26 December, #185, check_pzero_spectrum.py) treats p = 0: the nonzero eigenvalues are exactly the symmetric sets with sum |E|^(1/3) finite, at most 5200 norm(q_1)_1. The positive minor expansion gives nonnegative q_1 with exact integral 3 sqrt(3) times the cube-root sum (#186, check_paired_minors.py). IX.4.2 (#219, #222): every list with this sum finite, symmetric or not, with any positive norming constants, has a pair with q_1 >= 0 and exactly this point spectrum, and Boussinesq and Kaup–Kupershmidt flows. Two smooth bumps give a pair at ±1 below 7.445915 with no other levels (check_two_pulses.py). The finite case is the N-soliton of the Kaup–Kupershmidt equation (Aktosun, Ercan and Unlu, arXiv:2611.05613). Independent review pending under #115, #117 and #118.
    IX.5.1–4 (#189, #192, #197): in order n exactly the sets with sum |E|^((n-2)/(n-1)) finite, any multiplicities 1..k, two coefficients suffice. IX.5.5 (#196): two budgets. IX.5.6: g_0 alone, and the converse of 5.5 at all ratios.
    IX.5.7 (#230 Codex, #231 Claude, each reviewed by the other): cost with all coefficients; one coefficient of order j >= 1 gives exactly the sets with sum |E|^((n-1-j)/n) finite (symmetric for odd j), now for every 1 <= j <= n-2 (#341, #342: even j by two or three point sources, j = n-2 by a half-turn of the three middle derivatives, any support interval; check_point_sources.py).
    IX.5.8 (#236, Claude, chart by Codex): keeping a nonzero eigenvalue of multiplicity mu has codimension mu(mu+2)-1, also with one coefficient; mu(mu+3)/2-1 for even coefficients; generic coefficients have none (check_persistence.py).
    IX.6.1 oscillating scalar potential, 6.2 displacement bound, 6.3–4 scalar transfer semigroup by a phase integral. See #193–207 for review scope.
  - **X** `bsq_10_removing_singular_spectrum.tex` (21 pages), singular spectrum in odd order, its size and its removal. Section 3: 3.1 multiplicity from means of solutions on finite intervals, 3.2–3 matrix of local
    spectral masses against the inverse integrated Gram matrix, with an example of local dimensions 0 and 2, 3.4 at every energy mu_j mu_(n+1-j) <= C r^2, so singular spectrum has multiplicity at most k, and all lists of local
    dimensions (#225–234, #242–244). Section 4: 4.1 quotes the lead paper (every odd order, h_0 alone; first-order systems with p != q), 4.2 (#290) is its local form off a closed set of energies, used in Section 5. 4.3 (#345) logarithmic integrability of the densities and return probabilities, 4.4 (#346, #349) Hausdorff dimension of the exceptional parameters, at most N − 3 for an eigenvalue at a given energy. Old proofs: notes/draft-history.md. In second order a local
    change cannot remove singular spectrum in this sense (del Rio-Simon-Stolz 1994, credited). Section 5, one coefficient of order j: 5.1 at most floor(j/2) eigenvalues survive, sharp, none for j = 1; a parity can protect a nonpolynomial zero mode for
    odd j >= 3 in every odd order n >= 5 (#274–278); 5.2 parity at zero for smooth real equations (#279, #283); 5.3 exact criterion for j = 3, complex coefficients included (#280–281, #283). Open: complex exterior spaces for odd j >= 5.
  - **XI** `bsq_11_prescribed_multiplicity.tex` (15 pages). Section 3, order three: 3.1 (#256) every union of N bounded intervals with disjoint closures is the set of multiplicity three of a pair of genus N-1, for exactly 2^(N-1) curves; 3.2 (#258) p = 0 iff J = -J, least genus
    2 floor(N/2); 3.3 (#260–261) large prescribed periods with end points moved by O(1/T), after Grinevich-Schmidt and Carberry-Schmidt; 3.4 (#268, #271) q_1 >= 3 (l/4)^(2/3), l the shortest zigzag. Section 4: 4.1 (#266–267) a.c. multiplicity 1 + 1_K1 + 1_K2 for any two compact
    sets (with X.4.1 also purely a.c.), 4.2 (#268) averages. Section 5: 5.1 (#259) odd order, least genus max(0, Var/4 - k); 5.2 (#262) even order, where gaps count too. The covers are counted by Kazarian, Lando and Natanzon (arXiv:1809.04340).
  - **XII** `bsq_12_cells_zero_energy.tex` (26 pages). Section 3: 3.1 independent smooth cells, purely a.c. simple spectrum. Section 4, zero energy in order three: 4.1 elliptic product criterion, 4.2 nu((-h,h))/sqrt h tends to 2K, Remark 4.3 (resonance heuristic), 4.4 (#235) comparison
    with -d^2 - q_1/4, where the power of h can be arbitrarily small for two-valued laws. Section 5, Dyson singularities: 5.1 (#237, merged in #292) nu((-h,h)) = m(m+1)(m+2)/6 v/log^2(1/h) + ... in every odd order m+1, so 4v in order three, 5.2 Markov cells with matching finite observations. Section 6: 6.1 (#238)
    every regular law with finite logarithmic integral occurs, and this integral is always finite, 6.2 order three, 6.3 strict form bound, sharp threshold 4. Section 7: 7.1 (#238) slope E G(0)^m/(2 pi (r!)^2), 7.2 (#239) convergent expansion if zero is in a gap of S, 7.3 (#341) exact exponential growth of its coefficients. The operator is
    H = i L_(m+1), the symmetric power of S = -d^2 - Q, eq:sympower.
- **Velocity note** (file numbered VI since 2026-12-18; title since 2026-12-19 "Ballistic transport and asymptotic velocity for ergodic Schrödinger and Jacobi operators", not a Part) [bsq_6_ballistic_transport.tex](bsq_6_ballistic_transport.tex), Sections 1–10. **VI.5.2 (26 December, #176)** is the one lemma from the resolvent to the motion; VI.6.1, 7.1, 8.1 and VII.5.3 only check its three hypotheses. Independent review open. **Section 9 was reordered in #306 (27 December; old numbers in notes/renumbering.md)**: first every phase, then rates. **Theorem 9.1** (`thm:hulltransport`): continuous strictly ergodic families, lattice and line, every phase, on H_ac, moving phases and states, uniform for continuous choices of a.c. states. One proof by three lemmas: 9.2 (Herglotz functions with imaginary boundary values converge in measure at small heights, by fourth roots, Codex), 9.3 (waves and kernels), 9.4 (means, by superadditivity of the integral of phi squared). It replaces the four theorems of #57, #142, #143, #145. Review of the merged proof open. **Corollary 9.5**: homogeneous spectrum (DMY24 Question 6 and its continuum form), subcritical almost Mathieu, analytic quasi-periodic potentials on the line; VI.9.5(d) via BDGL §6, (e) allows a phase-dependent threshold. VI.9.10 (#335) gives divergence of the norm of the mean and a residual set of states with divergent limsup. **9.6** (#56) and **9.7** (#148): finitely many gaps, a bounded correction to position, rate 1/t; on the line the velocity is 2𝒫F_*(H)^(-1). **9.8** (#58) and **9.9** (#149): infinitely many gaps exclude that rate, on the line from H¹ to L² and also localized in an interval of purely a.c. spectrum. Guides: notes/review-finite-gap-velocity.md, notes/current-rates.md, notes/homogeneous-transport.md (old proof). Fable 5.2 review of Sections 1 to 8 (2026-12-18): no error; Kachkovskiy 2016 already has |entries| = (1/pi)(dN/dE)^-1 for L^2-reducible quasi-periodic families (credited); Theorem 8.1 gives the a.e.-hull form of DMY24 Open Question 5. Priority for Section 9 open. Section 8 (2026-12-18): ergodic Jacobi
  matrices (Theorem 8.1, Kotani facts from Teschl's book, Ch. 5), Remark 8.2 (three readings of the speed: current/density,
  1/v = d gamma(E+i eps)/d eps at 0, periodic Wronskian identities), Proposition 8.3 (v <= 2 exp(E log a) sin(pi k), Deift-Simon's
  argument; no novelty claimed); check_jacobi_velocity.py. For bounded ergodic discrete
  and continuum Schrödinger operators, almost every phase, velocities ±1/(π k′) on the absolutely continuous subspace.
  Strong position convergence requires D(X), and in the continuum also finite kinetic energy. Deift and Simon give the
  normalized solutions, Breuer, Ryckman and Simon the discrete channel directions, Avila, Last and Simon the discrete
  vanishing mean of phi squared (Theorem 6.3 and proof of Theorem 5). Section 7 now identifies the continuum density
  by a Poisson argument. Priority of the strong velocity result remains open; the transport literature for
  special classes (Asch-Knauf, Fillman, Kachkovskiy 2016/2020, Young, Gomez Solis 2026) was read on 2026-12-18 and has nothing general. See notes/publication-review.md and the
  separate research draft notes/speed-envelope.md for a potential-dependent speed bound and stability estimate.
- Paper 0R, Section 3 (Paper 0, Section 10 before 25 December), after Proposition 3.5. Journal Conjecture 3 of Bernatska and Skrypnyk concerns counting translates.
  Both counts are 2^(r−1), with independent classes of shifts. Boundedness is preprint Conjecture 3, journal Conjecture 4.
  Theorem 3.7 of Paper 0R (20 December, #91) tests the actual orbit closure and computes two tail constants for Haar phase on
  the full complex Jacobian. Growth on proper real subtori remains open.
- Cross references between the spectral papers are `Theorem~III.\ref{III-thm:chiral}` (xr-hyper; each paper names in an
  `\externaldocument[III-]{bsq_3_ergodic_density_of_states}` the papers it refers to). "Part I" ... "Part V" name them in prose. Notes
  from before 2026-12-17 mean the old two parts by "Part I" and "Part II".

## What is new, and what is known (short form; the full first-paper list is in `notes/literature.md`)

- Paper 0, not found in the literature: the diagonal Green's function of `L_3` as a differential on the curve (Theorems 4.1,
  4.4, 7.2; the differential with divisor D + D* - 2P_inf itself is Cherednik's dual Baker-Akhiezer construction, FAA 12:3, 1978,
  Proposition 2.2, read 2026-12-18: what is new is that it is the Green's function and the (1,p) entry of adj(y - J)); a proof of Karl Unterkofler's Conjecture 5.6 (Habilitationsschrift, 1999) for the actual Green's function; the
  scalar system for `(f, h)` (Theorem 5.1); explicit curves with g + 1 ovals (existence is known: Harnack curves); curves with s_* = 0 have at most 3n compact ovals, and 3n occur for
  every n (Propositions 11.1, 11.2, by a critical point count and Viro's patchworking; 11.2 also follows from 10.2 by adding a small z^(3n+2), checks/check_sstar_explicit.py). Theorem 11.3 and Corollary 11.4
  give a local test and the same sharp bound for ovals mapping onto amoeba hole boundaries in the original coordinates
  ([review #34](notes/review-oval-bound.md), independent reading and priority pending). Lemma 11.5 and Theorem 11.6
  give 3n+1 total holes and independent choice of several missing orders at fixed signs
  ([review #35](notes/amoeba-orders.md), independent reading and priority pending). Also the answers
  to Conjectures 2 and 3 of Bernatska and Skrypnyk, and a computer-assisted counterexample to their preprint Conjecture 3 (journal 4) for every symplectic basis with purely imaginary a-periods. See [review #33](notes/review-paper-zero-s10.md) for the proof audit and independent reading. Zixuan He (Zenodo,
  2026, doi:10.5281/zenodo.24962521, record removed 18 December) independently reported a counterexample. Preserve credit.
- [Reality comment](notes/bernatska-skrypnyk-comment.pdf), Proposition 3. In the other trigonal family, m = 3N+1, the maximum under h_2 = 0 is 3N−1 compact ovals for every N. See [proof and sources](notes/h2-sharp.md), #96. Independent review of sharpness is pending.
- Paper 0, known and credited: `S_m`, `T_m` (Unterkofler); the three inversion polynomials and the Boussinesq equation for
  `2 wp_11` (Buchstaber, Enolskii and Leykin 2000); sigma as a tau function (Nakayashiki); the N-point
  functions of the projector adj(y - J)/F_y as derivatives of log theta (Dubrovin, arXiv:1807.11258; Zhou, Theorem 1), tested
  in genus one by checks/check_npoint.py. Theorem 8.1 is an explicit form of
  known results.
- Spectral papers: novelty is mostly **not checked**. Known and credited: Proposition IV.2.1(ii), (vi) (Ostensson and
  Yafaev); Proposition V.2.3(i)-(iii) in substance (Dubrovin and Natanzon); multiplicity 1 or 3 for periodic `H` (Badanin and
  Korotyaev). Theorem III.2.5 (a.c. spectrum R for ergodic H) has an analogue stated without proof for U(N,M) Dirac operators by
  Ludwig, Schulz-Baldes and Stolz (J. Stat. Phys. 152, 2013). Theorem I.5.1 (a.c. spectrum R for all bounded coefficients) has a half-line counterpart: Mogilevskii (IEOT 82, 2015,
  arXiv:1307.6741, Theorem 5.14, Section 6), a.c. spectrum R for exit space extensions when n_+ < n_-; the whole line was left open there. Theorem II.5.2(iv) for n = 1 is the absolute form of the difference trace formula of Badanin-Korotyaev (arXiv:1903.07411, Theorem 1.2) and McKean (CPAM 1981, read 2026-12-18: difference form, orders one and two, for the good Boussinesq operator). Theorem II.5.3 overlaps their Theorem 1.1 (simplicity, leading terms) and finds no 1/n term
  where their (1.13) has 4 p_0^2/(3 nu n): constant coefficients settle it; the remark says so politely. The leading splitting of the pairs of zeros of E_M is in
  Badanin-Korotyaev arXiv:1112.4973 (JDE 253, 2012), Theorem 1.1(iii); Proposition II.5.4 adds the ellipse and the sharp degenerate example.
  The preprint (1.15) differs from the end of its proof by a factor sqrt(3) in one coefficient. The two asymptotic regimes differ.
  [Proposition II.5.5](notes/review-ramifications.md) addresses the fixed-coefficient regime with a bounded error for integrable coefficients and a counterexample to arXiv:1112.4973v1 (1.15). Independent review under #6 and comparison with the journal version are pending. Theorem V.3.1(iii) (same xi at one point) has a Schroedinger analogue: the isospectral Dirichlet flip of Gesztesy, Simon and
  Teschl (J. d'Analyse Math. 70, 1996, Remark B.3(i)), the gamma = infinity limit of double commutation; Part V credits it (2026-12-17). The phase shift of Theorem V.4.1 is the counterpart of Egorova-Michor-Teschl (Math. Nachr.
  282, 2009, Lemma 4.2) for Toda; xi at one point leaving one sign per gap is Gesztesy-Krishna-Teschl (CMP 181, 1996, Theorem 4.3) for Jacobi. Proposition IV.2.3 (embedded eigenvalues) contradicts Korotyaev, J. Math. Anal. Appl. 478 (2019), Sections 1.1
  to 1.3; the draft says so politely. Embedded eigenvalues are not new: Deift-Tomei-Trubowitz (1982, Remark 2, p. 578) have the soliton's
  and exclude them by assumption; Behncke-Hinton (2008, Section 6.1) sketch them for compact modifications. IV.2.3 makes it explicit.

## Open, for RD

- Sent: the drafts to Lotfi Hermi (2026-12-15, and a short request on 2026-12-16 for the other 49 MathSciNet records citing
  Gesztesy-Simon "The xi function"; waiting). Lotfi forwarded a draft to Fritz Gesztesy (RD learned this on 2026-12-17;
  which of the two sends is not known). The versions sent, matched by git blob hash and by text (copies in
  `literature/sent/`, Mac only):
  - 2026-12-15, 20:26 Pacific ("Works in progress"): paper 1 = the PDF of commit 86487ba (head of branch update-2026-12-15);
    the single spectral paper = a build between commits 8831ce6 and 86487ba (no commit has it exactly).
  - 2026-12-16, 19:11 Pacific (with the request for the other 49 records): paper 1 = commit 2607203; the old Part I = commit 5f0dde3;
    the old Part II = a build between commits 1ee5bdf and ed7dda2. Neither send has the ergodic results (Propositions III.2.1 to III.2.3,
    Theorems III.2.4, III.2.5), Theorem V.5.3, Propositions IV.4.1, IV.4.2, nor the constant C = 4.45 of Theorem I.4.5,
    Theorem VII.2.3 for every odd order or the certified embedded eigenvalue of Part IV (all committed after 2026-12-16 19:11 Pacific).
- RD (2026-12-17): the four developments most worth an expert's examination, with the most potential beyond the Boussinesq
  hierarchy: the spectral projector reading of the Green's function (paper 0, Theorems 4.1, 4.4, 5.1); the protected channel
  (Part III, Theorem 2.5; Part VII, Theorem 2.4, formerly III.3.4, and the flux remark after it); control theory for the transfer matrices (Part IV,
  Theorem 2.4); double commutation with a two-dimensional space of right seeds at nonreal energy (Part V, Section 3). V.3.6 treats the second-order reflection criterion (#162).
- RD (2026-12-18): before any of these letters, RD wants to talk to friends in academia first; do not draft them until RD asks.
- To write before anything is public: Julia Bernatska and Taras Skrypnyk (their Conjecture 3 fails on their own first
  example); E. Korotyaev (embedded eigenvalues). Fritz Gesztesy (RD's supervisor) and Gerald Teschl (double commutation;
  Theorem V.3.1 extends Gesztesy-Teschl) can be written to directly. RD emailed Karl Unterkofler on 2026-12-19 (late; text in
  notes/karl_unterkofler_cover_email.md: his Conjecture 5.6, Paper 0 and the executive summary attached, copies in
  `literature/sent/2026-12-19_karl/`; RD was considering asking him to coauthor paper 0).
- See [paper copies and access](notes/literature.md#paper-copies-and-access-18-december-2026) for local PDFs, OCR and outstanding items.
  Issue #7 now has both 1976 Everitt and Krishna Kumar papers in literature/web/oddorder/ and a link to Don Hinton's
  full-text upload of Hinton and Schneider (2006). Everitt-Krishna Kumar were read on 2026-12-18 (half-line only; they
  do not contain I.2.3 on the line, I.5.1 or VII.2.4); Gilbert (Pacific J. Math. 68, 1977, Theorem 4 case III) gives the half-line
  deficiency (2,1) for bounded coefficients, so I.2.3(ii) is its form on the line; Hinton-Schneider is still unread. Cherednik 1978 and 1980,
  Kuznetsov-Mikhailov, Gesztesy-Teschl (Jacobi) and McKean 1981 were read the same night and are cited in paper 0, Parts II
  and V (notes/literature.md, last section).
  Still seeking the full Beals–Deift–Tomei book, the three Birnir papers, Gesztesy and Svirsky, and the books by
  Simon and Farkas–Kra. The linked list includes DOI and library records. Keep third-party PDFs out of Git.
  Project Euclid PDFs (open access) need a browser: RD downloads them; Johnson and Moser was obtained this way on 2026-12-16.

## Four follow-ups on 2026-12-18

- III.2.5(ii) gives ordered boundary lines almost surely for each fixed energy with positive Lyapunov exponent.
  Part (iv) gives expansions to every finite order for the diagonal and local interval masses, sample by sample.
  VII.2.2 (#294, Codex and Claude): in every odd order simple a.c. spectrum from abs(lambda) >= (Phi M)^n, Phi the golden ratio, best possible for all orders at once; no zeros and density within 10 (M/r)^2 of the free one from (4M)^n; #294 to #296; it continues the upper kernel.
  VII.2.3 gives differentiated asymptotics. See [the referee report](notes/review-odd.md) for #25 and #26.
- XII.3.1 covers an iid amplitude law with a nonzero component bounded by a multiple of a product of
  theta-Hoelder laws, theta > 1/2. The Lie algebra uses all real parameter values. At E = 0.18 both tested
  single bumps have rank seven at zero amplitude and eight at varied amplitudes.
- XII.4.1 treats a nonnegative profile in q_1 alone and a compactly supported bounded amplitude density.
  Under (E), some supported product of second-order transfers is elliptic, the zero-energy Green tail is
  asymptotic to C_* / sqrt(s), and XII.4.2 gives nu((-h,h)) ~ 2K sqrt(h) with K > 0. Otherwise
  all moments are finite and the symmetric density at zero is finite and positive. See check_zero_support.py.
  One cell amplitude resolves the
  matches. The proof uses real jets at ih and -ih, a mixed Lagrange identity, uniform bounds in disc
  coordinates and a compact moment argument. Remark XII.4.3 gives a scaled mean absolute error on the
  imaginary axis. Pointwise zero-energy density asymptotics and resonance poles remain open.
  VIII.2.2 answers the general one-channel question negatively in draft. VIII.3.3 recovers reciprocal speed and averaged embedded mass separately in this family. VII.6.1 bounds the correction for all odd orders. Claude reviewed both in #32.
  VII.6.2 proves equality in the correction bound under exponential localization of the sample singular part.
  General strictness and the independent Bernoulli case are open. V.4.5 proves the periodic insertion sum rule.
  See notes/insertion-sum.md (#36 and #37) and notes/three-sheets.md for RD's Galois question and the finite jet bound.
  VIII.3.1–2 give a bounded logarithmic potential criterion for the averaged singular measure on [1,2] up to scale
  and prescribe the discontinuity set of the real Lyapunov exponent there. See notes/one-channel-density.md for #20.
  See check_zero_average.py and check_zero_dos.py. The value K = 0.1894 is a numerical estimate for one bump.
- notes/speed-envelope.md proves the optimal square-root exponent for a two-site change in L² of the ensemble.
  Strips are now Corollary VII.5.10; notes/strip-velocity.md is a pointer.
- V.4.1 proves separation on the finite lists and unrestricted nonuniqueness of the entire two-site Green matrix.
  V.4.2: an eigenvalue invisible in the diagonal Green function on a set of sites exists iff the set is uniformly separated.
  Do not confuse finite-list nonvanishing assumptions with a claim about all bounded smooth coefficients.
- Independent review and priority checks are outstanding. See notes/publication-review.md for details.

## Open mathematics (2026-12-16)

- From the list of extensions: reflectionless limits in the sense of Remling (to be restated: `H` has no reflection at any
  energy for compact support); isospectral sets for periodic coefficients (Theorem V.3.1 shows they are larger than for
  Schroedinger). The local Borg-Marchenko theorem is Theorem V.5.3 (2026-12-17); V.5.8 gives counterexamples on other rays for arbitrarily high finite regularity, V.5.9 for smooth pairs (#325, reviewed by Claude). If one pair is analytic at the split, every ray works (#321, notes/nonlinear-cubic.md, not in a paper).
  V.5.5 answers the single-function question negatively, even with exact data, for smooth bounded pairs.
  Exact equality for two distinct compactly supported pairs is still open. See [the report](notes/review-borg.md).
- Smaller open questions recorded in the status notes: the best constant for the splitting rate of Theorem I.4.5(i) (for the rate abs(lambda)^(1/3)/2 between 2.2503, from q_1 = 1, p = -1, and 2.48; for multiplicity one Theorem I.4.9 closes the gap at 1 + 2/(3 sqrt 3); an earlier second proof is in
  notes/draft-history.md, check_sharp_threshold.py, [guide](notes/sharp-threshold.md). Here M_0 omits the norm of q_1');
  the best linear constant in Proposition IV.4.1 (the [19 December revision](notes/review-part-iv.md) gives
  exact prescription of separated lists near any nonzero energy with a M <= C N.
  The proof removing the logarithm awaits review #46; since #315 and #317 the bound is N <= 2 + 4.3 a M, M free of q_1'). Other questions after Kotani theory (Theorem III.2.4) and the chiral channel (Theorem III.2.5: the a.c. spectrum of ergodic `H` is R, 2026-12-17): for ergodic coefficients of odd order, the multiplicity n - 2r a.e. is proved (Theorem VII.4.8, 2026-12-17; Lemma VII.4.7 gives the rate
  of the central exponents from the subharmonicity of the partial sums across the axis; tested for n = 5 and n = 7, r = 1, 2). VII.4.7–8 also give finite normal derivatives, strict signs at zero exponents and the density formula VII.(6), checked independently by Claude in #30. Open questions include determinism for odd order (needs a local Borg-Marchenko theorem of order n); point spectrum for independent two-valued cells outside XII.3.1 (VIII.2.2 has a correlated example); integrable decay without exponential decay (D continues across the axis, eigenvalues accumulate only at 0, are simple zeros of D, and the wave operators are complete, for L^1 coefficients, Proposition IV.3.1, 2026-12-18, (iv) by Codex; Proposition IV.3.3, 2026-12-18: 0 is not an eigenvalue under the moments int(|x||q_1| + x^2|p|) < inf on a half-line (sharp by an Euler example), Z finite under the same moments on both half-lines, including n(0) = 0. IV.3.3(ii)–(iii) now gives the sharp resonant lower bound 1/3 and a phase count, and IV.2.6(iv) allows simultaneous prescription of compatible transfers and point spectrum. These extensions await independent review. IV.3.4 (#347) proves the expansion of `log D` and the integrated time delay under moments. Open under L^1 alone are finiteness and the expansion of `log D`);
  the splitting of the pairs of zeros of E_M for fixed coefficients beyond first order (gap lengths. Proposition II.5.4 treats fixed n and small coupling);
  even order; the integrated trace formulas for variable coefficients of odd order `n >= 7` (n = 7 tested on 2026-12-17 for constant
  coefficients and through the expansion of G_H); a discrete analogue (item 18 of the old list in
  `notes/history.md`).

## Moving between computers

- Mac (main): Python `~/Documents/GitHub/math-ai/.venv.nosync/bin/python`, LaTeX through `sh tools/build_pdf.sh`, pages rendered with
  `gs`. Mac mini for parallel runs: see `literature/mac-share.md` (the mini keeps its own `~/Documents/GitHub/.venv.nosync`; rsync excluding `.git`, `.venv`, `literature`).
- Windows: Python `C:\venvs\BaseVenv\Scripts\python.exe` (python-flint 0.9.0 installed), PDFs through `tools\build_pdf.ps1`,
  pages through `tools\page_shots.py`. The working copy is CRLF there.
- Run the scripts in `spectral/checks/` from inside that folder (they import each other); `ruff check` from the root.
- Claude's memory folder is local to each computer; everything else needed is in the repository.
