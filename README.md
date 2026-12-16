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
| `boussinesq_curves_green_sigma.pdf` | Reading copy, 21 pages, compiled with LaTeX by `tools/build_pdf.sh`. |
| `genus3.py` | The real genus-3 example: moves three points on the curve and checks the equations. |
| `figures.py` | Makes both figures (about a minute). |
| `checks/` | One script per group of statements; see below. |
| `tools/build_pdf.sh` | Build the PDF with LaTeX (Mac). |
| `tools/build_pdf.ps1`, `tools/tex2html.py` | Build a PDF through HTML (Windows, no LaTeX). |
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
understand. Both lists should be empty.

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
| `check_m_curves.py` | Proposition 10.2: real curves with g + 1 ovals for m = 4, 5, 7, 8 (Question 3) | exact and certified: nonsingularity by exact gcd of resultants, oval count by certified root isolation of the discriminant (python-flint); the parameters for m >= 7 come from a numerical search (minutes) |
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

`boussinesq_spectral_theory.tex` (build with `sh tools/build_pdf.sh boussinesq_spectral_theory`). Checks in `spectral/checks/`:

| Script | What it tests | How |
|---|---|---|
| `check_free_xi.py` | xi of the free operator i d^3: 5/6 for lambda > 0, 1/6 for lambda < 0 | residues against numerical integral |
| `check_xi_m2.py` | Proposition 5.2 (genus one, q_1 = -3 wp(x + omega_3)): Green's function formula, Herglotz property, xi = 1/2 on the band, xi(-lambda) = 1 - xi(lambda), xi = 5/6 + (sqrt 3 / 6 pi) q_1 lambda^(-2/3) + ... | monodromy matrix by ODE integration (double precision, |lambda| <= 1000); sign fixed on the free operator |
| `check_xi_mult3.py` | Theorem 4.3: xi = 1/2 on the spectrum of multiplicity three, for a periodic potential that is not algebro-geometric (q_0 imaginary, nonzero) | monodromy matrix; 62 points of the multiplicity-three set, four values of x (4 s) |
| `check_trace_xi.py` | Theorem 4.1 (trace formulas, proved given Theorem 6.3 of paper 1): (i) the integral of xi - xi_0 against y^2/(lambda^2 + y^2) tends to (2/3) Im q_0(x); (ii) the odd kernel gives q_1(x), for a smooth periodic potential with imaginary q_0 | monodromy matrix; 6001 values of xi (18 s); agreement about 1%, slow convergence; output in `trace_x0.3.log.txt` |
| `check_xi_const.py` | Example after Corollary 4.2 (constant coefficients q_1 = 3, q_0 = 0.7i): xi = 1/2 on the multiplicity-three interval (-2.7, 1.3), and both trace formulas of Theorem 4.1, with errors decreasing like y^(-2/3) | exact residue formula in 30-digit mpmath, compared with the k-integral to 5e-32 (15 s) |
| `check_xi_boundary.py` | Theorem 5.1: the expansion of xi on the real axis at infinity for algebraic Green's functions; (i) two terms at +/- infinity, (ii) even part O(lambda^(-5/3)), (iii) int_0^inf (xi(lambda) + xi(-lambda) - 1) = (2/3) Im q_0. Constant coefficients and genus one | 40-digit mpmath, residue formula and Proposition 5.2(i); integral to 4e-12 (5 s) |
| `check_lame_bands.py` | Proposition 5.2(v): the band is the spectrum of multiplicity three, via the Lame (n = 1) Hill equation for the eigenvalues of P_2 | Lame bands at 93 energies; L_3 and Hill multipliers compared at 8 values of lambda (3 s) |
| `check_hill_benchmark.py` | Benchmark of the projector method on second-order Hill operators against known results: Lame Green's function, xi = 1/2 on bands and 0 or 1 in gaps (Gesztesy-Simon), and the Gesztesy-Simon trace formula V = E_0 + int (1 - 2 xi) for Mathieu V = 3 cos 2 pi x | monodromy projector; band edges from Hill's Fourier matrix, gap widths checked against perturbation theory; trace formula to 1e-8 (20 s) |
| `check_resolvent_coeffs.py` | The coefficients a_k (k <= 9) and b_k (k <= 7) of the high-energy expansion, by the WKB sheet formula; used in Theorem 5.3 | sympy, exact; benchmarked against paper 1 (a_2..a_5), the exact constant-coefficient expansion (a_2..a_9), and for second order against i/(2 sqrt(E - V)) and the Lame formula (12 s) |
| `check_trace_higher.py` | Theorem 5.3 for j = 1: the regularized first moment of xi - xi_0 equals Re b_6 | 30-digit mpmath, Richardson in R^(-2/3); constant coefficients to 5e-11, genus one to 3e-12 at four values of W (11 s) |

