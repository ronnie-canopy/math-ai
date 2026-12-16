# Burchnall–Chaundy curves, Green's functions, and sigma functions for the Boussinesq hierarchy

Draft paper by Ronnie Dickson, December 2026. Private. On 2026-12-15 the PDFs of both papers were emailed to Lotfi
Hermi for a first opinion; nothing has been posted publicly.

## New results

These were not found in the literature. The search covered the papers listed in `CLAUDE.md` and was not exhaustive.

1. **The Green's function is a differential on the curve** (Theorems 4.1 and 4.4).
   - On the diagonal, the Green's function of `L_3` is `(F_m y + alpha_m) / F_y`, where `F_y` is the derivative in
     `y` of the curve's polynomial.
   - Multiplied by `dz`, it has one double pole, at infinity, and vanishes exactly at the Dirichlet divisors of `L_3`
     and of its adjoint.
   - A similar statement holds for operators of any order.
2. **Its numerator solves the Jacobi inversion problem** (Theorem 7.2).
   - On a nonsingular curve, `F_m y + alpha_m` is the first of the functions that solve the inversion problem, with
     Kleinian `wp`-functions as coefficients.
   - The inversion polynomials of Buchstaber, Enolskii and Leykin (2000) are the entries (1,3), (1,2) and (2,3) of
     `adj(y - J)`. They built them from the curve alone; here they come from the commuting operator.
3. **A nonlinear differential system for the Green's function** (Theorem 5.1).
   - The Green's function `f` and a companion function `h` satisfy two scalar equations. They say that a spectral
     projector has rank one.
   - The system gives the high-energy expansion by a recursion with no integrations.
4. **Proof of Karl Unterkofler's conjecture of 1999** (Theorems 6.1 to 6.3).
   - The expansion he conjectured in his Habilitationsschrift (Conjecture 5.6 there) holds for the actual Green's
     function, and it converges for algebro-geometric potentials.
5. **Real bounded solutions** (Section 10).
   - A real curve with the maximal number `g + 1` of ovals gives real bounded solutions. With fewer ovals, real
     solutions with dense orbits are unbounded.
   - This answers a question of Bernatska and Skrypnyk (arXiv:2507.19179). Their Conjecture 3 is true for `g + 1`
     ovals, and fails on their own first example. The failure is proved by a computation with rigorous error bounds
     (ball arithmetic). The only uncertified inputs are the identification of their homology basis from their
     five-digit periods, and the relation between sigma and theta.
   - Independently, Zixuan He (Zenodo, December 2026, doi:10.5281/zenodo.24962521) proved that Conjecture 3 fails on
     another curve, with three ovals, in a homology basis chosen in the construction. The draft cites this.
   - An explicit bounded example of genus 3 is computed and drawn.
   - Curves with `g + 1` ovals are given for every `m` by formulas (Proposition 10.2): perturb the rational curve
     `y^3 - 3 z beta gamma y = z beta^3 + z^2 gamma^3`, whose `g` double points are all solitary when `beta` and
     `gamma` come from a Gauss quadrature formula. That such curves exist is known (Harnack, Itenberg and Viro, as
     stated by Mikhalkin and Rullgård, arXiv:math/0010087); the formulas were not found in the literature, which
     was not searched for them beyond that paper.
   - For `m = 3n + 2` the coefficient `s_*` of weight one cannot vanish on such a curve (Proposition 10.6, added
     2026-12-16): with `s_* = 0` there are at most `3n` compact ovals, one fewer than needed. Proof by counting the
     critical points of `T / |S|^(3/2)` and the argument principle for `T / (-S)^(3/2)` off the intervals where
     `S > 0`. Whether `3n` is attained is open (Question 3; for `m = 5` only two compact ovals were found). The
     literature on real trigonal curves was not searched for this statement.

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
| `boussinesq_curves_green_sigma.tex` | The paper (amsart). Needs the two `.png` files beside it. The source of truth. |
| `boussinesq_curves_green_sigma.pdf` | Reading copy, current with the `.tex`. Built with LaTeX on the Mac by `sh tools/build_pdf.sh` on 2026-12-15, with no overfull boxes. |
| `genus3.py` | The real genus-3 example: moves three points on the curve and checks the equations. |
| `figures.py` | Makes both figures (about a minute). |
| `checks/` | One script per group of statements; see below. |
| `tools/build_pdf.sh` | Build the PDFs with LaTeX (Mac): every paper by default, or the ones named. With `--no-status`, a copy of the second paper without its status notes, to send (`*_no_status.pdf`, not committed). |
| `tools/build_pdf.ps1`, `tools/tex2html.py` | Build a PDF through HTML (Windows, no LaTeX). |
| `tools/page_shots.py` | After a Windows build: pictures of the HTML page in slices, each with the number of formulas MathJax could not typeset. The way to look at the pages that changed on Windows. |
| `tools/ps_text.py` | Text of a preprint that exists only as PostScript (used for Grébert, Guillot and Klopp, mp_arc 97-9). |
| `CLAUDE.md` | Notes for a later session with Claude: rules, notation, what is new, what is open. |

