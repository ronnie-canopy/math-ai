# Green's functions and Jacobi inversion for the Boussinesq hierarchy

Draft paper by Ronnie Dickson, December 2026. Private. On 2026-12-15 the PDFs of both papers were emailed to Lotfi
Hermi for a first opinion; nothing has been posted publicly.

## Reality conjectures of Bernatska and Skrypnyk

[Six-page comment](notes/bernatska-skrypnyk-comment.pdf) · [Source](notes/bernatska-skrypnyk-comment.tex) · [Draft email](notes/bernatska-skrypnyk-email.md) · [Referee record, issue #94](notes/review-ledger.md)

Under the normalization $h_2=0$ in (55), [Proposition 3, pp. 2–3](notes/bernatska-skrypnyk-comment.pdf#page=2) gives the sharp maximum of $3N-1$ compact ovals for every $N\ge1$. [Construction and priority review](notes/h2-sharp.md). The bound forces poles somewhere on each real component of the Jacobian. Theorem 6 separately certifies poles on the specified solution plane of the first example. Proposition 5 treats both translates in journal Conjecture 4 for a maximal real curve in an oval basis.

## Discrete third-order operators

[One diagonal Green function on a trigonal lattice and the number of periodic operators](discrete_1_trigonal_green.pdf) · [LaTeX](discrete_1_trigonal_green.tex) · [Referee notes and open questions](notes/discrete-green-review.md)

The [general count, pp. 8–11](discrete_1_trigonal_green.pdf#page=8), is now in the first discrete note. For fixed period $N$ the draft gives $\binom{2g}{g}$ generic complex answers from one marked diagonal, with $g=\lfloor3(N-1)/2\rfloor$. For $N\ge3$ the neighbouring coefficient $b_1$ separates all the answers. See [the proof guide](notes/discrete-general.md) and [issue #93](notes/review-ledger.md).

In period three one chooses three out of six zeros. The [walk example on p. 5](discrete_1_trigonal_green.pdf#page=5) gives 24 possible rate arrays from returns at zero, 12 from observations at every third site and one if the exit rate at site 1 is also known. [Pages 6–8](discrete_1_trigonal_green.pdf#page=6) treat the two divisors and interpolation. Claude independently reviewed §§1–5 under [#88](notes/review-ledger.md). Priority and independent review of §6 remain open.

[How many moments determine a diagonal Green function for a period-three difference operator?](discrete_2_return_moments.pdf) · [LaTeX](discrete_2_return_moments.tex) · [Checks](spectral/checks/check_discrete_moments.py)

This six-page companion treats finite measurements. For positive period-three walks, nine derivatives at sites 0 and 3, through order four, determine the entire transition kernel on every third site. [Theorem 5.1](discrete_2_return_moments.pdf#page=5) gives uniform stability for individual destinations. With returns alone, [Theorem 2.1](discrete_2_return_moments.pdf#page=3) gives a sharp generic cutoff of ten for monic operators. [An exceptional pair](discrete_2_return_moments.pdf#page=4) first differs at eleven. Independent review requested under [#89](notes/review-ledger.md).

## Spectral recovery at one point

These two technical notes are separate from Papers 0–VII. Both are six pages. For the latest result, start on [page 5 of the second note](recovery_2_finite_gap.pdf#page=5).

| Note | Question |
|---|---|
| [1. Recovery of a spectral curve from a diagonal Green function at one point](recovery_1_spectral_curve.pdf) · [LaTeX](recovery_1_spectral_curve.tex) | Which normalized curve can a single diagonal determine? Includes the even-order transpose ambiguity and a symmetric five-edge example. |
| [2. A sharp cutoff for recovery of five real band edges from the fifth-order Green function](recovery_2_finite_gap.pdf) · [LaTeX](recovery_2_finite_gap.tex) | How many coefficients and additional observations suffice? Theorem 3.2 treats reflection in arbitrary genus. Corollary 3.3 gives a sharp stability estimate for a fixed curve. |

[Earlier independent review](notes/spectral-recovery-review.md) · [New review request #87](notes/review-ledger.md) · [Exact tests](checks/check_recovery_reflection.py)

## Results and open priority questions

The literature search covered the papers listed in `CLAUDE.md` and was not exhaustive. See the individual entries for prior results and open questions.

1. **The Green's function is a differential on the curve** (Theorems 4.1 and 4.4).
   - Each selected sheet contributes `(F_m y + alpha_m) / F_y` to the diagonal Green function of `L_3`, where `F_y` is the derivative in
     `y` of the curve's polynomial.
   - On the smooth curve the sheet differential has one double pole at infinity and vanishes on the two Dirichlet divisors. The Krylov determinants count their projections with multiplicity, even at branch points.
   - A similar statement holds for operators of any order.
2. **Its numerator solves the Jacobi inversion problem** (Theorem 7.2).
   - On a nonsingular curve, `F_m y + alpha_m` is the first of the functions that solve the inversion problem, with
     Kleinian `wp`-functions as coefficients.
   - The inversion polynomials of Buchstaber, Enolskii and Leykin (2000) are the entries (1,3), (1,2) and (2,3) of
     `adj(y - J)`. They built them from the curve alone; here they come from the commuting operator.
   - [Corollary 7.6](bsq_0_green_jacobi_inversion.pdf#page=23) recovers the constant coefficient of the third-order operator from this polynomial and the sum of the projected divisor coordinates, without differentiating the divisor. On one smooth quartic the polynomial alone can give different values of the coefficient. Even with the sum, its spatial derivative is ambiguous. See the [derivation](notes/brezhnev-interpolation.md) and [reading record](notes/reading-program.md). Independent review and priority are open.
   - [Proposition 12.2 and Corollary 12.3](bsq_0_green_jacobi_inversion.pdf#page=50) give all p−1 inversion differentials for a smooth coprime pair and recover the coefficients of L_p with u_(p−1) = 0 from the curve and the first polynomial as a function of x.
   - [Theorem 12.4](bsq_0_green_jacobi_inversion.pdf#page=51) extracts every second logarithmic derivative from two projectors in a fixed sigma normalization. The fourth combination for L₅ is on p. 52. See the [proof guide](notes/row-closure.md).
3. **A nonlinear differential system for the Green's function** (Theorem 5.1).
   - A single sheet contribution `f` and its companion `h` satisfy two scalar equations. For the converse one also needs `q_0 = z` on intervals where `h` vanishes identically. Isolated zeros need no extra condition.
   - The system gives the high-energy expansion by a recursion with no integrations.
   - [Theorem 12.1](bsq_0_green_jacobi_inversion.pdf#page=49) characterizes a single normalized product and p−2 companions by 2p−3 quadratic equations for every order p ≥ 2, including at zeros. No commuting operator is required. Decay still determines which sheets contribute to the Green function.
4. **Proof of Karl Unterkofler's conjecture of 1999** (Theorems 6.1 to 6.3).
   - The expansion in [Unterkofler’s Conjecture 5.6](https://itp.tugraz.at/~karl/pdfs/Habilitation_KU.pdf#page=85) holds for the selected sheet. The resolvent uses decay at the ends to select the sheets. For algebro-geometric potentials the expansion converges.
5. **Real bounded solutions** (Section 10).
   - A real curve with the maximal number `g + 1` of ovals gives real bounded solutions. With fewer ovals, real
     solutions with dense orbits are unbounded.
   - [Theorem 10.7](bsq_0_green_jacobi_inversion.pdf#page=39) tests boundedness of `q_1` on the actual orbit closure, including a single spatial line. For a uniform phase on the full complex Jacobian, the chance of exceeding height H in absolute value decays as 1/H at one point and as 1/√H on a fixed spatial interval. The paper gives both constants and an elliptic example with quadratic growth but no real pole. Independent review and priority are open.
   - Preprint Conjecture 3 of Bernatska and Skrypnyk holds for `g + 1` ovals in the basis of Proposition 10.4.
     On their first example the [new certificate](bsq_0_green_jacobi_inversion.pdf#page=35) gives a pole for every symplectic
     basis with purely imaginary a-periods. It constructs the cycles and checks all eight shifts.
     [Independent review of this extension](notes/review-paper-zero-s10.md) is pending.
   - Zixuan He independently reported failure of preprint Conjecture 3 on a different curve. Zenodo removed record 24962521 on December 18. The draft retains credit. Our proof uses the first curve of Bernatska and Skrypnyk.
   - Journal Conjecture 3 of Bernatska and Skrypnyk concerns a separate counting problem. Section 10 gives 2^(r−1) translates in each direction for r ovals and explains independence of shifts. Boundedness is journal Conjecture 4.
   - An explicit bounded example of genus 3 is computed and drawn.
   - Curves with `g + 1` ovals are given for every `m` by formulas (Proposition 10.2): perturb the rational curve
     `y^3 - 3 z beta gamma y = z beta^3 + z^2 gamma^3`, whose `g` double points are all solitary when `beta` and
     `gamma` come from a Gauss quadrature formula. That such curves exist is known (Harnack, Itenberg and Viro, as
     stated by Mikhalkin and Rullgård, arXiv:math/0010087); the formulas were not found in the literature, which
     was not searched for them beyond that paper.
   - For `m = 3n + 2` the coefficient `s_*` of weight one cannot vanish on such a curve (Proposition 11.1, added
     2026-12-16): with `s_* = 0` there are at most `3n` compact ovals, one fewer than needed. Proof by counting the
     critical points of `T / |S|^(3/2)` and the argument principle for `T / (-S)^(3/2)` off the intervals where
     `S > 0`. `3n` is attained for every `n` (Proposition 11.2, 2026-12-17): Viro's patchworking with Harnack's signs, on a triangulation
     whose only non-unimodular triangle is (0,3), (m,0), (m-1,0), around the missing point (2n+1, 1)
     (`checks/check_patchwork.py`). Question 3 was removed.
   - [Theorem 11.3 and Corollary 11.4](bsq_0_green_jacobi_inversion.pdf#page=44) give a local sign test for the boundary of an amoeba hole and a sharp case of [Nisse's Question 29.1](https://arxiv.org/pdf/2612.06475#page=53). For the triangle with vertices (0,0), (3n+2,0), (0,3), omitting (2n+1,1) leaves at most 3n real ovals mapping onto hole boundaries, even allowing singular curves. Smooth examples attain the bound before depressing the cubic. See the [proof guide and literature comparison](notes/review-oval-bound.md). Independent review and priority remain open.

   - [Lemma 11.5 and Theorem 11.6](bsq_0_green_jacobi_inversion.pdf#page=46) give the sharp total of 3n+1 holes with the same missing coefficient. More generally, with k prescribed omissions we can realize any subset of those k orders by changing the magnitudes of coefficients while fixing all their signs. See the [worked example and review guide](notes/amoeba-orders.md). Krasikov's Example 2.13 already has a hole of missing order. Priority for independent choices is open.

**Explicit forms of known results, not new theorems:**

- Theorem 8.1 writes every flow of the hierarchy with the sigma function: straight lines on the Jacobian, with
  directions and constants that are polynomials in the curve's coefficients. In substance this is Nakayashiki's
  relation between the sigma function and the tau function (arXiv:0904.0846), and for the first flow the Boussinesq
  equation of Buchstaber, Enolskii and Leykin. Added here: the directions and constants for the flows of the 1999
  papers, and the formula for `q_0` when `m = 3n + 2` is not normalized.
- The formulas for `m = 5` (genus 4) and `m = 2` (genus 1). For the cyclic curve with `m = 5` they agree with
  Baldwin, Eilbeck, Gibbons and Ônishi (arXiv:math/0612654).

What was already known is credited in the paper's introduction ("What was known").

## Setting

- The paper continues two 1999 papers by Dickson, Gesztesy and Unterkofler on the Boussinesq hierarchy
  (Math. Nachr. 198, 51–108; Rev. Math. Phys. 11, 823–879, arXiv:solv-int/9809004).
- `L_3` is the third-order operator of the hierarchy, and `P_m` commutes with it, `m = 3n + 1` or `3n + 2`.
- They satisfy `F(L_3, P_m) = 0` for the curve `F(z, y) = y^3 + S_m(z) y - T_m(z) = 0`.
- `J` is the matrix of `P_m` on solutions of `L_3 psi = z psi`, and `F(z, y) = det(y - J)`.

## Files

| File | What it is |
|---|---|
| `bsq_0_green_jacobi_inversion.tex` | The paper (amsart). Needs the two `.png` files beside it. The source of truth. |
| `bsq_0_green_jacobi_inversion.pdf` | Reading copy, current with the `.tex`. Built with LaTeX on the Mac by `sh tools/build_pdf.sh`, with no overfull boxes; 52 pages including the peak estimates of 2026-12-20. |
| `genus3.py` | The real genus-3 example: moves three points on the curve and checks the equations. |
| `figures.py` | Makes both figures (about a minute). |
| `checks/` | One script per group of statements; see below. |
| `lean/` | Lean 4 + Mathlib formalizations (2026-12-18): the double-commutation identities (eq:sharp), the transformation of solutions, and (eq:sharp2) of Part V, and two lemmas of Theorem V.4.3, machine-checked. `lean/README.md` says how to build (`brew install elan-init`, `lake exe cache get`, `lake build`) and what is out of reach. |
| `bsq_1_weyl_trace.tex` to `bsq_5_recovery_nonuniqueness.tex`, `bsq_7_odd_order.tex` | The spectral theory of H = i L_3, in six papers, Parts I to V and VII (see "Spectral papers" below), with their PDFs. Part VII was split off from Part III on 2026-12-19 and received Part III's Section 3 (odd order) the same night. |
| [bsq_6_ballistic_transport.tex](bsq_6_ballistic_transport.tex) | Separate note, 29 pages. For bounded ergodic discrete and continuum Schrödinger operators, and ergodic Jacobi matrices (Section 8), the channel velocities are ±1/(π k′) almost everywhere on the zero Lyapunov set; for Jacobi matrices v ≤ 2 exp(E log a) sin(π k) (Proposition 8.3, the Deift-Simon argument). The ergodic proof adapts VII.4.3. [Theorem 9.1](bsq_6_ballistic_transport.pdf#page=16) gives every reflectionless finite-gap Jacobi matrix a bounded correction to position and a sharp inverse-time rate in operator norm for the averaged current. Claude checked that proof. [Theorem 9.2](bsq_6_ballistic_transport.pdf#page=19) treats every phase in continuous strictly ergodic families with purely absolutely continuous spectrum throughout. Applications include homogeneous reflectionless Jacobi matrices and the subcritical almost Mathieu operator at every irrational frequency. [Review pending](notes/homogeneous-transport.md). [Theorem 9.3](bsq_6_ballistic_transport.pdf#page=22) characterizes the inverse-time rate by finiteness of the gaps in the homogeneous reflectionless class. For Cantor spectrum it also gives divergence of the mean squared position error for a single initial site after phase averaging. [Proof guide](notes/current-rates.md). |
| [Publication review](notes/publication-review.md) | Research priorities and the distinction between the density in moving channels and the full density of states. |
| [Speed bound](notes/speed-envelope.md) | Research draft on the sharp bound from a single potential value in distribution, equality cases and stability. Priority open. |
| `tools/build_pdf.sh` | Build the PDFs with LaTeX (Mac): every paper by default, or the ones named. One PDF per paper, always without the status notes (RD, 2026-12-19); the notes stay in the `.tex` source, read by `tools/ledger.py`. |
| `tools/ledger.py` | Keeps notes/review-ledger.md (one row per numbered result, keyed by label) in step with the papers: reports new, gone, renumbered and changed results; `--update` rewrites the tables, keeps the reviewers' cells, and marks reviews of changed results STALE and of their users CHECK (hashes in notes/ledger-state.json). |
| `tools/deps.py` | Parses the seven papers: results, labels, the checks named in their status notes, and which results each one uses (`python tools/deps.py <label>`, `--most`). |
| `tools/session_start.py` | Run first in every session, by every model: git state, work claimed (notes/in-progress.md), last handoff entry, ledger report and open issues, stale checks. Read-only. |
| `tools/claim.py` | Claims of work in progress between models (notes/in-progress.md): `start <Model> "<work>" --files ...`, `done <id or Model>`; stale after 24 h. |
| `notes/templates.md` | Templates for a check script, a status note, a ledger entry and a handoff entry. |
| `tools/build_pdf.ps1`, `tools/tex2html.py` | Build a PDF through HTML (Windows, no LaTeX). |
| `tools/page_shots.py` | After a Windows build: pictures of the HTML page in slices, each with the number of formulas MathJax could not typeset. The way to look at the pages that changed on Windows. |
| `tools/ps_text.py` | Text of a preprint that exists only as PostScript (used for Grébert, Guillot and Klopp, mp_arc 97-9). |
| `CLAUDE.md` | Notes for a later session with Claude: rules, notation, a short state of the papers, what is new, what is open (shortened on 2026-12-16; the detail is in `notes/`). |
| `notes/history.md` | Every session note up to 2026-12-16, moved word for word from CLAUDE.md: what was proved when, how it was tested, what was read. |
| `notes/literature.md` | What is new and what is known (first paper), and the record of citations checked against their sources on 2026-12-16, with those still unchecked. |
| `notes/numerical-traps.md` | Slips met in the numerics and the tools, to read before writing a check. |
| `.claude/skills/add-result/SKILL.md` | The steps for adding a result to a paper (a project skill for Claude Code). |
| `tools/run_checks.py` | Runs every check script, several at a time, and writes a table of results. Records each run in notes/check-runs.json (status, time, commit, hash of the script and its local imports); `--stale` runs only scripts changed since their last PASS, `--list-stale` lists them. |

Papers by other authors saved in this folder for reference are not in the repository (see `.gitignore`); `literature/web/` holds open-access copies fetched while checking citations.

## Building the PDF

On the Mac, with LaTeX (MacTeX):

```sh
sh tools/build_pdf.sh
```

- It runs `latexmk` in `tools/_build` and copies each PDF beside its source. With no arguments it builds the eight papers, both recovery notes and both discrete notes. To build the discrete notes run `sh tools/build_pdf.sh discrete_1_trigonal_green discrete_2_return_moments`.
- For the technical notes alone, run `sh tools/build_pdf.sh recovery_1_spectral_curve recovery_2_finite_gap`.
- It prints overfull boxes, undefined references and LaTeX warnings. The list should be empty.

On Windows, without LaTeX, `pwsh -NoProfile -File tools\build_pdf.ps1` makes a PDF through HTML and MathJax with
headless Edge instead. Its converter, `tools/tex2html.py`, lists uncited references and any LaTeX command it did not
understand. Both lists should be empty. For a spectral paper add its name:
`pwsh -NoProfile -File tools\build_pdf.ps1 bsq_1_weyl_trace` (or `_ii` to `_v`).

To look at the result on Windows, photograph the HTML page in slices of 1250 pixels:
`C:\venvs\BaseVenv\Scripts\python.exe tools\page_shots.py bsq_1_weyl_trace 4 6` writes
`tools\_build\shots\bsq_1_weyl_trace_4.png` to `..._6.png`. Each picture shows "MathJax errors: N" in its
top right corner; N should be 0.

## Checks

The scripts need Python 3.12 or later with numpy, scipy, sympy, mpmath and matplotlib; the two certified checks also
need python-flint (0.9 or later, for `acb_mat.theta`). The versions used are fixed in `pyproject.toml` and `uv.lock`, so with
[uv](https://docs.astral.sh/uv/) installed, from the repository root:

```
uv sync                                       # makes .venv with the locked versions
uv run python tools/run_checks.py --skip-slow # all checks but the six slow ones
cd spectral/checks && uv run python lax3.py   # one script, from its own folder
```

`uv sync --no-dev` leaves out ruff and pypdf, which only the writing of the papers needs. On a Mac whose Documents folder
is in iCloud, keep the environment out of iCloud: `export UV_PROJECT_ENVIRONMENT=.venv.nosync` before `uv sync` (iCloud
skips names ending in `.nosync`). Do not point `UV_PROJECT_ENVIRONMENT` at a shared environment: `uv sync` removes the
packages that the lock file does not list. Without uv, `pip install numpy scipy sympy mpmath python-flint matplotlib` in any
Python 3.12 environment also works. Run the checks from inside their folder.

`python tools/run_checks.py` runs every `check_*.py` of `checks/` and `spectral/checks/`, each in its own folder, several at a
time (`--jobs`, default 3), and writes a table of PASS/FAIL and times to `tools/_build/checks.txt`. `--skip-slow` leaves out the six
scripts that take more than a quarter of an hour; words after the options select scripts by name. On 2026-12-16 all 54 other scripts
passed (about 25 minutes with four jobs).

| Script | Statement checked | How |
|---|---|---|
| `check_theorem31.py` | Theorem 3.1, including the corrected matrix, its commutator defect, minors and determinant against DGU (2.24) | symbolic |
| `check1.py`, `check2.py` | S_m, T_m and the Wronskian formulas for low m; signs for zero potentials | symbolic |
| `check_green_m2.py` | Theorem 4.1 for m = 2 | direct numerical resolvent |
| `check_singular.py` | Proposition 4.5: Theorem 4.4 on singular curves (nodes of solitons, cusps of rational solutions) | exact over Q(sqrt(-3)): operators made by dressing, expanded in Taylor series at a generic point; [adj(y-J)]_13 from psi psi^* against the same entry from P_m, det(y-J) = F, the orders of dz/F_y and of Omega at the singular preimages; one and two solitons, rational operators, m = 2, 4, 5; the closed form for the cusp y^3 = z^2; the nodal Lame limit symbolically. 7 s |
| [check_green_divisors.py](checks/check_green_divisors.py) | Paper 0, 4.3–5 and 5.1 | Exact ramification orders for sizes 2–6, two zeros in a fibre, two nodes, normalized pairs with zeros and a spurious pair, 0.3 s |
| `check_nonlinear.py` | Theorem 5.1 (first part), Theorem 5.5 of Unterkofler's Habilitationsschrift, the recursion for j ≤ 3 | symbolic |
| `check_rest.py` | Proposition 4.3 for p ≤ 5, the m = 4 relations, Theorem 6.3 for a potential with no curve | exact and numerical |
| `check_tau.py` | Theorem 7.1 | symbolic |
| `check_sigma.py` | Theorem 7.2 for m = 4 and m = 5 | exact rational arithmetic |
| `check_nonspecial.py` | The lemma in the proof of Theorem 7.2 (the Dirichlet divisor D(x) is nonspecial, so sigma(u(x)) != 0): for random jets at one point, m = 4, 5, the Krylov determinant has degree g, one root y over each of its zeros kills the first row of adj(y - J), chi_j = a_{j+1,3}/a_{13} ~ zeta^j at P_infinity, and det(phi_k(P_i)) != 0 (smallest normalized 1.9e-4 over 40 trials) | 40 digits (mpmath), 3 s |
| `check_intuition.py` | The remarks headed "Why" in the first paper: adj(y - J) = y^2 + yJ + J^2 + S (p = 3), y + J (p = 2), off-diagonal degree p - 2 (p = 4); the free projector entry 1/(p zeta^(p-1)) = d zeta/dz (p = 2..8); a trace-one projector satisfies M^2 = M/3 + 2/9, and a Jordan block with the same S, T does not; constant coefficients: a_{3j} = 0 to order 30, f(zeta) + f(w zeta) + f(w^2 zeta) = 0, only odd powers for p = 2. Mixing the free solutions doubles the Wronskian quotient at zero | exact (sympy; roots of unity modulo the cyclotomic polynomial), 40 s |
| `check_hierarchy.py` | Theorem 8.1 for m = 2, 4, 5, 7, 8, including a nonzero mixed coefficient for m = 2, 5 and the m = 5 relations | exact rational arithmetic |
| `check_ivp_collision.py` | Theorem 8.2(i) at a double point of the initial divisor on a smooth genus-three curve, including both flow equations and the adjugate row | exact rational arithmetic |
| [check_theta_peaks.py](checks/check_theta_peaks.py) | [10.7](bsq_0_green_jacobi_inversion.pdf#page=39), theta poles and maxima | Elliptic tail constants, repeated periods, two irrational rotations and genus-three curvature from a circle mean, 1.4 s |
| [check_real_translates.py](checks/check_real_translates.py) | Section 10, counting real and imaginary translates | Both printed period examples and all 1,098 symmetric binary matrices through genus four, 0.05 s |
| `check_reality.py` | Theorem 10.3(ii) and Conjecture 3 of Bernatska and Skrypnyk (arXiv:2507.19179), on the two curves in that paper | numerical, from the periods printed there (about 2 minutes) |
| `check_conjecture3.py` | The counterexample to Conjecture 3 of Bernatska and Skrypnyk | numerical, all periods computed from the curve |
| `check_conjecture3_certified.py` | Section 10, explicit cycles and poles for all bases with imaginary a-periods | Exact intersection matrix, Arb continuation, periods, conjugation and fourteen circle windings, about 4.5 min |
| `check_conjecture3_independent.py` | Independent floating-point recomputation (Claude, #33) of the counterexample after Proposition 10.4: own root continuation, quadrature and theta sum; omega imaginary, tau symmetric with Im tau > 0 and equal to the printed tau to 5e-6, all fourteen windings and nearby zeros. Does not recompute the intersection matrix. | 160 s |
| `check_h2_sharp.py` | [Comment, Proposition 3](notes/bernatska-skrypnyk-comment.pdf#page=3). Joint isolation of discriminant and constant-term roots, squarefreeness and the sharp counts 2, 5, 8, 11, 14, 17, 20, 23 for N = 1 through 8. Two additional quartics and a degree-seven example. | exact, 1 s |
| `check_bs_lax.py` | [Skrypnyk reading notes](notes/skrypnyk-reading.md), journal (45), (57), (69), (70). Checks the adjugate and the sign of the eliminant, differentiates along both Lax flows and reproduces two discrepancies on a smooth genus-three example. PASS refers to the comparison. | exact, SymPy |
| `check_bs_comment.py` | [Comment for Bernatska and Skrypnyk](notes/bernatska-skrypnyk-comment.pdf): oval counts of their two curves and of the example (r = 1, 2, 4), the degree of W and the bound of Proposition 3 (h_2 = 0 gives at most 3N - 1 compact ovals), a separate Sturm and sign check of the earlier h_2 = 0 quartic, a random search, and the rank count in their (80) | exact except the search, 15 s |
| `check_nsheet_reality.py` | [Comment for Bernatska and Skrypnyk](notes/bernatska-skrypnyk-comment.pdf), Section 4 (n sheets): for n = 2 a genus-two curve with real branch points has purely imaginary tau and exactly one zero-free real translate (Bernatska, J. Geom. Phys. 206 (2024), Proposition 2); the theta sign test of Remark 7 for random Y in genera 2–4, and imaginary arguments in Proposition 5 against Jacobi theta and a Poisson sum | numerical, 17 s |
| `check_m_curves.py` | Proposition 10.2: real curves with g + 1 ovals for every m, from the rational curve z = s^3, y = s beta(z) + s^2 gamma(z) with g solitary points. Part (i) (prescribed positive roots force the other n roots to be real and negative) for all m <= 20 and two sets of roots; part (ii) for m = 4, 5, 7, 8, 10, 11 with eps = 1/100 | exact: root counts by Sturm sequences, nonsingularity by resultants, oval count by Sturm sequences on the discriminant. Also the exact bound eps_0 after the proof (the smallest positive root of a resultant in eps; for 0 < eps < eps_0 the conclusion holds) for each m, and for m = 4, 5 the exact oval counts just below and above eps_0, which show that it is sharp there. No search: about 5 seconds in all. Other m as arguments: m = 13, 14, 16 were certified on 2026-12-15 in 27 s, 45 s and 197 s, and m = 17, 19, 20 on 2026-12-17 on the Mac mini in 90 s, 212 s and 454 s (eps = 1e-10, 1e-12, 1e-14; eps_0 = 2.6e20, 3.4e25, 6.2e26); `--full` prints S and T |
| `check_j_symmetry.py` | The remark after Theorem 3.1: tr J = 0 fixes H in (7); J_12 = G - F_x/2, J_23 = G + F_x/2; the Lagrange form B is conserved between L_3 psi = z psi and L_3^t chi = z chi; B J(F, G) + Jhat(-F, G)^T B = -E_1 e_1 e_1^T (and no other signs) | exact, sympy, arbitrary F, G, q_0, q_1; 1 second |
| `check_sstar_explicit.py` | Paper 0, remark after Proposition 11.2: Proposition 11.2 from Proposition 10.2. The (3, 3n+1) curves of 10.2 (t_k = k, eps = 1/100) have deg S = 2n; adding eta z^(3n+2) (eta = 10^-6, 10^-14, 10^-22) gives curves with m = 3n + 2, s_* = 0, nonsingular and with exactly 3n compact ovals for m = 5, 8, 11; the displayed m = 5 example | exact (sympy): resultants for nonsingularity, three independent oval counters (check_m_curves.py, check_h2_sharp.py and a bisection counter); about 160 seconds |
| `check_s_star_zero.py` | Proposition 11.1 (no curve with g + 1 ovals and s_* = 0 when m = 3n + 2, n >= 1): the double root 3T/(2S) and the derivatives through W = 2T'S - 3TS' (n <= 4); the count of zeros of f - c from the argument principle, against the roots of T^2 - c^2 (-S)^3 for 120 random cases (n <= 3); an m = 5 curve with two compact ovals; a random search (10^5 curves each for m = 5, 8) finds at most 2 and 3 compact ovals; part E: curves with 3n compact ovals for m = 5 and m = 8 (found by `search_s_star_zero.py`; no longer printed in the paper, which now gives exact examples, see `check_sstar_explicit.py`); part F: n >= 1 is needed, since for m = 2 the curve y^3 - 3y = z^2 (s_* = 0) is nonsingular with one compact oval | exact for the identities and the example (sympy, Sturm sequences); 40 digits for the zero count; about 40 seconds |
| `check_patchwork.py` | Proposition 11.2 (3n compact ovals with s_* = 0 for every m = 3n + 2, by Viro's patchworking): A. for n <= 10, the lift (i^2 + j^2 + ij, and h(C) with h(D) + h(C) + h(E) divisible by 3) gives a regular triangulation (every other point strictly above each lower face) consisting of the triangle DCE and unimodular triangles, and Harnack's signs isolate all 3n interior vertices; B. n = 1: the normalized b_t is nonsingular with exactly 3 finite ovals for t = 1/8, 1/10, 1/20. The default run also checks area coverage and 6 finite ovals for n = 2 at t = 1/8, 1/12, 1/20 | Exact fractions and sign brackets with FLINT suggestions, about 15 seconds |
| `check_amoeba.py` | Paper 0, 11.3–11.4. Exact phase, Hessian, dominance and edge estimates at 165 vertices for n = 1–10 and t = 2^(-128). All 970 single-neighbour flips break the sign test. Includes the circuit of Nisse 26.1 and a singular quintic under two perturbations. | Rational inequalities, lattice determinants and exact root counts, 6.5 s |
| [check_spectral_recovery.py](checks/check_spectral_recovery.py) | [Separate research note](recovery_1_spectral_curve.pdf), outside the eight papers | Exact quintic examples distinguishing exponents 14 and 16, directed chords in orders 4, 6 and 8, quartic quotient and pole bounds, 1.4 s |
| [check_recovery_extension_independent.py](checks/check_recovery_extension_independent.py) | [Companion note on five real edges](recovery_2_finite_gap.pdf), Claude's independent check (#85) | T_n formula by direct reversion, the elimination solved whole by Gröbner basis, the sharp pair by series reversion of R(y) = r^-5 (difference at H_12 = t^28), algebra of Theorem 3.1, 41 s |
| [check_spectral_recovery_independent.py](checks/check_spectral_recovery_independent.py) | The same note, Claude's independent check ([review](notes/spectral-recovery-review.md)) | Sheet formula F/R' against eigenprojectors of the fifth-order KdV operator on jets, H_0..H_6 by Newton iteration, the sharp and interior pairs exactly, monodromy groups D_5 and S_5 by root tracking, 75 s |
| [check_discrete_scope.py](spectral/checks/check_discrete_scope.py) | [Discrete analogue](notes/discrete-analogue.md), Sections 1–2 | Periodic scalar self-adjoint split k : k and zero signed crossing count; trigonal operator, periodic Green's function against the Bloch integral; walk C(n) diag(S^2, S^-1): flux 1, one or three unimodular multipliers, crossings against the winding of det, 1 s |
| [check_discrete_green.py](spectral/checks/check_discrete_green.py) | [Discrete analogue](notes/discrete-analogue.md), Section 4: Green's function of the trigonal difference operator | Local stationary equations on 44 sites; G(n,n) = -adj(y - J)_21/F_y against the Neumann series; genus 3; zeros of the numerator split 3 + 3 into D(n) and D*(n+1); sum over sheets zero, residues ±1, 2.5 s |
| [check_discrete_inverse_independent.py](spectral/checks/check_discrete_inverse_independent.py) | [discrete_1_trigonal_green.pdf](discrete_1_trigonal_green.pdf), Theorems 1.1 and 4.1, Claude's independent check (#88) | Groebner count 20 of same curve and minor, eliminant degree 20 square-free, 20 real, 12 positive, reflected transpose pairing; two sheets 2^g in periods 2–4; the 24 walks from their generators, 6 s |
| [check_discrete_general.py](spectral/checks/check_discrete_general.py) | [Discrete note, §6](discrete_1_trigonal_green.pdf#page=8), even ends and general count | Exact reconstructions in periods 2–5, same curve and minor, complementary pairs and neighbouring coefficients, 0.5 s |
| [check_discrete_counts.py](spectral/checks/check_discrete_counts.py) | [Discrete analogue](notes/discrete-analogue.md), Section 5: C(2g, g) operators per diagonal germ | Period 2 by Groebner (2), period 4 by monodromy (70); `--period5` gives 924 (40 min), 90 s |
| [check_discrete_moments_independent.py](spectral/checks/check_discrete_moments_independent.py) | [discrete_2_return_moments.pdf](discrete_2_return_moments.pdf), Theorems 1.1, 2.1, Propositions 3.1, 4.1, Claude's independent check (#89) | Bloch identities; nine moments solved by Groebner in the invariants (two tuples, m_10 and m_11 gaps); 20 real preimages, 12 positive, 48 walks per moment list; unique nine-derivative recovery for three walks, ranks 9 and 7; branch values of 4.1, 30 s |
| [check_compact_weyl_independent.py](spectral/checks/check_compact_weyl_independent.py) | [Compact Weyl data](notes/compact-weyl.md), Claude's independent check (#90) | Free window q = p = 0 at 50 digits (sign of −2ν/g), exact tail cancellation, measurement preserved at four energies for a real and a nonreal seed with its own cutoff and the plain equation, about 10 min (slow) |
| [check_qp_coexistence.py](spectral/checks/check_qp_coexistence.py) | [Quasi-periodic coexistence](notes/qp-coexistence.md) | Weyl lines B-null; Schrödinger control has coinciding lines; two-frequency H has a converged positive near miss 1.6e−3, about 5 min |
| [check_discrete_green_independent.py](spectral/checks/check_discrete_green_independent.py) | [Discrete note](discrete_1_trigonal_green.pdf), Theorems 2.1, 5.1 and interpolation | Gaussian rational periods 3 and 5. Bloch minors against transfers and finite sections, degree 3 + 3 and 6 + 6, interpolation rank, 20 reconstructions modulo 257 and the even-period exception, 1.8 s |
| [check_discrete_twenty.py](spectral/checks/check_discrete_twenty.py) | [Discrete note](discrete_1_trigonal_green.pdf), Theorems 1.1 and 4.1 | All 20 splits modulo 1229, 12 positive by rational intervals, numerical return moments and drift for 24 walks, visible transitions on a ring for 12, 1 s |
| [check_discrete_moments.py](spectral/checks/check_discrete_moments.py) | [Discrete note 2](discrete_2_return_moments.pdf), Theorems 1.1, 2.1, 5.1 and Propositions 3.1, 4.1 | Exact paths versus cell powers through order 11, recovery and ranks, sign brackets, exceptional gap and resultant degrees. Numerical contraction and ring checks. The dimension, stability and uniform cutoff arguments are analytic. About 2 s |
| [check_recovery_extension.py](checks/check_recovery_extension.py) | [Five real edges](recovery_2_finite_gap.pdf), separate note, Theorems 1.1 and 3.1 | Exact cutoff 28, two interior examples, symbolic fifth-order projector for four sign choices, resultant degrees and derivative recovery in genera 1–5, 3.1 s |
| [check_recovery_reflection.py](checks/check_recovery_reflection.py) | [Recovery up to reflection](recovery_2_finite_gap.pdf#page=5), Theorem 3.2 and Corollary 3.3, outside the eight papers | Exact oval derivatives and series reversion for genera 1–6. Tests the sharp last exponent 4g, endpoint signs and square-root loss on a fixed quintic, 1.3 s |
| [check_higher_sheets.py](checks/check_higher_sheets.py) | [Orders four and five](notes/higher-sheets.md), recovery from the physical diagonal | Exact quintic reconstruction through exponent 76, two real gap examples, quartic transpose ambiguity, cyclic sums and flux obstruction through order 16, about 1 s |
| [check_green_field.py](checks/check_green_field.py) | [Three sheets](notes/three-sheets.md), the self-adjoint obstruction to cyclic symmetry and finite recovery of the Green cubic | 2,046 phase patterns, exact real root count, discriminant identity and rational reconstruction from seven truncated series, 1.3 s |
| `check_amoeba_orders.py` | Paper 0, 11.5–11.6. The missing order of the pentagon, three torus witnesses, 124 choices of lower faces, smooth optimal examples for n = 1–10, and Krasikov 2.13. | Rational inequalities, integer lifts, discriminants modulo 1009 and Arb for Krasikov, 6.9 s |
| `check_amoeba_independent.py` | Independent floating-point test (Claude, #34/#35) of the conclusions of 11.3–11.5, own lift: Lemma 11.5 on a 3000^2 torus grid (distance of p/u from [0, inf) equals b e^2), its three witnesses and the rectangle bounds; for b_t of 10.7, n = 1, 2, t = 1/10, slices of the amoeba give exactly the 3n interior vertices as orders of holes (X absent) and every sampled gap end is attained at phase 0 by a real root of the predicted sign | floating point, 65536 phases, Newton-polished roots; false gaps near balanced edge terms filtered by refinement and persistence; about 3 minutes |
| `search_s_star_zero.py` | Search, not a check: curves with s_* = 0, m = 3n + 2, and 3n solitary real double points (the linear equations F = F_y = F_z = 0 in the coefficients, solved by variable projection over the y_i for random z_i), whose perturbations have 3n compact ovals. `python search_s_star_zero.py <n> <samples> <seed> <workers>` | floating point; hits certified exactly in check_s_star_zero.py part E. n = 1: 12 of 300 samples, 7 s; n = 2: 4 of 300, 14 s on 4 cores |
| `check_beta_misprint.py` | The integrating factor beta after Theorem 3.1: the beta printed in Math. Nachr. 198 (1999) after (5.15) does not make the combination for T an exact derivative; the full beta does | symbolic (Euler operator) |
| `check_anyp.py` | Proposition 7.3 for p = 4, m = 5 (genus 6), excluding the sigma normalization | exact rational arithmetic for the operators, the curve and the shape of the entry (1,4); 50 digits for the divisor and its motion |
| `check_higher_order.py` | Proposition 7.4: the row recursion of adj(y - J), the (r, f) system and the coefficients of L_p from the Green's differential | exact: formal series for p = 3, 4, 5 against residues of fractional powers; rational operators L_p T = T d^p (p = 4, 5, 6); the genus-6 pair of `check_anyp.py` modulo F and at P_infinity to zeta^-5; 75 s |
| [check_row_closure.py](checks/check_row_closure.py) | Paper 0, 12.1–3, normalized products, inversion and recovery | Exact second-order reduction, free zeros and nonconstant jets through p=8, three polar parts and first regular coefficients on (4,5), formal recovery through p=5. 47.4 s |
| [check_row_kernel.py](checks/check_row_kernel.py) | Paper 0, 12.4, determinant and two-point extraction | Free cases p=2,3,4,5,7 exact. Smooth elliptic example, determinants and cycles through N=5 and sampled coefficients through s=9 at 75 digits. 0.7 s |
| [check_row_five.py](checks/check_row_five.py) | Paper 0, 12.4, fourth combination for L₅ | Arbitrary formal jets through weight three, rational dressing for the matrix derivative through s=12. Exact, 3.9 s |
| [check_inversion_fibres.py](checks/check_inversion_fibres.py) | [Paper 0, 7.5](bsq_0_green_jacobi_inversion.pdf#page=22), excess common zeros | Exact local expansions and evaluation ranks for p = 2 through 5, including confluence and ramification | 3.1 s |
| [check_brezhnev.py](checks/check_brezhnev.py) | [Paper 0, 7.6](bsq_0_green_jacobi_inversion.pdf#page=23), trace recovery | Exact coefficients for six orders, a rational example and three smooth quartics including divisors with the same inversion polynomial and different spatial derivatives | 2.8 s |
| `check_npoint.py` | The remark after Theorem 7.2: the N-point functions of the projector adj(y - J)/F_y (Dubrovin, Main Theorem; Zhou, Theorem 1) in genus one, against -wp_{1..1} du^N | exact, modulo F at each point, p = 2 (KdV) and p = 3 (m = 2), N = 2, 3, 4; 20 s |
| `check_matveev_smirnov.py` | The application of Theorem 10.3 to the curve of Matveev and Smirnov (1987); since 2026-12-18 also that the ratio of the two oval periods is not constant (affine invariance, and its lam^(-1/2) growth with the Beta-function limits) | symbolic and numerical, 1 s |

Limits of these checks

- The [proof review for Sections 2, 3, 7 and 8](notes/review-paper-zero-sigma.md) explains the local collision test.
  The global existence and uniqueness assertions of Theorem 8.2(i) and the torus assertion in Proposition 10.5
  rest on their proofs. Section 10 gives six certified examples of transverse zeros as in Theorem 8.2(ii).
- Section 7 derives the required inversion rows by residues, following Bernatska and Leykin (arXiv:2212.14492).
  `check_anyp.py` does not compare the result with independent sigma-function evaluations.
- Section 12 has no independent proof review yet. The exact tests use the first inversion polynomial in genus six. They do not evaluate higher-genus sigma functions. The analytic converse, determinant identity for general curves, period normalizations and dimension bound rest on the proofs. The elliptic Fourier test samples finitely many points.
- The comparisons with other papers' formulas were made by hand: Baldwin, Eilbeck, Gibbons and Ônishi
  (arXiv:math/0612654) for m = 5, and Buchstaber, Enolskii and Leykin (Funct. Anal. Appl. 34, 2000) for the three
  inversion polynomials and the Boussinesq equation.

## Before this goes to anyone

- Fritz Gesztesy and Karl Unterkofler should read it. Karl's 1999 conjecture and formula are central to it.
- Before any correspondence with Julia Bernatska and Taras Skrypnyk, see the [Section 10 report](notes/review-paper-zero-s10.md).
  The counterexample now uses an explicit basis. The printed values serve only as a comparison.
- The full list of open points is in `CLAUDE.md`.

## Spectral papers (drafts): spectral theory of H = i L_3, in five parts

On 2026-12-17 the two parts of the spectral theory (Part I, 76 pages; Part II, 55 pages) were split into five papers of
27 to 30 pages, at RD's request ("some of these documents are very long now. Split into more papers?", and "if
splitting, first review content for appropriate material ordering and grouping"), after the three-point trace formula
was finished. The split was done by a script from the text of commit e52cfa6; statements, proofs and status notes are
unchanged, except: Lemma 6.1 of Part I (the coefficients d_6, d_7, d_8, used in Sections 4 and 6 and in Part II)
moved before the higher trace formulas, where it is Lemma I.4.6; subsections that became sections have new headings;
"this subsection" became "this section" twice; each paper has a new abstract and introduction, made from the old ones,
with a paragraph on the series; each bibliography lists only what its paper cites.

- Part I, `bsq_1_weyl_trace.tex`: Weyl theory, the xi-function and trace formulas. Section 2 the self-adjoint case;
  3 the free operator; 4 the xi-function, trace formulas and the spectrum at high energy; 5 the absolutely continuous
  spectrum from the Weyl solutions (Theorem I.5.1, the old Theorem I.2.6, which uses Theorem I.4.5). The theorems of Borg type are now Part V, Section 5.
- Part II, `bsq_2_floquet_three_point.tex`: finite-gap and periodic coefficients. Section 2 periodic coefficients, genus
  one, a commuting operator, convergence, the spectral resolution; 3 the three sheets; 4 averages over a period;
  5 three-point eigenvalues, their asymptotics and trace formulas, and [high-energy splitting for fixed integrable coefficients](bsq_2_floquet_three_point.pdf#page=34).
  [Proposition II.5.5](notes/review-ramifications.md) distinguishes the coefficient in (1.15) from the one at the end of its proof in both the preprint and the journal article. Independent proof review remains open. Section 6 covers the non-self-adjoint case (its proof uses Proposition II.4.1).
- Part III, `bsq_3_ergodic_density_of_states.tex`: ergodic coefficients of order three and the density of states. Section 2 ergodic
  coefficients (Thouless formula, Kotani theory, the chiral channel); 3 smooth random cells and zero energy; 4 bounds and
  singularities of the density of states. Its old Sections 3 and 4 are in Part VII since 2026-12-19.
  Theorem III.3.1 gives pure absolute continuity for smooth independent cells, m >= 1 linearly independent profile
  pairs per cell, whose parameter law dominates a multiple of a measure bounded by a product of theta-Hoelder laws,
  theta > 1/2 (one uniform or one middle-thirds Cantor amplitude per cell suffices).
  At each fixed energy with positive exponent Theorem III.2.5 identifies both boundary lines in order.
  Almost surely the diagonal Green function and the local masses of shrinking intervals have expansions
  to every finite order there. The exceptional set of samples can depend on the energy.
  For every odd order $n\ge3$, VII.2.2 gives a strictly positive real analytic local density throughout
  $|\lambda|>C_nM^n$. VII.2.3 allows differentiation of the expansion to every fixed order.
  [VII.2.5](bsq_7_odd_order.pdf#page=11) gives pure absolute continuity for every phase of a sufficiently small
  analytic quasi-periodic perturbation of a smooth periodic background under a Diophantine condition.
  Claude independently checked the [real-torus estimate](notes/reading-pass-three.md) in #72. Priority remains open.
  For $p=0$ and one nonnegative profile in $q_1$, Theorems III.3.2–3 assume a compactly supported bounded amplitude density.
  If some finite product of supported second-order transfers is elliptic, the Green magnitude at zero has an inverse square root
  tail, $\nu((-h,h))\sim 2K\sqrt h$ with $K>0$, and the harmonic mean speed is asymptotic to $\sqrt h/(2\pi K)$.
  Otherwise all Green moments at zero are finite and the interval mass is asymptotically linear with positive coefficient.
  For nonpositive $q_1$, [III.4.1](bsq_3_ergodic_density_of_states.pdf#page=24) gives a cube-root bound on the density of states measure.
  Smooth ergodic examples with positive Lyapunov exponent everywhere attain mass of order $h^{1/3}/\log(1/h)$
  at prescribed energies. The set where the averaged density fails to be locally essentially bounded
  can be any nonempty compact set. See the [construction](notes/plateau-dos.md).
  [III.4.2–3](bsq_3_ergodic_density_of_states.pdf#page=26) distinguish this from actual divergence at a point.
  The density belongs to weak $L^{3/2}$ and its exceptional set for differentiation has Hausdorff dimension
  at most $2/3$. A [Cantor example](notes/plateau-kernel.md) attains this dimension.
  [III.4.4–5](bsq_3_ergodic_density_of_states.pdf#page=29) give an $A_1$ bound and a density at every energy,
  possibly infinite. The [sets of infinite density](notes/dos-capacity.md) are precisely the bounded
  $G_\delta$ sets polar for $|x-y|^{-2/3}$.
  [III.4.6–7](bsq_3_ergodic_density_of_states.pdf#page=31) extend the density estimates to nonnegative velocity form.
  [III.4.8](bsq_3_ergodic_density_of_states.pdf#page=33) classifies [both singular sets together](notes/dos-endpoint.md).
  The density can be finite everywhere and fail every finite Lorentz refinement near zero.
  See the [reading guide](notes/part-iii-guide.md) for the fifth-order example and proof outline.
- Part IV, `bsq_4_scattering_embedded.tex`: coefficients that decay. Section 2 compact support and embedded eigenvalues;
  3 coefficients that decay; 4 the number of eigenvalues, and sum rules.
  [IV.4.1, pp. 26–30](bsq_4_scattering_embedded.pdf#page=26) now gives $N\le 2+5.15aM$.
  Near each nonzero energy choose a sufficiently small fixed interval $J$. Any $N$ points in it spaced
  at least $|J|/(2N)$ apart can be prescribed as the full point spectrum with $aM\le C_J N$.
  The [new proof](notes/review-part-iv.md) awaits a second reader. Priority remains open.
- Part V, `bsq_5_recovery_nonuniqueness.tex`: the xi-function at one point (Section 2), double commutation and solitons (3), observation sets, hidden eigenvalues and a sum rule (4), theorems of Borg type and the local Borg-Marchenko theorem (5, formerly I.6).
  [V.2.5–6](bsq_5_recovery_nonuniqueness.pdf#page=13) give generic recovery on each fixed smooth curve by any prescribed nonzero
  linear combination of the two slopes. [V.2.7](bsq_5_recovery_nonuniqueness.pdf#page=17) gives a genus-four loop where every continuous
  real scalar fails somewhere. See the [comparison of inverse data](notes/slope-priority.md).
  [V.2.8](bsq_5_recovery_nonuniqueness.pdf#page=18) counts the ambiguity after one spatial derivative of the diagonal Green function. The second preserves it and the third removes it.
  [V.2.9](bsq_5_recovery_nonuniqueness.pdf#page=21) gives a sharp cutoff in ordinary coefficient derivatives for the same smooth classes. [V.2.10](bsq_5_recovery_nonuniqueness.pdf#page=22) gives examples with arbitrarily many exceptional energies. [Review guide](notes/universal-recovery.md).
  Theorem V.4.1 gives separation of finite lists and simultaneous nonuniqueness at two prescribed sites
  among arbitrary smooth bounded pairs. Theorem V.4.2 characterizes sets on which an eigenvalue
  can be invisible as precisely the uniformly separated sets.
  [V.4.5](bsq_5_recovery_nonuniqueness.pdf#page=43) gives the energy distribution of the one state removed from the propagating modes by a real periodic-background insertion.
- Part VII, `bsq_7_odd_order.tex` (split off from Part III on 2026-12-19): operators of odd order. Section 2 bounded smooth
  coefficients (formerly III.3); 3 ergodic multiplicity; 4 density, flux and velocity; 5 one channel at third order; 6 slopes and speeds. [Theorem VII.3.8](bsq_7_odd_order.pdf#page=23) counts the channels and Corollary VII.3.9 identifies their initial data.
  The [new extension of VII.3.7–8](notes/review-multiplicity.md) gives the normal slopes of the exponents and a density formula with a nonnegative correction. Claude checked this extension under #30.
  Theorem VII.4.1 recovers the spectral weights from flux and spatial means at real energy.
  Corollary VII.4.2 gives the Green function on the scale of the reciprocal imaginary part of the energy.
  [Theorem VII.4.3](bsq_7_odd_order.pdf#page=30) identifies the velocity of each absolutely continuous channel.
  Its exact domain is $W^{n-1,2}$ on the absolutely continuous subspace. The averaged current converges there.
  The strong position limit also requires $xf$ in $L^2$. The [proof on p. 32](bsq_7_odd_order.pdf#page=32)
  gives a high-energy estimate with sharp remainder.
  Corollary VII.5.1 identifies the density of states from
  the channel speeds for the cells of Theorem III.3.1 and on the three-channel set in general.
  [Theorem VII.5.2](bsq_7_odd_order.pdf#page=35) gives an ergodic counterexample to equality in general.
  Embedded eigenvalues contribute an extra $w(E)/L$ to the one-channel density, for any bounded probability
  density on $[1,2]$ and sufficiently large spacing $L$. [Corollary VII.5.3](bsq_7_odd_order.pdf#page=38)
  evaluates the Lyapunov exponent and bounds it below by $\sqrt3 |E|^{1/3}/4$. See [the construction and review questions](notes/one-channel-density.md).
  [Theorem VII.5.4](bsq_7_odd_order.pdf#page=39) realizes a probability law on $[1,2]$ up to scale as the
  averaged singular part precisely when its logarithmic potential is bounded. [Corollary VII.5.5](bsq_7_odd_order.pdf#page=40)
  prescribes any countable union of closed nowhere dense sets there as the discontinuity set of the Lyapunov exponent,
  with absolutely continuous density of states measure and one moving channel almost everywhere.
  [Theorem VII.5.6](bsq_7_odd_order.pdf#page=41) recovers the averaged embedded mass from the largest exponent and reciprocal speed from the middle slope in these families.
  [Proposition VII.5.7](bsq_7_odd_order.pdf#page=43) bounds the mass of two nearly degenerate states on one interval. Two solitons attain the logarithmic length scale.
  [Theorem VII.5.8](bsq_7_odd_order.pdf#page=44) gives smooth limit-periodic examples. For the uniform law on $[1,2]$ and spacing 160 the localized states contribute an extra $1/160$ to the averaged density throughout this interval, almost everywhere.
  [Corollary VII.5.9](bsq_7_odd_order.pdf#page=45) decomposes every sample of all three constructions into a free cubic channel and exactly the listed embedded eigenvalues. See [the research notes](notes/bsq-research-bridges.md).
  [Theorem VII.5.10](bsq_7_odd_order.pdf#page=47) constructs smooth two-frequency quasiperiodic coefficients with exponentially localized states dense in a prescribed interval inside the absolutely continuous spectrum, at every phase. The selected atoms give a positive lower bound on the density missed by the moving channel after averaging. [Proof guide and review questions](notes/qp-operator.md). Independent review and priority remain open.
  [VII.6.1](bsq_7_odd_order.pdf#page=52) gives a sharp bound for general odd order. See [the proof guide and review questions](notes/normal-slopes.md).
  [VII.6.2](bsq_7_odd_order.pdf#page=53) gives equality in the upper bound when the sample singular part is pure point with exponentially decaying eigenfunctions. The full density can still exceed the moving contribution. See [the independent review questions](notes/insertion-sum.md).

The numerical order is a reading guide. For example, the determinism step in [III.2.4](bsq_3_ergodic_density_of_states.pdf#page=9)
uses the local Borg–Marchenko theorem [V.5.3](bsq_5_recovery_nonuniqueness.pdf#page=45).
Each paper refers to the others as "Theorem III.2.5" through
`\externaldocument` of the `xr-hyper` package, so the numbers stay correct when a paper changes.
`sh tools/build_pdf.sh` compiles every paper named in an `\externaldocument` once first, so that all `.aux` files
exist; `tools/tex2html.py` numbers the other papers itself (sections, results and equations).

**Restructure of 2026-12-19 (night).** At RD's request ("fix", after the flow review in
[notes/flow-review.md](notes/flow-review.md)): Part I, Section 6 (theorems of Borg type, the local Borg-Marchenko theorem,
the Weyl fibres and the Weyl response) became Part V, Section 5, since some of its proofs use the double commutation of
Part V; Part III, Section 3 (operators of any odd order) became Section 2 of the odd-order paper (VII), whose title is now
"Self-adjoint differential operators of odd order: trace formulas, absolutely continuous spectrum and ergodic coefficients";
the ergodic remark after I.5.4 was folded into the proof of III.4.6. Sections were split in III (2 ergodic; 3 random cells
and zero energy; 4 density of states), VII (2 bounded smooth coefficients; 3 ergodic multiplicity; 4 density, flux and
velocity; 5 one channel at third order; 6 slopes and speeds), V (4 observation sets, hidden eigenvalues and a sum rule),
VI (9 every phase and rates; the numerical tests moved to the end as Section 10) and Paper 0 (Corollary 9.1 moved to
the end of Section 7; Section 11 ovals and amoeba holes). Script names in proofs moved to closing "Computations" sections.
The files were renamed so that each name has an Arabic number right after `bsq_` (RD: "the file name labelling mixes 0
with i, ii, etc", and "does lax need to be in the file names?"): `bsq_lax_i_weyl_trace` became `bsq_1_weyl_trace`,
and so on to `bsq_vii_odd_order_ergodic`, which became `bsq_7_odd_order`; the names are now `bsq_<digit>_<topic>`. Labels did not change. Notes and reviews written before this keep the old numbers; the ledger
rows moved with their review cells. Old and new numbers (from the `.aux` files before and after):

| Old | New | Label |
|---|---|---|
| Corollary P0 9.1 | Corollary P0 7.6 | `cor:divisortrace` |
| Proposition P0 10.6 | Proposition P0 11.1 | `prop:sstar` |
| Proposition P0 10.7 | Proposition P0 11.2 | `prop:patch` |
| Proposition P0 10.8 | Proposition P0 10.6 | `prop:count` |
| Theorem P0 10.9 | Theorem P0 11.3 | `thm:hole` |
| Corollary P0 10.10 | Corollary P0 11.4 | `cor:ovalholes` |
| Lemma P0 10.11 | Lemma P0 11.5 | `lem:pentagon` |
| Theorem P0 10.12 | Theorem P0 11.6 | `thm:missingorders` |
| Section P0 11 | Section P0 12 | `sec:q` |
| Section I.6 | Section V.5 | `sec:unique` |
| Theorem I.6.1 | Theorem V.5.1 | `thm:borg` |
| Theorem I.6.2 | Theorem V.5.2 | `thm:const` |
| Theorem I.6.3 | Theorem V.5.3 | `thm:localbm` |
| Proposition I.6.4 | Proposition V.5.4 | `prop:oneweyl` |
| Theorem I.6.5 | Theorem V.5.5 | `thm:weylfibres` |
| Theorem I.6.6 | Theorem V.5.6 | `thm:weylresponse` |
| (14) of I | (17) of V | `eq:weylresponse` |
| Theorem III.2.7 | Theorem III.3.1 | `thm:cell` |
| Theorem III.2.8 | Theorem III.3.2 | `thm:zerotail` |
| Theorem III.2.9 | Theorem III.3.3 | `thm:zerodos` |
| Remark III.2.10 | Remark III.3.4 | `rem:zerodos` |
| Theorem III.2.11 | Theorem III.4.1 | `thm:plateau` |
| Theorem III.2.12 | Theorem III.4.2 | `thm:dosdimension` |
| Theorem III.2.13 | Theorem III.4.3 | `thm:plateaukernel` |
| Theorem III.2.14 | Theorem III.4.4 | `thm:dospoint` |
| Theorem III.2.15 | Theorem III.4.5 | `thm:dospolar` |
| Corollary III.2.16 | Corollary III.4.6 | `cor:velformdos` |
| Theorem III.2.17 | Theorem III.4.7 | `thm:velgapdos` |
| Theorem III.2.18 | Theorem III.4.8 | `thm:dosendpoint` |
| Section III.3 | Section VII.2 | `sec:odd` |
| Lemma III.3.1 | Lemma VII.2.1 | `lem:odd` |
| Theorem III.3.2 | Theorem VII.2.2 | `thm:odd` |
| Theorem III.3.3 | Theorem VII.2.3 | `thm:oddtrace` |
| Theorem III.3.4 | Theorem VII.2.4 | `thm:acodd` |
| Theorem III.3.5 | Theorem VII.2.5 | `thm:qpac` |
| (13) of III | (1) of VII | `eq:realcost` |
| Theorem V.3.5 | Theorem V.4.1 | `thm:two` |
| Theorem V.3.6 | Theorem V.4.2 | `thm:hidden` |
| Theorem V.3.7 | Theorem V.4.3 | `thm:hiddenmany` |
| Proposition V.3.9 | Proposition V.4.5 | `prop:insertionsum` |
| Section VI.7 | Section VI.10 | `sec:tests` |
| Section VI.8 | Section VI.7 | `sec:continuum` |
| Theorem VI.8.1 | Theorem VI.7.1 | `thm:continuum` |
| Section VI.9 | Section VI.8 | `sec:jacobi` |
| Theorem VI.9.1 | Theorem VI.8.1 | `thm:jacobi` |
| Remark VI.9.2 | Remark VI.8.2 | `rem:readings` |
| Proposition VI.9.3 | Proposition VI.8.3 | `prop:dsjacobi` |
| Theorem VI.9.4 | Theorem VI.9.1 | `thm:finitegapvelocity` |
| Theorem VI.9.5 | Theorem VI.9.2 | `thm:hulltransport` |
| Theorem VI.9.6 | Theorem VI.9.3 | `thm:rateobstruction` |
| (1) of VII | (2) of VII | `eq:normalsum` |
| (2) of VII | (3) of VII | `eq:gasmeasure` |
| Section VII.2 | Section VII.3 | `sec:ergodicodd` |
| Proposition VII.2.1 | Proposition VII.3.1 | `prop:ipodd` |
| Theorem VII.2.2 | Theorem VII.3.2 | `thm:kotaniodd` |
| Lemma VII.2.3 | Lemma VII.3.3 | `lem:rcs` |
| Proposition VII.2.4 | Proposition VII.3.4 | `prop:window` |
| Lemma VII.2.5 | Lemma VII.3.5 | `lem:split` |
| Proposition VII.2.6 | Proposition VII.3.6 | `prop:kstransfer` |
| Lemma VII.2.7 | Lemma VII.3.7 | `lem:sublip` |
| Theorem VII.2.8 | Theorem VII.3.8 | `thm:strip` |
| Corollary VII.2.9 | Corollary VII.3.9 | `cor:center` |
| Theorem VII.2.10 | Theorem VII.4.1 | `thm:meanflux` |
| Corollary VII.2.11 | Corollary VII.4.2 | `cor:greenprofile` |
| Theorem VII.2.12 | Theorem VII.4.3 | `thm:velocity` |
| Corollary VII.2.13 | Corollary VII.5.1 | `cor:cubicdos` |
| Theorem VII.2.14 | Theorem VII.5.2 | `thm:solitondensity` |
| Corollary VII.2.15 | Corollary VII.5.3 | `cor:solitonexponent` |
| Theorem VII.2.16 | Theorem VII.5.4 | `thm:solitonmeasure` |
| Corollary VII.2.17 | Corollary VII.5.5 | `cor:solitondiscontinuity` |
| Theorem VII.2.18 | Theorem VII.5.6 | `thm:solitonslopes` |
| Theorem VII.2.19 | Theorem VII.6.1 | `thm:slopebound` |
| Theorem VII.2.20 | Theorem VII.6.2 | `thm:localizedslopes` |
| (3) of VII | (4) of VII | `eq:solitonjump` |
| (4) of VII | (5) of VII | `eq:slopebound` |

**Split of 2026-12-19.** At RD's request ("split") Section 4 of Part III, ergodic coefficients of odd order (then 36 of
Part III's 76 pages), became Part VII, `bsq_7_odd_order.tex`, with one results section: III.4.k is now VII.2.k for
k = 1, ..., 19, with the same labels. Its equations (5) to (8) of Part III are now VII.(1) to VII.(4): eq:normalsum,
eq:gasmeasure, eq:solitonjump, eq:slopebound; (1) to (4) of Part III are unchanged. File VI stays the velocity note, which is not a Part. Notes, reviews and handoff entries
written before the split keep III.4.k; the README, CLAUDE.md, the check scripts and the review ledger's tables use VII.2.k.
The ledger rows moved with their review cells (tools/ledger.py keys rows by paper and label).

**Titles and file names of 2026-12-19.** At RD's request the eight papers carry the titles proposed in
[notes/paper-titles.md](notes/paper-titles.md): I to V are "The Boussinesq Lax operator. I." to "V."; paper 0, the
velocity paper (VI) and the odd-order paper (VII) have their own titles, and the text cites VII as "the odd-order paper"
or "a separate paper". The files were renamed to follow the titles (tools/rename_papers.py, which also rewrote the
references in tools, check docstrings and notes; notes/history.md and notes/draft-history.md keep the names of their time):

| Until 2026-12-19 | Now |
|---|---|
| boussinesq_0_curves_green_sigma | bsq_0_green_jacobi_inversion |
| boussinesq_spectral_i | bsq_1_weyl_trace |
| boussinesq_spectral_ii | bsq_2_floquet_three_point |
| boussinesq_spectral_iii | bsq_3_ergodic_density_of_states |
| boussinesq_spectral_iv | bsq_4_scattering_embedded |
| boussinesq_spectral_v | bsq_5_recovery_nonuniqueness |
| boussinesq_spectral_vi_ergodic_velocity | bsq_6_ballistic_transport |
| boussinesq_spectral_vii | bsq_7_odd_order |

LaTeX labels, `\externaldocument` prefixes (I- to VII-), result numbers and the ledger tags (P0, I to V, VII, VEL) did not
change.

**File names of 2026-12-18.** At RD's request the first paper and the velocity note were renamed so that the seven files
sort in reading order: `boussinesq_curves_green_sigma.tex` became `boussinesq_0_curves_green_sigma.tex` ("paper 0"; the
notes before 2026-12-18 call it "paper 1", and tools/deps.py now writes P0 for P1), and `ergodic_velocity.tex` became
`boussinesq_spectral_vi_ergodic_velocity.tex`. Results, labels and numbers did not change. Older notes and handoff
entries keep the old file names.

**Renumbering of 2026-12-17.** Notes and status notes written on 2026-12-16 and 2026-12-17 before the split use the
numbers of Parts I and II on the left. Equations: (1) to (7) of Part I keep their numbers, (8) is II.(1); (1) to (10) of
Part II are IV.(1) to IV.(10), (11) to (22) are V.(1) to V.(12). The first line of the docstring of every spectral
check names the new numbers; further down, older docstrings keep the numbers of their time.

| Old (2026-12-16) | New (2026-12-17) | Label |
|---|---|---|
| Section I.2 | Section I.2 | `sec:sa` |
| Lemma I.2.1 | Lemma I.2.1 | `lem:sa` |
| Lemma I.2.2 | Lemma I.2.2 | `lem:lagrange` |
| Lemma I.2.3 | Lemma I.2.3 | `lem:weyl` |
| Lemma I.2.4 | Lemma I.2.4 | `lem:adj` |
| Lemma I.2.5 | Lemma I.2.5 | `lem:analytic` |
| Theorem I.2.6 | Theorem I.5.1 | `thm:acmult` |
| Section I.4 | Section I.4 | `sec:xi` |
| Lemma I.4.1 | Lemma I.4.1 | `lem:exp` |
| Theorem I.4.2 | Theorem I.4.2 | `thm:boundary` |
| Corollary I.4.3 | Corollary I.4.3 | `cor:xi` |
| Theorem I.4.4 | Theorem I.4.4 | `thm:trace` |
| Theorem I.4.5 | Theorem I.4.5 | `thm:ac` |
| Theorem I.4.6 | Theorem I.4.7 | `thm:higher` |
| Section I.5 | Section II.2 | `sec:fg` |
| Proposition I.5.1 | Proposition II.2.2 | `prop:g1` |
| Proposition I.5.2 | Proposition II.2.1 | `prop:per` |
| Lemma I.5.3 | Lemma II.2.3 | `lem:Q` |
| Proposition I.5.4 | Proposition II.2.4 | `prop:Q` |
| Proposition I.5.5 | Proposition II.2.5 | `prop:conv` |
| Proposition I.5.6 | Proposition II.2.6 | `prop:res` |
| Proposition I.5.7 | Proposition II.4.1 | `prop:avg` |
| Proposition I.5.8 | Proposition II.3.1 | `prop:sheets` |
| Proposition I.5.9 | Proposition II.3.2 | `prop:persheets` |
| Proposition I.5.10 | Proposition II.3.3 | `prop:perres` |
| Proposition I.5.11 | Proposition III.2.1 | `prop:ergodic` |
| Proposition I.5.12 | Proposition III.2.2 | `prop:ip` |
| Proposition I.5.13 | Proposition III.2.3 | `prop:thouless` |
| Theorem I.5.14 | Theorem III.2.4 | `thm:kotani` |
| Theorem I.5.15 | Theorem III.2.5 | `thm:chiral` |
| Corollary I.5.16 | Corollary III.2.6 | `cor:mult3` |
| Lemma I.5.17 | Lemma II.5.1 | `lem:threepoint` |
| Theorem I.5.18 | Theorem II.5.2 | `thm:threepoint` |
| Section I.6 | Section I.6 | `sec:unique` |
| Lemma I.6.1 | Lemma I.4.6 | `lem:d8` |
| Theorem I.6.2 | Theorem I.6.1 | `thm:borg` |
| Theorem I.6.3 | Theorem I.6.2 | `thm:const` |
| Theorem I.6.4 | Theorem I.6.3 | `thm:localbm` |
| Proposition I.6.5 | Proposition I.6.4 | `prop:oneweyl` |
| Proposition I.7.1 | Proposition II.6.1 | `prop:nsa` |
| Section I.8 | Section III.3 | `sec:odd` |
| Lemma I.8.1 | Lemma III.3.1 | `lem:odd` |
| Theorem I.8.2 | Theorem III.3.2 | `thm:odd` |
| Theorem I.8.3 | Theorem III.3.3 | `thm:oddtrace` |
| Theorem I.8.4 | Theorem III.3.4 | `thm:acodd` |
| Proposition I.8.5 | Proposition VII.2.1 | `prop:ipodd` |
| Theorem I.8.6 | Theorem VII.2.2 | `thm:kotaniodd` |
| Lemma I.8.7 | Lemma VII.2.3 | `lem:rcs` |
| Section II.2 | Section IV.2 | `sec:cs` |
| Proposition II.2.1 | Proposition IV.2.1 | `prop:scat` |
| Proposition II.2.2 | Proposition IV.2.2 | `prop:cs` |
| Proposition II.2.3 | Proposition IV.2.3 | `prop:embedded` |
| Theorem II.2.4 | Theorem IV.2.4 | `thm:control` |
| Proposition II.2.5 | Proposition IV.2.5 | `prop:onto` |
| Theorem II.2.6 | Theorem IV.2.6 | `thm:exact` |
| Proposition II.2.7 | Proposition IV.3.1 | `prop:decay` |
| Proposition II.2.8 | Proposition IV.3.2 | `prop:expdecay` |
| Proposition II.2.9 | Proposition IV.4.1 | `prop:count` |
| Proposition II.2.10 | Proposition IV.4.2 | `prop:sumrules` |
| Section II.3 | Section V.2 | `sec:onepoint` |
| Proposition II.3.1 | Proposition V.2.1 | `prop:onepoint` |
| Proposition II.3.2 | Proposition V.2.2 | `prop:genusone` |
| Proposition II.3.3 | Proposition V.2.3 | `prop:divisor` |
| Proposition II.3.4 | Proposition V.2.4 | `prop:soliton` |
| Section II.4 | Section V.3 | `sec:dc` |
| Theorem II.4.1 | Theorem V.3.1 | `thm:transform` |
| Proposition II.4.2 | Proposition V.3.2 | `prop:insert` |
| Proposition II.4.3 | Proposition V.3.3 | `prop:nsolitons` |
| Theorem II.4.4 | Theorem V.3.4 | `thm:background` |

**Renumbering of 2026-12-16** (the single second paper into Parts I and II). The notes below, the older notes in
`CLAUDE.md` and older docstrings use the numbers of the single paper. Sections 1 to 4, 7 and 8 and Propositions 5.1 to
5.7 and 6.1 to 6.3 kept their numbers in Part I (compose with the table above). The others:

| Old | New | Label |
|---|---|---|
| Proposition 5.8 | Proposition II.2.1 | `prop:scat` |
| Proposition 5.9 | Proposition I.5.8 | `prop:sheets` |
| Proposition 5.10 | Proposition I.5.9 | `prop:persheets` |
| Proposition 5.11 | Proposition I.5.10 | `prop:perres` |
| Proposition 5.12 | Proposition II.2.2 | `prop:cs` |
| Proposition 5.13 | Proposition II.2.3 | `prop:embedded` |
| Theorem 5.14 | Theorem II.2.4 | `thm:control` |
| Proposition 5.15 | Proposition II.2.5 | `prop:onto` |
| Theorem 5.16 | Theorem II.2.6 | `thm:exact` |
| Proposition 6.4 | Proposition II.3.1 | `prop:onepoint` |
| Proposition 6.5 | Proposition II.3.2 | `prop:genusone` |
| Proposition 6.6 | Proposition II.3.3 | `prop:divisor` |
| Proposition 6.7 | Proposition II.3.4 | `prop:soliton` |
| Theorem 6.8 | Theorem II.4.1 | `thm:transform` |
| Proposition 6.9 | Proposition II.4.2 | `prop:insert` |
| Proposition 6.10 | Proposition II.4.3 | `prop:nsolitons` |
| Theorem 6.11 | Theorem II.4.4 | `thm:background` |

The five papers build with `sh tools/build_pdf.sh` (or `sh tools/build_pdf.sh bsq_1_weyl_trace
bsq_2_floquet_three_point bsq_3_ergodic_density_of_states bsq_4_scattering_embedded bsq_5_recovery_nonuniqueness bsq_7_odd_order`). The checks for all of them
are in `spectral/checks/`; run them from inside that folder,
because they import each other:

| Script | What it tests | How |
|---|---|---|
| `check_free_xi.py` | xi of the free operator i d^3: 5/6 for lambda > 0, 1/6 for lambda < 0; the remark "Why 5/6 and 1/6" of Part I (Im G_0 = density of states times pi, sin(pi xi_0) = 1/2, odd real part; -d^2 for comparison) | residues against numerical integral, 30 digits |
| `check_xi_m2.py` | Proposition II.2.2 (genus one, q_1 = -3 wp(x + omega_3)): Green's function formula, Herglotz property, xi = 1/2 on the band, xi(-lambda) = 1 - xi(lambda), xi = 5/6 + (sqrt 3 / 6 pi) q_1 lambda^(-2/3) + ... | monodromy matrix by ODE integration (double precision, |lambda| <= 1000); free sign check, both turning points at zero approached from above, and multiplier moduli at both band edges |
| `lax3.py` | Not a check: the shared numerical core of the spectral checks (zeta_+, xi_0, G_0, the equation in jets, monodromy, Floquet solutions, the matrix of B, G_H from the monodromy and from the two dominant solutions) | `python lax3.py` tests it against the free operator, constant coefficients and the decaying soliton (closed forms), and the two G_H against each other for a periodic potential: errors 2e-15 to 2e-13, under a second |
| `check_boundary_xi.py` | Lemma I.2.3 (Weyl solutions), Theorem I.4.2 (boundary values of the Green's function on the real axis at high energy, and its expansion there), Corollary I.4.3 (expansion of xi on the real axis to order abs(lambda)^(-5/3)), Theorem I.4.4 (first trace formula, both forms) | ODE integration of the two Weyl solutions, for a periodic and a quasi-periodic potential with no curve, abs(lambda) up to 1e7 (about 2 minutes). Principal-value trace formula: 1.759784 against (2/3) p = 1.759763 |
| [check_green_discs.py](spectral/checks/check_green_discs.py) | I.4.2(vi), I.4.5(iv)–(v), holomorphic continuation of the upper Green kernel and energy derivatives | Cauchy averages at three spatial pairs on both tails, constant cubic and periodic transfers with smooth or step coefficients. Scaled errors below 2e-9, first derivative compared with the cubic and the free leading term. About 1 s |
| `check_center.py` | Theorem I.4.5 (the spectrum at high energy): three lines of solutions and their Lagrange forms, the one bounded solution phi, the Green's function off the diagonal on the real axis, the spectral density phi(x) conj(phi(x')) / (2 pi), and the eigenfunction expansion | Floquet solutions of a periodic potential with no curve; the kernel at lambda + 1e-7 i from Lemma I.2.3 alone; and, independent of the paper's formulas, the eigenvalues and eigenvectors of H on a circle of length 60 (a Hermitian matrix of size 1801): agreement 4e-11 (about 1 minute) |
| `check_commuting.py` | Lemma II.2.3 and Proposition II.2.4: for a symmetric Q commuting with H, B(Qu, v) = B(u, Qv), and xi = 1/2 where the three eigenvalues of Q are real. Examples: genus 4 (q_1 = -24 wp(x + omega_3), q_0 = 0, Q = i P_5) and genus 1 with q_0 not constant | exact (sympy) for the commutator, the symmetry, the form identity and the curve; numerical for the Green's function (about 1 minute) |
| `check_spectral_resolution.py` | Proposition II.2.6 (the spectral resolution at all energies, with a commuting Q): the pattern of the Lagrange form on the spectrum of multiplicity one, the limits of the Weyl solutions, the spectral densities of rank one and rank three, and the eigenfunction expansion | the two examples of `check_commuting.py`; the kernel at lambda + 1e-7 i from Lemma I.2.3 alone, to 4e-7; and, independent of the paper's formulas, H on a circle of 40 and 320 periods (Hermitian matrices up to size 4815): agreement 2e-7 to 5e-5, improving with the length (about 2 minutes) |
| `check_floquet_average.py` | Proposition II.4.1 (periodic coefficients): the average of G_H(x, x, lambda) over a period is -w'(lambda), w = log of the multiplier of the Weyl solution; the density of states from Im w; the Lyapunov exponent Re w vanishes exactly on the spectrum of multiplicity three; the expansion of w at infinity through zeta^-5 | two periodic potentials with no curve; the density of states against the eigenvalues of H on a circle of 400 periods, to 8e-6 (20 s on 10 cores, in parallel over the energies) |
| `check_commutator_mult.py` | Proposition II.4.2 (periodic coefficients): for a Bloch wave B(psi, psi) = -<3|psi_x|^2 - q_1|psi|^2>; multiplicity one when -3 d^2 - q_1 >= 0, also for q_1 positive on intervals; the condition is not necessary | the identity exactly; B-orthogonality and the period formula for the potential of II.2.1 to 1e-14; two examples with an exact positive supersolution and no multiplicity three; Badanin-Korotyaev (JDE 2012) Theorem 1.3 on both sides of h = 0, with the width 4 h^(3/2) eps^3 of their (1.19) to four digits (3 s) |
| `check_velocity_p.py` | [II.4.3](notes/velocity-p.md), one channel even for q₁ = 1 and p = M cos(2πx) when abs(M) ≥ 64 | Exact rational inequalities on the ray, both small-coupling signs, Fourier currents and ODE multipliers (0.6 s) |
| `search_velocity_p.py` | Exploratory test for II.4.3 in random Fourier examples | `python search_velocity_p.py 100 1219` gave 39 passing cases including 30 using p, none with a detected negative velocity (about 2 s) |
| `check_critical_band.py` | [II.4.4](notes/critical-band.md), small coupling at h = 0 | Exact third, fourth and sixth coefficients, two Fourier cutoffs, band widths and ODE multiplier counts (about 1 s) |
| `check_cosine_threshold.py` | [II.4.5](notes/cosine-threshold.md), unique cosine transition and closing exponent 3/2 | Rational interval at q₁ = 1, continued fractions at two depths and ODE multipliers, scaling at three constant q₁ values (about 0.5 s) |
| `check_velocity_gap.py` | III.4.7 ([proof](notes/velocity-gap.md)), extension of III.4.2, 2.14, 2.15 to a nonnegative velocity form | Free case and three periodic families, gap, pairing comparison and scaled sector integrals on two grids (0.8 s) |
| `search_commutator_mult.py` | (exploratory) Proposition II.4.2 on random trigonometric coefficients: no multiplicity three when the bottom m_* of -3 d^2 - q_1 is nonnegative; how often m_* < 0 still gives multiplicity one | `python search_commutator_mult.py N SEED WORKERS`; 6000 instances on the Mac mini, 2026-12-19; with `near` (0 <= m_* small) 6000 more, seeds 11-14: no multiplicity three, smallest g = 0.0137 at m_* = 1.6e-4 (now proved for all m_* >= 0 by Theorem I.5.4) |
| `check_ergodic.py` | Propositions III.2.1 (ergodic coefficients): w = E[psi_-'/psi_-], w' = -E[G_H], the Thouless formula w = zeta_+ + int log(t - z) d(k - k_0); and III.2.2 (Lyapunov exponents gamma, 0, -gamma at real lam; a.c. multiplicity at most one where gamma > 0) | quasi-periodic q_1, p (frequencies 1 and sqrt 2), endpoint correction at length 0.73 to 5e-12, orbit averages of w' against -E[G_H] to 9e-7; the Thouless formula at four complex z against the eigenvalues of H on a circle (frequency 577/408, exact Fourier matrix of size 7201) to 1.2e-6; part C: exponents by QR steps, sum 0 to 4e-13, L |gamma_2| <= 0.45 for L = 1000, 2000; with q_1 shifted by 12, QR estimates at even energies in [-24,24] give gamma_1 <= 1e-3 for |lam| <= 14 and >= 0.035 for |lam| >= 16. 3 minutes on 10 cores |
| `check_thouless_real.py` | Proposition III.2.3: the Thouless formula at every real energy (T = max of the exponents of Phi and Phi^-1 is subharmonic, symmetric, = Re w above the axis, = gamma on it), gamma(lam) = lim Re w(lam + i eps), log-Hoelder density of states, solutions grow at most like e^(gamma |x|) | exact: the Lagrange identity at lam and conj lam; period one (Floquet): T(E + i eps) = T(E - i eps) to 4e-14 and decreasing like eps to gamma(E) at ten energies, three with gamma = 0; quasi-periodic (orbit 2000): T(E +- i eps) by QR agree to 4e-4, decrease to gamma(E) (within 1.6e-3 at eps = 0.02), Re w from the Weyl solution agrees with T to 5e-5. 44 s on 10 cores |
| `check_kotani.py` | Theorem III.2.4 (Kotani theory): E[a] = E[b] = gamma/eps for a = abs(v_1)^2/B(v,v), b = abs(u_1)^2/B(u,u); Im G <= sqrt(ab) <= (a+b)/2 with equality iff the lines [v], [u] agree; reflectionless on {gamma = 0}; a.c. spectrum on {gamma = 0}; deterministic if {gamma = 0} has positive measure | constant q_1 = 12 (closed form): a = b = gamma/eps, defect 1 - B(v,v)B(u,u)/abs(B(v,u))^2 falls like eps^2 at lam = 5, tends to 1 at lam = 20; period one (Floquet): period average of a = log abs(rho)/eps to 1e-6, defect like eps^2 at lam = 2, 9, tends to 1 at 25; quasi-periodic: defect 3.7e-5, 1.5e-5, 4.6e-6 at lam = 5 for eps = 0.1, 0.03, 0.01, 1 at lam = 25, average of a against T/eps by QR 0.0872/0.0877 and 11.973/11.974. (iii), (iv) not tested. 27 s on 10 cores |
| [check_random_cell.py](spectral/checks/check_random_cell.py) | III.3.1, smooth random cells | Exact endpoint rank, sphere cap, numerical transfer variations and matched Green values, 1 s |
| [check_single_site.py](spectral/checks/check_single_site.py) | III.3.1, one scalar per cell | Exact free eigenbasis, cycle entries and brackets (sympy); eight consecutive nonzero cells and their variations, least singular value above 0.00016 at E = 0.18, also for a pair cancelling one cycle; 2 s |
| [check_cell_stress.py](spectral/checks/check_cell_stress.py) | III.3.1, regular blocks and tails | At E = 0.18 both bumps have rank 7 at zero amplitude and 8 at varied amplitudes. At E = 0 the varied ranks are 3 and 8. Checks the mixed transfer against two direct solves. The fitted slopes over the full law are exploratory, 243 s |
| [check_zero_support.py](spectral/checks/check_zero_support.py) | III.3.2–3, elliptic products and the finite-density case | Two hyperbolic cells with elliptic product, exact traces and smooth approximation, angular derivatives in both directions, 512 samples uniform on [−1,0] at a cell boundary with maximum relative Green error below 4e−7 at height 1e−8, 0.7 s |
| [check_zero_tail.py](spectral/checks/check_zero_tail.py) | III.2.5 and III.3.2, ordered lines and the zero-energy Green function | Exact Wronskian pairing, independent second- and third-order transfers, limits on 160 cells per side and a Cauchy normalization test, 2 s |
| [check_zero_average.py](spectral/checks/check_zero_average.py) | III.3.3, conditional averaging | Symbolic pairing and Poisson constant, an exactly solvable constant exterior and an observation inside a smooth cell. Direct conditional integral within 0.055% of its limiting value at height 1e-9, 1.3 s |
| [check_plateau_dos.py](spectral/checks/check_plateau_dos.py) | III.4.1, sharp exponent for the averaged mass | Checks stationary weights, trimming and the free limit between smooth bumps at two quadrature orders. About 1 s |
| [check_plateau_kernel.py](spectral/checks/check_plateau_kernel.py) | III.4.2–3, dimension bound and pointwise density | Two-energy identity for periodic coefficients, weighted gaps with smooth markers, polynomial propagation at zero, critical Cantor shells and the modified tail. About 1 s |
| [check_dos_endpoint.py](spectral/checks/check_dos_endpoint.py) | III.4.8, [joint realization and weak tails](notes/dos-endpoint.md) | Free rearrangement to 1e−13, exact weights for 24 blocks, 128 log-log scales and two smooth ODE markers. 0.5 s |
| [check_dos_capacity.py](spectral/checks/check_dos_capacity.py) | III.4.4–5, spatial estimate and prescription of infinite density | Free and constant dispersion, two periodic potentials, stopping distances, smooth gaps in both regimes, repeated atoms and exact stationary weights. About 1–8 s |
| [check_velform_dos.py](spectral/checks/check_velform_dos.py) | III.4.6, density of states when -3d^2 - q_1 >= 0 | Exact gauge identity F' = B + 3\|Du\|^2 + gY; free bound 1/3; periodic q_1 = -1/2 + 2 cos 2 pi x (positive on intervals, m_* = 0.4831): h^(2/3)\|G_H\| <= 0.239, nu(I_h)/h^(1/3) decreasing, Floquet exponents positive. 5.8 s |
| [test_velform_random.py](spectral/checks/test_velform_random.py) | I.5.4 and III.4.6 on random non-periodic samples, q_1 = -3(phi'' + phi'^2) - m_0 (so m_* >= m_0 >= 0 exactly, q_1 up to about 73) | Asserts h^(2/3) abs(G) <= 3, Re b >= h^(2/3)/3, Re(r_L - r_R) > 0, pairing identity. 200 samples, seed 1, Mac mini 2026-12-19: ALL PASS (max h^(2/3) abs(G) = 0.474, min Re b/h^(2/3) = 1.89, min separation 0.635) |
| [check_zero_dos.py](spectral/checks/check_zero_dos.py) | III.3.3 and Remark III.3.4 | Four tuned samples, the scaled mean absolute error on the imaginary axis, an exploratory real-axis comparison and Monte Carlo estimate of K (0.1894 for the chosen bump), about 3 min |
| [check_zero_laws.py](spectral/checks/check_zero_laws.py) | III.3.3 for amplitudes uniform on [-3, 3] and [-0.5, 1.5] | gamma(0), K, model mean at h = 1e-4 and 1e-6 against (pi/sqrt 2) K, Im G against 1/(2 Delta^2 + h N) sample by sample at h = 1e-8 (1200 cells where gamma(0) = 0.01), 494 s |
| [check_qp_operator.py](spectral/checks/check_qp_operator.py) | [VII.5.10](bsq_7_odd_order.pdf#page=47), two-frequency coexistence | Exterior transfer, control rank, energy derivative, eight simultaneous matches on 41 cells and four return scales, 0.8 s |
| [check_soliton_collision.py](spectral/checks/check_soliton_collision.py) | [VII.5.7–9](bsq_7_odd_order.pdf#page=43), localization, limit-periodic sampling and spectral decomposition | Gram solve to gap 1e−16, 16384 binary cylinders, seven-site approximation and three-packet Parseval test, 0.8 s |
| [check_soliton_slopes.py](spectral/checks/check_soliton_slopes.py) | VII.5.6, complex growth, real waves and recovery of averaged point masses | Gram and ODE against normalized jets, flux and deficit, 46368-site product, two densities and a Cantor contour. Finite approximations only, under 1 s |
| [check_localized_slopes.py](spectral/checks/check_localized_slopes.py) | [VII.6.2](bsq_7_odd_order.pdf#page=53), lower bound from localized eigenspaces | Modified determinants on two backgrounds, repeated and nearby energies, exterior bounds and Jensen constants, 2.5 s |
| [check_slope_window.py](spectral/checks/check_slope_window.py) | VII.6.1, partial sums of slopes versus reciprocal speeds | Constant and periodic order five, both directions, finite-height pencil and Schur complement up to 3200 periods. No nonuniform growth tested, under 1 s |
| [check_soliton_measure.py](spectral/checks/check_soliton_measure.py) | VII.5.4–5, prescribed measures and discontinuity sets | Phase counts and pair bounds up to D = 987, exact gaps to level 11, quadrature and a 40-interval exponent test, 0.2 s |
| [check_soliton_exponent.py](spectral/checks/check_soliton_exponent.py) | VII.5.3, real Thouless correction | Direct logarithmic quadrature against the root formula for nine energies and three inputs, error below 2e−8, 0.3 s |
| [check_soliton_density.py](spectral/checks/check_soliton_density.py) | VII.5.2, ergodic soliton family | Finite weights vs Gram solve and Green integral, cubic residual below 3e−6, atom first moment 0.041666667 for L = 36, five sites and 48 phases. About 1.4 s |
| [check_soliton_green_ode.py](spectral/checks/check_soliton_green_ode.py) | VII.5.2 eq:gasmeasure and V.3.3(ii), against the operator (Claude, 2026-12-18) | Two solitons from the Gram matrix; G_H(0,0,lam) from the decaying solutions of the third-order equation (lax3.green_dominant) against atoms plus the moving part, four lam (one 0.05 from an embedded eigenvalue): relative error about 1e-8; q_1 = 3(log det M)'' by second differences. 1.4 s |
| [check_cubic_dos.py](spectral/checks/check_cubic_dos.py) | VII.5.1, cubic density of states | Flux, phase derivative and mean Green value for one and three channels, 1 s |
| `check_chiral.py` | Theorem III.2.5 (the chiral channel): where gamma > 0 the boundary lines of the Weyl solutions are the decaying lines L_-, L_+ (B-null), psi_0 (exponent 0) has B(psi_0, psi_0) < 0, and Im G(x, x, E + i0) = abs(psi_0(x))^2 / (2 abs(B(psi_0, psi_0))); a.c. spectrum of ergodic H is all of R | exact identity (sympy, rational null jets, three q_1); constant q_1 = 12 at E = 20, 40, -30 and period one at 25, 30, -25: Im G(E + i eps) - prediction linear in eps, 1.3e-6 and 4.1e-7 at eps = 1e-4, [v] -> L_-, [u] -> L_+ to 6e-13; quasi-periodic at 25, -20, 18: B(L,L) = 1e-13, linear extrapolation of Im G from eps = 0.1, 0.05, 0.02 agrees to 1e-7 (1.1e-6 at E = 18). 11 s on 10 cores |
| `check_chiral_expansion.py` | III.2.5(iv) and III.3.2, fixed-energy Green and interval expansions | Free binomial series, a cubic with constant coefficients at zero and periodic coefficients at ±25. Checks cubic and quartic errors for the quadratic approximations to the diagonal and interval mass. 0.7 s |
| `check_acmult.py` | Theorem I.5.1 (a.c. spectrum from the Weyl lines, all bounded coefficients): jet matrix K = (v u^*/B(v,u) + u v^*/conj B(v,u) - B^-1)/2 of the spectral density; multiplicity = rank K(E + i0) = 3 if the lines agree, else 1 + number of lines in the ball D; a.c. spectrum is R. Corollary III.2.6: multiplicity 3 on {gamma = 0}, 1 elsewhere (ergodic) | exact congruence and ranks (sympy) in all configurations, also for signature (1,1) (Schroedinger); q_1 = 12: K/pi = Fourier density to 1e-15, ranks 3, 3, 1; smooth step: rank 2, bump: rank 1; quasi-periodic: rank 3 at E = 5, 1 at E = 25; K > 0 for 2000 random line pairs. 20 s on 10 cores |
| [check_density_speed.py](spectral/checks/check_density_speed.py) | [I.5.5–6](bsq_1_weyl_trace.pdf#page=26), uniform Green bounds and velocity limits | Free interval, central phase against density quadrature, alternating constant blocks, matched step packet at times ±20 and ±80. 1 s |
| [check_velocity_form.py](spectral/checks/check_velocity_form.py) | [I.5.4](bsq_1_weyl_trace.pdf#page=25), pure simple a.c. spectrum for a nonnegative velocity form | Exact Riccati and half-line identities, free diagonal, compact bumps with form bottom 0 and 1/4, periodic slope gap against twice the Floquet exponent. Errors below 1e-9. 1.4 s |
| [check_cubic_holder.py](spectral/checks/check_cubic_holder.py) | I.5.3, cube-root continuity and interval mass | Symbolic mixed identity, free cubic, displaced step and periodic Weyl lines in both directions. About 2 s |
| [check_nonpositive_q.py](spectral/checks/check_nonpositive_q.py) | I.5.2, pure simple a.c. spectrum for nonpositive q₁ | Symbolic convexity, constant cubic, step with a cube-root cusp, periodic coefficients with q₁ identically zero or touching zero. About 2 s |
| [check_quasiperiodic_ac.py](spectral/checks/check_quasiperiodic_ac.py) | VII.2.5, odd-order quasi-periodic perturbations | Scaled periodic transfers and exact Jordan differences in orders 3, 5, 7. Two-cell phase shift in order 3 to 1e-11 at nine phase-energy pairs. Finite tests only. 0.6–1.1 s |
| `check_acmult_odd.py` | Theorem VII.2.4: the a.c. spectrum for every odd order n = 2k + 1 from the Weyl spaces: K = (P + P^dagger - 1) B^-1 / 2, rank K = n - dim rad V - dim rad U >= 1, so the a.c. spectrum is R | (A) exact over Q(sqrt 2): n = 3, 5, 7 and signature (1,1), 64 configurations of radicals, ker(1 - P - P^dagger) = rad V + rad U; (B) n = 5 constant coefficients: K/pi = Fourier density to 6e-15, ranks 5, 3, 1; (C) n = 5 bump and steps supported in [-3, -1]: K >= 0, rank = n - d_V - d_U, (n_- + n_+)/2 for steps; the bump moves V by 0.51, 0.36, 0.02. 2 s |
| `check_ergodic_odd.py` | Proposition VII.3.1: ergodic coefficients of odd order n = 2k + 1: exponents +-gamma_j around a zero exponent, a.c. multiplicity between 1 and n - 2r (r = number of positive exponents) | n = 5, quasi-periodic a, b (frequencies 1, sqrt 2), weak and strong: B conserved to 2e-10, signature (3, 2); exponents by QR on orbits of length 1500 at six energies: sum 0, symmetric to 2e-3, |gamma_3| <= 6e-4, r = 0, 1, 2, 1, 2, 2; rank of K(lam + i0) from eps = 0.16, 0.04, 0.01 (Weyl spaces from orbits of length 100/eps, converged to 1e-6): in [1, n - 2r], and equal to n - 2r in all six cases. 4 min on 7 cores (parallel.pmap) |
| `check_kotani_odd.py` | Theorem VII.3.2 and Lemma VII.3.3: Kotani theory for every odd order where all exponents vanish (V(lam + i0) = U(lam + i0), B > 0 on it, multiplicity n); the w-function (Re w = eps E a = eps E b, w' = -E G); reverse Cauchy-Schwarz and the deficit matrix D >= 0 | (A) exact over Q(i), n = 3, 5, 7, both signatures, 48 configurations: both inequalities, equality iff V = U; (B) constant coefficients n = 3, 5, 7: m = w, a = b = Re w/eps, w' = -G to 1e-7, deficit ~ eps^2 where all roots are real, ~ 1/eps elsewhere; (C) n = 5 weak quasi-periodic: R in (0, 1], (log R)' = 2 eps (a - b), orbit averages of a, b, Re m/eps agree to 1e-5, w' = -avg G to 2e-6; deficit 0.0013, 0.0003, 0.0001 at lam = 0.3 (eps = 0.16, 0.08, 0.04), 2.4, 4.9, 9.8 at lam = 2.5 (r = 1). 110 s |
| `check_window_odd.py` | Proposition VII.3.4: Gamma(x + L) = Gamma(x) + 2 eps O over windows, the exterior-power inequality 2L(kappa_{l+1} + ... + kappa_{p_+}) >= E[sum_{i>l} log(1 + 2 eps rho_i)] (equality for l = 0), and the condition of (ii): (gamma_2 + gamma_3)(E + i eps)/eps constant as eps -> 0 at energies with r = 1 | n = 5, quasi-periodic coefficients (no closed form); 400 windows at lam = 2.5 + 0.25i; exponents over [2000, 4000] with the eps = 0 bias removed: ratios 0.112 ... 0.100 (eps = 0.08 ... 0.005) and 0.223 ... 0.228, where sqrt(eps) would change them by 4 and 2. 30 s |
| `check_strip_odd.py` | Lemma VII.3.7 and Theorem VII.3.8 (multiplicity n - 2r for ergodic odd order): the maximal-function bound of the lemma; the one-sided increments of T_1 and T_3 at E + i eps for n = 5 at r = 1 (quasi-periodic, no closed form); the duality of the exponents on U | exact formula and floating point; QR on orbits of length 2000; 45 s on 7 cores |
| `check_strip_odd7.py` | Theorem VII.3.8 for n = 7 (r = 1 and r = 2): symmetric exponents at real E; (kappa_{r+1} + ... + kappa_4)/eps at E + i eps flat for eps = 0.02 ... 0.0025 (central exponents O(eps)); duality of the exponents | quasi-periodic coefficients, QR on orbits of length 2000 | 17 s on 7 cores |
| `check_normal_slopes.py` | VII.3.7–8, normal derivatives and (1). Mixed logarithmic potential, free orders 3, 5, 7, 9 and fifth-order periodic slopes against mode mass divided by flux. No nonzero fast contribution or nonperiodic limit tested | Floating point, under 1 s |
| `check_slope_duality.py` | VII.3.8, independent test (Claude, #30). Periodic third order (no closed form): the duality T_j(conj lam) = T_(3-j)(lam) to 5e-14, and (1) with sigma_r = 0, 2 pi nu' from the x-averaged Green function against the sum of the absolute slopes, to six digits at one-channel (r = 1) and three-channel (r = 0) energies, with the signs of the slopes. Slopes from Floquet multipliers at E + i eps, eps = 1e-7. Nonzero sigma_r not tested. | 1 s |
| `check_soliton_product.py` | VII.5.6, independent test (Claude). The principal-minor (Gram) identity for e^(-iax) psi at five sites, prod A = 1 over cube roots, the slope -D_+gamma_2 = W/(3k^2) at four energies, and D_+ + D_- of gamma_1 = 2 pi w/L for uniform mu on [1,2]. Not the infinite-volume passage. | under 1 s |
| `check_density_center.py` | Theorem VII.3.8, shorter proof, and Corollary VII.3.9. Log kernel integral, density range, signature, trace and single-channel formula | Quadrature and order-five monodromy at three energies, constant and periodic coefficients, Fourier comparison for constants, under 1 s |
| `check_multichannel.py` | Theorem VII.4.1. Generalized eigenvalue reconstruction, two spatial means and the cubic identity for twice the density matrix times the flux matrix | Exact ambiguity example, free order three, Fourier order five, quasiperiodic order five with three central modes vs. nonreal Weyl data. 46 s |
| `check_meanflux_limit.py` | Theorem VII.4.1. Bounded quotient and limiting dynamics on each half-line | Exact oblique projections, order-five constant and periodic transfers, projected Floquet amplitudes at four heights, under 1 s |
| `check_green_profile.py` | Corollary VII.4.2. Scaled Green function and tail mass on both half-lines | Constant and periodic order five, one, three and five channels, infinite geometric sums, five heights, 0.4 s |
| `check_velocity.py` | Theorem VII.4.3. Asymptotic velocity equals minus the normalized flux | Forward and backward wave packets, free and periodic order five, free order two, and three Laplace averages, 0.4 s |
| [check_velocity_domain.py](spectral/checks/check_velocity_domain.py) | [VII.4.3](bsq_7_odd_order.pdf#page=30), exact domain and sharp velocity remainder | Orders 3, 5, 7. Exact free Fourier tail and constant-coefficient limit. Periodic variable coefficients, current against band differences to relative error below 7e-11 at 18 momenta, with two Fourier windows (about 1 s). |
| `check_velocity_audit.py` | Theorem VII.4.3 and the zero-energy packet calculation after it | Exact time-weight integrals, a narrow spike, symbolic cubic identity, forward and backward quasiperiodic propagation with mesh and box checks, 3–6 s |
| `check_schrodinger_velocity.py` | The note `bsq_6_ballistic_transport.tex`: Lemma 3.1 (G(n, m, E+i0) = i conj(phi(min)) phi(max), W = i), Theorem 3.5 (mean of phi^2 = 0, mean of \|phi\|^2 = pi k'), Theorem 1.1 (velocities +-1/(pi k'), pathwise) | free operator exact (sympy, Bessel sum = 2 t^2); period three: resolvent at E + i eps on 160 001 sites to 9e-6, Bloch velocity to 1e-9, direct evolution of delta_0 for each of the three phases against the prediction to 1e-5; almost Mathieu lambda = 0.5: Weyl solution by continued fraction, \|mean phi^2\| <= 0.005, direct evolution for four phases (0.455 to 0.601) against the pathwise prediction to 0.5%; the Deift-Simon bound v <= 2 sin(pi k) on both Bloch tables (max ratio 0.913). 64 s |
| [check_current_rates.py](spectral/checks/check_current_rates.py) | Velocity note, Theorem 9.3 | Exact free and alternating models, lattice variance, spectral cuts and two-site recovery in a 31-site box, periodic almost Mathieu projection derivatives and time quadrature (0.6 s). Divergence and the category argument are analytical. |
| [check_hull_transport.py](spectral/checks/check_hull_transport.py) | Velocity note, Theorem 9.2 | Exact two-site identities, free geometric sum, Bloch periods 5, 13, 34 and almost Mathieu 21/34, Schur complement, block estimate and independent Green matrix calculation (1.3 s). Convergence with changing phases and the infinite-gap result are analytical. |
| [check_finite_gap_velocity.py](spectral/checks/check_finite_gap_velocity.py) | Velocity note, Theorem 9.1, every finite-gap phase | Free and one-gap Wronskians, signed velocity entry within 0.001 at time 400 for three divisors, Bloch commutator and integrated identities for periods three and five within 1e-13, symbolic sharpness check (1.6 s). The torus bound and exponential decay are proved analytically. |
| `check_jacobi_velocity.py` | The note `bsq_6_ballistic_transport.tex`, Section 8: Theorem 8.1 (ergodic Jacobi matrices, velocities +-1/(pi k')), Remark 8.2 (periodic Wronskian identities, gamma(E+i eps)/eps = 1/v), Proposition 8.3 (v <= 2 abar sin(pi k), abar = exp E log a; abs(Z) <= 4 abar) | free Jacobi a = 0.7 (Bessel sum 2a^2); period three a = (1, 0.55, 1.4), b = (0.3, -0.5, 0.2): W = i to 2e-15, Green's function against a sparse resolvent (400 001 sites, second-order Richardson in eps) to 7e-8, mean phi^2 / mean abs(phi)^2 <= 5e-4, Bloch velocity to 2e-9, direct evolution of delta_0 for each phase against the prediction to 1e-5 (phases differ by 65%); period two, b = 0, a = (1, 0.4): the same, and the closed form 2 min(a)^2 = 0.32; Deift-Simon bound (max ratio 0.915, 0.9005, equality for constant a); periodic identities and Cauchy-Riemann to 6e-9. 17 s |
| [check_poisson_velocity.py](spectral/checks/check_poisson_velocity.py) | Section 7, the two Poisson bounds | Free continuum and scalar model with a pole. 45 cases, error below 5e−16, 0.5 s |
| [check_strip_velocity.py](spectral/checks/check_strip_velocity.py) | [Block velocity argument](notes/strip-velocity.md) | Mixed multiplicity with identity hopping, coupled Bloch bands and two-site resolvent; the projection identities of Section 1 on random non-periodic blocks (added 2026-12-18, 1e-16), 0.6 s |
| [check_speed_envelope.py](spectral/checks/check_speed_envelope.py) | Research note on the sharp speed bound | 51,419 Bloch values, exact remainder, sharp square-root rate by periods three and six, 0.4 s |
| `check_continuum_velocity.py` | The note `bsq_6_ballistic_transport.tex`, Section 7: Theorem 7.1 for -d^2/dx^2 + V (Weyl solution, G(x, y, E+i0) = i conj(phi(min)) phi(max), mean of phi^2 = 0, velocities +-1/m(E), 1/(pi k') = v <= min(2 pi k, 2 sqrt(E + M)), pathwise) | free operator exact (sympy; prediction = 4 \|Pf\|^2); period one: monodromy by fourth-order Magnus steps, mean \|phi\|^2 = 1/v_Bloch to 3e-9, G(E + i eps) error linear in eps, split-step (Forest-Ruth) evolution of a Gaussian for three translates against the prediction from phi alone to 3e-4 (phases differ by 9%); quasi-periodic 0.5 (cos 2 pi x + cos 2 pi alpha x): Weyl means by backward propagation against the approximant 55/89 to 0.1%, direct evolution for three phases against the prediction to 0.26% (phases differ by 12%); bounds on the Bloch table. 3.5 min |
| `check_weyl_split.py` | Lemma VII.3.5 and Proposition VII.3.6: V and N_+ split the cocycle (B >= c on V, <= -c on N_+, angle bounded below), exponents on V = the p_+ largest, Re w = T; Gamma/eps nonincreasing in a Herglotz graph normalization (V if p_+ = p_- + 1, V^perp with -B otherwise); (iv) eps*a nondecreasing (isotropic block inside {v_1 = 0}); D: eps*rho_i nondecreasing window by window for the quasi-periodic coefficients (numerical only); E: free i d^n in closed form: the second eigenvalue is not monotone (counterexample to the strong form), the largest and the product are, partial sums monotone up to 0.76 eps | constant coefficients n = 3, 5, 7 (closed form; Cauchy-Riemann by finite differences); n = 5 quasi-periodic weak and strong (no closed form), eps = 0.2 ... 0.025; exponents on V against the full cocycle; E: mpmath, 40 digits. 4 min |
| `check_flux_signature.py` | Remark after Theorem VII.2.4: B(e^{ikx}, e^{ik'x}) = -(sigma(k) - sigma(k'))/(k - k') e^{i(k-k')x} (B = minus the group velocity on plane waves), and #{sigma' < 0} - #{sigma' > 0} over the real roots = p_+ - p_- (+-1 for odd order, 0 for even) | exact (sympy), orders 2 to 8, symbolic coefficients and 30 energies per order; Descartes' rule for the signature. 7 s |
| `check_dirichlet_trace.py` | Lemma II.5.1 and Theorem II.5.2: zeros of N(., x) = three-point eigenvalues and their conjugates (N = D conj D(conj lam)), D = Vand(rho) prod psi_k(x) / Wronskian; counts 4m + 2, 2m, 4m in |lam| < R_m; trace formulas sum eps^n - 2 sum mu^n -> n c_n, sum eps^n - sum nu^n -> 3n d_{3n} | exact (sympy): the two polynomial identities, the Riccati series and c_1, c_2, Re c_n = 3 d_{3n} (n <= 3), constant coefficients; numerical: two periodic pairs, circles m = 1..6 (R up to 13110), moments to 1e-9 / 3e-7 / 1e-8 (n = 1, 2, 3), zeros found individually at R_1. 34 s |
| [check_ramification_scale.py](spectral/checks/check_ramification_scale.py) | Proposition II.5.5, high-energy discriminant zeros | Exact block and cube conversion, constant transfer and collision, backward products through nested steps at six indices up to 128, two resolutions and a shifted mean (0.6 s). The infinite series and error bound are analytical. |
| `check_threepoint_collision.py` | II.5.3(iii) and II.5.4(ii), coalescing multipliers | Free multiplier ratio, exact two-mode calculation and monodromy contour moments. The scaled gap tends to 2/sqrt(54) in the sharp example (1.1 s). |
| `check_threepoint_asym.py` | Theorem II.5.3 and Proposition II.5.4: for large \|n\| one simple three-point eigenvalue mu_n(x) near i t_n^3 (t_n = 2 pi n / sqrt 3), mu_n = i zeta_n^3 + O(n^-K) with Gamma(zeta_n) = t_n (averages <b_j> of the Riccati coefficients), independent of x to all orders, no 1/t_n term; two zeros of E_M within O(n^-K); D = lim prod (mu_n - lam) / t_n^6; (v) E_M = 27 lim prod (eps - lam) / t_n^12, so e_3 is a ratio of products | exact (sympy): b_1..b_5, the inversion to t_n^-4; constant coefficients at 50 digits from k_a - k_b = 2 pi i n (no 1/t_n term, unlike (1.13) of Badanin-Korotyaev); numerical: three examples (one with real q_0, their setting), 0 < \|n\| <= 14 by a stable plane method, series and x-independence to 1e-14 relative; product formula to 2e-11; zeros of E_M in U_n by contour moments of a stable h (pair means within 9e-9 of mu_n at n = 14), product for E_M to 4e-11. Proposition II.5.4 (small coefficients: mu_n(x) on an ellipse with the two zeros of E_M as foci): first-order determinant exact (sympy), errors O(h^2) at h = 0.2, 0.05 (ratio 16); for fixed coefficients the splitting is (2/sqrt 3) t_n \|q_1^(n)\| (ratio 0.998 at n = 9), 1/sqrt 3 of (1.15) of Badanin-Korotyaev arXiv:1112.4973. 60 s |
| `check_trace_nonconstant.py` | Theorems I.4.4(ii) and I.4.7 (j = 0, 1, 2) for coefficients with p not constant: the genus-one example of Proposition II.2.4, with xi in closed form from the eigenvectors of J (Proposition II.2.6) | 30 digits, integrals up to R = 1e8 with Richardson extrapolation; agreement 4e-11 at six points x, with all derivative terms of d_6 and d_9 (95 s on 10 cores, the six points in parallel; about 10 minutes on one core) |
| `check_odd_order.py` | Lemma VII.2.1 and Theorem VII.2.2 (odd order n): the Lagrange form from the concomitant, its signature, the three spaces at high energy, sign B(phi, phi) = (-1)^k, |phi|^2, the rank-one density, the eigenfunction expansion | n = 3 against Lemma I.2.2, and periodic operators of order 5 and, since 2026-12-16, order 7 (signature (3, 4), B(phi, phi) < 0: the other case of the signs); the kernel from the projectors of Lemma VII.2.1(iv) to 4e-8; H on a circle of 120 periods (917 exponentials, order 5) and of 200 periods (1527 exponentials, order 7) to 1.4e-8 (about 2 minutes) |
| `check_one_point.py` | Proposition V.2.1: xi(., x0) is unchanged by the reflection (q_1, p)(x) -> (q_1, p)(2 x0 - x); every d_j is even in the derivatives | exact for d_2, ..., d_9 (recursion of the companion paper); numerical for a periodic potential that is not symmetric, to 1.4e-12 (1 s) |
| `check_nonselfadjoint.py` | Proposition II.6.1 (q_0 real, H not self-adjoint): the spectrum in the strip inf q_0 <= Im lam <= sup q_0, the symmetry lam -> -conj(lam), and for periodic coefficients the spectral curve lam(s) = s^3 - <q_1> s + i <q_0> - (i/3) cov(q_0, q_1) s^-2 + ... | exact inversion of the series (sympy); the eigenvalues of a non-Hermitian matrix on a circle of 40 periods; the central Floquet multiplier from forward and backward integration, up to Re lam = 1e4. Part D checks cyclic symmetry, pointwise diagonal coefficients through order four and period averages through order five in Q(omega). |
| `check_borg.py` | Section 6: Lemma I.4.6 (the coefficients d_6, d_7, d_8 of log(G_H/G_0), and d_9 for Theorem I.4.7), Theorem V.5.1 (xi is the free xi-function, up to a shift, only for q_1 = 0 and constant p) and Theorem V.5.2 (xi does not depend on x only for constant q_1 and p) | exact (sympy, with the recursion of `checks/check2.py`); 40 digits for constant coefficients; ODE integration for three examples (about 2 seconds) |
| `check_local_bm.py` | Theorem V.5.3 (local Borg-Marchenko theorem for the Weyl functions m_1, m_2 of (-inf, 0]): A. the last step of (iii) => (i), that a lambda-independent T with A T = T_x + T A~ and T(0) = 1 forces T = 1 and equal coefficients; B. coefficients equal on [-1, 0]: the fit of log|Delta m_j| against r(lambda) gives the exponent a = 1 to 0.6% on four rays, inside the bounds of (ii); C. on lambda in iR_+ the quantity of (iii) gives back the interval of agreement b = 0.5, 1, 1.5 to 0.015; D. the same computation for Schroedinger reproduces e^{-2 Im(z^{1/2}) a} of Gesztesy-Simon (CMP 211, Theorem I.2.3); E. the cone of the proof | exact (sympy); ODE integration, with psi ^ psi~ integrated by its own equation; 8 seconds |
| [check_weyl_response.py](spectral/checks/check_weyl_response.py) | [Theorem V.5.6](bsq_5_recovery_nonuniqueness.pdf#page=50), one Weyl ratio and its variation under the second flow | Symbolic jet compatibility, endpoint expansion, constant and pole examples. Periodic Floquet differences at three energies recover the other ratio within 2e-11 | 1.7 s |
| [check_compact_weyl.py](spectral/checks/check_compact_weyl.py) | [Proposed compact-support extension of V.5.5](notes/compact-weyl.md), outside the paper | Symbolic seed equation and free tail. Direct integrations for three measurements and four energies including a complex seed, maximum discrepancy below 1e-11, 4 s |
| `check_weyl_fibres.py` | Theorem V.5.5, exact nonuniqueness for any single fixed linear combination of the two Weyl functions | Symbolic transformation, both endpoint maps, explicit free solution, Taylor factors in V.5.4(ii). Independent integrations on a nonconstant background at three energies and three choices of data give maximum error below 3e-9 from −16. About 1 s |
| `check_weyl_fibres_iterate.py` | Theorem V.5.5, independent test (Claude), including the iteration of (i) and of (ii) | Background q_1 = 0.3 + 0.8 cos 1.3x, p = 0.5 sin 0.7x - 0.2 cos 2.1x; seeds integrated backward with tau, Weyl functions forward from -18; (i), (ii) with h = 0.6 - 0.4i (also at the seed energy), (i) twice and (ii) twice agree with the formulas to 2e-8 | 3 s |
| `check_weyl_one.py` | Proposition V.5.4 (one Weyl function): A. first variations of m_1, m_2 at zero coefficients for q_1 = x^j, p = x^j (j <= 13): blind exactly for q_1 = x^(3 mod 6), p = x^(5 mod 6) (m_1) and q_1 = x^(1 mod 6), p = x^(3 mod 6) (m_2), and the four kernels of (i); B. formal nonlinear continuation of the blind directions to order eps^13 (no obstruction); C. the truncated series cut off below -1: \|m_1 - zeta\| e^{3/2 zeta} <= 0.021, \|m_2 - zeta^2\| e^{3/2 zeta} <= 0.018 on iR_+, against zeta^-3 for a visible perturbation | exact (sympy, fractions); DOP853; 2 seconds |
| `search_elliptic.py` | The search behind the genus-4 example: for q_1 = -s wp(x), q_0 = 0, an operator of order 4 commutes with L_3 only for s = 3, and one of order 5 for s = 3 and s = 24. With `--extended`: a parameter gamma of weight one in q_1 and q_0 = gamma (b wp + e gamma^2) gives b != 0 only for s = 3 (orders 4, 5), and s = 8, 15 commute with nothing up to order 14 (orders tested) | exact (sympy), a few seconds; 20 s with `--extended` |
| `check_reality_flows.py` | Section 2: P_r^* = (-1)^r P_r, and the flow t_r keeps q_1 real and q_0 imaginary for real t_r (r odd) or imaginary t_r (r even), for r = 1, 2, 4, 5, 7, 8 | exact, L_3^(1/3) as a pseudo-differential series. Since 2026-12-16 its computation is in functions (`cube_root`, `main`), so `check_stationary_analytic.py` can import it |
| `check_trace_xi.py` | Theorem I.4.4(i) (first trace formula): the integral of xi - xi_0 against y^2/(lambda^2 + y^2) tends to (2/3) Im q_0(x); and Theorem I.4.4(iii): the odd kernel gives q_1(x)/4; for a smooth periodic potential with imaginary q_0 | monodromy matrix; 6001 values of xi (18 s); agreement about 1%, slow convergence; output in `trace_x0.3.log.txt` |
| `check_mult3.py` | Lemma I.2.2 (Lagrange identity) and Proposition II.2.1 (periodic coefficients): multipliers at conj(lambda) are 1/conj of those at lambda; the Green's function is i psi_- conj(chi_+) / B(psi_-, chi_+); where the three Floquet multipliers are distinct and of modulus one, G(x, x, lambda + i0) = i abs(psi)^2 / B(psi, psi) and xi = 1/2. Also the integral behind the remark on fractional powers in Section 4 | monodromy matrix, for a periodic potential with no curve (10 s); agreement 1e-13 off the real axis, 1e-8 on it |
| `check_xi_mult3.py` | Proposition II.2.1(iii): xi = 1/2 on the spectrum of multiplicity three, a second test with a large periodic potential that has no curve (q_0 imaginary, nonzero) | monodromy matrix; 62 points of the multiplicity-three set, four values of x (4 s) |
| `check_xi_const.py` | The example with constant coefficients after Proposition II.2.1 (q_1 = 3, q_0 = 0.7i): xi = 1/2 on the multiplicity-three interval (-2.7, 1.3); Theorem I.4.4(i) and (iii), and the coefficient -(5/96) q_1^2 of the remainder in (iii) | exact residue formula in 30-digit mpmath, compared with the k-integral (about a minute) |
| `check_xi_boundary.py` | Proposition II.2.5 and Corollary I.4.3 for algebraic Green's functions: the terms of xi at +/- infinity, the even part -(2 sqrt3 / 9 pi)(p'' + q_1 p) abs(lambda)^(-5/3), and Theorem I.4.4(ii) without a remainder. Constant coefficients and genus one | 40-digit mpmath, residue formula and Proposition II.2.2(i); the integral to 4e-12 (5 s) |
| `check_lame_bands.py` | Proposition II.2.2(v): the band is the spectrum of multiplicity three, via the Lame (n = 1) Hill equation for the eigenvalues of P_2 | Lame bands at 93 energies; L_3 and Hill multipliers compared at 8 values of lambda (3 s) |
| `check_hill_benchmark.py` | Benchmark of the monodromy-projector method on second-order Hill operators, where the answers are known: the Lame Green's function, xi = 1/2 on bands and 0 or 1 in gaps (Gesztesy and Simon), and the Gesztesy-Simon trace formula V = E_0 + int (1 - 2 xi) for the Mathieu potential V = 3 cos 2 pi x | monodromy projector; band edges from Hill's Fourier matrix; trace formula to 1e-8 (20 s) |
| `check_resolvent_coeffs.py` | Part I, Lemma 4.6 and Theorem 4.7. Formal WKB calculation of a_2 through a_11 by default. The argument K sets the last a_k and yields b_k through K − 2. | Exact SymPy comparison of i^(-k) b_k with the polynomials d_2 through d_9 tested separately by `check_borg.py`. Also checks constant coefficients and the second-order Lamé formula. |
| `check_trace_higher.py` | Theorem I.4.7. Extrapolated first and second moments, plus the closed contour and exact boundary moments for q_1 = 0, p = ±0.7 and j = 0, 1, 2, 5. | 30-digit mpmath. Richardson extrapolation in R^(-2/3) for constant coefficients and genus one (first moment only for genus one). Absolute tolerances are 1e-5 for extrapolation and 1e-24 for the translated free operator. |
| `check_trace_periodic.py` | Theorem I.4.7 (old 4.6) for j = 1 and j = 2 with coefficients that are not finite-gap: the periodic potential with no curve of `check_center.py`, at x = 0.3 | xi from the monodromy matrix for abs(lambda) < 300 and from Weyl solutions for 300 < abs(lambda) < 1e5; the tail from the expansion of Corollary I.4.3, with d_8, d_10, d_11 exact (d_10, d_11 from `check_resolvent_coeffs.py 13`) and two more terms fitted. j = 1: 988.382139 against -d_6 = 988.381846 (relative 3e-7); j = 2: 147666.56 against -d_9 = 147668.56 (relative 1.4e-5); the numerical remainders confirm d_8 to 8e-4 and d_11 to 2e-4 (40 s on the 10 cores of an M4, in parallel over the energies) |
| `check_periodic_resolution.py` | Proposition II.3.3 (first stated as a remark after Proposition II.2.6): the spectral resolution at all energies for periodic coefficients with no commuting operator, with Floquet solutions and the monodromy matrix. q_1 = 40 cos 2 pi x + 10 sin 4 pi x, p = 10 sin 2 pi x + 1/2, all at abs(lambda) <= 40, far below the range of Theorem I.4.5 | three multipliers of modulus one exactly on [-3.90, 2.25] (grid of step 0.05), one elsewhere; the matrix of B diagonal there with one positive and two negative entries; the densities of rank one and three at lambda + 1e-6 i from Lemma I.2.3 alone, to 5e-7; H on a circle of 240 periods (a Hermitian matrix of size 2751), with Gaussian windows inside the spectrum of multiplicity three and on both sides of it: agreement 1e-8 (30 s on 10 cores, in parallel over the energies) |
| `check_scattering.py` | Proposition IV.2.1 (coefficients of compact support): B(psi, chi) = 3 zeta^2 D; int (G_H(x, x, lambda) - G_0) dx = -D'/D; the bounded solution is transmitted with the factor T = conj(D)/D of modulus one; the time delay int (abs(phi)^2 - (1/3) abs(lambda)^(-2/3)) dx = d(arg T)/d lambda; the expansion of log D through zeta^-5; which densities are conserved by the Boussinesq flow. Part B is also the test of Theorem I.4.5(iii) for coefficients that are not periodic | two smooth bumps for q_1 and two for p, support [-1.5, 1.5]; ODE integration; (ii) to 4e-7, T to 2e-11 with abs(D) between 0.76 and 0.94, the time delay to 1e-6; exact (sympy, Euler operator) for the conserved densities: q_1, q_0, q_0 q_1 and the density of A_8 are conserved, d_6 is not. Part E, for Proposition IV.2.1(vi): det(1 + (H - H_0)(H_0 - lambda)^-1), computed on L^2(-a, a) from the kernel V_x G_0(x, y) by the trapezoidal rule with one extrapolation, equals D(lambda) from the differential equation to 4e-11 at six lambda. Parts F to H, for Proposition IV.2.2 (every real energy): the identity k^2 abs(alpha)^2 = 2 Re(zeta^2 D conj(beta)); the trace identity, T = conj(D)/D and the time delay at lambda = +-0.3, +-1, +-4, +-15, far below the range of Theorem I.4.5; xi_K = (1/pi) arg D(lambda + i0) jumps by 2/3 at 0, arg D followed along the whole real axis returns to 0, and log D(z) = int xi_K(t)/(t - z) dt to 5e-10 at four z; an eigenvalue in the continuous spectrum for the even pair q_1 = s bump(x/a), p = 2 bump(x/a), a = 3/2, at lambda = -19.5957892927, s = 36.0844744518 (D and alpha vanish to 4e-13, psi = beta chi to 9e-13, D' from the eigenfunction to 4e-12), and the Levinson count N = 1.000000000 for it and N = 0.000000000 for the first potential (several minutes) |
| `check_sheets.py` | Proposition II.3.1 (the diagonal Green's function on the three sheets of the curve): the three values over one lambda add up to zero; the symmetry under (lambda, eta) -> (conj lambda, conj eta); the cubic equation; the product of the three values is (i/27) M / E with E the monic discriminant, and sum beta_l^n - sum mu_j^n = 3 n d_3n for the roots beta_l of E and mu_j of M; the values on the real axis; xi -> 1 at the right end and xi -> 0 at the left end of each band of multiplicity three, with a square-root law | the two examples of `check_commuting.py` (genus 4 and genus 1): exact (sympy) for the cubic, M, E and the power sums for n = 1, 2, 3; numerical for the rest, to 4e-7 or better; the band ends also for the periodic potential with no curve of `check_periodic_resolution.py`. Part E, for Proposition II.3.2 (the same statements for periodic coefficients, with the monodromy matrix and the Floquet multipliers), on that potential: G_H computed without Floquet theory against the sheet of the largest multiplier to 3e-13; symmetry, the formula with B, the sum and e_3 = i NN / DD to 2e-12; the discriminant DD real, negative exactly where three multipliers have modulus one; the values on the real axis to 2e-7; two complex zeros of NN where a Floquet solution vanishes at x (a few minutes) |
| `check_stationary_analytic.py` | Lemma I.2.5: [P_m, L_3] = E_1 d + E_0; the linear parts of E_1, E_0 are the remainder of u(xi)((xi + K)^m - xi^m) modulo (xi + K)^3 - xi^3 (plane waves), the determinant of the coefficients of the highest derivatives q_1^(m), q_0^(m-1), q_1^(m+1), q_0^(m) is 3^(1-m), and the nonlinear terms have lower order. So the stationary equations can be solved for the highest derivatives and their solutions are real analytic. Also the two equations for m = 2 with the lower flow c_1 P_1 | exact, for m = 1, 2, 4, 5, 7, 8, with L_3^(1/3) from `check_reality_flows.py` (20 s) |
| `check_genus_one_unique.py` | Proposition V.2.2 (xi at one point, genus zero and one), the identities of the proof: an operator of order two that commutes with L_3 is alpha P_2 + b_1 P_1 + c; the stationary equations reduce to w''' = 12 w w'; the curve eta^3 + eta (A - 3 gamma lambda) + lambda^2 + b lambda + C and its Weierstrass form mu^2 = -(y^3 - (g_2/4) y - g_3/4); the comparison of coefficients that gives equal parameters; the rational curve for constant coefficients | exact (sympy), a few seconds. The statement itself is a uniqueness statement and has no numerical test |
| `check_divisor.py` | Proposition V.2.3 (xi at one point for genus at least three, and the divisors of real bounded coefficients), on the genus-4 example q_1 = -24 W, p = 0 at x_0 = 0.37: the divisor D(x_0) of four points and the numerator N of the Green's function from them; the motion of the points in x; the sign of N / F_eta on the real points and the Stokes identity (the real points bound a half of the curve); the 16 divisors with the same D + tau D; the range of q_1 and p over all coefficients with this curve | the points are moved by equations of Dubrovin type, with a detour in the complex x-plane around collisions of two points; against D(x) from J to 9e-10. The integral of lam^2 dlam / F_eta over the real points is -1e-12 with the boundary orientation and 0.59 with the orientation of increasing lambda. All 16 divisors give real coefficients without poles and with the period of W (imaginary parts at most 2e-5, at most 1e-9 where no two points come close); the Floquet discriminant of the new operator equals that of H to 9e-9 and its Green's function at (x_0, x_0), from its own monodromy matrix, equals that of H to 2e-8; N'(x)/N(x_0) >= 0 at 3900 real points; any two of the 16 pairs differ by at least 0.38; eight have p not constant. Sampled linear program estimates the q_1 range as [-24.14, 72.81] and the maximum of abs(p) as 30.92, uncertified (about 3 minutes) |
| [check_divisor_slopes.py](spectral/checks/check_divisor_slopes.py) | [V.2.5–6](bsq_5_recovery_nonuniqueness.pdf#page=13), a fixed linear combination of slopes | Exact elimination and 200-bit balls for 20 and 70 complex choices. At t = 0 the mixed slope separates the 16 real choices even though q₁′ has ties. At t = 1 the minimum gaps for q₁′, p′ and q₁′ + 2p′ exceed 0.093, 0.100 and 0.800. Flow error below 6.5e-9 (about 1 s). |
| [check_green_jets.py](spectral/checks/check_green_jets.py) | [V.2.8](bsq_5_recovery_nonuniqueness.pdf#page=18), recovery including exceptional energies | Exact determinant and elliptic identities and real-root counts. Taylor equations in 320-bit balls for all eight splits | 0.6 s |
| [check_ordinary_jets.py](spectral/checks/check_ordinary_jets.py) | [V.2.9](bsq_5_recovery_nonuniqueness.pdf#page=21), sharp ordinary derivative cutoff | Exact recurrence and perturbation at an elliptic turning point. Two 384-bit divisor evolutions | 0.5 s |
| [check_many_fibres.py](spectral/checks/check_many_fibres.py) | [V.2.10](bsq_5_recovery_nonuniqueness.pdf#page=22), prescribed sampling obstruction | Exact discriminants and root counts, numerical continuation, 800-bit Taylor equations for one to three exceptional energies | 1.5 s |
| [check_divisor_loop.py](spectral/checks/check_divisor_loop.py) | [V.2.7](bsq_5_recovery_nonuniqueness.pdf#page=17), obstruction to continuous scalar recovery | Exact quartic and discriminant counts. Tracking at 128 and 512 steps gives the same transposition, moving 8 of 16 admissible choices (0.3 s). |
| `check_soliton.py` | Proposition V.2.4 (order two with a singular curve: the soliton on a constant background): the eigenfunctions psi(x, k) = e^(ikx) (k - k_c + i kappa tanh), the singular point of the curve and its discriminant, the form B and the Green's function on the curve, the embedded eigenvalue lambda_b with its residue, the trace identity with D = (k - conj k_1) / (k - k_1), the transmission factor, the decaying case | exact (sympy); and G_H(x, x, lambda) from Weyl solutions computed by integrating the differential equation, for two sets of parameters at 12 values each, to 3e-13. The uniqueness statement (iv) has no numerical test |
| `check_embedded.py` | Proposition IV.2.3 (coefficients of compact support with an eigenvalue at a prescribed real energy): the formulas q_1 = 3 t^2 - s^2 - 2 s' and p = -lambda_0 - 2 s^2 t - 2 t^3 - 3 s t' - s' t - t'' for arbitrary functions s, t; the soliton as a special case | exact for the formulas; for three choices with lambda_0 = -8, 3, -2, D(lambda_0) and alpha(lambda_0) from the differential equation alone vanish to 4e-12, and the Levinson-type formula counts one eigenvalue (1 min) |
| [check_soliton_zero.py](spectral/checks/check_soliton_zero.py) | V.3.3, a hidden eigenvalue at zero | Exact Gram system and second derivative for arbitrary positive weight, plus independent integrations of the cubic for two and three solitons. About 6 s |
| `check_transform.py` | Theorem V.3.1 and Propositions V.3.2, V.3.3 (double commutation for H, what xi at one point does not see, eigenvalues at prescribed real energies, N solitons): the identities for arbitrary coefficients; the periodic example q_1 = 9 r^2 (2 cos t - 1)/(2 - cos t)^2, p = 0 with xi(., 0) = xi_0 and the Floquet multipliers of i d^3; a general periodic background; a decaying example; two added eigenvalues; the 2^3 choices for N = 3 | exact for the identities and the example; Green's functions from Weyl solutions or the monodromy matrix of the new operator alone, 1e-11 or better, atom masses 1e-7 |
| `check_schrodinger_flip.py` | Part V, Section 3 (status note of Theorem V.3.1): the Schroedinger analogue of Theorem V.3.1(iii), the Dirichlet flip of Gesztesy, Simon and Teschl (J. Analyse Math. 70, 1996, Remark B.3(i)), keeps G(z, x0, x0); Mathieu potential 6 cos(2 pi x), first two gaps | floating point (solve_ivp, rtol 1e-12): discriminants 6e-13, G at x0 2e-12, G at x0 + 0.3 changes by 0.7% to 140%; the free case G = i/(2 sqrt z); 3 s |
| [check_two_sites.py](spectral/checks/check_two_sites.py) | V.4.1, preserving both sites | Free and perturbed roots of the two-point determinant, full Green matrix for the periodic transform, 0.6 s |
| [check_hidden_sites.py](spectral/checks/check_hidden_sites.py) | V.4.2, an invisible eigenvalue at uniformly separated sites | Prescribed zeros and the insertion by symbolic differentiation (sympy); full Green matrices at three sites from both differential equations; 3 s |
| [check_hidden_many.py](spectral/checks/check_hidden_many.py) | V.4.3, several eigenvalues hidden at the same sites | Fits two right solutions, checks both insertion orders and compares full Green matrices for all subsets at two complex energies. A finite scan cannot certify the absence of other eigenvalues. About 24 s |
| [check_hidden_composition.py](spectral/checks/check_hidden_composition.py) | V.4.3, three energies and three sites | Fits from the rounded 3b data with variational equations. Tests the original global ratio against 1e-7 by matrix products and direct integrations. About 8 s |
| [check_hidden_subsets.py](spectral/checks/check_hidden_subsets.py) | V.4.3, all eight subsets on the new fit | Tests site jets, insertion order and full Green matrices at three complex energies. About 76 s |
| `stress_hidden_precision.py` | V.4.3, rounded right interval at −3 | Optional 30-digit Taylor calculation, two orders compared with DOP853. About 12 s |
| [check_insertion_sum.py](spectral/checks/check_insertion_sum.py) | [V.4.5](bsq_5_recovery_nonuniqueness.pdf#page=43), spectral measure removed by an insertion | Constant examples with one and three branches, periodic overlaps, sum and height derivative, 13.4 s |
| [check_insertion_threeband.py](spectral/checks/check_insertion_threeband.py) | [V.4.5](bsq_5_recovery_nonuniqueness.pdf#page=43), independent test (Claude, #36) across a three-channel band: all waves counted, the sum rule gives 1.000084, 1.000012, 1.000048 for three insertion energies | floating point; X_u by quadrature and geometric series; sine maps at band edges, fitted tail; about 14 s |
| [check_hidden_weights.py](spectral/checks/check_hidden_weights.py) | V.4.3(iii) and Remark V.3.8, independent masses of the hidden eigenfunctions | Exact algebra and a free integral, then numerical ODE solutions, sequential and Gram formulas, masses and second derivatives at two sites. About 1 s |
| `check_background.py` | Theorems V.3.4 and V.4.1 (short-distance separation of eight candidates, N solitons at real energies on a background with a nonsingular curve of genus g; what xi at one point leaves open: 2^(g + N) choices) and the phase shift of the background. Genus one, N = 2: the formulas, the residues and the sign of the differential theta#, the 8 choices of zeros. Genus four (the background of `check_divisor.py`), N = 1: the 32 choices | closed formulas with Weierstrass functions for genus one, linear algebra on the curve and the flow of the divisor for genus four; in all 40 cases the constants c_j are positive, the background is real, and G_H(x0, x0, lambda), computed from the new coefficients alone, agrees: 2e-14 for genus one, 2e-8 for genus four (about 1 minute). The converse (iv) has no numerical test |
| `check_wave_operators.py` | Proposition IV.2.2(vi) (wave operators for coefficients of compact support, S = T(H_0)) | pseudospectral H on a circle (L = 300, 6144 points); Gaussian packets evolved by exp(-itH) against the prediction from T: errors 3e-8 to 2e-6, against 0.08 to 0.66 with T = 1 (about 2 minutes) |
| `check_dn_normalization.py` | The comparison of Proposition V.2.3 with the KP1 theorem of Dubrovin and Natanzon: their Omega of (3.22) is -theta (jets in -i d), their Gamma^+ is K^+, their boundary orientation is the opposite of Stokes'; the signs cancel | exact (sympy): the general identity, constant coefficients, the Weyl sheet of the free operator |
| `check_decay.py` | Proposition IV.3.1 (coefficients that decay: Jost solutions, D, its continuation across the real axis, no reflection, nonzero eigenvalues as the nonzero real zeros of D, accumulating only at 0) | (A) the decaying soliton of Proposition V.2.4: D from the Volterra solutions against (K - conj k_1)/(K - k_1) to 3e-13 at 13 energies, the eigenvalue, D' there against the integral formula; (B) conj(D)/D against the explicit transmission factor to 1e-10; (C) coefficients decaying like x^-2: convergence of D in the cut-off L (order 1/L), and log D against -int q_1/(3 zeta) at high energy; (D, 2026-12-18) the continuation of D to C minus the ray -i[0, infinity) for integrable coefficients: the soliton below the axis against the closed form to 3e-13, the x^-2 coefficients below the axis converging in L, Cauchy's formula on a circle crossing the axis (9 seconds) |
| `check_decay_l1.py` | Proposition IV.3.1(iv) for coefficients with algebraic tails: D'(lambda_j) at the embedded eigenvalue of an IV.2.3 example against the exact L^2 mass 2K_1(2); a Fourier box evolution against the scattering phase T = conj(D)/D | Volterra D from +-L, L = 40 to 320 (error 2.8% to 0.35%); 1024-mode box, t = 1, 2.5 (finite box: completeness not tested) | 5 s |
| `check_decay_moments.py` | Part IV, Proposition 3.3 (prop:moments): 0 is not an eigenvalue under int(abs(x) abs(q_1) + x^2 abs(p)) < inf on a half-line; original nonresonant test of continuity of n at 0 (see the stronger conclusion below) | sympy: the Euler-variable system dV/dtau = (A_0 + R)V and the eigenvectors of A_0; q_1 = 2(1+x^2)^-2, p = x(1+x^2)^-5/2 + (1/2)(1+(x-1)^2)^-2 (algebraic decay): smallest Gram eigenvalue of the zero-energy solutions grows like L at both ends; Euler example p = 10/x^3, u = abs(x)^(-1-i) square integrable (weights sharp); n(zeta) -> n(0) = 0.758 - 0.223i. Exact zero eigenfunction for integrable coefficients outside the moment hypothesis. 1.8 s |
| [check_resonant_moments.py](spectral/checks/check_resonant_moments.py) | [IV.3.3(ii)–(iii)](bsq_4_scattering_embedded.pdf#page=24), finiteness under the first moment of q₁ and second of p, including a bounded zero-energy solution. Sharp lower bound 1/3 for the resonant limit and a phase count | Free and one-soliton checks, exact zero-mode substitution and a slowly decaying resonant example. Maximum error on three rays decreases from 0.237 to 0.00961. About 1 s |
| `check_constant_c.py` | Theorem I.4.5: the explicit constant C = 4.45 including absence of zeros | exact positive leading minors in both time directions, roots for the original bounds (sympy), the norm identity for R_1 in 200 random cases; for four periodic pairs with M ≤ 1 at lambda = +-4.45 and +-23.3: one multiplier of modulus one, B(phi, phi) < 0, and phi without zeros; the lower bound 1.3849 from q_1 = p = 1; E. the lower bound for the theorem as stated (the rate mu in (i)): lambda_* = 1.9498 for q_1 = 1, p = -1, from a polynomial, confirmed by Floquet multipliers, and no larger value on a grid of constant coefficients (4 seconds) |
| [check_critical_green.py](spectral/checks/check_critical_green.py) | I.4.9, one-sided endpoints, sign of the diagonal and strictly positive density | Symbolic flux and null identities, constant cubics, nonsymmetric periodic pairs and 600 switched pieces. About 2 s |
| [check_sharp_threshold.py](spectral/checks/check_sharp_threshold.py) | I.4.8, sharp multiplicity threshold 1 + 2/(3 sqrt 3) | Exact rank-one corner, remaining minors, affine extension and constant example. Tests both signs and shifts against the ordinary jet on a nonconstant example. About 3 s |
| `check_cubic_forms.py` | Proposition I.4.8, constant shifts from 1.405, absence of zeros from 1.70 and the original rate from 2 in units of M_0 cubed | Verifies the modified jet identity and all four rational matrices, principal minor bounds for all coefficient corners, both energy signs and shifts, the restrictions at a zero and the rate comparisons. 0.3 s |
| `check_lyapunov_threshold.py` | Earlier computer proof of the 1.55 M^3 bound in I.4.8, retained for comparison | Hermitian forms A from a semidefinite program (cvxpy), rounded to rationals; positivity of A N + N^* A at the eight extreme points proved by Sylvester minors in ball arithmetic (python-flint) on 128 arcs of arg lambda in [0, pi] (first splitting) and at arg 0, pi (second); exact inertia by Descartes' rule; controls: infeasible at 1.3 (constant pair (1,-1)), one real wave number for constant coefficients at +-1.55, Floquet moduli (<1, 1, >1) for three periodic pairs with M = 1 at +-1.56 (13 seconds) |
| [check_floquet_rates.py](spectral/checks/check_floquet_rates.py) | I.4.5(i), forward and backward rates | Constant roots through absolute energy 100, moderate periodic transfer and regressions for both signs in one grid cell, grid ceiling and incomplete solves. About 2 s |
| `search_constant_c.py` | I.4.5(i), search for the largest failure of the prescribed rate in units of M cubed | Differential evolution over trigonometric polynomials. The original K = 1, 2, 3 runs found nothing above 1.94986. Revised search integrates in both directions. The mesh can miss short intervals |
| `search_cubic_threshold.py` | Proposition I.4.8, earlier exploration of constant shifts below 1.405 M_0^3 (exploration, not run by run_checks) | Common quadratic forms at the four corners (SDP) exist from about 1.4037, not at 1.4035; the binding pair is q_1 = 1, p = +-1; two- and three-piece periodic switchings never grow slower than the constant corner, so no periodic multiplicity-three band was found above 1 + 2/(3 sqrt 3); 9 s |
| `explore_insertion_offset.py` | Direction 3 (strictness in VII.(4)), exploration, not run by run_checks: one eigenvalue inserted by double commutation into a one-channel periodic background. The mass-normalized far-left offset M satisfies M'(0) = (excess mass)/|flux| at E = 0.6, 1, 3, -2; the geometric-mean offset <log abs P> differs from it by 0.08 to 0.5 per cent, a normalization term that cancels along a chain of insertions (zero on the free background, where all three agree with the closed form of VII.5.6). Second part: the sum rule (1/2 pi) int dm/|b| dE = -1 (the inserted eigenvalue takes one state from the channel) on a background with one channel at every energy, lam0 = -3, 0.5, 2, 7: -1.0000 to 2.4e-4 (tail-limited; free background -1.00003) | floating point (DOP853, 4001-point grid, central differences in eps = 1e-5; Gauss-Legendre in k = E^(1/3) with a fitted tail); about 22 s |
| `check_constant_cn.py` | VII.2.2, one threshold for the spectral and no-zero conclusions | Ball enclosures for odd orders 3 through 11, perturbation norm, exact fifth-order matrix and weighted bounds for higher orders. Periodic tests at both signs in orders 5 and 7 include Cauchy averages of the continued kernel. 3 s |
| `check_odd_projector.py` | VII.2.3, formal spectral projectors | Independent recursion from invariance and idempotence reproduces the fifth-order coefficients through weight five including derivatives, and checks the first two missing powers for constant coefficients in orders 3, 5 and 7. 1.7 s |
| `odd_resolvent.py` | Theorem VII.2.3: the formal diagonalization for odd order n (any n), the series r of the (1, n) entry of the formal projector, and the coefficients c_m of log(G_H/G_0) | 50 digits (mpmath), coefficients identified in Q(sqrt 5) by integer relations; `python odd_resolvent.py n order` prints them. n = 3 against Theorem I.4.7 (in `check_trace_odd.py`). Order 10 in 1.5 s |
| `check_trace_odd.py` | Theorem VII.2.3: the expansion of G_H and the trace formulas for odd order, and the explicit formula for n = 5, j = 0 | (A) n = 3: c_6 = -d_6, c_9 = i d_9 (exact); (B) n = 5, constant coefficients, G_H in closed form from the roots of the symbol: expansion to 0.68 |zeta|^-15, j = 0 to 5e-12, j = 1 to 1e-7; (C) n = 5, periodic coefficients, xi from the monodromy and from the projector of Theorem VII.2.2(iv): the two methods agree at +-3000 to 2e-10, and the regularized integral at R = 1e7 matches the limit 3.357 (dominated by (2/5) b_xx) to 3e-5. 4 minutes in all on 10 cores (Part C in parallel over the energies; 15 minutes on one core) |
| `check_trace_odd7.py` | Theorem VII.2.3 for order n = 7 (the first test beyond n = 3, 5): A. the series (h_j against symmetric_operator; c_1 = 0; c_m real for even m, imaginary for odd m; e enters the zeroth formula as -(6/7) e); B. constant coefficients: the expansion (i) to m = 16 against G_H from the roots of the symbol, and the trace formulas (iii) for j = 0, 1; C. variable coefficients (frequency 0.15): log(G_H/G_0) at lam = i y and y e^{i pi/4}, y = 1e5 ... 1e9, against the series, which tests c_7 with its derivative terms | exact roots and quadrature (j = 0 to 5e-10, j = 1 to 7e-5 at R = 1e5); projector with scaled jets, remainder 0.06 to 0.10 |zeta|^-3; 13 seconds |
| `parallel.py` | (helper) `pmap`: maps a function over independent inputs on all cores of the computer; `PARALLEL=0` runs it in one process | used by `check_trace_odd.py`, `check_trace_nonconstant.py`, `check_trace_periodic.py`, `check_floquet_average.py`, `check_periodic_resolution.py` |
| `check_expdecay.py` | Proposition IV.3.2 (exponential decay: n analytic near zero energy, finitely many eigenvalues, 0 not an eigenvalue, the trace formula, the expansion of log D, the spectral shift function and the eigenvalue count) | (A) exact for the decaying soliton: the trace formula and the expansion of log D through zeta^-5; the eigenvalue count (N = 1, m = 2) and the time delay to 1e-10. (B) q_1 = 2 sech^2 x, p = sech x tanh x + (1/2) sech^2(x - 1): n analytic near 0 (Cauchy's formula, 8e-10), n(0) = 2.57, so m = 0, count N = -0.001 (no eigenvalue), log D against its expansion (remainder times abs(zeta)^6 at most 0.003). 73 s |
| [check_eigen_tree.py](spectral/checks/check_eigen_tree.py) | [IV.4.1](bsq_4_scattering_embedded.pdf#page=26), angular mean and linear construction | 128-bit ball enclosure of slope 5.1421317796–5.1421317797. Free and bump checks. Arrangement through 1024, retuned trees for N = 3, 4, 8 with independent matching error below 5.2e-10. Sampled complex circles for 3 and 4. Uniform contraction and exact removal of extra eigenvalues rely on the proof. 6 s |
| `check_eigen_count.py` | Earlier IV.4.1(i) estimate for compact support, N <= c_1 + c_2 a M (c_1 about 2.80, c_2 about 14.3), by Jensen's formula for the entire n(zeta) | the constants and the cone condition; n against D (5e-12) and entire (Cauchy, 2e-8); four random pairs (a M = 1.5 to 16) and the pairs of `check_control.py` with 2 and 3 eigenvalues: lower bound at K M, upper bound on the circle, zeros of n in the disc by the argument principle between N and the bound (bounds 24 to 232; the pairs with 2 and 3 eigenvalues give 87 and 95, so the bound is far from sharp). 6 minutes on 10 cores |
| `check_eigen_gluing.py` | IV.4.1(ii), earlier fixed-gap gluing tests with one retuned pair per eigenvalue | one copy (the certified even pair plus an odd term): d = alpha = 0, the 3 x 3 derivative of gamma invertible, d' != 0; the coupling of copies against the gap (rate 2.62 > gamma_0 = 2.32); chains of N = 2, 4, 8 at gap 1 retuned by Newton's method and checked by DOP853 through the whole pair (2e-10), N/(a M) = 0.095 to 0.086; `--big`: N = 16, 32, 64. 37 s (`--big`: 39 minutes on the Mac mini, N/(a M) = 0.083 at N = 64) |
| `check_sum_rules.py` | Proposition IV.4.2: sum rules. (i) int w_n log D(t + i0) dt - Gamma_n(R) -> i pi A_(n+3)/n for the weights w_n = zeta_+^n / t; (ii) the power sums of the eigenvalues as regularized moments of the time delay | (A) the decaying soliton, D in closed form, 20 digits: (i) for n = 1..7 (2e-8 for n = 1, 1.3e-13 otherwise), (ii) for j = 1..4 against lam_b^j (2e-9), the real form for n = 1 (3e-9); (B) the pair of bumps of `check_scattering.py`, D from the ODE: (i) for n = 1..5, errors 2e-9 to 5.5e-3 at R = 64000, as predicted by the first unknown term; (C) (ii) with an embedded eigenvalue at -8 (compact support, coefficients of Proposition IV.2.3), D' exact by the variational equation: j = 1 to 2.8e-7, j = 2 to 0.012 by a fit in powers of R^(-1/3). About 2 minutes (part C uses all cores) |
| `check_embedded_certified.py` | The eigenvalues of the even example after Proposition IV.2.2 (q_1 = s beta(x/a), p = 2 beta(x/a) and p = 0), a computer-assisted proof | ball arithmetic (python-flint): the equation with its derivatives in lam and s, Gronwall near -a, Taylor steps with Cauchy-majorant tails; Krawczyk test for (r, w) on a box of radius 1e-12; psi(0) != 0, enclosures against the floating-point solver to 9e-13. 7 s |
| `check_control.py` | Theorem IV.2.4 (transfer matrices at finitely many real energies prescribed arbitrarily; any finite set of nonzero real eigenvalues for coefficients with support in any given interval): the equation as a control system in the jets (u, u', u'' + q_1 u/2), the relations of the proof, the generated Lie algebra for up to four energies; pairs with support in [-3/2, 3/2] and the eigenvalues {-8, 3} and {-8, 3, 20}; prescribed values of D at two energies | exact for the algebra; numerical for the examples (D/beta below 1e-10, number of eigenvalues 2.000000000 and 3.000000000) |
| [check_fixed_transfer.py](spectral/checks/check_fixed_transfer.py) | [IV.2.4 and IV.2.6(iv)](bsq_4_scattering_embedded.pdf#page=12), compatible transfers and exact point spectrum | Checks the Lie algebra basis, two conjugates of Y and triangular threshold formula. Preserves all entries at −8 to 2.1e−12 while removing the match at 3 in a numerical example. About 2 s |
| `check_exact.py` | Proposition IV.2.5 (the transfer matrices at different real energies vary independently unless an operator of an order not divisible by 3 commutes with L_3; the rank is 8N minus the number of such orders up to 3N - 4) and Theorem IV.2.6 (exactly prescribed eigenvalues for compact support): the identities of the proof; ranks for zero, constant, genus-one, genus-four and polynomial coefficients, N = 1, ..., 6; the rank for compact support; an eigenvalue removed with two others kept | exact for the identities and the 36 ranks; numerical for the rest (number of eigenvalues 3.000000000 before, 2.000000000 after) |

State on 2026-12-15 (second session):

- Proposition 5.1 (genus one) is now proved in all five parts. The proof of (iv) uses Theorem 6.3 of the first paper
  on the positive imaginary axis; the proof of (v) uses the classical spectrum of the Lamé operator (Magnus and Winkler, added at the merge).
- Proposition 5.2 is new in the draft and proved there: `xi = 1/2` on the spectrum of multiplicity three, for any
  smooth periodic coefficients. Whether it is in the literature was not checked beyond the papers already listed.
- The scripts choose the growing Floquet solution as the one with the largest multiplier. The earlier test
  `abs(multiplier) < 1` failed on Windows at `lambda = 1000`, where one multiplier is within `1e-8` of the unit circle.

State on 2026-12-15 (third session). The numbering of Section 4 changed: the first trace formula is now Theorem 4.4.

- Lemma 2.3 (new, proved): for `Im lambda > 0` and bounded coefficients, one solution is square integrable at
  `-infinity`, one solution at `conj(lambda)` at `+infinity`, and
  `G_H(x, x', lambda) = i psi_-(x) conj(chi_+(x')) / B(psi_-, chi_+)` for `x <= x'`.
- Theorem 4.2 (new, proved): for `abs(lambda) >= R` the diagonal Green's function extends continuously to the real
  axis, and the expansion `G_H ~ (i/3) sum a_k zeta_+^(-k)` of the first paper holds uniformly on the closed upper
  half plane. The coefficients `a_k` are real for even `k` and imaginary for odd `k`.
- Corollary 4.3 (new, proved), with `s = sign(lambda)`:
  `xi = xi_0 + s (sqrt3 / 6 pi) q_1 abs(lambda)^(-2/3) - s (sqrt3 / 36 pi) q_1^2 abs(lambda)^(-4/3)
  - (sqrt3 / 9 pi) (p'' + q_1 p) abs(lambda)^(-5/3) + O(abs(lambda)^(-7/3))`, where `q_0 = i p`.
- Theorem 4.4 (first trace formula) is now proved, with the next term, and in principal-value form:
  `lim_{R -> infinity} int_{-R}^{R} (xi - xi_0) dlambda = (2/3) Im q_0(x)`.
- Lemma 5.3 and Proposition 5.4 (new, proved): `xi = 1/2` for algebro-geometric coefficients of any genus, on the set
  where the three points of the curve over `lambda` are real in the sense of the symmetric operator `Q = i^m P_m`.
  No period is needed. Test case of genus 4, found by a symbolic search: `q_1 = -24 wp(x + omega_3)`, `q_0 = 0`.
- Section 6 (new on 2026-12-15, fourth session, proved): two theorems of Borg type, with `q_0 = i p`.
  - Theorem 6.1: `q_1 = 0` and `p` constant, if and only if `xi(lambda, x) = xi_0(lambda + c)` for all `x`, if and
    only if `xi(lambda, x) - xi_0(lambda) = o(lambda^(-5/3))` as `lambda -> +infinity` for every `x`.
  - Theorem 6.2: `q_1` and `p` constant, if and only if `xi(lambda, x)` does not depend on `x`, if and only if
    `xi(lambda, x) - xi(lambda, x') = o(lambda^(-8/3))` as `lambda -> +infinity` for all `x`, `x'`. The order `8/3` is
    sharp for a nonconstant cosine example when the squared cosines at the two sites differ.
  - [Theorem V.5.3](bsq_5_recovery_nonuniqueness.pdf#page=45) recovers the length of agreement from the joint
    exponential decay rate of the two Weyl differences. [Theorem V.5.5](bsq_5_recovery_nonuniqueness.pdf#page=48)
    constructs families with any one fixed linear combination unchanged at every upper-half-plane energy.
    Cutting off the examples gives exponential agreement of that combination for compactly supported pairs.
    See the [referee report](notes/review-borg.md).
  - [Theorem V.5.6](bsq_5_recovery_nonuniqueness.pdf#page=50) recovers the interval of agreement from the first Weyl ratio
    and its variation in the direction of the second Boussinesq flow. Both data are needed in this argument.
    See the [source comparison and review questions](notes/reading-pass-two.md).
- Theorem 4.5 (new on 2026-12-15, fifth session, proved): the spectrum at high energy, for coefficients that are
  only bounded (`q_1`, `q_1'`, `p`; no smoothness, periodicity or decay). Let
  `M = max(sup abs(q_1)^(1/2), (sup abs(q_1') + sup abs(p))^(1/3))`. Take `C = 4.45`. For nonzero real `abs(lambda) >= C M^3` the following holds.
  - `H u = lambda u` has exactly one bounded solution `phi` up to a factor. It has no zeros. The outer lines decay at opposite ends at least at rate
    `(sqrt3 / 4) abs(lambda)^(1/3)`. The Lagrange form is negative on `phi`, and with `B(phi, phi) = -1`,
    `abs(phi(x))^2 = (1/3) abs(lambda)^(-2/3) (1 + O(M^2 abs(lambda)^(-2/3)))` uniformly in `x`.
  - The upper Green kernel continues holomorphically through the real axis on explicit discs, off the diagonal too. The local density is strictly positive and real analytic. It eventually decreases with absolute energy. The jump gives
    `(G(x, x') - conj(G(x', x))) / (2 pi i) = phi(x) conj(phi(x')) / (2 pi)`.
  - So the spectrum of `H` contains `abs(lambda) > C M^3`, and is purely absolutely continuous and of multiplicity one
    there. `f -> int conj(phi(x, lambda)) f(x) dx` is the eigenfunction expansion.
  - [Proposition I.4.8](bsq_1_weyl_trace.pdf#page=17) uses the modified jet `(u, u', u'' + q_1 u/2)`.
    With `M_0 = max(sup abs(q_1)^(1/2), sup abs(p)^(1/3))`, pure absolute continuity of multiplicity one holds
    for `abs(lambda) > (1 + 2/(3 sqrt 3)) M_0^3`. A variable weight gives the sharp threshold.
    The quantitative rows give the rate of I.4.5(i) from `2 M_0^3`. The assumption that `q_1'` is bounded is retained.
  - [Theorem I.4.9](bsq_1_weyl_trace.pdf#page=19) gives another proof with one-sided endpoints. For
    `d = 2(max(0, ess sup q_1)/3)^(3/2)`, the spectrum is simple and purely absolutely continuous outside
    `[-ess sup p - d, -ess inf p + d]`. The central solution never vanishes there and the local density is
    real analytic and bounded away from zero uniformly in space on compact energy subsets.
  - [Theorem I.5.2](bsq_1_weyl_trace.pdf#page=23) gives purely absolutely continuous spectrum of multiplicity
    one on the entire line for `q_1 <= 0` and arbitrary bounded real p. Except for translates of the free operator
    the local density is continuous and positive at every energy. See [the review guide](notes/threshold-audit.md).
  - [I.5.3](bsq_1_weyl_trace.pdf#page=24) proves the sharp $1/3$ exponent for Weyl slopes and the local density
    in I.5.2, with a uniform interval mass bound even for free translates. See the [proof guide](notes/cubic-holder.md).
  - [I.5.4](bsq_1_weyl_trace.pdf#page=25) extends simple purely absolutely continuous spectrum and the cube-root
    interval mass bound to $-3\partial^2-q_1\ge0$ as a quadratic form. This allows sign changes without periodicity.
    See [the proof guide and review of II.4.2](notes/review-velmult.md).
  - [II.4.3](bsq_2_floquet_three_point.pdf#page=19) gives a [periodic test using both coefficients](notes/velocity-p.md).
    It recovers the small coupling sign and allows arbitrarily large cosine amplitudes in p with q₁ = 1.
  - [II.4.4](bsq_2_floquet_three_point.pdf#page=20) uses the periodic band slope when the [quadratic term vanishes](notes/critical-band.md).
    A three-channel interval can open for just one sign of the coupling with length of order 9/2 in its magnitude.
  - [II.4.5](bsq_2_floquet_three_point.pdf#page=21) determines the [unique threshold](notes/cosine-threshold.md)
    for positive constant q₁ ≤ 1 and p = M cos(2πx). At q₁ = 1 it lies between 31.5304717257 and 31.5304717258.
  - [I.5.5–6](bsq_1_weyl_trace.pdf#page=26) identify when the upper diagonal continues uniformly in position
    and when a single channel has a limiting velocity. The [alternating blocks](notes/density-speed.md) give
    two different forward velocity limits along subsequences even for smooth coefficients and strictly positive current.
  - Compared with Grébert, Guillot and Klopp (J. Differential Equations 135 (1997), read as the preprint
    mp_arc 97-9): they prove the same conclusion for quasi-periodic analytic coefficients with Diophantine
    frequencies, for every odd order, by a KAM method. The published statements on pp. 42–44,
    Behncke and Hinton (2008) and the periodic results of Badanin and Korotyaev are discussed in
    [the literature notes](notes/literature.md). Priority for the uniform threshold is open.
- Not checked against the literature: all of the above. See the status blocks in the draft.

State on 2026-12-15 (merge, on the Mac). The branches `update-2026-12-15` and `update-2026-12-15-b` were written in
parallel and are both merged into `main`. Where both had a result, the version of `-b` was kept; the numbering of `-b`
is unchanged. Added from `update-2026-12-15`:

- Theorem 4.4(iii) (proved): a trace formula for `q_1` with an odd kernel,
  `y^(2/3) int (xi - xi_0) (lambda/(lambda^2 + y^2) - lambda/(lambda^2 + 64 y^2)) dlambda = q_1/4 - (5/96) q_1^2 y^(-2/3) + O(y^(-4/3))`.
  So `xi(., x)` determines `q_1(x)` and `p(x)`.
- Proposition 5.5 (proved): for finite-gap coefficients the expansion of `xi` at infinity converges.
- Theorem 5.6 (now Theorem 4.6, proved after the merge for all smooth bounded coefficients): trace formulas for all moments,
  `lim [int_{-R}^{R} lambda^j (xi - xi_0) dlambda - D_j(R)] = -d_{3j+3}(x)`, where `D_j(R)` subtracts the
  non-integrable tails. For `j = 1` the right side is `-(108 p^2 + 16 q_1^3 + 60 q_1 q_1'' + 45 q_1'^2 + 12 q_1'''') / 324`.
- The example with constant coefficients after Proposition 5.2, and the tests in the last seven rows of the table.
- Both PDFs were rebuilt with LaTeX (`sh tools/build_pdf.sh`, which now builds every paper): no overfull boxes or
  undefined references.

After the merge, the same day: the higher trace formulas became Theorem 4.6 and hold for all smooth bounded
coefficients (tested for j = 1 and j = 2); Lemma 2.4 proves `P_r^* = (-1)^r P_r` for all `r`; Lemma 2.3(iv) and the
proof of Theorem 4.2 fill the steps that cited standard facts in one line; the second paper has an abstract and an
introduction that state its results; and Proposition 10.2 of the first paper has an exact bound on `eps`.

State on 2026-12-16 (Windows PC, after pulling the work done on the Mac):

- Every check script that arrived with the pull was run on Windows, and all 18 pass. The two in `checks/` that import
  `flint` needed python-flint, which is now installed in `C:\venvs\BaseVenv` (version 0.9.0). Details are in
  `CLAUDE.md` under "Session of 2026-12-16 on the Windows PC".
- New tests of results that were already in the draft: Theorem 4.6 for a periodic potential with no curve
  (`check_trace_periodic.py`), the spectral resolution at low energy for periodic coefficients with no commuting
  operator (`check_periodic_resolution.py`), and order 7 in `check_odd_order.py`.
- Proposition 5.8 (new, proved; subsection "Coefficients with compact support" at the end of Section 5, so no number
  changed). For smooth `q_1`, `p` with support in `[-a, a]`, let `psi = e^(zeta x)` for `x <= -a` and let `D(lambda)`
  be the coefficient of `e^(zeta x)` in `psi` for `x >= a`. Then:
  - `B(psi, chi) = 3 zeta^2 D`, and `D` is analytic without zeros in the upper half plane;
  - `int (G_H(x, x, lambda) - G_0(lambda)) dx = -D'(lambda)/D(lambda)`;
  - at high energy the bounded solution of Theorem 4.5 is `e^(ikx)` on the left and `T e^(ikx)` on the right, up to
    decaying terms, with `T = conj(D)/D`, so `|T| = 1`: no reflection;
  - with `B(phi, phi) = -1`: `int (|phi|^2 - (1/3)|lambda|^(-2/3)) dx = d(arg T)/d lambda` (time delay);
  - `log D = -sum_{k>=4} A_k zeta_+^(3-k) / (k - 3)`, `A_k = int a_k dx`. The `A_k` are constants of motion; `-5 A_8`
    is a multiple of the Boussinesq Hamiltonian `int (q_0^2 + q_1'^2/12 - q_1^3/9) dx`.
  - The trace formulas of Theorem 4.6 integrated over `x` do not give constants of motion: `int d_6 dx` is not
    conserved (exact check). An earlier note in `CLAUDE.md` expected the opposite.
  - Not compared with the scattering theory of Deift, Tomei and Trubowitz (Comm. Pure Appl. Math. 35, 1982), which
    was not read. Since part (vi), added later the same day, `D` is proved to be the perturbation determinant (see
    below). The names "spectral shift function" and "Birman-Krein formula" are still used as analogies.
- Remark "Is there a reflectionless class?" (after Proposition 5.8): `xi = 1/2` on a spectrum of multiplicity three
  that consists of finitely many bands does not force algebro-geometric coefficients, because it holds for every
  smooth periodic pair (Proposition 5.2(iii)) and algebro-geometric coefficients are real analytic.
- After Theorem 4.5: the constant `C` of that theorem satisfies `C >= 1 + 2/(3 sqrt 3) = 1.3849...`, from
  `q_1 = c > 0`, `p = c^(3/2)` (an earlier version had `p = 0` and the weaker bound `0.3849`). No upper bound is known.
- The HTML converter handles the second paper as it is now: no unknown commands, 0 MathJax errors. The committed
  `boussinesq_spectral_theory.pdf` is still the LaTeX build made on the Mac before these additions; it was not
  replaced by an HTML build. Rebuild it with `sh tools/build_pdf.sh` on the Mac.
- Proposition 5.9 (new, proved, later the same day; subsection "The three sheets, and the zeros of the Green's
  function", before the remark on a reflectionless class, so no number changed). Setting: a symmetric operator `Q`
  commutes with `H`. `GG(P, x) = i [Pi_P(x)]_13` is the diagonal Green's function as a function on the curve.
  - Over each `lambda` the three values add up to zero (this is in the first paper), `GG(tau P) = -conj(GG(P))` for
    `tau(lambda, eta) = (conj lambda, conj eta)`, and `GG(P) = i psi_P(x) conj(psi_tauP(x)) / B(psi_P, psi_tauP)`.
  - `GG^3 + e_2 GG - e_3 = 0`, and `e_3 = (i/27) M(lambda, x) / E(lambda)`, `E` the monic discriminant of the curve.
    The roots `mu_j(x)` of `M` are the points where an eigenfunction of `Q` at `mu` or at `conj(mu)` vanishes at `x`:
    the counterparts of the Dirichlet eigenvalues, not real in general.
  - `sum_l beta_l^n - sum_j mu_j(x)^n = 3 n d_3n(x)` for the roots `beta_l` of `E`. With Theorem 4.6 the power sums
    of the `mu_j(x)` are the regularized moments of `xi`; for `n = 1`:
    `sum_j mu_j(x) = sum_l beta_l + 2 p(x) = sum_l beta_l + 3 lim int_{-R}^{R} (xi - xi_0) dlambda`.
  - At the right end of each band of multiplicity three `xi -> 1`, at the left end `xi -> 0`, with a difference of
    order `|lambda - e|^(1/2)` (under two conditions that hold generically). So between two bands `xi` goes
    continuously from 1 to 0. This also holds for periodic coefficients without `Q`: Proposition 5.10 (below).
  - `xi(., x_0)` at one point determines the curve, up to a birational map that preserves `lambda`, and the divisor
    of zeros `D(x_0) + tau D(x_0)`. The reflection about `x_0` exchanges `D(x_0)` and `tau D(x_0)`. Open: whether for
    genus at least 2 another choice of `g` of the `2g` points belongs to real bounded coefficients. Uniqueness up to
    reflection in genus one is Proposition 6.5 (below).
  - Novelty not checked. Not compared with the algebraic trace formulas of the 1999 Math. Nachr. paper (Lemma 6.5).
- Four statements that the draft had stated without a written proof are now proved (RD, 2026-12-16: "can we prove
  more unproven statements"). The numbers of earlier results did not change: each new item is the last of its section,
  or a new part of an existing proposition.
  - Lemma 2.5 (`lem:analytic`, end of Section 2). `[P_r, L_3] = E_1 d + E_0`. The linear parts of `E_1`, `E_0` are
    `alpha_1 q_1^(m) + beta_1 q_0^(m-1)` and `alpha_2 q_1^(m+1) + beta_2 q_0^(m)` with
    `alpha_1 beta_2 - alpha_2 beta_1 = 3^(1-m)`, and the other terms have lower order. So if `L_3` commutes with
    `P_m + sum_{r<m} c_r P_r`, `m` not divisible by three, then `q_1` and `q_0` are real analytic. The proof computes
    the linear part on plane waves. `check_stationary_analytic.py`. The remark on a reflectionless class used this
    without proof before. Surely known; the literature was not searched.
  - Proposition 5.10 (`prop:persheets`, subsection "The three sheets for periodic coefficients"). For every smooth
    pair of period one, with the monodromy matrix `M_x(lambda)` on the jets at `x`, its characteristic polynomial, the
    discriminant `DD(lambda)` (an entire function, real on the real axis) and `tau(lambda, rho) = (conj lambda, 1/conj rho)`:
    `DD < 0` exactly on the spectrum of multiplicity three and `DD > 0` where one multiplier has modulus one; the three
    values of `i [Pi_P]_13` add up to zero, with the symmetry under `tau`, the formula with `B`, and `G_H` on the sheet
    of the multiplier outside the unit circle; their product is `i NN / DD` with `NN = det(M_13 M + M_12 M_23 - M_13 M_22)`
    entire, and `NN(mu) = 0` if and only if a Floquet solution at `mu` or `conj(mu)` vanishes at `x`; the values on the
    real axis; and `xi -> 1`, `xi -> 0` at the right and left ends of the bands of multiplicity three, with the
    square-root law. `check_sheets.py`, part E. Not done: the zeros of `NN` and a product formula; irreducibility of
    the curve of multipliers; the comparison with the Lyapunov function of Badanin and Korotyaev.
  - Proposition 6.5 (`prop:genusone`, subsection "One point: genus zero and genus one" at the end of Section 6).
    `C_0` = constant pairs; `C_1` = real, smooth, bounded pairs for which `H` commutes with a symmetric operator of
    order two with a nonsingular curve. (i) `C_1` is the family `q_1 = -3 wp(x - a + omega_3) + (3/4) gamma^2`,
    `p = -(gamma/2) q_1 + p_0`. (ii) Within `C_1`, `xi(., x_0)` determines `q_1` and `p` up to the reflection about
    `x_0` (which Proposition 6.4 shows cannot be removed). (iii) Within `C_0` and `C_1` together, constants are
    determined, and `xi(., x_0) = xi_0` only for `q_1 = p = 0`. The proof: Proposition 5.9(v) gives an isomorphism of
    the two elliptic curves that preserves `lambda`; by Riemann-Roch it is `eta -> alpha eta + beta`; comparing
    coefficients gives the same polynomial, so the same `gamma, p_0, g_2, g_3`; and `q_1(x_0)` fixes the translation
    up to the reflection. `check_genus_one_unique.py`. Order two with a singular curve (a soliton on a constant
    background) is Proposition 6.7, genus at least 3 is Proposition 6.6 (both below). Not covered: coefficients with
    no commuting operator.
  - Proposition 5.8(vi): for coefficients of compact support, `V (H_0 - lambda)^-1` with `V = H - H_0` is of trace
    class, `tr((H - lambda)^-1 - (H_0 - lambda)^-1) = int (G_H(x, x, lambda) - G_0) dx`, and
    `D(lambda) = det(1 + V (H_0 - lambda)^-1)`. The trace class property is proved directly (a product of two
    Hilbert-Schmidt operators plus an operator of rank one). The general properties of such determinants are cited
    from Simon, "Trace Ideals and Their Applications", from memory, without theorem numbers: check the reference.
    `check_scattering.py`, part E.
  - Also corrected: a sentence in the status note of Theorem 4.5 that said odd order was not written (it is
    Section 8).
  - The HTML conversion was run again after these additions: no unknown commands, 0 MathJax errors. The PDF was
    not rebuilt (LaTeX is on the Mac).
- The last two statements that the draft made without a written proof are now propositions (RD, 2026-12-16: "Let's
  1 by 1 address missing proofs and open math"). Both are new last items of Section 5; no earlier number changed.
  - Proposition 5.11 (`prop:perres`, subsection "The spectral resolution for periodic coefficients"). For every
    smooth periodic pair: the Green's function on the real axis off the finite set `Lambda` of real zeros of the
    discriminant of the monodromy matrix; the spectral density, of rank one where one multiplier has modulus one and
    of rank three where all have; the eigenfunction expansion with the Floquet solutions normalized by the form `B`;
    no eigenvalues, and a unitary map of `L^2(R)` onto `L^2(S_1, dlam/2pi) + L^2(S_3, dlam/2pi; C^3)`. The proof
    combines Proposition 5.10(iii) with the proofs of Theorem 4.5(vi) and Proposition 5.6. It replaces the remark
    after Proposition 5.6. `check_periodic_resolution.py`. That the spectrum is `R` with multiplicity one or three is
    the theorem of Badanin and Korotyaev; the form of the expansion is what the proposition adds. Novelty not checked.
  - Proposition 5.12 (`prop:cs`, subsection "Compact support: every real energy, eigenvalues, and the spectral shift
    function"). For coefficients of compact support and every real `lambda != 0`, with
    `psi = D e^(zeta x) + alpha e^(ikx) + beta e^(-conj(zeta) x)` on the right of the support:
    - `3 zeta^2 D` is an entire function of `zeta`, and `k^2 |alpha|^2 = 2 Re(zeta^2 D conj(beta))`;
    - the real zeros of `D` are exactly the eigenvalues of `H`; there are finitely many, each simple, with
      `D'(lambda_j) = -(i/(3 zeta^2)) int psi conj(chi) dx`; `0` is not an eigenvalue;
    - where `D != 0` there is one bounded solution, transmitted with `T = conj(D)/D`: no reflection at any energy;
    - the spectrum is `R`, absolutely continuous of multiplicity one, with the eigenvalues embedded in it and no
      singular continuous part;
    - `xi_K = (1/pi) Im log D(. + i0)` satisfies `log D(z) = int xi_K(t)/(t - z) dt` and Krein's trace formula for
      the resolvents, `T = exp(-2 pi i xi_K)`, it jumps by `-1` at each eigenvalue and by `2/3` at `0` (generically),
      and the total time delay is `2 pi (2/3 - N)`, a counterpart of Levinson's theorem.
    - Eigenvalues do occur: proved by Proposition 5.13 (below) for other coefficients. For even coefficients `D = 0`
      is two real conditions, and the script finds one numerically for `q_1 = s bump(x/a)`, `p = 2 bump(x/a)`. For
      typical coefficients none is expected (a count of conditions).
    - Not done: wave operators, so that `T` is the scattering matrix is not proved; Krein's general theory was not
      looked up; coefficients that decay without compact support. Novelty not checked.
    `check_scattering.py`, parts F to H.
- First item of the open mathematics, same request: which divisors give real, smooth, bounded coefficients, and what
  `xi` at one point determines when the genus is greater than one. Proposition 6.6 (`prop:divisor`, new last
  subsection of Section 6, "One point: the divisor, and the divisors of bounded real coefficients"; no earlier number
  changed). Class `C_m`, `m >= 4`: real smooth bounded pairs with a symmetric commuting `Q = i^m P_m`, the curve
  nonsingular and in normal form (no `eta^2`, no `lambda^(m-1)`), genus `g = m - 1`. `K` is the compact curve, `K_R`
  its real points with the point at infinity, `theta(x) = N dlam / F_eta = -i G dlam` (the Green's differential of
  the first paper times `i`), `tau(lambda, eta) = (conj lambda, conj eta)`.
  - (i) The real points separate the curve: `K \ K_R = K^+ + tau K^+`, where `K^+` contains the sheet of the Weyl
    solution over the upper half plane. With `K_R` oriented as the boundary of `K^+` (increasing `lambda` where
    `B(psi, psi) > 0`, decreasing where `B(psi, psi) < 0`), `theta(x) >= 0` on `K_R`, and the integral over `K_R` of
    every holomorphic differential is zero.
  - (ii) The set `P` of real numerators `n` (leading monomial fixed, the rest in the span of the `g` monomials of
    the holomorphic differentials) with `n dlam / F_eta >= 0` on `K_R` is convex and compact.
  - (iii) For `n` in `P` and any divisor `D'` of degree `g` with `D' + tau D'` equal to the zeros of `n`: `D'` is
    nonspecial, and the coefficients that the curve and `D'` determine (Theorem 8.2(i) of the first paper) are
    real, without poles on the real axis, bounded with all derivatives, and in `C_m`. Every pair in `C_m` with this
    curve arises in this way. So this is the condition on the divisor that was open.
  - (iv), (v) With `n = N(x_0)`: every `D'` gives the same Green's function at `(x_0, x_0)` and the same
    `xi(., x_0)`; different `D'` give different pairs; `D(x_0)` gives the pair itself and `tau D(x_0)` its
    reflection; if the `2g` zeros are distinct there are `2^g` pairs; and any pair in some `C_m'` with the same
    `xi(., x_0)` is one of them. So for genus at least three `xi` at one point does not determine the coefficients
    up to reflection.
  - (vi) `q_1(x)` and `p(x)` are affine functions of the numerator, so their values over all pairs with a given
    curve fill a compact convex set, computed by a linear program.
  - Genus-4 example (`q_1 = -24 W`, `p = 0`): 16 pairs with the same `xi(., 0.37)`, all computed; eight have `p`
    not constant (values between -27.8 and 27.8), so there are coefficients of genus four with `q_0` not constant,
    though not by formulas. The sampled bounds on this curve are approximate.
  - `check_divisor.py` tests the genus-four example. The curve recovery in (v) and a real example for
    `m = 3n + 1` remain outside that test. The current [V.2.3](bsq_5_recovery_nonuniqueness.pdf#page=6) credits
    Dubrovin and Natanzon for the sign and component results and compares their hypotheses and normalizations.
    [V.2.5](bsq_5_recovery_nonuniqueness.pdf#page=13) adds a generic one-derivative inverse result with a smooth exception.
    See the [review questions](notes/review-part-v.md) before drawing conclusions about priority.
- Order two with a singular curve (RD, 2026-12-16: "Continue with the singular curve of order two"). Proposition 6.7
  (`prop:soliton`, new last subsection of Section 6; no earlier number changed).
  - (i) The real, smooth, bounded coefficients with a symmetric commuting operator of order two and a singular curve
    are the constants and the solitons `q_1 = c + 3 kappa^2 sech^2(kappa (x - a))`, `p = k_c q_1 + p_0`,
    `c = 3 k_c^2 - kappa^2`.
  - (ii) Eigenfunctions and Green's function in closed form.
  - (iii) The spectrum is `R`, purely absolutely continuous except for one simple eigenvalue
    `lambda_b = -2 k_c (k_c^2 + kappa^2) - k_c c - p_0` embedded in it, with the eigenfunction
    `e^(i k_c x) sech(kappa (x - a))`; `xi -> 0` on its left and `xi -> 1` on its right.
  - (iv) `xi(., x_0)` determines the coefficients up to the reflection about `x_0` among all real bounded
    coefficients with a commuting operator of order two, and `xi(., x_0) = xi_0` only for `q_1 = p = 0` there.
  - `check_soliton.py`. Solitons of the Boussinesq equation are classical, and Deift, Tomei and Trubowitz was not
    read, so (ii) and (iii) may be known; nothing is claimed as new. Several solitons: Proposition 6.10, below.
- Proposition 5.13 (`prop:embedded`, subsection "Coefficients with an eigenvalue at a prescribed energy", last
  numbered item of Section 5; no earlier number changed). For every real `lambda_0 != 0` and `a > 0` there are smooth
  real `q_1`, `p` with support in `[-a, a]` for which `lambda_0` is an eigenvalue of `H`, inside the continuous
  spectrum. They are given by formulas: start from the eigenfunction `phi = exp(int (s + i t))`; `B(phi, phi) = 0`
  gives `q_1 = 3 t^2 - s^2 - 2 s'`, and the equation gives `p`. All coefficients of compact support with an eigenfunction
  without zeros are of this form. This replaces numerical evidence by a proof. `check_embedded.py`. The idea is that
  of von Neumann and Wigner (from memory); the literature for odd order was not searched.
- Several solitons, and all bounded coefficients (RD, 2026-12-16: "close as many gaps as possible"). Three new
  subsections at the end of Section 6; no earlier number changed. Test: `check_transform.py`.
  - Theorem 6.8 (`thm:transform`). Let `H f = lambda_0 f`, `nu = Im lambda_0 > 0`, `f` square integrable at `+inf`,
    `tau = int_x^inf |f|^2`. Then `q_1# = q_1 + 3 (log tau)''`, `p# = p - 3 (Im(f' conj f) / tau)'` are again real, smooth
    and bounded, and the new operator is unitarily equivalent to `H`. For every `x_0` and `lambda_0` there is one such `f`
    with `f(x_0) = 0`, and then `xi(., x_0)` does not change while `q_1'(x_0)` changes by `-12 nu`. So `xi` at one point
    never determines the coefficients among all bounded ones. For periodic coefficients and a Floquet solution `f` the
    new coefficients are periodic with the same Floquet multipliers.
  - Example from `q_1 = p = 0`: `q_1 = 9 r^2 (2 cos t - 1)/(2 - cos t)^2`, `p = 0`, `t = sqrt(3) r x + pi/3`. It has
    `xi(., 0) = xi_0`, the spectrum of `i d^3` and its Floquet multipliers, and commutes with `P_4 + r^2 P_2`. So
    `xi(., x_0) = xi_0` does not force `q_1 = p = 0`, and there is no Borg theorem for `H` in terms of the spectrum alone.
    Other `lambda_0` give decaying coefficients with the same property.
  - Proposition 6.9 (`prop:insert`): the same formulas with real `lambda_0` and `tau = alpha + int_x^inf |f|^2` add the
    eigenvalue `lambda_0`. Any finite set of nonzero real eigenvalues occurs for exponentially decaying coefficients.
  - Proposition 6.10 (`prop:nsolitons`): `N` solitons on a constant background, `N` embedded eigenvalues; `xi(., x_0)` leaves in
    general `2^N` choices, one zero from each conjugate pair, if no eigenfunction vanishes at `x_0`.
  - Literature. Gesztesy and Teschl (Proc. AMS 124, 1996) have the method for Sturm-Liouville operators and real
    `lambda_0`. Aktosun, Choque-Rivero, Toledo and Unlu (arXiv:2412.10971, Example 6.1) have the decaying `N`-solitons of
    this operator, so that part is known. The case of non-real `lambda_0` was not found in a short search.
- Several eigenvalues for compact support (RD, 2026-12-16: "continue with compact support"). Theorem 5.14 (`thm:control`, last
  numbered item of Section 5; no earlier number changed). For different real `lambda_1, ..., lambda_N` and any `a > 0`
  there are smooth real `q_1`, `p` with support in `(-a, a)` whose transfer matrices at all `lambda_j` are any given
  elements of the group (isomorphic to SU(1,2)) that preserves the Lagrange form. So any finite set of nonzero real
  numbers consists of eigenvalues of `H`, and the values `D(lambda_j)` can be prescribed, on any interval. The proof is
  self-contained, by control theory on Lie groups. It does not exclude further eigenvalues. Test: `check_control.py`.
- Exactly prescribed eigenvalues for compact support (RD, 2026-12-16: "continue with the next open math item").
  Proposition 5.15 (`prop:onto`) and Theorem 5.16 (`thm:exact`), the last numbered items of Section 5; no earlier number changed.
  - Proposition 5.15: at different real energies `lambda_1, ..., lambda_N` the transfer matrices vary independently under small changes
    of `q_1`, `p`, unless an operator of an order not divisible by 3 commutes with `L_3`. The rank of the derivative is `8N - nu_N`, where
    `nu_N` is the number of orders `m <= 3N - 4`, not divisible by 3, of commuting operators; for a nonsingular curve of genus `g`
    it is `6N + 2 + g` for large `N`.
  - Theorem 5.16: every finite set of nonzero real numbers is exactly the set of eigenvalues of `H` for suitable smooth
    coefficients with support in any given interval. Coefficients without eigenvalues contain an open dense set, and an
    eigenvalue persists only on a submanifold of codimension two. This proves the count of conditions made after Proposition 5.12.
  - Test: `check_exact.py`.
- Solitons on a background of positive genus (RD, 2026-12-16: "continue with the solitons"). Theorem 6.11 (`thm:background`), the last
  numbered item of Section 6; no earlier number changed.
  - `N` solitons at real energies in the spectrum of multiplicity one, on a pair `(q_1, p)` with a commuting operator and a nonsingular
    curve of genus `g`. `H` gets `N` simple embedded eigenvalues and is otherwise unitarily equivalent to the old `H`.
  - `xi(., x_0)` at one point, if no eigenfunction vanishes there, determines the curve and the eigenvalues and leaves the choice of one zero of
    the Green's function from each of `g + N` conjugate pairs: in general `2^(g + N)` pairs, and every choice occurs. A choice changes the
    background too: its divisor is the effective divisor equivalent to (chosen zeros) minus the points `tau P_j` over the eigenvalues.
  - From `-infinity` to `+infinity` the background is shifted by `sum (P_j - tau P_j)` in the Jacobian, whatever the constants `c_j` are.
  - Test: `check_background.py`. The literature was not searched.

The list of next steps, gaps and possible generalizations is in `CLAUDE.md`, under "Next steps for the second paper".