All parts of Proposition 5.2 are proved: (iv) as a case of Theorem 5.1, (v) by reduction to the Lame equation.

### Paper 2: results so far

| Result | Status |
|---|---|
| Theorem 4.1: trace formulas for Im q_0 (even kernel) and q_1 (odd kernel, y^(2/3)) | proved, given Theorem 6.3 of paper 1; tested |
| Corollary 4.2: xi for all x determines q_0, q_1; xi independent of x iff the coefficients are constant | proved |
| Theorem 4.3: xi = 1/2 on the spectrum of multiplicity three (periodic coefficients, any order) | proved; the Floquet facts used should be written out; tested |
| Theorem 5.1: convergent expansion of xi at infinity when G is algebraic (finite-gap); unregularized trace formula | proved; tested |
| Proposition 5.2: genus one, all parts | proved; tested |
| Theorem 5.3: higher trace formulas, regularized moments of xi - xi_0 = -Re(i^(j+1) b_{3j+3}); j = 1 explicit | proved; j = 1 tested |

### Paper 2: still to do

1. **Novelty.** MathSciNet search for papers citing Gesztesy and Simon, "The xi function" (Acta Math. 176, 1996), on
   odd-order operators (asked of Lotfi Hermi). Read Gesztesy and Holden, Rev. Math. Phys. 6 (1994), and check and
   read Gesztesy, Holden, Simon and Zhao, Rev. Math. Phys. 7 (1995), cited from memory. Then write to Fritz Gesztesy.
2. **Theorem 4.3:** write out the Floquet facts it uses (analytic simple multipliers, discrete exceptional set), or
   cite them from Badanin and Korotyaev.
3. **Theorem 5.3 for j = 2:** extend `check_resolvent_coeffs.py` to b_9 and test the second moment. Routine.
4. **Examples of higher genus with q_0 not constant.** Self-adjointness needs q_1 real and q_0 imaginary, a reality
   condition different from the one in paper 1 (q_0 real). Karl Unterkofler's elliptic examples have q_0 real on the
   real line, so they do not qualify. Needs either theta functions or a search among elliptic commuting pairs.
5. **The introduction and the "Goal" section** were written before the results; rewrite them as an abstract and a
   statement of results, and drop the status notes before anything is shared beyond Lotfi and Fritz.

### Paper 2: possible avenues

- **Smooth periodic coefficients that are not finite-gap.** Theorems 5.1 and 5.3 need G to be algebraic. For general
  periodic coefficients the expansion of xi on the real axis is open; high-energy Floquet asymptotics in the spirit of
  Badanin and Korotyaev may give it.
- **Averaged xi and the Floquet exponent.** For Schroedinger operators the x-average of G(x, x, z) is the derivative of
  the Floquet exponent. The same identity for L_3, with the growing multiplier, would tie the x-average of xi to the
  Lyapunov function of Badanin and Korotyaev, and give a density-of-states form of Theorem 4.3.
- **Uniqueness from one point.** Does xi(., x_0) for a single x_0, with other data, determine q_0, q_1 (the
  counterpart of the Gesztesy-Simon results)? Does xi = xi_0 off a bounded set force constant coefficients
  (Section 6 has the first step)?
- **A converse to Theorem 4.3** (reflectionless operators): if xi = 1/2 almost everywhere on a set, is the
  multiplicity three there? This is the third-order analogue of Kotani theory, for ergodic coefficients.
- **xi and the Dirichlet divisor.** For finite-gap Schroedinger operators xi encodes the Dirichlet points mu_j(x).
  Here the zeros of G are the divisor D + D* of paper 1, off the real axis; an argument-principle formula could relate
  xi to them.
- **Higher order.** Theorem 4.3 works for any order n. The trace formulas should extend to the Gelfand-Dickey
  operators of order n, with expansions in z^(1/n), using the WKB formula of Theorem 5.3 for any n.
- **The non-self-adjoint case** (Section 7): xi is not defined by the Herglotz argument. The contour argument of
  Theorem 5.3 does not use self-adjointness, so a version with arg G may survive.

### Paper 1: possible avenues

- Question 3 (curves with g + 1 ovals) for m >= 10: the random search for parameters in `checks/check_m_curves.py`
  does not finish; a constructive choice of the solitary points is needed.
- The other questions in Section 11 of paper 1.