Papers by other authors saved in this folder for reference are not in the repository (see `.gitignore`).

## Building the PDF

On the Mac, with LaTeX (MacTeX):

```sh
sh tools/build_pdf.sh
```

- It runs `latexmk` in `tools/_build` and copies the PDF to the repository root.
- It prints overfull boxes, undefined references and LaTeX warnings. The list should be empty.

On Windows, without LaTeX, `pwsh -NoProfile -File tools\build_pdf.ps1` makes a PDF through HTML and MathJax with
headless Edge instead. Its converter, `tools/tex2html.py`, lists uncited references and any LaTeX command it did not
understand. Both lists should be empty. For the second paper add its name:
`pwsh -NoProfile -File tools\build_pdf.ps1 boussinesq_spectral_theory`.

To look at the result on Windows, photograph the HTML page in slices of 1250 pixels:
`C:\venvs\BaseVenv\Scripts\python.exe tools\page_shots.py boussinesq_spectral_theory 4 6` writes
`tools\_build\shots\boussinesq_spectral_theory_4.png` to `..._6.png`. Each picture shows "MathJax errors: N" in its
top right corner; N should be 0.

## Checks

Run the scripts with Python 3, sympy, mpmath, numpy, scipy and matplotlib installed; the two certified checks also
need python-flint (0.9 or later, for `acb_mat.theta`). Run the checks from inside `checks/`.

| Script | Statement checked | How |
|---|---|---|
| `check_theorem31.py` | Theorem 3.1 | symbolic |
| `check1.py`, `check2.py` | S_m, T_m and the Wronskian formulas for low m; signs for zero potentials | symbolic |
| `check_green_m2.py` | Theorem 4.1 for m = 2 | direct numerical resolvent |
| `check_nonlinear.py` | Theorem 5.1 (first part), Theorem 5.5 of Unterkofler's Habilitationsschrift, the recursion for j ≤ 3 | symbolic |
| `check_rest.py` | Proposition 4.3 for p ≤ 5, the m = 4 relations, Theorem 6.3 for a potential with no curve | exact and numerical |
| `check_tau.py` | Theorem 7.1 | symbolic |
| `check_sigma.py` | Theorem 7.2 for m = 4 and m = 5 | exact rational arithmetic |
| `check_hierarchy.py` | Theorem 8.1 (all flows in sigma-function form) for m = 4, 5, 7, 8, also without the normalization for m = 5; the m = 5 relations | exact rational arithmetic |
| `check_reality.py` | Theorem 10.3(ii) and Conjecture 3 of Bernatska and Skrypnyk (arXiv:2507.19179), on the two curves in that paper | numerical, from the periods printed there (about 2 minutes) |
| `check_conjecture3.py` | The counterexample to Conjecture 3 of Bernatska and Skrypnyk | numerical, all periods computed from the curve |
| `check_conjecture3_certified.py` | The same counterexample, as a proof by computer | ball arithmetic (python-flint): Krawczyk-certified continuation, rigorous integration, certified theta function, exact winding numbers (about 3 minutes) |
| `check_m_curves.py` | Proposition 10.2: real curves with g + 1 ovals for every m, from the rational curve z = s^3, y = s beta(z) + s^2 gamma(z) with g solitary points. Part (i) (prescribed positive roots force the other n roots to be real and negative) for all m <= 20 and two sets of roots; part (ii) for m = 4, 5, 7, 8, 10, 11 with eps = 1/100 | exact: root counts by Sturm sequences, nonsingularity by resultants, oval count by Sturm sequences on the discriminant. Also the exact bound eps_0 after the proof (the smallest positive root of a resultant in eps; for 0 < eps < eps_0 the conclusion holds) for each m, and for m = 4, 5 the exact oval counts just below and above eps_0, which show that it is sharp there. No search: about 5 seconds in all. Other m as arguments: m = 13, 14, 16 were certified on 2026-12-15 in 27 s, 45 s and 197 s; `--full` prints S and T |
| `check_s_star_zero.py` | Proposition 10.6 (no curve with g + 1 ovals and s_* = 0 when m = 3n + 2): the double root 3T/(2S) and the derivatives through W = 2T'S - 3TS' (n <= 4); the count of zeros of f - c from the argument principle, against the roots of T^2 - c^2 (-S)^3 for 120 random cases (n <= 3); an m = 5 curve with two compact ovals; a random search (10^5 curves each for m = 5, 8) finds at most 2 and 3 compact ovals | exact for the identities and the example (sympy, Sturm sequences); 40 digits for the zero count; about 40 seconds |
| `check_beta_misprint.py` | The integrating factor beta after Theorem 3.1: the beta printed in Math. Nachr. 198 (1999) after (5.15) does not make the combination for T an exact derivative; the full beta does | symbolic (Euler operator) |
| `check_anyp.py` | Proposition 7.3 for p = 4, m = 5 (genus 6), except Theorem 2 of Bernatska and Leykin itself | exact rational arithmetic for the operators, the curve and the shape of the entry (1,4); 50 digits for the divisor and its motion |
| `check_matveev_smirnov.py` | The application of Theorem 10.3 to the curve of Matveev and Smirnov (1987) | symbolic and numerical |

Not tested numerically:

- Theorem 8.2 (the initial value problem for complex-valued data) and Proposition 10.5 (Conjecture 3 and the torus
  `u[K] + R^g`) rest on their proofs. The six certified zeros in Section 10 are an instance of Theorem 8.2(ii).
- Theorem 2 of Bernatska and Leykin (arXiv:2212.14492), on which Proposition 7.3 rests. `check_anyp.py` tests
  everything else in the proposition.
- The comparisons with other papers' formulas were made by hand: Baldwin, Eilbeck, Gibbons and Ônishi
  (arXiv:math/0612654) for m = 5, and Buchstaber, Enolskii and Leykin (Funct. Anal. Appl. 34, 2000) for the three
  inversion polynomials and the Boussinesq equation.

## Before this goes to anyone

- Fritz Gesztesy and Karl Unterkofler should read it. Karl's 1999 conjecture and formula are central to it.
- Write to Julia Bernatska and Taras Skrypnyk first: the paper says their Conjecture 3 fails on one of their own
  examples. The evidence is now a computation with rigorous error bounds, but it identifies their homology basis
  from their printed periods.
- The full list of open points is in `CLAUDE.md`.

## Second paper (draft): spectral theory of H = i L_3

`boussinesq_spectral_theory.tex` (built with the first paper by `sh tools/build_pdf.sh`, or alone with `sh tools/build_pdf.sh boussinesq_spectral_theory`). Checks in
`spectral/checks/`; run them from inside that folder, because they import each other:

| Script | What it tests | How |
|---|---|---|
| `check_free_xi.py` | xi of the free operator i d^3: 5/6 for lambda > 0, 1/6 for lambda < 0 | residues against numerical integral |
| `check_xi_m2.py` | Proposition 5.1 (genus one, q_1 = -3 wp(x + omega_3)): Green's function formula, Herglotz property, xi = 1/2 on the band, xi(-lambda) = 1 - xi(lambda), xi = 5/6 + (sqrt 3 / 6 pi) q_1 lambda^(-2/3) + ... | monodromy matrix by ODE integration (double precision, |lambda| <= 1000); sign fixed on the free operator |
| `check_boundary_xi.py` | Lemma 2.3 (Weyl solutions), Theorem 4.2 (boundary values of the Green's function on the real axis at high energy, and its expansion there), Corollary 4.3 (expansion of xi on the real axis to order abs(lambda)^(-5/3)), Theorem 4.4 (first trace formula, both forms) | ODE integration of the two Weyl solutions, for a periodic and a quasi-periodic potential with no curve, abs(lambda) up to 1e7 (about 2 minutes). Principal-value trace formula: 1.759784 against (2/3) p = 1.759763 |
| `check_center.py` | Theorem 4.5 (the spectrum at high energy): three lines of solutions and their Lagrange forms, the one bounded solution phi, the Green's function off the diagonal on the real axis, the spectral density phi(x) conj(phi(x')) / (2 pi), and the eigenfunction expansion | Floquet solutions of a periodic potential with no curve; the kernel at lambda + 1e-7 i from Lemma 2.3 alone; and, independent of the paper's formulas, the eigenvalues and eigenvectors of H on a circle of length 60 (a Hermitian matrix of size 1801): agreement 4e-11 (about 1 minute) |
| `check_commuting.py` | Lemma 5.3 and Proposition 5.4: for a symmetric Q commuting with H, B(Qu, v) = B(u, Qv), and xi = 1/2 where the three eigenvalues of Q are real. Examples: genus 4 (q_1 = -24 wp(x + omega_3), q_0 = 0, Q = i P_5) and genus 1 with q_0 not constant | exact (sympy) for the commutator, the symmetry, the form identity and the curve; numerical for the Green's function (about 1 minute) |
| `check_spectral_resolution.py` | Proposition 5.6 (the spectral resolution at all energies, with a commuting Q): the pattern of the Lagrange form on the spectrum of multiplicity one, the limits of the Weyl solutions, the spectral densities of rank one and rank three, and the eigenfunction expansion | the two examples of `check_commuting.py`; the kernel at lambda + 1e-7 i from Lemma 2.3 alone, to 4e-7; and, independent of the paper's formulas, H on a circle of 40 and 320 periods (Hermitian matrices up to size 4815): agreement 2e-7 to 5e-5, improving with the length (about 2 minutes) |
| `check_floquet_average.py` | Proposition 5.7 (periodic coefficients): the average of G_H(x, x, lambda) over a period is -w'(lambda), w = log of the multiplier of the Weyl solution; the density of states from Im w; the Lyapunov exponent Re w vanishes exactly on the spectrum of multiplicity three; the expansion of w at infinity through zeta^-5 | two periodic potentials with no curve; the density of states against the eigenvalues of H on a circle of 400 periods, to 8e-6 (about 1.5 minutes) |
| `check_trace_nonconstant.py` | Theorems 4.4(ii) and 4.6 (j = 0, 1, 2) for coefficients with p not constant: the genus-one example of Proposition 5.4, with xi in closed form from the eigenvectors of J (Proposition 5.6) | 30 digits, integrals up to R = 1e8 with Richardson extrapolation; agreement 4e-11 at six points x, with all derivative terms of d_6 and d_9 (about 10 minutes) |
| `check_odd_order.py` | Lemma 8.1 and Theorem 8.2 (odd order n): the Lagrange form from the concomitant, its signature, the three spaces at high energy, sign B(phi, phi) = (-1)^k, |phi|^2, the rank-one density, the eigenfunction expansion | n = 3 against Lemma 2.2, and a periodic operator of order 5; the kernel from the projectors of Lemma 8.1(iv) to 3e-8; H on a circle of 120 periods (917 exponentials) to 1e-8 (about 30 s) |
| `check_one_point.py` | Proposition 6.4: xi(., x0) is unchanged by the reflection (q_1, p)(x) -> (q_1, p)(2 x0 - x); every d_j is even in the derivatives | exact for d_2, ..., d_9 (recursion of the companion paper); numerical for a periodic potential that is not symmetric, to 1.4e-12 (1 s) |
| `check_nonselfadjoint.py` | Proposition 7.1 (q_0 real, H not self-adjoint): the spectrum in the strip inf q_0 <= Im lam <= sup q_0, the symmetry lam -> -conj(lam), and for periodic coefficients the spectral curve lam(s) = s^3 - <q_1> s + i <q_0> - (i/3) cov(q_0, q_1) s^-2 + ... | exact inversion of the series (sympy); the eigenvalues of a non-Hermitian matrix on a circle of 40 periods; the central Floquet multiplier from forward and backward integration, up to Re lam = 1e4; part D, exact in Q(omega): the cyclic symmetry of the formal diagonalization and its diagonal coefficients lambda_1..lambda_5 for complex q_0, the step that completes the proof of (iii) (about 10 s) |
| `check_borg.py` | Section 6: Lemma 6.1 (the coefficients d_6, d_7, d_8 of log(G_H/G_0), and d_9 for Theorem 4.6), Theorem 6.2 (xi is the free xi-function, up to a shift, only for q_1 = 0 and constant p) and Theorem 6.3 (xi does not depend on x only for constant q_1 and p) | exact (sympy, with the recursion of `checks/check2.py`); 40 digits for constant coefficients; ODE integration for three examples (about 1 minute) |
| `search_elliptic.py` | The search behind the genus-4 example: for q_1 = -s wp(x), q_0 = 0, an operator of order 4 commutes with L_3 only for s = 3, and one of order 5 for s = 3 and s = 24. With `--extended`: a parameter gamma of weight one in q_1 and q_0 = gamma (b wp + e gamma^2) gives b != 0 only for s = 3 (orders 4, 5), and s = 8, 15 commute with nothing up to order 14 (orders tested) | exact (sympy), a few seconds; 20 s with `--extended` |
| `check_reality_flows.py` | Section 2: P_r^* = (-1)^r P_r, and the flow t_r keeps q_1 real and q_0 imaginary for real t_r (r odd) or imaginary t_r (r even), for r = 1, 2, 4, 5, 7, 8 | exact, L_3^(1/3) as a pseudo-differential series |
| `check_trace_xi.py` | Theorem 4.4(i) (first trace formula): the integral of xi - xi_0 against y^2/(lambda^2 + y^2) tends to (2/3) Im q_0(x); and Theorem 4.4(iii): the odd kernel gives q_1(x)/4; for a smooth periodic potential with imaginary q_0 | monodromy matrix; 6001 values of xi (18 s); agreement about 1%, slow convergence; output in `trace_x0.3.log.txt` |
| `check_mult3.py` | Lemma 2.2 (Lagrange identity) and Proposition 5.2 (periodic coefficients): multipliers at conj(lambda) are 1/conj of those at lambda; the Green's function is i psi_- conj(chi_+) / B(psi_-, chi_+); where the three Floquet multipliers are distinct and of modulus one, G(x, x, lambda + i0) = i abs(psi)^2 / B(psi, psi) and xi = 1/2. Also the integral behind the remark on fractional powers in Section 4 | monodromy matrix, for a periodic potential with no curve (10 s); agreement 1e-13 off the real axis, 1e-8 on it |
| `check_xi_mult3.py` | Proposition 5.2(iii): xi = 1/2 on the spectrum of multiplicity three, a second test with a large periodic potential that has no curve (q_0 imaginary, nonzero) | monodromy matrix; 62 points of the multiplicity-three set, four values of x (4 s) |
| `check_xi_const.py` | The example with constant coefficients after Proposition 5.2 (q_1 = 3, q_0 = 0.7i): xi = 1/2 on the multiplicity-three interval (-2.7, 1.3); Theorem 4.4(i) and (iii), and the coefficient -(5/96) q_1^2 of the remainder in (iii) | exact residue formula in 30-digit mpmath, compared with the k-integral (about a minute) |
| `check_xi_boundary.py` | Proposition 5.5 and Corollary 4.3 for algebraic Green's functions: the terms of xi at +/- infinity, the even part -(2 sqrt3 / 9 pi)(p'' + q_1 p) abs(lambda)^(-5/3), and Theorem 4.4(ii) without a remainder. Constant coefficients and genus one | 40-digit mpmath, residue formula and Proposition 5.1(i); the integral to 4e-12 (5 s) |
| `check_lame_bands.py` | Proposition 5.1(v): the band is the spectrum of multiplicity three, via the Lame (n = 1) Hill equation for the eigenvalues of P_2 | Lame bands at 93 energies; L_3 and Hill multipliers compared at 8 values of lambda (3 s) |
| `check_hill_benchmark.py` | Benchmark of the monodromy-projector method on second-order Hill operators, where the answers are known: the Lame Green's function, xi = 1/2 on bands and 0 or 1 in gaps (Gesztesy and Simon), and the Gesztesy-Simon trace formula V = E_0 + int (1 - 2 xi) for the Mathieu potential V = 3 cos 2 pi x | monodromy projector; band edges from Hill's Fourier matrix; trace formula to 1e-8 (20 s) |
| `check_resolvent_coeffs.py` | The coefficients a_k (k <= 9, or k <= 11 with the argument 11, 30 s) and b_k = i^k d_k (k <= 7, or 9) of the high-energy expansion, by the formal WKB method, independently of the recursion of the first paper; used in Theorem 5.6 | sympy, exact; against the first paper (a_2..a_5), the exact constant-coefficient expansion (a_2..a_9), and for second order against i/(2 sqrt(E - V)) and the Lame formula (12 s) |
| `check_trace_higher.py` | Theorem 4.6 for j = 1 (the regularized first moment of xi - xi_0 equals -d_6) and j = 2 (constant coefficients, -d_9, to 1e-10) | 30-digit mpmath, Richardson extrapolation in R^(-2/3); constant coefficients to 5e-11, genus one to 3e-12 at four values of W (11 s) |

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
  - Theorem 6.2: `q_1 = 0` and `p` constant, if and only if `xi(lambda, x) = xi_0(lambda + c)` for all `x`, if and
    only if `xi(lambda, x) - xi_0(lambda) = o(lambda^(-5/3))` as `lambda -> +infinity` for every `x`.
  - Theorem 6.3: `q_1` and `p` constant, if and only if `xi(lambda, x)` does not depend on `x`, if and only if
    `xi(lambda, x) - xi(lambda, x') = o(lambda^(-8/3))` as `lambda -> +infinity` for all `x`, `x'`. The order `8/3` is
    sharp: for `q_1 = c > 0` and `p = k/c + A cos(sqrt(c) x + phi)` the difference is of exactly that order.
- Theorem 4.5 (new on 2026-12-15, fifth session, proved): the spectrum at high energy, for coefficients that are
  only bounded (`q_1`, `q_1'`, `p`; no smoothness, periodicity or decay). Let
  `M = max(sup abs(q_1)^(1/2), (sup abs(q_1') + sup abs(p))^(1/3))`. There is an absolute constant `C` such that for
  real `abs(lambda) >= C M^3`:
  - `H u = lambda u` has exactly one bounded solution `phi` up to a factor; the other two grow or decay at the rate
    `(sqrt3 / 2) abs(lambda)^(1/3)`. The Lagrange form is negative on `phi`, and with `B(phi, phi) = -1`,
    `abs(phi(x))^2 = (1/3) abs(lambda)^(-2/3) (1 + O(M^2 abs(lambda)^(-2/3)))` uniformly in `x`.
  - The Green's function extends continuously to the real axis, off the diagonal too, and
    `(G(x, x') - conj(G(x', x))) / (2 pi i) = phi(x) conj(phi(x')) / (2 pi)`.
  - So the spectrum of `H` contains `abs(lambda) > C M^3`, and is purely absolutely continuous and of multiplicity one
    there. `f -> int conj(phi(x, lambda)) f(x) dx` is the eigenfunction expansion.
  - Compared with Grébert, Guillot and Klopp (J. Differential Equations 135 (1997), read as the preprint
    mp_arc 97-9): they prove the same conclusion for quasi-periodic analytic coefficients with Diophantine
    frequencies, for every odd order, by a KAM method. Whether Theorem 4.5 is in the literature was not checked
    beyond that paper; Behncke and Hinton (Proc. London Math. Soc. 2008) is the next one to read.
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

The list of next steps, gaps and possible generalizations is in `CLAUDE.md`, under "Next steps for the second paper".
